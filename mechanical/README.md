# Mechanical catalog

BowTieBench is a 45 mm grid of 3D-printed tiles. Each tile holds one
development board, and bowtie (double-dovetail) keys join neighbouring
tiles. Every unique tile-and-cover configuration is a Fusion 360 script with
its exported STL (for slicing) and STP (for CAD) files beside it.

![The reference tray with its boards](../docs/site/img/bench_tray_iso.webp)

## Modules

| Module | Board | Cells | Printable parts |
|---|---|---|---|
| [esp32_devkitc_32e](components/esp32_devkitc_32e/) | Espressif ESP32-DevKitC-32E, reversible (up/down) | 1×2 | tile, cover |
| [sparkfun_prt12615_breadboard](components/sparkfun_prt12615_breadboard/) | SparkFun PRT-12615 breadboard | 4×2 | tile |
| [elegoo_30row_breadboard](components/elegoo_30row_breadboard/) | ELEGOO 400-point, 30 rows A–J | 3×2 | tile |
| [adafruit_938_oled](components/adafruit_938_oled/) | Adafruit 938 128×64 OLED, inclined stand | 1×2 | tile, bezel cover |
| [nucleo_h723zg](components/nucleo_h723zg/) | ST NUCLEO-H723ZG | 2×4 | tile, cover |
| [arduino_uno_r3](components/arduino_uno_r3/) | Arduino UNO R3 (A000066) | 2×2 | tile |
| [usb_logic_analyzer_8ch](components/usb_logic_analyzer_8ch/) | USB logic analyzer, 24 MHz 8 channels | 2×1 | tile |
| Cable streets: [1×1](components/cable_street_1x1/), [2×1](components/cable_street_2x1/), [3×1](components/cable_street_3x1/), [4×1](components/cable_street_4x1/) | 2020-style slot with 45° lips | 1–4×1 | tile |
| [cable_street_cross](components/cable_street_cross/) | 2020-style slot; corner, T or four-way junction | 1×1 | tile |
| [cable_clip](components/cable_clip/) | Snap-in cable clips for the street slot | — | d4, d6, d8, d10, d12 |
| [dovetail_key](components/dovetail_key/) | Bowtie key joining two tiles | — | key |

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
- `images/`: Fusion screenshots from earlier design reviews. Current renders
  are on the [documentation site](https://q-bot2021.github.io/BowTieBench/site/).

The documentation site (`docs/site/`) is generated from these scripts and
their exports, and `tests/test_site.py` checks that it still matches them.
See the site's [Contributing page](https://q-bot2021.github.io/BowTieBench/site/contributing.html).

## Build or re-export

1. In Fusion, open **Utilities → Scripts and Add-Ins** and click **+ →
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
  your slicer's default settings.
- The key is **0.05 mm larger than its socket pair on every side** (0.025 mm
  per face, flanks and ends), so it presses in lightly. A 0.5 mm key printed
  a little too tight; a 0.1 mm key fitted, but a little less was wanted. Its bottom edges have
  a 1.44 × 0.72 mm lead-in chamfer; print it chamfer down. If it is too
  tight on your printer, lower `key_interference` in `lib/bench.py` and
  re-export `dovetail_key`. Only the key changes: tiles, sockets and cover
  notches are sized from the socket, so no tile or cover needs re-printing.
- Cover markings are debossed 0.01 mm: enough for a second colour on a
  multi-material printer, too shallow to see on a single-colour print.
- Heat-set inserts (M2 and M3) and screws are listed in each module's
  `hardware_kit`, a list of `dict(qty, kind, thread, length, use)`. The
  site turns it into a buy list on each module page, with insert sizes from
  `INSERT` and four bumpers per tile.
- Every board module except `usb_logic_analyzer_8ch` has a recorded passing
  trial fit ([#9](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244)).
  The logic-analyzer tile and the 0.05 mm bowtie key have not been printed yet.

## Cable streets

Straight streets and the four-way junction share one slot recessed into the
tile top ([lib/cable_rail.py](lib/cable_rail.py)). It keeps the 20×20
aluminium extrusion opening: 6.2 mm through 2 mm lips, 11 mm wide below and
5.5 mm deep, leaving a 1.5 mm floor. No raised rail is needed. The lip
undersides are 45° chamfers, not the extrusion's flat ledges, so no overhang
in the printed tile exceeds 45°.

Extrusion clips with flat-topped barbs, such as Ravenex's
[Cable Clips for 2020 Extrusion](https://www.thingiverse.com/thing:4612080),
do not fit the chamfered slot. Use the matching
[cable_clip](components/cable_clip/) set instead: five sizes for 4, 6, 8,
10 and 12 mm bundles. Each clip is a closed loop with a split bottom. Its
lead-in ramps close the legs through the opening, and its barbs spring out
1.2 mm under each lip, with faces cut at 45° parallel to the chamfers. Thread
the cables through the loop, then push the clip in.

Join the straight pieces end-to-end with standard bowtie keys. For a corner,
use two adjacent arms of the four-way junction; use three for a T or all
four for a crossing. Place clips along the arms, not across the centre or a
tile seam. The slots stop 8.2 mm before each joint line to leave room for
the keys. Cables bridge those gaps; the clips snap into individual rails
and do not slide across the seams. Leave slack at corners for the cable bend.

The street and clip STL/STEP files were made with OpenCascade from the
Fusion module sources. Print a 1×1 street and one clip first to check snap
force and retention with your material.
