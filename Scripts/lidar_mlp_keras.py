import argparse
import glob
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import keras
from keras import layers

ARCHS = {
    "A": [16],
    "B": [32, 16],
    "C": [64, 32, 16],
    "D": [128, 64, 32],
}

ZONE_COLS = [f"zone_{i}" for i in range(64)]


def build_mlp(hidden, n_outputs, input_noise=0.0):
    inp = keras.Input(shape=(64,), name="lidar_64")
    x = inp
    if input_noise > 0:
        x = layers.GaussianNoise(input_noise)(x)
    for h in hidden:
        x = layers.Dense(h, activation="relu")(x)
    out = layers.Dense(n_outputs, activation="linear", name="out")(x)
    return keras.Model(inp, out, name="lidar_mlp")


def preprocess(X, max_range):
    """Neveljavne meritve (NaN, <=0, >max_range) -> max_range, nato skaliranje v [0, 1]."""
    X = np.asarray(X, dtype=np.float32).copy()
    X[~np.isfinite(X) | (X <= 0)] = max_range
    X = np.clip(X, 0, max_range)
    return X / max_range


def split_by_position(pos_ids, frac=(0.70, 0.15, 0.15), seed=0):
    """Delitev izkljucno po merilnih polozajih (position_id), nikoli po ponovitvah (frame)."""
    rng = np.random.default_rng(seed)
    uniq = np.unique(pos_ids)
    rng.shuffle(uniq)
    n = len(uniq)
    n_test = max(1, round(n * frac[2]))
    n_val = max(1, round(n * frac[1]))
    test = uniq[:n_test]
    val = uniq[n_test:n_test + n_val]
    train = uniq[n_test + n_val:]
    assert len(train) > 0, "Premalo polozajev za ucno mnozico."
    return np.isin(pos_ids, train), np.isin(pos_ids, val), np.isin(pos_ids, test)


def assign_position_id(df):
    """
    Ustvari position_id iz (distance_mm, angle, yaw).
    Vse ponovitve (frame) z istim polozajem in orientacijo dobijo enak position_id.
    """
    d_key = np.round(df["distance"].astype(float), 3)
    a_key = np.round(df["angle"].astype(float), 3)
    y_key = np.round(df["yaw"].astype(float), 3)
    keys = list(zip(d_key, a_key, y_key))
    uniq_keys = {k: i for i, k in enumerate(sorted(set(keys)))}
    return np.array([uniq_keys[k] for k in keys], dtype=np.int64)


def normalize_dataframe_schema(df, source_label="csv"):
    """Poenoti imena stolpcev v pomnilniku na zone_0..zone_63, distance, angle, yaw, position_id."""
    out = pd.DataFrame(index=df.index)

    if all(c in df.columns for c in ZONE_COLS):
        for c in ZONE_COLS:
            out[c] = pd.to_numeric(df[c], errors="coerce")
    elif all(f"d{i}" in df.columns for i in range(64)):
        for i in range(64):
            out[f"zone_{i}"] = pd.to_numeric(df[f"d{i}"], errors="coerce")
    else:
        raise ValueError(f"V viru '{source_label}' manjkajo stolpci zone_0..zone_63.")

    if "distance_mm" in df.columns:
        out["distance"] = pd.to_numeric(df["distance_mm"], errors="coerce")
    elif "distance" in df.columns:
        out["distance"] = pd.to_numeric(df["distance"], errors="coerce")
    else:
        raise ValueError(f"V viru '{source_label}' manjka stolpec 'distance_mm' (ali 'distance').")

    if "angle" not in df.columns:
        raise ValueError(f"V viru '{source_label}' manjka stolpec 'angle'.")
    out["angle"] = pd.to_numeric(df["angle"], errors="coerce")

    if "yaw" in df.columns:
        out["yaw"] = pd.to_numeric(df["yaw"], errors="coerce").fillna(0.0)
    else:
        out["yaw"] = 0.0

    if "frame" in df.columns:
        out["frame"] = pd.to_numeric(df["frame"], errors="coerce")

    if "position_id" in df.columns:
        out["position_id"] = df["position_id"]
    else:
        out["position_id"] = assign_position_id(out)

    return out


def load_logs_from_dir(logs_dir):
    """Prebere vse vl53l8cx_log_*.csv datoteke iz mape."""
    pattern = os.path.join(logs_dir, "vl53l8cx_log_*.csv")
    files = sorted(glob.glob(pattern))
    if not files:
        raise FileNotFoundError(f"Ni najdenih datotek po vzorcu: {pattern}")

    dfs = []
    for fp in files:
        raw = pd.read_csv(fp)
        dfs.append(normalize_dataframe_schema(raw, source_label=os.path.basename(fp)))

    combined = pd.concat(dfs, ignore_index=True)
    # Ce isti (distance_mm, angle, yaw) nastopa v vec datotekah, se doloci position_id
    combined["position_id"] = assign_position_id(combined)
    return combined


def make_demo_data(n_pos=40, reps=30, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    gx, gy = np.meshgrid(np.linspace(-1, 1, 8), np.linspace(-1, 1, 8))
    for p in range(n_pos):
        dist = rng.uniform(300, 900)
        ang = rng.uniform(-60, 60)
        yaw = rng.uniform(-30, 30)
        base = dist + 80 * (gx * np.sin(np.deg2rad(ang + yaw)) + gy * 0.3)
        for f_idx in range(1, reps + 1):
            m = base + rng.normal(0, 10, base.shape)
            rows.append([f_idx, yaw, dist, ang] + list(m.ravel()) + [p])
    cols = ["frame", "yaw", "distance_mm", "angle"] + ZONE_COLS + ["position_id"]
    return pd.DataFrame(rows, columns=cols)


def evaluate(model, X, y_norm, y_mean, y_std, names):
    """MAE / RMSE v realnih enotah (mm za distance_mm, stopinje za angle in yaw)."""
    pred = model.predict(X, verbose=0) * y_std + y_mean
    true = y_norm * y_std + y_mean
    err = pred - true
    return {
        n: {
            "MAE": float(np.abs(err[:, i]).mean()),
            "RMSE": float(np.sqrt((err[:, i] ** 2).mean())),
        }
        for i, n in enumerate(names)
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--logs_dir", help="Mapa z vl53l8cx_log_*.csv (brez spreminjanja izvornih datotek)")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--max_range", type=float, default=2000.0, help="Maksimalna razdalja v enakih enotah kot zone_k (mm)")
    ap.add_argument("--arch", choices=ARCHS, default="C")
    ap.add_argument("--n_outputs", type=int, choices=[2, 3], default=2)
    ap.add_argument("--epochs", type=int, default=300)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--noise", type=float, default=0.0)
    ap.add_argument("--patience", type=int, default=30)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tag", default="")
    args = ap.parse_args()

    if not (args.demo or args.csv or args.logs_dir):
        ap.error("Podajte --csv, --logs_dir ali --demo")

    keras.utils.set_random_seed(args.seed)

    if args.demo:
        df = normalize_dataframe_schema(make_demo_data(), source_label="demo")
    elif args.logs_dir:
        df = load_logs_from_dir(args.logs_dir)
    else:
        df = normalize_dataframe_schema(pd.read_csv(args.csv), source_label=args.csv)

    target_cols = ["distance", "angle", "yaw"][:args.n_outputs]
    df = df.dropna(subset=target_cols + ["position_id"]).copy()

    X = preprocess(df[ZONE_COLS].values, args.max_range)
    y = df[target_cols].values.astype(np.float32)

    tr, va, te = split_by_position(df["position_id"].values, seed=args.seed)
    print(f"Samples   train/val/test: {tr.sum()}/{va.sum()}/{te.sum()}")
    print(
        f"Positions train/val/test: {df.loc[tr, 'position_id'].nunique()}/"
        f"{df.loc[va, 'position_id'].nunique()}/{df.loc[te, 'position_id'].nunique()}"
    )

    y_mean, y_std = y[tr].mean(0), y[tr].std(0) + 1e-8
    yn = ((y - y_mean) / y_std).astype(np.float32)

    model = build_mlp(ARCHS[args.arch], args.n_outputs, args.noise)
    model.compile(optimizer=keras.optimizers.Adam(args.lr), loss="mse", metrics=["mae"])
    model.summary()

    hist = model.fit(
        X[tr], yn[tr],
        validation_data=(X[va], yn[va]),
        epochs=args.epochs,
        batch_size=args.batch,
        shuffle=True,
        verbose=2,
        callbacks=[
            keras.callbacks.EarlyStopping(
                monitor="val_loss", patience=args.patience, restore_best_weights=True
            )
        ],
    ).history

    results = {
        "val": evaluate(model, X[va], yn[va], y_mean, y_std, target_cols),
        "test": evaluate(model, X[te], yn[te], y_mean, y_std, target_cols),
    }
    print(json.dumps(results, indent=2))

    suffix = f"_{args.tag}" if args.tag else ""
    plt.figure(figsize=(6, 4))
    plt.plot(hist["loss"], label="train")
    plt.plot(hist["val_loss"], label="validation")
    plt.yscale("log")
    plt.xlabel("epoch")
    plt.ylabel("MSE (normalized)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"loss_curves_{args.arch}{suffix}.png", dpi=150)
    plt.close()

    model.save(f"lidar_mlp_{args.arch}{suffix}.keras")
    with open(f"lidar_mlp_{args.arch}{suffix}_norm.json", "w") as f:
        json.dump(
            {
                "max_range": args.max_range,
                "targets": target_cols,
                "y_mean": y_mean.tolist(),
                "y_std": y_std.tolist(),
            },
            f,
            indent=2,
        )
    print(f"Saved lidar_mlp_{args.arch}{suffix}.keras, lidar_mlp_{args.arch}{suffix}_norm.json, loss_curves_{args.arch}{suffix}.png")


if __name__ == "__main__":
    main()
