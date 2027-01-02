# Mechanical catalog

BowTieBench is a 45 mm grid of 3D-printed tiles. Each tile holds one
development board, and bowtie (double-dovetail) keys join neighbouring
tiles. Every unique tile-and-cover configuration is a Fusion 360 script with
its exported STL (for slicing) and STP (for CAD) files beside it.

![The reference tray with its boards](../docs/site/img/bench_tray_iso.webp)

## Modules

| Category | Module | Boards | Cells | Printable parts |
|---|---|---|---|---|
| Joint | [dovetail_key](components/dovetail_key/) | Bowtie key joining two tiles | — | key |
| Raspberry Pi | [raspberry_pi_b](components/raspberry_pi_b/) | Raspberry Pi 5 / 4B / 3B+ / 3B; Libre Computer boards | 3×2 | tile, optional cover |
| Raspberry Pi | [raspberry_pi_3a_plus](components/raspberry_pi_3a_plus/) | Raspberry Pi 3 Model A+ | 2×2 | tile, optional cover |
| Raspberry Pi | [raspberry_pi_zero](components/raspberry_pi_zero/) | Raspberry Pi Zero / Zero W / Zero 2 W | 2×2 | tile, optional cover |
| Raspberry Pi | [raspberry_pi_pico](components/raspberry_pi_pico/) | Raspberry Pi Pico / Pico W / Pico 2 / Pico 2 W | 2×1 | cradle tile |
| Arduino | [arduino_uno_r3](components/arduino_uno_r3/) | Arduino UNO R3 / R4 and UNO-footprint boards; Adafruit Metro ESP32-S3/S2 | 2×2 | tile |
| Arduino | [arduino_mega](components/arduino_mega/) | Arduino Mega 2560 Rev3 / Due / GIGA R1 WiFi | 3×2 | tile |
| Arduino | [arduino_nano](components/arduino_nano/) | Arduino Nano family, 43.18 mm (Nano, Every, 33 BLE, RP2040, ESP32, Matter, R4) | 2×1 | cradle tile |
| Arduino | [arduino_nano_33_iot](components/arduino_nano_33_iot/) | Arduino Nano 33 IoT (44 mm PCB) | 2×1 | cradle tile |
| Arduino | [arduino_micro](components/arduino_micro/) | Arduino Micro | 2×1 | cradle tile |
| Arduino | [arduino_mkr](components/arduino_mkr/) | Arduino MKR WiFi 1010 / MKR Zero | 2×1 | cradle tile |
| ESP32 | [esp32_devkitc_cradle](components/esp32_devkitc_cradle/) | Espressif ESP32-DevKitC-32E, snap clips | 2×1 | cradle tile |
| ESP32 | [esp32_devkitc_32e](components/esp32_devkitc_32e/) | Espressif ESP32-DevKitC-32E, reversible (up/down) | 1×2 | tile, cover |
| ESP32 | [esp32_s3_devkitc_1](components/esp32_s3_devkitc_1/) | Espressif ESP32-S3-DevKitC-1 / S3-DevKitM-1 / S2-DevKitC-1 | 2×1 | cradle tile |
| ESP32 | [esp32_c6_devkitc_1](components/esp32_c6_devkitc_1/) | Espressif ESP32-C6-DevKitC-1 / C61 | 2×1 | cradle tile |
| ESP32 | [esp32_c6_devkitm_1](components/esp32_c6_devkitm_1/) | Espressif ESP32-C6-DevKitM-1 / H2 | 2×1 | cradle tile |
| ESP32 | [esp32_c5_devkitc_1](components/esp32_c5_devkitc_1/) | Espressif ESP32-C5-DevKitC-1 | 2×1 | cradle tile |
| ESP32 | [esp32_c3_devkitm_1](components/esp32_c3_devkitm_1/) | Espressif ESP32-C3-DevKitM-1 | 2×1 | cradle tile |
| ESP32 | [esp32_devkitm_1](components/esp32_devkitm_1/) | Espressif ESP32-DevKitM-1 | 2×1 | cradle tile |
| ESP32 | [adafruit_feather](components/adafruit_feather/) | Adafruit Feather ESP32 family | 2×1 | cradle tile |
| ESP32 | [adafruit_qt_py](components/adafruit_qt_py/) | Adafruit QT Py ESP32 family | 1×1 | cradle tile |
| Other SBC | [beaglebone_black](components/beaglebone_black/) | BeagleBone Black | 3×2 | tile, optional cover |
| Other SBC | [lattepanda_3_delta](components/lattepanda_3_delta/) | LattePanda 3 Delta | 4×3 | tile, optional cover |
| NVIDIA Jetson | [jetson_orin_nano](components/jetson_orin_nano/) | Jetson Orin Nano, Orin Nano Super and Nano 2GB developer kits | 3×3 | tile |
| NVIDIA Jetson | [jetson_agx_thor](components/jetson_agx_thor/) | Jetson AGX Thor developer kit (print two cradles, end to end) | 3×4 each | end cradle, strap |
| Duet 3 | [duet3d_100x123](components/duet3d_100x123/) | Duet 3 Mini 5+, Duet 2 WiFi / Ethernet / Maestro, DueX5 / DueX2 (M4) | 3×4 | tile |
| Duet 3 | [duet3_mb6hc](components/duet3_mb6hc/) | Duet 3 Main Board 6HC (M4) | 4×4 | tile |
| Duet 3 | [duet3_mb6xd](components/duet3_mb6xd/) | Duet 3 Main Board 6XD (M4) | 4×4 | tile |
| Duet 3 | [duet3_exp3hc](components/duet3_exp3hc/) | Duet 3 Expansion 3HC (M4) | 3×3 | tile |
| Duet 3 | [duet3_exp1hcl](components/duet3_exp1hcl/) | Duet 3 Expansion 1HCL (M3) | 2×3 | tile |
| Duet 3 | [duet3_exp1xd](components/duet3_exp1xd/) | Duet 3 Expansion 1XD (M3) | 2×2 | tile |
| Duet 3 | [duet3_tool_distribution](components/duet3_tool_distribution/) | Duet 3 Tool Distribution Board (M3) | 2×2 | tile |
| Duet 3 | [duet3_szp](components/duet3_szp/) | Duet 3 Scanning Z Probe (M2) | 2×1 | tile |
| Duet 2 | [duet2_expansion_bob](components/duet2_expansion_bob/) | Duet Expansion Breakout Board (M4) | 3×1 | tile |
| Duet 2 | [duet_ir_probe](components/duet_ir_probe/) | Duet3D IR probe (M2.5) | 1×1 | tile |
| PanelDue and DuetScreen | [paneldue_43](components/paneldue_43/) | PanelDue 4.3" with separate controller, inclined at 72° | 4×2 | stand |
| PanelDue and DuetScreen | [paneldue_5](components/paneldue_5/) | PanelDue 5" with separate controller, inclined at 72° | 4×2 | stand |
| PanelDue and DuetScreen | [paneldue_7](components/paneldue_7/) | PanelDue 7" with separate controller, across two end stands | 3×2 each | west and east stands |
| PanelDue and DuetScreen | [paneldue_5i](components/paneldue_5i/) | PanelDue 5i, inclined at 72° | 4×2 | stand |
| PanelDue and DuetScreen | [paneldue_7i](components/paneldue_7i/) | PanelDue 7i, inclined across two end stands | 3×2 each | west and east stands |
| PanelDue and DuetScreen | [duetscreen_7](components/duetscreen_7/) | DuetScreen 7, screwed from behind into its posts | 4×2 | stand |
| Raspberry Pi displays | [rpi_touch_display_2_5](components/rpi_touch_display_2_5/) | Raspberry Pi Touch Display 2 (5"), portrait, Pi 4 / 5 on its back | 3×2 | stand |
| Raspberry Pi displays | [hosyond_dsi_5](components/hosyond_dsi_5/) | Hosyond 5" 800×480 DSI display, Pi 4 on its back | 3×2 | stand |
| Raspberry Pi displays | [hosyond_dsi_7](components/hosyond_dsi_7/) | Hosyond 7" 800×480 DSI display, Pi 4 on its back | 5×2 | stand |
| Air quality sensors | [adafruit_5190_scd41](components/adafruit_5190_scd41/) | Adafruit SCD-41 CO2 sensor (5190) | 2×1 | tile |
| Air quality sensors | [sensirion_sen55](components/sensirion_sen55/) | Sensirion SEN55 / SEN54 / SEN50 sensor node | 2×2 | tile, clamps |
| Air quality sensors | [dfrobot_sen0466](components/dfrobot_sen0466/) | DFRobot SEN0466 Gravity CO sensor, probe up | 2×2 | tile |
| Other microcontrollers | [nucleo_h723zg](components/nucleo_h723zg/) | ST NUCLEO-H723ZG | 2×4 | tile, cover |
| UI and displays | [adafruit_938_oled](components/adafruit_938_oled/) | Adafruit 938 128×64 OLED, inclined stand | 1×2 | tile, bezel cover |
| Prototyping | [sparkfun_prt12615_breadboard](components/sparkfun_prt12615_breadboard/) | SparkFun PRT-12615 breadboard | 4×2 | tile |
| Prototyping | [elegoo_30row_breadboard](components/elegoo_30row_breadboard/) | ELEGOO 400-point, 30 rows A–J | 3×2 | tile |
| Prototyping | [adafruit_64_breadboard](components/adafruit_64_breadboard/) | Adafruit half-size breadboard (64), 30 rows A–J | 3×2 | tile |
| Test equipment | [usb_logic_analyzer_8ch](components/usb_logic_analyzer_8ch/) | USB logic analyzer, 24 MHz 8 channels | 2×1 | tile |
| Connectivity | [rshtech_rsh_a37s](components/rshtech_rsh_a37s/) | RSHTECH RSH-A37S 7-port powered USB 3.0 hub | 4×2 | tile, clamp |
| Connectivity | [adafruit_5625_qt_hub](components/adafruit_5625_qt_hub/) | Adafruit STEMMA QT 5 Port Hub (5625) | 1×1 | tile |
| Cable streets | [cable_street_1x1](components/cable_street_1x1/), [2x1](components/cable_street_2x1/), [3x1](components/cable_street_3x1/), [4x1](components/cable_street_4x1/) | 2020-style slot with 45° lips | 1×1 to 4×1 | tile |
| Cable streets | [cable_street_cross](components/cable_street_cross/) | 2020-style slot; corner, T or four-way junction | 1×1 | tile |
| Cable streets | [cable_clip](components/cable_clip/) | Snap-in cable clips for the street slot, 4–12 mm bundles | — | d4, d6, d8, d10, d12 |

The [module catalogue](https://q-bot2021.github.io/BowTieBench/site/catalogue.html) lists every board each tile takes.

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
- `tools/occ_export/`: builds a module with CadQuery/OpenCascade instead of
  Fusion (`python occ_export.py <ids>`), and checks that its reference board
  does not overlap the printed parts.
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
- The key is **0.075 mm larger than its socket pair on every side** (0.0375 mm
  per face, flanks and ends), so it presses in lightly. A 0.5 mm key printed
  a little too tight; a 0.1 mm key fitted, but a little less was wanted; a
  0.05 mm key did not fit as wanted, so it is now halfway. Its bottom edges have
  a 1.44 × 0.72 mm lead-in chamfer; print it chamfer down. If it is too
  tight on your printer, lower `key_interference` in `lib/bench.py` and
  re-export `dovetail_key`. Only the key changes: tiles, sockets and cover
  notches are sized from the socket, so no tile or cover needs re-printing.
- Cover markings are debossed 0.01 mm: enough for a second colour on a
  multi-material printer, too shallow to see on a single-colour print.
- Every tile holds its device down: screws through the board's own holes,
  an optional screwed cover (SBCs), or snap clamps where there are no
  usable holes. Clamps touch the device line to line (no wiggle, no
  compression). Each post is checked in `bench.snap_hooks` to bend clear
  of its lip at no more than 0.6 % root strain and 5 N: it prints upright,
  so it bends across its layer lines. Press the board in until it clicks;
  spread a post to lift it out.
- Heat-set inserts (M2 and M3) and screws are listed in each module's
  `hardware_kit`, a list of `dict(qty, kind, thread, length, use)`. The
  site turns it into a buy list on each module page, with insert sizes from
  `INSERT` and four bumpers per tile.
- See the [trial-fit record](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244)
  for the original board modules. The logic-analyzer tile and 0.075 mm bowtie
  key have not been printed yet.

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
