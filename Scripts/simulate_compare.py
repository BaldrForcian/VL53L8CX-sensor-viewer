import argparse
import json
import os
import struct
import keras
import numpy as np
import pandas as pd

from lidar_mlp_keras import (
    ARCHS,
    ZONE_COLS,
    build_mlp,
    evaluate,
    load_logs_from_dir,
    normalize_dataframe_schema,
    preprocess,
    split_by_position,
)


def resolve_path(path):
    if os.path.exists(path):
        return path
    root_candidate = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", path))
    return root_candidate if os.path.exists(root_candidate) else path


def load_stl_triangles(stl_path):
    """Prebere vse trikotnike (3D točke) iz binarnega ali tekstovnega (ASCII) STL modela."""
    stl_path = resolve_path(stl_path)
    with open(stl_path, "rb") as f:
        header = f.read(80)
        data = f.read()

    # Binarni STL ima 4-bajtni števec trikotnikov, nato vsak trikotnik zavzame 50 bajtov.
    if len(data) >= 4:
        tri_count = struct.unpack("<I", data[:4])[0]
        if 4 + tri_count * 50 == len(data):
            tris = np.empty((tri_count, 3, 3), dtype=np.float64)
            for i in range(tri_count):
                offset = 4 + i * 50
                verts = struct.unpack("<9f", data[offset + 12 : offset + 48])
                tris[i] = np.array(verts, dtype=np.float64).reshape(3, 3)
            return tris

    # Če ni binarni, ga preberemo kot tekstovni (ASCII) STL.
    verts, current = [], []
    for line in (header + data).decode("utf-8", errors="ignore").splitlines():
        parts = line.strip().split()
        if len(parts) == 4 and parts[0].lower() == "vertex":
            current.append([float(parts[1]), float(parts[2]), float(parts[3])])
            if len(current) == 3:
                verts.append(current)
                current = []
    return np.asarray(verts, dtype=np.float64)


def ray_triangle_intersect_batch(origins, dirs, v0, v1, v2, eps=1e-8):
    """Izračuna razdaljo od vsakega žarka do najbližjega trikotnika, ki ga žarek zadane."""
    edge1, edge2 = v1 - v0, v2 - v0
    best_t = np.full(len(origins), np.inf, dtype=np.float64)

    # Žarke obdelamo v manjših paketih.
    for start in range(0, len(origins), 256):
        o = origins[start : start + 256][:, None, :]
        d = dirs[start : start + 256][:, None, :]

        h = np.cross(d, edge2[None, :, :])
        det = np.sum(edge1[None, :, :] * h, axis=-1)
        parallel = np.abs(det) <= eps
        inv_det = np.where(parallel, 0.0, 1.0 / np.where(parallel, 1.0, det))

        s = o - v0[None, :, :]
        u = inv_det * np.sum(s * h, axis=-1)
        q = np.cross(s, edge1[None, :, :])
        v = inv_det * np.sum(d * q, axis=-1)
        t = inv_det * np.sum(edge2[None, :, :] * q, axis=-1)

        hit = (~parallel) & (u >= 0.0) & (v >= 0.0) & (u + v <= 1.0) & (t > eps)
        best_t[start : start + 256] = np.min(np.where(hit, t, np.inf), axis=1)

    return best_t


def zone_directions_8x8(fov_h_deg=45.0, fov_v_deg=45.0):
    """Vrne 64 smernih vektorjev za mrežo 8x8 con glede na vidno polje senzorja."""
    az = np.linspace(-np.deg2rad(fov_h_deg) / 2, np.deg2rad(fov_h_deg) / 2, 8)
    el = np.linspace(np.deg2rad(fov_v_deg) / 2, -np.deg2rad(fov_v_deg) / 2, 8)
    aa, ee = np.meshgrid(az, el)
    dirs = np.stack([np.cos(ee) * np.cos(aa), np.cos(ee) * np.sin(aa), np.sin(ee)], axis=-1)
    dirs = dirs.reshape(64, 3)
    return dirs / np.linalg.norm(dirs, axis=-1, keepdims=True)


def rot_z(deg):
    """Vrne 3D rotacijsko matriko za zasuk okoli navpične osi Z (v stopinjah)."""
    rad = np.deg2rad(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]], dtype=np.float64)


def simulate_lidar_8x8(
    tris,
    distance,
    position_angle_deg,
    lidar_yaw_deg=0.0,
    sensor_height=0.0,
    pitch_deg=0.0,
    fov_h_deg=45.0,
    fov_v_deg=45.0,
    max_range=2000.0,
    bias_mat=None,
    noise_std=0.0,
    rng=None,
):
    """Simulira eno meritev 8x8 LiDAR-ja na podani razdalji, kotu položaja in yaw kotu senzorja."""
    pos_rad = np.deg2rad(position_angle_deg)
    origin = np.array([-distance * np.cos(pos_rad), -distance * np.sin(pos_rad), sensor_height])

    # yaw = 0 pomeni smer naprej vzdolž vzdolžne osi letala; pitch doda nagib gor/dol.
    rot = rot_z(position_angle_deg + lidar_yaw_deg)
    if pitch_deg != 0.0:
        pr = np.deg2rad(pitch_deg)
        rot = rot @ np.array([
            [np.cos(pr), 0.0, np.sin(pr)],
            [0.0, 1.0, 0.0],
            [-np.sin(pr), 0.0, np.cos(pr)],
        ])

    world_dirs = zone_directions_8x8(fov_h_deg, fov_v_deg) @ rot.T
    origins = np.broadcast_to(origin, world_dirs.shape)

    dists = ray_triangle_intersect_batch(origins, world_dirs, tris[:, 0], tris[:, 1], tris[:, 2])
    invalid = (~np.isfinite(dists)) | (dists <= 0.0) | (dists > max_range)
    mat = np.where(invalid, max_range, dists).reshape(8, 8)

    valid = mat < max_range
    if bias_mat is not None:
        mat = np.where(valid, mat + bias_mat, max_range)
    if noise_std > 0.0:
        rng = rng or np.random.default_rng(0)
        noisy = np.clip(mat + rng.normal(0.0, noise_std, size=(8, 8)), 0.0, max_range)
        mat = np.where(valid, noisy, max_range)

    return mat


def calibrate_against_real(df_real, tris, args):
    """Primerja simulirane 8x8 matrike z realnimi meritvami ter oceni sistematični odmik (bias) in šum."""
    sim_mats, real_mats = [], []
    for _, row in df_real.iterrows():
        sim_mats.append(
            simulate_lidar_8x8(
                tris,
                float(row["distance"]),
                float(row["angle"]),
                float(row["yaw"]),
                args.sensor_height,
                args.pitch_deg,
                args.fov_h,
                args.fov_v,
                args.max_range,
            )
        )
        real_mats.append(row[ZONE_COLS].values.astype(np.float64).reshape(8, 8))

    sim_arr, real_arr = np.stack(sim_mats), np.stack(real_mats)
    valid = (sim_arr < args.max_range) & (real_arr > 0) & (real_arr < args.max_range)
    diff = np.where(valid, real_arr - sim_arr, np.nan)

    bias_mat = np.where(np.any(valid, axis=0), np.nanmean(diff, axis=0), 0.0)
    residual = diff - bias_mat[None, :, :]
    return {
        "global_bias": float(np.nanmean(diff)) if np.any(valid) else 0.0,
        "noise_std": float(np.nanstd(residual)) if np.any(valid) else 0.0,
        "bias_mat_8x8": np.nan_to_num(bias_mat, nan=0.0).tolist(),
    }


def generate_synthetic_dataset(tris, args, bias_mat, noise_std, n_positions=120, reps=15, seed=42):
    """Ustvari sintetični nabor podatkov z novimi položaji, naključnim yaw kotom in dodanim šumom."""
    rng = np.random.default_rng(seed)
    rows = []
    for p in range(n_positions):
        dist = float(rng.uniform(args.dist_min, args.dist_max))
        ang = float(rng.uniform(args.ang_min, args.ang_max))
        yaw = float(rng.uniform(args.yaw_min, args.yaw_max))
        base = simulate_lidar_8x8(
            tris, dist, ang, yaw, args.sensor_height, args.pitch_deg,
            args.fov_h, args.fov_v, args.max_range, bias_mat=bias_mat
        )
        valid = base < args.max_range
        for f_idx in range(1, reps + 1):
            noisy = np.clip(base + rng.normal(0.0, noise_std, size=(8, 8)), 0.0, args.max_range)
            m = np.where(valid, noisy, args.max_range)
            rows.append([f_idx, yaw, dist, ang] + list(m.ravel()) + [f"sim_{p}"])

    return pd.DataFrame(rows, columns=["frame", "yaw", "distance_mm", "angle"] + ZONE_COLS + ["position_id"])


def train_eval_split(df_train, df_val, df_test, target_cols, args):
    """Nauči MLP model na podani učni/validacijski množici in vrne napake na testni množici."""
    X_tr = preprocess(df_train[ZONE_COLS].values, args.max_range)
    X_va = preprocess(df_val[ZONE_COLS].values, args.max_range)
    X_te = preprocess(df_test[ZONE_COLS].values, args.max_range)

    y_tr = df_train[target_cols].values.astype(np.float32)
    y_va = df_val[target_cols].values.astype(np.float32)
    y_te = df_test[target_cols].values.astype(np.float32)

    y_mean, y_std = y_tr.mean(0), y_tr.std(0) + 1e-8
    model = build_mlp(ARCHS[args.arch], len(target_cols), input_noise=args.noise)
    model.compile(optimizer=keras.optimizers.Adam(args.lr), loss="mse", metrics=["mae"])
    model.fit(
        X_tr, (y_tr - y_mean) / y_std,
        validation_data=(X_va, (y_va - y_mean) / y_std),
        epochs=args.epochs,
        batch_size=args.batch,
        shuffle=True,
        verbose=0,
        callbacks=[keras.callbacks.EarlyStopping(monitor="val_loss", patience=args.patience, restore_best_weights=True)],
    )
    return {
        "val": evaluate(model, X_va, (y_va - y_mean) / y_std, y_mean, y_std, target_cols),
        "test": evaluate(model, X_te, (y_te - y_mean) / y_std, y_mean, y_std, target_cols),
    }


def main():
    """Prebere podatke, izvede kalibracijo in simulacijo ter primerja modele na realnih, sintetičnih in kombiniranih podatkih."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--stl", required=True)
    ap.add_argument("--real_csv")
    ap.add_argument("--logs_dir")
    ap.add_argument("--max_range", type=float, default=2000.0)
    ap.add_argument("--fov_h", type=float, default=45.0)
    ap.add_argument("--fov_v", type=float, default=45.0)
    ap.add_argument("--sensor_height", type=float, default=0.0)
    ap.add_argument("--pitch_deg", type=float, default=0.0)
    ap.add_argument("--dist_min", type=float, default=200.0)
    ap.add_argument("--dist_max", type=float, default=1500.0)
    ap.add_argument("--ang_min", type=float, default=-60.0)
    ap.add_argument("--ang_max", type=float, default=60.0)
    ap.add_argument("--yaw_min", type=float, default=-35.0)
    ap.add_argument("--yaw_max", type=float, default=35.0)
    ap.add_argument("--sim_positions", type=int, default=120)
    ap.add_argument("--sim_reps", type=int, default=15)
    ap.add_argument("--arch", choices=ARCHS, default="C")
    ap.add_argument("--n_outputs", type=int, choices=[2, 3], default=3)
    ap.add_argument("--epochs", type=int, default=250)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--noise", type=float, default=0.01)
    ap.add_argument("--patience", type=int, default=25)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    if not (args.real_csv or args.logs_dir):
        ap.error("Podajte --real_csv ali --logs_dir")

    keras.utils.set_random_seed(args.seed)
    tris = load_stl_triangles(args.stl)
    target_cols = ["distance", "angle", "yaw"][: args.n_outputs]

    df_real = (
        load_logs_from_dir(resolve_path(args.logs_dir))
        if args.logs_dir
        else normalize_dataframe_schema(pd.read_csv(resolve_path(args.real_csv)), source_label=args.real_csv)
    )
    df_real = df_real.dropna(subset=["distance", "angle", "position_id"]).copy()

    tr_m, va_m, te_m = split_by_position(df_real["position_id"].values, seed=args.seed)
    df_real_tr, df_real_va, df_real_te = df_real[tr_m], df_real[va_m], df_real[te_m]

    cal = calibrate_against_real(df_real_tr, tris, args)
    with open("lidar_calibration.json", "w") as f:
        json.dump(cal, f, indent=2)
    print(f"Kalibracija: global_bias={cal['global_bias']:.3f}, noise_std={cal['noise_std']:.3f}")

    df_sim_raw = generate_synthetic_dataset(
        tris, args, np.array(cal["bias_mat_8x8"]), max(cal["noise_std"], 1.0),
        args.sim_positions, args.sim_reps, seed=args.seed + 100
    )
    df_sim_raw.to_csv("synthetic_lidar_data.csv", index=False)
    df_sim = normalize_dataframe_schema(df_sim_raw, source_label="synthetic")

    sim_tr_m, sim_va_m, _ = split_by_position(df_sim["position_id"].values, frac=(0.8, 0.2, 0.0), seed=args.seed)
    df_sim_tr, df_sim_va = df_sim[sim_tr_m], df_sim[sim_va_m]

    comparison = {
        "real_only": train_eval_split(df_real_tr, df_real_va, df_real_te, target_cols, args),
        "synthetic_only": train_eval_split(df_sim_tr, df_sim_va, df_real_te, target_cols, args),
        "combined": train_eval_split(
            pd.concat([df_real_tr, df_sim_tr], ignore_index=True),
            pd.concat([df_real_va, df_sim_va], ignore_index=True),
            df_real_te,
            target_cols,
            args,
        ),
    }
    print("=== Primerjava (vrednoteno na realnem testnem naboru po položajih) ===")
    print(json.dumps(comparison, indent=2))
    with open("comparison_results.json", "w") as f:
        json.dump(comparison, f, indent=2)


if __name__ == "__main__":
    main()
