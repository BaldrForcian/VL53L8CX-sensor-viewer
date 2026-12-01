# VL53L8CX range viewer

The viewer uses a project-local Python virtual environment, so PySerial is not
installed into your system Python.

From the project root, run these commands in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r Scripts\requirements.txt
.\.venv\Scripts\python.exe Scripts\vl53l8cx_viewer.py
```

You do not need to activate the environment. The `python.exe` path above keeps
both the viewer and its dependencies in `.venv`.

If the `py` launcher is unavailable and you use the MSYS2 Python installed at
`C:\msys64\ucrt64\bin\python.exe`, use its environment's `bin` directory:

```powershell
& 'C:\msys64\ucrt64\bin\python.exe' -m venv .venv
.\.venv\bin\python.exe -m pip install -r Scripts\requirements.txt
.\.venv\bin\python.exe Scripts\vl53l8cx_viewer.py
```

In the viewer, select the COM port for either the USART3 USB-to-TTL adapter or
the USB CDC VCP. USART3 is configured for 230400 baud; the baud-rate setting is
ignored by USB CDC.

The 8×8 grid uses 100 mm distance bands across 0–4000 mm. The band colors
sample a heat map that fades from red to purple by 150 mm, reaches blue at
350 mm, then blends toward green at 4000 mm. The zone tiles are drawn with
minimal spacing to make the grid read as a connected surface. Connection
controls, firmware status, and frame information are grouped in a left
sidebar; the grid uses the remaining window area.
When a zone has no new return, its last distance and status remain visible at
full color by default. **Show stale readings** toggles those retained values;
hidden stale zones are marked `STALE HIDDEN`, while zones that have never
returned a target remain marked `NO RETURN`.
The optional spatial-gradient overlay highlights depth edges between fresh
neighboring zones. Green borders indicate flatter regions; red borders indicate
stronger depth changes, with values shown in mm per zone.
The sharp-edge curve is independently toggleable and draws in yellow when
fresh neighboring zones differ by at least 25% of their average distance
(symmetric percent difference). Curves connect only zones with current
measurements, avoiding inferred edges through unmeasured areas.

Use **Start CSV logging** to create a uniquely named log in `Scripts/LOGS`
and record incoming data. The viewer creates the folder if needed. Each
logging session creates a new CSV with frame metadata, one row per fresh zone
measurement, and an `empty_frame` row when the sensor reports no targets.
Host receive timestamps are included; stop logging or close the viewer to
finish the file.

Each ranging frame starts with
`frame,<uptime_ms>,<interrupt_interval_ms>,<read_duration_us>`. Uptime is
measured from MCU startup using the HAL millisecond tick; the interval is the
time between GPIO5 data-ready interrupts, and read duration measures the
`vl53l8cx_get_ranging_data()` call in microseconds using the Cortex-M DWT cycle
counter. The viewer shows these timings in the frame metrics panel. Serial
connection and sensor errors are shown in dialogs. USB CDC carries only these
ranging records for the viewer; fatal sensor diagnostics remain on USART3.
