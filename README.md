# FeatherBoard VL53L8CX Viewer

Firmware for an STM32F405RGTx board that reads an 8×8 VL53L8CX time-of-flight
sensor and streams measurements over USB CDC or USART3. The Python viewer
displays the live range matrix and can save CSV logs.

## Hardware setup

### Sensor

Connect the VL53L8CX module to the board using the I²C interface:

| Sensor signal | STM32F405 signal | Pin |
| --- | --- | --- |
| SCL | I2C1_SCL | PB6 |
| SDA | I2C1_SDA | PB7 |
| GPIO5 / data ready | EXTI input | PC7 |
| GND | GND | GND |
| Power | Board-compatible sensor supply | — |

The firmware configures I²C1 for 400 kHz and triggers ranging-data reads on the
falling edge of GPIO5. Use 3.3 V-compatible logic and ensure the I²C bus has
appropriate pull-ups. Follow the sensor module's documentation for its supply,
decoupling, and any additional pin requirements.

The firmware initializes SPI2 as well, but the VL53L8CX platform driver in this
project communicates with the sensor over I²C.

### Data connection to the computer

Choose either USB CDC or a USB-to-serial adapter:

- **USB CDC:** Connect the board's USB full-speed device connection to the
  computer. The device enumerates as a virtual COM port. The viewer ignores
  the baud-rate setting for this connection.
- **USART3:** Connect a 3.3 V USB-to-TTL adapter to PB10 (USART3_TX), PB11
  (USART3_RX), and GND. Cross TX/RX between the board and adapter. Configure
  the viewer for **230400 baud, 8 data bits, no parity, 1 stop bit (8N1)**.

The firmware sends ranging records over USB CDC when USB is configured;
otherwise it sends them over USART3. Fatal sensor diagnostics are sent on
USART3.

## Build and flash firmware

### Build tools

Install and make available on `PATH`:

- CMake 3.22 or newer
- Ninja
- GNU Arm Embedded Toolchain (`arm-none-eabi-gcc`, `arm-none-eabi-objcopy`,
  and related tools)

From the project root, configure and build the Debug firmware in PowerShell:

```powershell
cmake --preset Debug
cmake --build --preset Debug
```

For an optimized Release build, use:

```powershell
cmake --preset Release
cmake --build --preset Release
```

The build outputs are placed in `build\Debug\` or `build\Release\`. The
programmer-ready image is `FeatherBoard.hex`; the corresponding ELF file is
`FeatherBoard.elf`.

### Flash over USB DFU with STM32CubeProgrammer

1. Install STM32CubeProgrammer with its USB DFU support.
2. Set the STM32 boot selection to **system memory** (BOOT0 high, BOOT1 low).
   Use the board's boot jumper or strap; consult the board hardware if these
   pins are not exposed.
3. Connect the board's USB full-speed device port to the computer, then reset
   or power-cycle the board. It should enumerate as the STM32 DFU bootloader.
4. In STM32CubeProgrammer, select **USB** as the connection type and connect.
   Open `build\Debug\FeatherBoard.hex` (or the Release image), program it, and
   verify the result.
5. Disconnect USB, restore BOOT0 low for normal boot, and reset or power-cycle
   the board. The firmware should now start.

The CLI can also be used from the project root if
`STM32_Programmer_CLI.exe` is on `PATH`:

```powershell
STM32_Programmer_CLI -c port=USB1 -w build\Debug\FeatherBoard.hex -v -rst
```

Use the Release image path instead when flashing a Release build. Ensure the
board is powered in a way supported by its hardware; avoid conflicting power
sources. If the device is not detected, check the boot straps, USB data
connection, and the USB DFU driver before retrying.

## Python viewer setup

The viewer requires Python 3. Create and activate a virtual
environment from the project root using the commands for your operating
system and shell:

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

With the environment active, install the dependency and start the viewer:

```sh
python -m pip install -r Scripts/requirements.txt
python Scripts/vl53l8cx_viewer.py
```

In the viewer, select the COM port corresponding to USB CDC or the USART3
adapter, then click **Connect**. The USART3 baud field defaults to 230400.
Display options include the spatial-gradient overlay, sharp-edge curve, and
stale-reading toggle. **Start CSV logging** saves a new log under
`Scripts\LOGS`; the viewer creates this folder when needed.

For more information about the viewer's matrix, overlays, timing display, and
CSV format, see [Scripts/README.md](Scripts/README.md).

## TODO
- Fix logger so it only logs three full sensor reads(3 x 64)
- logger logs user inputed yaw of sensor, distance and angle
- everything logged into one file and not susceptible to corrupts