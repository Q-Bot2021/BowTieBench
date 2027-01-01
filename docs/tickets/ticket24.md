# Ticket 24: Board family tiles and a categorised page tree

- [Issue #24](https://github.com/Q-Bot2021/BowTieBench/issues/24)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #22. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_24_release`.

## Request

Add tiles for:

- Raspberry Pi boards from the Pi 3 on, including Zero and Pico (RP2040/RP2350);
- Arduino boards Arduino sells now;
- single-board computers Micro Center stocks;
- Adafruit ESP32 modules;
- Espressif ESP32 DevKits.

Group the page tree into categories, move the existing modules into them, and
put Printing and assembly above the catalogue.

## Design

Two shared builders in `mechanical/lib/bench.py`. Each module script holds
only its board data (`BOARD`) and placement (`PLACE`).

- **Standoff tile** (`standoff_tile`): used for boards with mounting holes.
  - Ø4 mm columns, 6 mm high, with M2 heat-set inserts pressed in from below.
  - The script's M2 screw length is checked against the column.
  - Optional reliefs for through-hole pin tails.
- **Header cradle** (`cradle_tile`): used for boards with two pins-down
  header rows and no usable holes.
  - The PCB sits 28 mm above the tile, so a Dupont housing fits on every pin.
  - Rails touch the PCB beside the strips and sit on a hollow spine.
  - End posts stop the board sliding. There are no screws.
- `check_key_band` keeps every raised feature 7.15 mm inside each grid edge,
  so keys still drop in from above.
- The sockets, key and tile base are unchanged.

## Modules added

| Category | Module | Style | Cells | Boards |
|---|---|---|---|---|
| Raspberry Pi | `raspberry_pi_b` | standoff | 3×2 | Pi 5, 4B, 3B+, 3B; Libre Computer Le Potato, Sweet Potato, Tritium, Renegade, Alta, Solitude |
| Raspberry Pi | `raspberry_pi_3a_plus` | standoff | 2×2 | Pi 3 A+ |
| Raspberry Pi | `raspberry_pi_zero` | standoff | 2×2 | Zero, Zero W, Zero 2 W |
| Raspberry Pi | `raspberry_pi_pico` | cradle | 2×1 | Pico, Pico W, Pico 2, Pico 2 W |
| Arduino | `arduino_mega` | standoff | 3×2 | Mega 2560 Rev3, Due, GIGA R1 WiFi |
| Arduino | `arduino_nano` | cradle | 2×1 | Nano, Every, 33 IoT, 33 BLE Rev2, 33 BLE Sense Rev2, RP2040 Connect, ESP32, Matter, R4 |
| Arduino | `arduino_micro` | cradle | 2×1 | Micro |
| Arduino | `arduino_mkr` | cradle | 2×1 | MKR WiFi 1010, MKR Zero |
| ESP32 | `esp32_s3_devkitc_1` | cradle | 2×1 | S3-DevKitC-1, S3-DevKitM-1, S2-DevKitC-1 |
| ESP32 | `esp32_c6_devkitc_1` | cradle | 2×1 | C6-DevKitC-1, C61-DevKitC-1 |
| ESP32 | `esp32_c6_devkitm_1` | cradle | 2×1 | C6-DevKitM-1, H2-DevKitM-1 |
| ESP32 | `esp32_c5_devkitc_1` | cradle | 2×1 | C5-DevKitC-1 |
| ESP32 | `esp32_c3_devkitm_1` | cradle | 2×1 | C3-DevKitM-1 |
| ESP32 | `esp32_devkitm_1` | cradle | 2×1 | ESP32-DevKitM-1 |
| ESP32 | `adafruit_feather` | cradle | 2×1 | 8 Adafruit ESP32 Feathers |
| ESP32 | `adafruit_qt_py` | cradle | 1×1 | QT Py ESP32-S3, S2, Pico, C3 |
| Other SBC | `beaglebone_black` | standoff | 3×2 | BeagleBone Black |
| Other SBC | `lattepanda_3_delta` | standoff | 4×3 | LattePanda 3 Delta 864 |

The existing UNO tile now also lists:

- UNO R4 Minima and R4 WiFi, UNO R3 SMD, Leonardo, Zero and UNO Q (same hole
  pattern);
- Adafruit Metro ESP32-S3 and S2 (the UNO pattern turned 180°).

The Metro boards are also listed under ESP32, and the Libre Computer boards
under Other SBC, as aliases.

## Sources

- Raspberry Pi mechanical drawings (datasheets.raspberrypi.com): Pi 5, 4B,
  3B+, 3A+, Zero 2 W, Pico and Pico 2.
- Arduino Eagle and DXF files from docs.arduino.cc.
- Espressif ESP-dev-kits user guides and board DXF/PCB files.
- Adafruit Eagle files on GitHub (Adafruit-ESP32-*-PCB) and Learn guides.
- BeagleBoard System Reference Manual.
- LattePanda 3 Delta documentation.
- Libre Computer hub pages.

Each module page links the source for every board.

## Assumptions and exclusions

- **None of the new modules has been printed.** On every module page:
  - each board is marked CAD pass (reference model clears the tile) or form
    (outline only);
  - Proven hardware is empty.
- **LattePanda 3 Delta:** the hole spacing is published, but not the edge
  offset. The holes are assumed to be 3.5 mm from each edge, so the board is
  marked form with a callipers warning.
- **Approximate geometry:**
  - The Pi, BeagleBone and LattePanda part envelopes are approximate. They are
    used only for the reference model and the key-band check.
  - The BeagleBone hole diameter (3.18 mm) is a convention.
- **Micro Center stock could not be checked** (the site refuses automated
  requests). The Other SBC list comes from the boards Micro Center is known
  to carry: Raspberry Pi, Libre Computer, BeagleBone and LattePanda.
- **Left out for now:**

  | Board | Reason |
  |---|---|
  | ESP32-S2-DevKitM-1, ESP32-C3-DevKitC-02 | discontinued |
  | Feather ESP32-S2 Reverse TFT | parts face down |
  | MKR WAN 1310, MKR NB 1500 | 67.7 mm long; needs its own cradle |
  | Portenta | hole diameter unresolved |
  | NVIDIA Jetson | no dimensional data found |
  | CM4 and CM5 IO boards | published hole data inconsistent |
  | BeagleY-AI | holes unverified |

- There is no Sensors category yet, because there are no sensor modules.

## Exports

The new modules were exported with the new
`mechanical/tools/occ_export/occ_export.py`:

- It runs each Fusion module script through CadQuery/OpenCascade stand-ins.
- It was checked against the Fusion export of `arduino_uno_r3`, giving an
  identical volume (52.38 cm³).
- For each module it reports one solid and 0 mm³ overlap between the
  reference board and the printed parts.

A Fusion re-export (`tools/export_all`) will replace the files with the same
geometry.

## Site

- The navigation now reads: Home, Specification, Printing and assembly,
  Module catalogue, Contributing.
  - The catalogue holds 9 category pages, and each category holds its
    modules.
- The catalogue is grouped by category.
- Module cards show the render with the reference board.
- `render_cad.py` finds modules by itself and can render a subset
  (`-- <ids>`).

## Validation evidence

- `python -m unittest discover -s tests`: 18 tests pass, including two new
  ones:
  - `test_every_module_has_one_category`;
  - `test_reference_boards_clear_the_tiles`.

## Resolution

Merged in PR #25 (c936c9b). 18 board modules in four families from two shared tile styles; the catalogue is a 9-category tree with Printing and assembly above it. None of the new modules has been printed yet.
