# Mechanical catalog

BowTieBench is a 45 mm grid of 3D-printed tiles. Each tile holds one
development board, and bowtie (double-dovetail) keys join neighbouring
tiles. Every unique tile-and-cover configuration is a Fusion 360 script with
its exported STL (for slicing) and STP (for CAD) files beside it.

![Assembled bench](images/bench-tray-assembled-iso.png)

## Modules

| Module | Board | Cells | Printable parts |
|---|---|---|---|
| [esp32_devkitc_32e](components/esp32_devkitc_32e/) | Espressif ESP32-DevKitC-32E, reversible (up/down) | 1?2 | tile, cover |
| [sparkfun_prt12615_breadboard](components/sparkfun_prt12615_breadboard/) | SparkFun PRT-12615 breadboard | 4?2 | tile |
| [elegoo_30row_breadboard](components/elegoo_30row_breadboard/) | ELEGOO 400-point, 30 rows A?J | 3?2 | tile |
| [adafruit_938_oled](components/adafruit_938_oled/) | Adafruit 938 128?64 OLED, inclined stand | 1?2 | tile, bezel cover |
| [nucleo_h723zg](components/nucleo_h723zg/) | ST NUCLEO-H723ZG | 2?4 | tile, cover |
| [arduino_uno_r3](components/arduino_uno_r3/) | Arduino UNO R3 (A000066) | 2?2 | tile |
| [dovetail_key](components/dovetail_key/) | Bowtie key joining two tiles | ? | key |

Each module folder contains:

- `<id>.py` and `<id>.manifest`: the Fusion script.
- `<id>_<part>.stl` and `<id>_<part>.stp`: the exported solids.

## Layout

- `lib/`: shared library. `benchlib.py` provides the CAD primitives,
  dovetail and appearance helpers; `bench.py` provides the grid, tiles,
  sockets, inserts, mounts, labels and build/export plumbing.
- `components/`: one folder per module.
- `assembly/bench_tray/`: the optional full bench. It places every module
  with reference boards and keys, then runs interference and clearance
  validation.
- `tools/export_all/`: rebuilds and re-exports every module, then writes
  `export_report.txt`.
- `images/`: renders.

## Build or re-export

1. In Fusion, open **Utilities ? Scripts and Add-Ins** and click **+ ?
   Script or add-in from device**. Select a module folder (or
   `tools/export_all`).
2. Run it. The module is built in a new design called
   `BowTieBench - <id>`, and its STL/STP files are written beside the
   script. Your open designs are left alone.
3. Check the report in the message box: each part must show
   `solid_bodies: 1` and `ok: True`.

Edit shared dimensions in `lib/bench.py`. The grid is `G = 45`, the tile
base is `TB = 7`, and the key and socket are set by `DT`. Board-specific
geometry is in each module. The interface contract is in the
[specification](../docs/requirements.md).

## Printing

- Print the tiles and covers flat, without supports, in PLA or PETG with
  at least 4 perimeters.
- The key has **0.5 mm total interference** in its socket, so it must be
  pressed in. If it is too tight on your printer, lower
  `key_interference` in `lib/bench.py` and re-export `dovetail_key`.
- Heat-set inserts (M2 and M3) and screws are listed in each module's
  `hardware_kit`.
- The ELEGOO tile is not yet trial-fitted. Measure your board first (see
  the [research note](../docs/research/elegoo-400-breadboard.md)).
