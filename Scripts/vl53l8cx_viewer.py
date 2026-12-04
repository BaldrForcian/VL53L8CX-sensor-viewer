"""Live 8x8 VL53L8CX ranging viewer for USART3 or USB CDC virtual COM ports."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
import math
import os
from pathlib import Path
import queue
import tempfile
import threading
import tkinter as tk
from tkinter import messagebox, ttk
from typing import TextIO

import serial
from serial.tools import list_ports


BACKGROUND = "#212224"
PANEL = "#30353d"
EMPTY_CELL = "#30353d"
FOREGROUND = "#e5edf7"
MUTED = "#91a0b7"
ACCENT = "#38bdf8"
MAX_DISTANCE_MM = 4000
DISTANCE_BAND_MM = 100
MAX_GRADIENT_MM_PER_ZONE = 500.0
SHARP_EDGE_THRESHOLD_PERCENT = 50.0
DISTANCE_COLOR_STOPS = (
    (0, "#ef4444"),
    (150, "#a855f7"),
    (350, "#3b82f6"),
    (MAX_DISTANCE_MM, "#22c55e"),
)
REPORT_BUFFER_SIZE = 2048
UINT32_MAX = 0xFFFFFFFF
TARGET_LOG_FRAMES = 3
ZONES_PER_FRAME = 64


@dataclass(frozen=True)
class LogPoseInput:
    yaw: float
    distance: float
    angle: float


def parse_frame_timing_line(line: str) -> tuple[int, int, int | None] | None:
    """Parse frame uptime, interrupt interval, and ranging-read time."""
    fields = line.strip().split(",")
    if len(fields) not in (3, 4) or fields[0].strip().lower() != "frame":
        return None

    try:
        timestamp_ms, interval_ms = int(fields[1]), int(fields[2])
        read_duration_us = int(fields[3]) if len(fields) == 4 else None
    except ValueError:
        return None

    if not (
        0 <= timestamp_ms <= UINT32_MAX
        and 0 <= interval_ms <= UINT32_MAX
        and (read_duration_us is None or 0 <= read_duration_us <= UINT32_MAX)
    ):
        return None
    return timestamp_ms, interval_ms, read_duration_us


def parse_measurement_line(line: str) -> tuple[int, int, int] | None:
    """Parse one firmware CSV record: zone,distance_mm,status."""
    fields = line.strip().split(",")
    if len(fields) != 3:
        return None

    try:
        zone, distance_mm, status = (int(field) for field in fields)
    except ValueError:
        return None

    if not (0 <= zone < 64 and 0 <= status <= 255):
        return None
    return zone, distance_mm, status


def blend_color(background: str, foreground: str, amount: float) -> str:
    """Blend two #RRGGBB colors."""
    amount = min(max(amount, 0.0), 1.0)
    background_rgb = tuple(int(background[index:index + 2], 16) for index in (1, 3, 5))
    foreground_rgb = tuple(int(foreground[index:index + 2], 16) for index in (1, 3, 5))
    result = tuple(
        round(start + (end - start) * amount)
        for start, end in zip(background_rgb, foreground_rgb)
    )
    return "#{:02x}{:02x}{:02x}".format(*result)


def distance_color(distance_mm: int) -> str:
    """Map 100 mm distance bands from close red to distant green."""
    distance = min(max(distance_mm, 0), MAX_DISTANCE_MM)
    position = min(
        (distance // DISTANCE_BAND_MM) * DISTANCE_BAND_MM + DISTANCE_BAND_MM // 2,
        MAX_DISTANCE_MM,
    )

    for stop_index in range(1, len(DISTANCE_COLOR_STOPS)):
        upper_position, upper_color = DISTANCE_COLOR_STOPS[stop_index]
        if position <= upper_position:
            lower_position, lower_color = DISTANCE_COLOR_STOPS[stop_index - 1]
            fraction = (position - lower_position) / (upper_position - lower_position)
            return blend_color(lower_color, upper_color, fraction)
    return DISTANCE_COLOR_STOPS[-1][1]


def _axis_gradient(
    center_distance: int,
    before_distance: int | None,
    after_distance: int | None,
) -> tuple[float, bool]:
    if before_distance is not None and after_distance is not None:
        return (after_distance - before_distance) / 2.0, True
    if after_distance is not None:
        return float(after_distance - center_distance), True
    if before_distance is not None:
        return float(center_distance - before_distance), True
    return 0.0, False


def spatial_distance_gradients(
    measurements: dict[int, tuple[int, int]],
    current_zones: set[int],
) -> dict[int, float]:
    """Calculate fresh per-zone spatial depth gradients in mm per zone."""
    gradients = {}
    for zone in current_zones:
        row, column = divmod(zone, 8)
        center_distance = measurements[zone][0]
        left = measurements[zone - 1][0] if column > 0 and zone - 1 in current_zones else None
        right = measurements[zone + 1][0] if column < 7 and zone + 1 in current_zones else None
        above = measurements[zone - 8][0] if row > 0 and zone - 8 in current_zones else None
        below = measurements[zone + 8][0] if row < 7 and zone + 8 in current_zones else None
        gradient_x, has_horizontal_neighbor = _axis_gradient(center_distance, left, right)
        gradient_y, has_vertical_neighbor = _axis_gradient(center_distance, above, below)
        if has_horizontal_neighbor or has_vertical_neighbor:
            gradients[zone] = math.hypot(gradient_x, gradient_y)
    return gradients


def gradient_color(gradient_mm_per_zone: float) -> str:
    """Color flat areas green and stronger depth edges red."""
    strength = min(max(gradient_mm_per_zone / MAX_GRADIENT_MM_PER_ZONE, 0.0), 1.0)
    return blend_color("#22c55e", "#ef4444", strength)


def relative_distance_difference_percent(first_distance: int, second_distance: int) -> float:
    """Return the symmetric percent difference between two distances."""
    mean_distance = (abs(first_distance) + abs(second_distance)) / 2.0
    if mean_distance == 0:
        return 0.0
    return abs(first_distance - second_distance) / mean_distance * 100.0


def sharp_edge_paths(
    measurements: dict[int, tuple[int, int]],
    current_zones: set[int],
) -> list[list[tuple[int, int]]]:
    """Trace connected grid boundaries where fresh neighboring depths jump."""
    segments: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for zone in current_zones:
        neighbors = []
        if zone % 8 < 7:
            neighbors.append(zone + 1)
        if zone < 56:
            neighbors.append(zone + 8)

        for neighbor in neighbors:
            if neighbor not in current_zones:
                continue
            difference_percent = relative_distance_difference_percent(
                measurements[zone][0], measurements[neighbor][0]
            )
            if difference_percent < SHARP_EDGE_THRESHOLD_PERCENT:
                continue

            row, column = divmod(zone, 8)
            neighbor_row, neighbor_column = divmod(neighbor, 8)
            if row == neighbor_row:
                boundary = max(column, neighbor_column)
                segment = ((boundary, row), (boundary, row + 1))
            else:
                boundary = max(row, neighbor_row)
                segment = ((column, boundary), (column + 1, boundary))
            segments.add(tuple(sorted(segment)))

    adjacency: dict[tuple[int, int], set[tuple[int, int]]] = {}
    for start, end in segments:
        adjacency.setdefault(start, set()).add(end)
        adjacency.setdefault(end, set()).add(start)

    unused = set(segments)
    paths = []
    while unused:
        endpoints = [
            point for point, connected in adjacency.items()
            if len(connected) != 2
            and any(tuple(sorted((point, neighbor))) in unused for neighbor in connected)
        ]
        start = endpoints[0] if endpoints else next(iter(unused))[0]
        path = [start]
        current = start
        while True:
            next_point = next(
                (
                    neighbor for neighbor in adjacency[current]
                    if tuple(sorted((current, neighbor))) in unused
                ),
                None,
            )
            if next_point is None:
                break
            unused.remove(tuple(sorted((current, next_point))))
            path.append(next_point)
            current = next_point
            if len(adjacency[current]) != 2:
                break
        if len(path) > 1:
            paths.append(path)
    return paths


class VL53L8CXViewer(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("VL53L8CX · 8×8 Range Viewer")
        self.geometry("1280x860")
        self.minsize(1050, 700)
        self.configure(background=BACKGROUND)

        self.events: queue.Queue = queue.Queue()
        self.reader_thread: threading.Thread | None = None
        self.stop_event: threading.Event | None = None
        self.measurements: dict[int, tuple[int, int]] = {}
        self.current_frame_zones: set[int] = set()
        self.frame_count = 0
        self.frame_timestamp_ms: int | None = None
        self.measurement_interval_ms: int | None = None
        self.read_duration_us: int | None = None
        self._frame_metadata_seen = False
        self.firmware_error: str | None = None

        self.log_file: TextIO | None = None
        self.log_path: str | None = None
        self._log_tmp_path: Path | None = None
        self._log_final_path: Path | None = None
        self._log_pose: LogPoseInput | None = None
        self._logged_frames = 0
        self._logged_frame_open = False
        self._logged_frame_zones: set[int] = set()
        self._logged_frame_records: list[tuple] = []

        self.port_var = tk.StringVar()
        self.baud_var = tk.StringVar(value="230400")
        self.gradient_overlay_var = tk.BooleanVar(value=False)
        self.edge_curve_var = tk.BooleanVar(value=False)
        self.stale_view_var = tk.BooleanVar(value=True)
        self.summary_var = tk.StringVar(value="Waiting for ranging data")
        self.log_status_var = tk.StringVar(value="Not logging")

        self._build_ui()
        self.refresh_ports()
        self.after(40, self._poll_events)
        self.protocol("WM_DELETE_WINDOW", self._close)

    def _build_ui(self) -> None:
        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")
        self.option_add("*TCombobox*Listbox.foreground", "#000000")
        self.option_add("*TCombobox*Listbox.background", "#ffffff")
        style.configure(
            "Range.TCombobox",
            fieldbackground="#ffffff",
            background="#ffffff",
            foreground="#000000",
            arrowcolor="#000000",
        )
        style.map(
            "Range.TCombobox",
            fieldbackground=[("readonly", "#ffffff")],
            foreground=[("readonly", "#000000")],
        )

        layout = tk.Frame(self, background=BACKGROUND, padx=18, pady=16)
        layout.pack(fill="both", expand=True)

        sidebar = tk.Frame(layout, background=BACKGROUND, width=350)
        sidebar.pack(side="left", fill="y", padx=(0, 32))
        sidebar.pack_propagate(False)

        header = tk.Frame(sidebar, background=BACKGROUND)
        header.pack(fill="x", pady=(0, 18))
        tk.Label(
            header,
            text="VL53L8CX",
            font=("Segoe UI", 23, "bold"),
            foreground=FOREGROUND,
            background=BACKGROUND,
        ).pack(anchor="w")

        controls = tk.Frame(sidebar, background=PANEL, padx=14, pady=14)
        controls.pack(fill="x")

        tk.Label(
            controls, text="Serial / USB VCP port", foreground=FOREGROUND, background=PANEL
        ).pack(anchor="w")
        port_row = tk.Frame(controls, background=PANEL)
        port_row.pack(fill="x", pady=(5, 12))
        self.port_box = ttk.Combobox(
            port_row, textvariable=self.port_var, state="readonly", width=20,
            style="Range.TCombobox",
        )
        self.port_box.pack(side="left", fill="x", expand=True, padx=(0, 6))
        tk.Button(
            port_row, text="Scan", command=self.refresh_ports,
            background="#26354a", foreground=FOREGROUND, activebackground="#344862",
            activeforeground=FOREGROUND, relief="flat", padx=12, pady=6,
        ).pack(side="right")

        tk.Label(
            controls, text="USART3 baud", foreground=FOREGROUND, background=PANEL
        ).pack(anchor="w")
        tk.Entry(
            controls, textvariable=self.baud_var, width=12,
            background="#0f1725", foreground=FOREGROUND, insertbackground=FOREGROUND,
            relief="flat",
        ).pack(fill="x", pady=(5, 12), ipady=7)

        self.connect_button = tk.Button(
            controls, text="Connect", command=self.toggle_connection,
            background="#0ea5e9", foreground="#06111e", activebackground="#38bdf8",
            activeforeground="#06111e", relief="flat", font=("Segoe UI", 10, "bold"),
            padx=18, pady=9,
        )
        self.connect_button.pack(fill="x")

        tk.Label(
            controls, text="CSV DATA LOG", foreground=MUTED, background=PANEL,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(14, 4))
        self.log_button = tk.Button(
            controls, text="Start CSV logging", command=self._toggle_logging,
            background="#26354a", foreground=FOREGROUND, activebackground="#344862",
            activeforeground=FOREGROUND, relief="flat", padx=12, pady=6,
        )
        self.log_button.pack(fill="x")
        tk.Label(
            controls, textvariable=self.log_status_var, foreground=MUTED,
            background=PANEL, font=("Segoe UI", 8), justify="left",
            wraplength=310,
        ).pack(anchor="w", pady=(4, 0))

        metrics = tk.Frame(sidebar, background=PANEL, padx=12, pady=10)
        metrics.pack(fill="x", pady=(12, 0))
        tk.Label(
            metrics, text="FRAME METRICS", foreground=MUTED, background=PANEL,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w")
        tk.Label(
            metrics, textvariable=self.summary_var, foreground=FOREGROUND,
            background=PANEL, font=("Segoe UI", 10),
            justify="left", wraplength=310,
        ).pack(anchor="w", pady=(4, 0))

        options = tk.Frame(sidebar, background=PANEL, padx=16, pady=16)
        options.pack(fill="x", pady=(12, 0))
        tk.Label(
            options, text="DISPLAY OPTIONS", foreground=MUTED, background=PANEL,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(0, 6))
        tk.Checkbutton(
            options, text="Spatial gradient overlay",
            variable=self.gradient_overlay_var, command=self._draw_grid,
            foreground=FOREGROUND, background=PANEL, activeforeground=FOREGROUND,
            activebackground=PANEL, selectcolor="#0f1725",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(4, 0))
        tk.Checkbutton(
            options, text="Sharp-edge curve",
            variable=self.edge_curve_var, command=self._draw_grid,
            foreground=FOREGROUND, background=PANEL, activeforeground=FOREGROUND,
            activebackground=PANEL, selectcolor="#0f1725",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(6, 0))
        tk.Checkbutton(
            options, text="Show stale readings",
            variable=self.stale_view_var, command=self._draw_grid,
            foreground=FOREGROUND, background=PANEL, activeforeground=FOREGROUND,
            activebackground=PANEL, selectcolor="#0f1725",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(6, 0))

        self.canvas = tk.Canvas(
            layout, background=BACKGROUND, highlightthickness=0,
        )
        self.canvas.pack(side="left", fill="both", expand=True, padx=(12, 0))
        self.canvas.bind("<Configure>", self._draw_grid)

    def _prompt_log_pose(self) -> LogPoseInput | None:
        dialog = tk.Toplevel(self)
        dialog.title("Sensor Pose Metadata")
        dialog.configure(background=PANEL)
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()

        tk.Label(
            dialog,
            text="Enter pose for this 3-read log:",
            foreground=FOREGROUND,
            background=PANEL,
            font=("Segoe UI", 10, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=14, pady=(14, 10))

        entries: dict[str, tk.Entry] = {}
        fields = (
            ("yaw", "Yaw:"),
            ("distance", "Distance:"),
            ("angle", "Angle:"),
        )
        for idx, (key, label_text) in enumerate(fields, start=1):
            tk.Label(
                dialog, text=label_text, foreground=FOREGROUND, background=PANEL
            ).grid(row=idx, column=0, sticky="w", padx=(14, 8), pady=5)
            entry = tk.Entry(
                dialog,
                width=18,
                background="#0f1725",
                foreground=FOREGROUND,
                insertbackground=FOREGROUND,
                relief="flat",
            )
            entry.grid(row=idx, column=1, sticky="ew", padx=(0, 14), pady=5, ipady=4)
            entries[key] = entry

        entries["yaw"].focus_set()
        result: list[LogPoseInput | None] = [None]

        def on_submit(_: tk.Event | None = None) -> None:
            try:
                yaw = float(entries["yaw"].get().strip())
                distance = float(entries["distance"].get().strip())
                angle = float(entries["angle"].get().strip())
                if not (
                    math.isfinite(yaw)
                    and math.isfinite(distance)
                    and math.isfinite(angle)
                ):
                    raise ValueError
            except ValueError:
                messagebox.showerror(
                    "Invalid input",
                    "Enter valid finite numbers for yaw, distance, and angle.",
                    parent=dialog,
                )
                return
            result[0] = LogPoseInput(yaw=yaw, distance=distance, angle=angle)
            dialog.destroy()

        def on_cancel() -> None:
            dialog.destroy()

        dialog.protocol("WM_DELETE_WINDOW", on_cancel)
        dialog.bind("<Return>", on_submit)
        dialog.bind("<Escape>", lambda _: on_cancel())

        btn_row = tk.Frame(dialog, background=PANEL)
        btn_row.grid(row=4, column=0, columnspan=2, sticky="e", padx=14, pady=(10, 14))
        tk.Button(
            btn_row,
            text="Cancel",
            command=on_cancel,
            background="#26354a",
            foreground=FOREGROUND,
            relief="flat",
            padx=12,
            pady=5,
        ).pack(side="left", padx=(0, 8))
        tk.Button(
            btn_row,
            text="Start",
            command=on_submit,
            background="#0ea5e9",
            foreground="#06111e",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=5,
        ).pack(side="left")

        self.wait_window(dialog)
        return result[0]

    def _toggle_logging(self) -> None:
        if self._log_tmp_path is not None:
            self._stop_logging(commit=self._logged_frames == TARGET_LOG_FRAMES)
            return

        pose = self._prompt_log_pose()
        if pose is None:
            return

        log_file: TextIO | None = None
        tmp_path: Path | None = None
        final_path: Path | None = None
        timestamp = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S_%f")

        try:
            directory = Path(__file__).resolve().parent / "LOGS"
            directory.mkdir(exist_ok=True)
            counter = 0
            while True:
                suffix = f"_{counter}" if counter else ""
                final_path = directory / f"vl53l8cx_log_{timestamp}{suffix}.csv"
                if not final_path.exists():
                    break
                counter += 1

            fd, raw_tmp = tempfile.mkstemp(
                prefix=".tmp_vl53_", suffix=".csv", dir=str(directory)
            )
            os.close(fd)
            tmp_path = Path(raw_tmp)
            log_file = tmp_path.open("w", newline="", encoding="utf-8")
            csv.writer(log_file).writerow((
                "record_type",
                "host_time",
                "logged_frame",
                "source_frame",
                "uptime_ms",
                "interrupt_interval_ms",
                "read_duration_us",
                "zone",
                "distance_mm",
                "status",
                "yaw",
                "distance",
                "angle",
            ))
            log_file.flush()
            os.fsync(log_file.fileno())
        except OSError as error:
            detail = str(error)
            if log_file is not None:
                try:
                    log_file.close()
                except OSError as close_error:
                    detail += f"\nCould not close the log file: {close_error}"
            if tmp_path is not None:
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError as unlink_error:
                    detail += f"\nCould not remove temporary file: {unlink_error}"
            messagebox.showerror("CSV logging error", detail, parent=self)
            return

        self.log_file = log_file
        self._log_tmp_path = tmp_path
        self._log_final_path = final_path
        self._log_pose = pose
        self._logged_frames = 0
        self._logged_frame_open = False
        self._logged_frame_zones.clear()
        self._logged_frame_records.clear()
        self.log_path = str(final_path)
        self.log_status_var.set(
            f"Logging 0/{TARGET_LOG_FRAMES} reads to {final_path.name}"
        )
        self.log_button.configure(text="Stop CSV logging")

    def _create_log_row(
        self,
        record_type: str,
        zone: int | None = None,
        distance_mm: int | None = None,
        status: int | None = None,
    ) -> tuple:
        return (
            record_type,
            datetime.now().astimezone().isoformat(timespec="milliseconds"),
            self._logged_frames + 1,
            self.frame_count,
            self.frame_timestamp_ms,
            self.measurement_interval_ms,
            self.read_duration_us,
            zone,
            distance_mm,
            status,
            self._log_pose.yaw if self._log_pose is not None else None,
            self._log_pose.distance if self._log_pose is not None else None,
            self._log_pose.angle if self._log_pose is not None else None,
        )

    def _discard_current_logged_frame(self) -> None:
        self._logged_frame_open = False
        self._logged_frame_zones.clear()
        self._logged_frame_records.clear()

    def _complete_current_logged_frame(self) -> None:
        if (
            not self._logged_frame_open
            or len(self._logged_frame_zones) != ZONES_PER_FRAME
            or self.log_file is None
        ):
            return

        try:
            writer = csv.writer(self.log_file)
            writer.writerows(self._logged_frame_records)
            self.log_file.flush()
            os.fsync(self.log_file.fileno())
        except OSError as error:
            self._stop_logging(error=error, commit=False)
            return

        self._logged_frames += 1
        self._discard_current_logged_frame()

        if self._log_final_path is not None:
            self.log_status_var.set(
                f"Logging {self._logged_frames}/{TARGET_LOG_FRAMES} reads "
                f"to {self._log_final_path.name}"
            )

        if self._logged_frames == TARGET_LOG_FRAMES:
            self._stop_logging(commit=True)

    def _stop_logging(
        self, error: OSError | None = None, commit: bool = True
    ) -> None:
        log_file = self.log_file
        tmp_path = self._log_tmp_path
        final_path = self._log_final_path
        display_name = final_path.name if final_path else (self.log_path or "CSV log")

        should_commit = (
            commit
            and error is None
            and self._logged_frames == TARGET_LOG_FRAMES
        )

        self.log_file = None
        self._log_tmp_path = None
        self._log_final_path = None
        self._log_pose = None
        self._discard_current_logged_frame()
        self.log_path = None
        self.log_button.configure(text="Start CSV logging")

        close_error: OSError | None = None
        if log_file is not None:
            try:
                log_file.flush()
                os.fsync(log_file.fileno())
            except OSError as flush_error:
                if error is None:
                    error = flush_error
                should_commit = False
            try:
                log_file.close()
            except OSError as caught_error:
                close_error = caught_error
                should_commit = False

        if error is not None or close_error is not None or not should_commit:
            if tmp_path is not None:
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError as unlink_error:
                    if error is None:
                        error = unlink_error

            if error is not None or close_error is not None:
                detail = f"Could not write to {display_name}: {error}" if error else ""
                if close_error is not None:
                    if detail:
                        detail += "\n"
                    detail += f"Could not close {display_name}: {close_error}"
                self.log_status_var.set("Logging stopped with an error")
                messagebox.showerror("CSV logging error", detail, parent=self)
            elif self._logged_frames == TARGET_LOG_FRAMES:
                self.log_status_var.set("Not logging")
            else:
                self.log_status_var.set(
                    f"Log discarded: {self._logged_frames}/{TARGET_LOG_FRAMES} "
                    "complete reads"
                )
            return

        if tmp_path is not None and final_path is not None and tmp_path.exists():
            try:
                os.replace(tmp_path, final_path)
                self.log_status_var.set(f"Saved {final_path.name}")
            except OSError as replace_error:
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError:
                    pass
                self.log_status_var.set("Logging stopped with an error")
                messagebox.showerror(
                    "CSV logging error",
                    f"Could not finalize {display_name}: {replace_error}",
                    parent=self,
                )
        else:
            self.log_status_var.set("Not logging")

    def _write_log_record(
        self,
        record_type: str,
        zone: int | None = None,
        distance_mm: int | None = None,
        status: int | None = None,
    ) -> None:
        if self.log_file is None or self._log_pose is None:
            return

        if record_type == "frame":
            self._discard_current_logged_frame()

            if self._logged_frames >= TARGET_LOG_FRAMES:
                self._stop_logging(commit=True)
                return

            self._logged_frame_open = True
            self._logged_frame_records.append(self._create_log_row("frame"))
            return

        if record_type == "empty_frame":
            self._discard_current_logged_frame()
            return

        if record_type != "measurement":
            return

        if not self._logged_frame_open:
            return

        if zone is None or not 0 <= zone < ZONES_PER_FRAME:
            return

        if zone in self._logged_frame_zones:
            return

        self._logged_frame_zones.add(zone)
        self._logged_frame_records.append(
            self._create_log_row(
                "measurement",
                zone,
                distance_mm,
                status,
            )
        )

        if len(self._logged_frame_zones) == ZONES_PER_FRAME:
            self._complete_current_logged_frame()

    def refresh_ports(self) -> None:
        previous = self.port_var.get()
        ports = list(list_ports.comports())
        labels = [
            f"{port.device} — {port.description or 'Serial device'}"
            for port in ports
        ]
        self.port_box["values"] = labels
        if previous in labels:
            self.port_var.set(previous)
        elif labels:
            self.port_var.set(labels[0])
        else:
            self.port_var.set("")

    def toggle_connection(self) -> None:
        if self.stop_event is not None:
            self.stop_event.set()
            self.connect_button.configure(state="disabled", text="Stopping…")
            return

        selected_port = self.port_var.get()
        if not selected_port:
            messagebox.showwarning(
                "No serial port selected",
                "Select a serial / USB VCP port before connecting.",
                parent=self,
            )
            return
        try:
            baud = int(self.baud_var.get())
            if baud <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid baud rate",
                "Enter a positive baud rate.",
                parent=self,
            )
            return

        port = selected_port.split(" — ", 1)[0]
        self.stop_event = threading.Event()
        self.reader_thread = threading.Thread(
            target=self._read_serial,
            args=(port, baud, self.stop_event),
            daemon=True,
        )
        self.reader_thread.start()
        self.connect_button.configure(text="Disconnect")

    def _read_serial(
        self, port: str, baud: int, stop_event: threading.Event
    ) -> None:
        try:
            with serial.Serial(port, baudrate=baud, timeout=0.25) as connection:
                self.events.put(("connected", port))
                while not stop_event.is_set():
                    raw_line = connection.readline()
                    if raw_line:
                        line = raw_line.decode("ascii", errors="replace").strip()
                        if line:
                            self.events.put(("line", line))
        except (serial.SerialException, OSError) as error:
            self.events.put(("error", str(error)))
        finally:
            self.events.put(("disconnected", None))

    def _poll_events(self) -> None:
        redraw = False
        while True:
            try:
                event, payload = self.events.get_nowait()
            except queue.Empty:
                break

            if event == "connected":
                self.firmware_error = None
            elif event == "line":
                redraw = self._consume_line(str(payload)) or redraw
            elif event == "error":
                messagebox.showerror(
                    "Serial connection error", str(payload), parent=self
                )
            elif event == "disconnected":
                self.stop_event = None
                self.reader_thread = None
                self.connect_button.configure(state="normal", text="Connect")

        if redraw:
            self._update_summary()
            self._draw_grid()
        self.after(40, self._poll_events)

    def _consume_line(self, line: str) -> bool:
        normalized = line.strip().lower()
        if normalized.startswith("vl53l8cx "):
            if self.firmware_error != line:
                self.firmware_error = line
                messagebox.showerror("Sensor error", line, parent=self)
            return False

        timing = parse_frame_timing_line(line)
        if timing is not None:
            self.firmware_error = None
            self.current_frame_zones.clear()
            self.frame_count += 1
            (
                self.frame_timestamp_ms,
                self.measurement_interval_ms,
                self.read_duration_us,
            ) = timing
            self._frame_metadata_seen = True
            self._write_log_record("frame")
            return True

        if normalized == "zone,distance_mm,status":
            self.firmware_error = None
            self.current_frame_zones.clear()
            if not self._frame_metadata_seen:
                self.frame_count += 1
                self.frame_timestamp_ms = None
                self.measurement_interval_ms = None
                self.read_duration_us = None
                self._write_log_record("frame")
            self._frame_metadata_seen = False
            return True

        if normalized == "none":
            self._write_log_record("empty_frame")
            return True

        measurement = parse_measurement_line(line)
        if measurement is None:
            return False

        zone, distance_mm, status = measurement
        self.measurements[zone] = (distance_mm, status)
        self.current_frame_zones.add(zone)
        self._write_log_record("measurement", zone, distance_mm, status)
        return True

    def _update_summary(self) -> None:
        current_count = len(self.current_frame_zones)
        retained_count = len(self.measurements) - current_count
        lines = [
            f"Frame: {self.frame_count}",
            f"Zones this frame: {current_count}",
            f"Retained zones: {retained_count}",
        ]
        if self.frame_timestamp_ms is not None:
            lines.append(f"Uptime: {self.frame_timestamp_ms} ms")
        if self.measurement_interval_ms is not None:
            lines.append(f"GPIO5 interval: {self.measurement_interval_ms} ms")
        if self.read_duration_us is not None:
            lines.append(f"Sensor read: {self.read_duration_us} µs")
        self.summary_var.set("\n".join(lines))

    def _draw_grid(self, _: tk.Event | None = None) -> None:
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 1)
        height = max(self.canvas.winfo_height(), 1)
        gap = 1
        side = min(width - 24, height - 24)
        cell_size = (side - gap * 7) / 8
        if cell_size <= 0:
            return

        start_x = (width - side) / 2
        start_y = (height - side) / 2
        gradient_overlay = self.gradient_overlay_var.get()
        gradients = (
            spatial_distance_gradients(self.measurements, self.current_frame_zones)
            if gradient_overlay else {}
        )
        edge_paths = (
            sharp_edge_paths(self.measurements, self.current_frame_zones)
            if self.edge_curve_var.get() else []
        )
        show_stale = self.stale_view_var.get()
        for zone in range(64):
            row, column = divmod(zone, 8)
            x1 = start_x + column * (cell_size + gap)
            y1 = start_y + row * (cell_size + gap)
            x2, y2 = x1 + cell_size, y1 + cell_size
            stored_reading = self.measurements.get(zone)
            stale_hidden = (
                stored_reading is not None
                and zone not in self.current_frame_zones
                and not show_stale
            )
            reading = None if stale_hidden else stored_reading
            outline_width = 1

            if reading is None:
                is_current = False
                fill = EMPTY_CELL
                outline = "#29374b"
                distance_text = "—"
                status_text = "STALE HIDDEN" if stale_hidden else "NO RETURN"
                accent = "#34445c"
            else:
                distance_mm, status = reading
                is_current = zone in self.current_frame_zones
                heat = distance_color(distance_mm)
                fill = blend_color(PANEL, heat, 0.78)
                accent = heat
                distance_text = f"{distance_mm} mm"
                if gradient_overlay and is_current:
                    gradient = gradients.get(zone)
                    if gradient is None:
                        outline = "#65758b"
                        status_text = "GRAD —"
                    else:
                        outline = gradient_color(gradient)
                        outline_width = 3
                        status_text = f"GRAD {gradient:.0f}"
                else:
                    outline = heat if status in (5, 9) else "#f59e0b"
                    status_text = f"STATUS {status}"

            self.canvas.create_rectangle(
                x1, y1, x2, y2, fill=fill, outline=outline, width=outline_width
            )
            self.canvas.create_text(
                (x1 + x2) / 2, y1 + cell_size * 0.20,
                text=f"ZONE {zone:02d}", fill=MUTED,
                font=("Segoe UI", max(7, int(cell_size * 0.12)), "bold"),
            )
            self.canvas.create_text(
                (x1 + x2) / 2, y1 + cell_size * 0.52,
                text=distance_text,
                fill=FOREGROUND if reading else MUTED,
                font=("Segoe UI", max(8, int(cell_size * 0.16)), "bold"),
            )
            self.canvas.create_text(
                (x1 + x2) / 2, y1 + cell_size * 0.82,
                text=status_text, fill=accent if reading else MUTED,
                font=("Segoe UI", max(6, int(cell_size * 0.095)), "bold"),
            )

        def grid_x(boundary: int) -> float:
            if boundary == 0:
                return start_x
            if boundary == 8:
                return start_x + side
            return start_x + boundary * (cell_size + gap) - gap / 2

        def grid_y(boundary: int) -> float:
            if boundary == 0:
                return start_y
            if boundary == 8:
                return start_y + side
            return start_y + boundary * (cell_size + gap) - gap / 2

        for path in edge_paths:
            coordinates = [
                coordinate
                for column, row in path
                for coordinate in (grid_x(column), grid_y(row))
            ]
            self.canvas.create_line(
                *coordinates, fill="#0b1220", width=5,
                smooth=True, splinesteps=12, capstyle=tk.ROUND, joinstyle=tk.ROUND,
            )
            self.canvas.create_line(
                *coordinates, fill="#facc15", width=2,
                smooth=True, splinesteps=12, capstyle=tk.ROUND, joinstyle=tk.ROUND,
            )

    def _close(self) -> None:
        if self._log_tmp_path is not None:
            self._stop_logging(commit=self._logged_frames == TARGET_LOG_FRAMES)
        if self.stop_event is not None:
            self.stop_event.set()
        self.destroy()


if __name__ == "__main__":
    VL53L8CXViewer().mainloop()
