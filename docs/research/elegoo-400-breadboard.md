# ELEGOO 400-point (30-row A–J) breadboard

Issue: [#3](https://github.com/Q-Bot2021/BowTieBench/issues/3).
Module: [elegoo_30row_breadboard](../../mechanical/components/elegoo_30row_breadboard/elegoo_30row_breadboard.py).

## Board identification

| Property | Value | Source |
|---|---|---|
| Product | ELEGOO half-size solderless breadboard, 400 tie points | ELEGOO listing |
| Terminal strip | 30 rows (1–30) × columns A–J, centre channel between E and F | Board print |
| Power rails | Two rail pairs, one pair per long side | Board print |
| Pitch | 2.54 mm | Standard |
| Body | 84 × 55 × 8 mm | ELEGOO listing; clip inclusion not stated |
| Back | Self-adhesive foam tape | ELEGOO listing |
| Edge features | Dovetail joining clips on the long and short sides | ELEGOO listing photos |

The hole count alone does not identify the board: other 400-point boards
are 82–83.5 mm long. Check the length before you print.

## Tile design decisions

- **3 × 2 cells (135 × 90 mm).** The key sockets reach 6.8 mm in from the
  tile edge. A 2 × 2 tile leaves a 76 mm free band, which is less than
  the 84 mm board, so the board would cover the west and east key paths.
- **Open pocket, no cover.** The board drops into an 85 × 56 mm pocket
  (0.5 mm clearance per side) inside a 4 mm wide, 5 mm high rim. The
  board stands 3 mm proud of the rim, so every row, column, and rail stays
  reachable.
- **Clip reliefs.** A 70 mm relief, 1.5 mm deep, is cut into each long
  rim wall for the joining clips. These dimensions are unverified.
- **Finger notches.** Four notches with a 9 mm radius sit in the long rims
  at W/2 × 25 mm so that you can lift the board out.
- **Corner reliefs.** These ?3 mm reliefs clear the moulded corner radii
  and elephant's-foot.

All of these are module constants (`ELG_POCKET`, `ELG_RIM_T`, `ELG_RIM_H`,
`ELG_CLIP_RELIEF`, `ELG_CLIP_SPAN`, `ELG_NOTCH_R`) and can be adjusted
after measurement.

## Verification status

| Check | Status |
|---|---|
| Board measured with callipers (length, width, height, clips) | **Not run** |
| CAD: one closed solid; STL and STP exported | Pass (Fusion, 83.8 cm³) |
| CAD: tile sockets clear of pocket and notches | Pass (by construction; see module docstring) |
| CAD: assembly placement at cells (2,4) without interference | See the [ticket 03 breadcrumb](../tickets/ticket03.md) |
| Physical trial fit | Pass, 2026-12-29 ([record](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244)) |

Measure your board and compare it with the values above. If it is
larger, increase `ELG_POCKET` before you print the full tile.
