# Ticket 26: Retention on every tile, optional SBC covers

- [Issue #26](https://github.com/Q-Bot2021/BowTieBench/issues/26)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #24. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_26`.

## Request

- Every tile needs a retention mechanism: screws through the board's mounting
  holes, or a clamp or cover where there are no usable holes.
- A clamp must hold the board with no wiggle room and no compression.
- The SBCs get optional covers like the STM32 (Nucleo) cover, with access to
  every connector.
- Review follow-up: the clamps must flex enough to mount the board.

## Design

All of it lives in shared builders in `mechanical/lib/bench.py`.

- **Snap clamp** (`snap_hooks`):
  - A post touches the device edge and a lip reaches over its top face, both
    line to line: no gap, no preload. A 45° lead-in spreads the post as the
    board is pressed in.
  - Each post is checked as a cantilever from its free root to its lip. Root
    strain `3·t·d / (2·L²)` must be ≤ 0.6 %, because an upright post bends
    across its layer lines (PLA layer bonds fail at about 2 %). Push must be
    ≤ 5 N (E = 3500 MPa). Otherwise the build raises `ValueError`.
  - `well=` sinks a short post's root into a floor well to lengthen it. The
    well is 0.8 mm clear in the flex direction and 0.6 mm across it, so it
    stays outside the socket zone.
- **Header cradle** (`cradle_tile`):
  - `retain='clamp'` (default): the rails meet the header strips line to line,
    and clamps sit at both PCB ends. The posts stand free above 5 mm webs.
  - `retain='screws'`: columns under the holes with M2 inserts pressed into
    their tops.
  - `BOARD['stop_l']` covers a family with two PCB lengths. The far clamp sits
    at the longer end with a 0.5 mm overlap on the shorter PCB, on a thinner
    1.6 mm post, and stops at the header-strip ends locate both lengths.
- **Breadboards** (`breadboard_clamps`):
  - Pads on the long walls take the nominal width line to line; the pocket
    keeps its clearance.
  - 1.2 mm end clamps stand in slots through the rims, rooted 4.5 mm deep in
    floor wells.
- **SBC cover** (`sbc_cover`):
  - The plate sits 1 mm above the tallest part, 2.4 mm thick. Its skirt floats
    0.3 mm above the tile.
  - Skirt openings and plate windows sit over every connector.
  - Tubes land on the PCB round the mounting holes. A longer M2 screw
    replaces the board screw, into the same insert.
  - Windows may not cut a boss or tube, and the plate must stay one piece.
- `occ_export` supports `prism_on` (profiles on construction planes), for the
  lips.

## Per-module retention

| Module | Retention | Why |
|---|---|---|
| Pi Model B, Pi 3 A+, Pi Zero, BeagleBone Black, LattePanda | screws + optional cover | mounting holes. Cover screws are M2×16 (Pis, BBB) or M2×20 (LattePanda). BBB: 2 screws, 2 locating pins. |
| UNO, Mega, OLED, Nucleo, ESP32-DevKitC-32E | screws (unchanged) | mounting holes |
| Arduino MKR | screw cradle, M2×6 | Ø2.25 corner holes clear of the pins; far columns 5.4 mm |
| Pico, Feather | clamp | holes too close to the pin housings for an insert column |
| Nano, Micro | clamp | holes 1.65 / 1.2 mm, too small for M2 |
| ESP32 DevKits, QT Py | clamp | no holes |
| Logic analyzer | 4 clamps (1.6 mm posts in 4.5 mm wells) | a plastic case with no holes; foam tape optional |
| Breadboards | side pads + 2 end clamps | no holes |

Measured on the exported STLs (free length from slices of the real geometry):

| Clamp | Post | Free length | Lip | Strain | Push |
|---|---|---|---|---|---|
| Cradles | 2.5 × 3 mm | 24.5 mm | 0.8 mm | 0.50 % | 2.2 N |
| Nano far clamp | 1.6 × 3 mm | 24.5 mm | 1.32 mm | 0.53 % | 1.0 N |
| Logic analyzer | 1.6 × 8 mm | 20.5 mm | 0.8 mm | 0.46 % | 2.7 N |
| ELEGOO breadboard | 1.2 × 10 mm | 12.5 mm | 0.5 mm | 0.58 % | 3.9 N |
| SparkFun breadboard | 1.2 × 10 mm | 14.0 mm | 0.5 mm | 0.46 % | 2.8 N |

Before the wells, the first logic-analyzer and breadboard clamps needed
17–32 N at 1.2–1.9 % strain. They would have been too stiff to mount, and
`test_stiff_snap_clamp_is_rejected` now guards against that.

## Affected prints

- All 12 cradles, both breadboards and the logic analyzer change, so each
  needs a new print.
- The breadboard trial fits (2026-12-29) are marked superseded.
- The Pi, BeagleBone and LattePanda tiles are unchanged; only their new
  covers need printing.
- The key and sockets are untouched.

## Assumptions

- The cover openings use approximate connector positions from the makers'
  drawings. The LattePanda hole offsets are still unverified.
- Clamp corners assume no unmodelled top-side parts at the PCB corners (e.g.
  the Feather JST, ESP32 buttons). The QT Py STEMMA QT position is
  approximate.
- PLA values are used for the flex check. PETG is more forgiving.

## Verification

- OCC export of every changed module: one solid per part, reference-board
  overlap 0 mm³.
- Blender renders checked.
- `python -m unittest discover -s tests`: 20 tests, including
  `test_every_tile_retains_its_device` and `test_stiff_snap_clamp_is_rejected`.

## Resolution

Merged in [PR #27](https://github.com/Q-Bot2021/BowTieBench/pull/27) (3472a59), CI green.
Every tile now retains its device. The clamps were re-checked after review: the
logic-analyzer and breadboard posts were too stiff (17-32 N) and now flex at
under 4 N. Re-print the cradles, breadboards and logic analyzer; print the new
SBC covers as wanted.
