# Board fit audit (ticket 30)

Every board listed on a module page must fit that tile as printed. A board
that only shares a maker's form-factor claim gets its own tile. Tiles that
screw a board down need its mounting holes checked against the maker's CAD.
Clamp cradles need its outline and pin rows checked. The rule is enforced by
`test_every_listed_board_fits_as_printed` in `tests/test_site.py`.

This audit checked each board that had been listed on a form-factor claim
alone against the maker's CAD files. Every one fits its current tile, so no
board needed a tile of its own.

| Tile | Board | Source measured | Result |
|---|---|---|---|
| `arduino_uno_r3` | UNO R4 WiFi (ABX00087) | Arduino CAD files, drill file | Holes match the UNO R3 |
| `arduino_uno_r3` | UNO Q (ABX00162) | Arduino CAD files. The board file is turned 90°: X = 68.58 − y, Y = x | Holes match the UNO R3. Bottom parts under 2 mm (6 mm columns). Bottom connectors clear the columns by at least 2.9 mm |
| `arduino_mega` | GIGA R1 WiFi (ABX00063) | Arduino CAD files | Holes within 0.03 mm of the Mega |
| `arduino_mkr` | MKR Zero (ABX00012) | Arduino CAD files | Holes, outline and rows match the MKR WiFi 1010 (hole Ø2.2 vs 2.25) |
| `arduino_nano` | Every, 33 BLE, 33 BLE Sense, RP2040 Connect, ESP32, Matter, R4 | Arduino CAD files (Every: DXF) | All 43.18 × 17.78 mm. Rows at x 3.81–39.37, y 1.27 / 16.51. An earlier "45 mm" belief came from rounded datasheet figures |
| `raspberry_pi_b` | Libre Renegade, Alta, Solitude | Libre Computer STEP models (`libre.computer/products/<sku>/<SKU>.stp.gz`) | Holes at (3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5). East overhang to 87.6 mm and bottom parts under 2.9 mm, inside the Pi B tile's envelope |
| `lattepanda_3_delta` | LattePanda 3 Delta | STEP model, LattePandaTeam/LattePanda-3D-Models | Holes 3.5 mm from each edge, as modelled. Bottom parts 5.1 mm (10 mm columns) |
| `adafruit_feather` | 5477, 5400, 5000, 5300, 5483, 5933, 3405 | Adafruit Eagle files. Adafruit states 5477 is the 5323 PCB | 50.8 × 22.86 mm with the same rows. The 0.8 mm clamp lips clear the corner holes |
| `rshtech_rsh_a37s` | RSHTECH RSH-A37S | Owner measurements | Reference envelope (pass) |

## Jetson sources

The Jetson tiles were measured from NVIDIA's STEP models, downloaded from
the Jetson Download Center:

- `P3766-P3768SKU4-P3767ENVELOPE.stp` (Orin Nano Developer Kit):
  - 100 × 79 × 1.57 mm carrier;
  - Ø2.75 holes at (4, 17), (90, 17), (4, 75) and (90, 75);
  - 28.3 mm above the PCB and 4.8 mm below it.
- `675_13541_batuu_dev_kit_top_ass_asm.stp` (Nano 2GB Developer Kit): the same outline and holes.
- `Jetson_Thor_DevKit_V01.stp` (AGX Thor Developer Kit):
  - 240.86 mm between the flat chassis end faces, and 112.4 mm between the flat sides, which run up to 26.9 mm;
  - flat top 56.88 mm above the feet;
  - symmetric feet, 2.45 mm in from each end.

The AGX Orin, Xavier NX and original Nano (B01) models need an NVIDIA
developer login, so they are not yet checked or listed.
