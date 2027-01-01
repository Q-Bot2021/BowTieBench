# Ticket 34: Duet 2 family, older PanelDue and DuetScreen stands

- [Issue #34](https://github.com/Q-Bot2021/BowTieBench/issues/34)
- Native parent: #1. Follows #32. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_34`.

## Request

- Add the Duet 2 boards and the products around them.
- Add the older PanelDue with the separate controller.
- Rules from #32 still apply:
  - no tile for boards that plug onto another board;
  - a display and its daughter board share one tile;
  - skip the accelerometer and the tool boards.

## Design

- The catalogue's Duet3D category is split into **Duet 3**, **Duet 2** and
  **PanelDue and DuetScreen**.
  - The Duet 2 WiFi / Ethernet, Maestro and DueX5 / DueX2 have the same
    holes as the Mini 5+, so they are listed under Duet 2 as aliases of
    `duet3d_100x123`. The Maestro's holes were checked in its KiCad layout.
- `bench.py` gains the M2.5 size: insert, column, screw lengths.
- `DisplayStand` changes:
  - **Fix:** inserts are now pressed into the boss tops from the front.
    - In #32 the back gussets covered the back-pressed insert bores on the
      5i and 7i stands, so the inserts could not be installed.
    - The 5i and 7i are re-exported and now take M3 × 6 screws.
  - Stacked PCBs: a hole given as `(x, y, d, back)` is in a PCB that sits
    `back` mm behind the display. `rests` are plain posts under such a PCB.
  - `mount='posts'`: the display's own tapped posts rest on the legs. Screws
    go in from the back of the leg, with the heads in counterbores.
  - `reliefs` pocket a leg under a deep part.
  - The screw length is computed and checked against the module's kit.
- `hardware_kit` entries accept `into='board'` for screws that go into the
  board's own posts. The buy-list test accepts these without inserts.

## Modules

| Module | Boards | Cells | Hardware |
|---|---|---|---|
| `duet2_expansion_bob` | Duet Expansion Breakout Board v1.1 | 3 × 1 | 4 × M4 |
| `duet_ir_probe` | Duet3D IR probe | 1 × 1 | 2 × M2.5 |
| `paneldue_43` | PanelDue 4.3" + Controller v3.0 | 4 × 2 stand | 3 × M3 × 6 |
| `paneldue_5` | PanelDue 5" + Controller v3.0 | 4 × 2 stand | 3 × M3 × 6 |
| `paneldue_7` | PanelDue 7" + Controller v3.0 | two 3 × 2 stands | 4 × M3 × 6 |
| `duetscreen_7` | DuetScreen 7 v1.0 | 4 × 2 stand | 6 × M3 × 8, no inserts |

- PanelDue with the separate controller:
  - The controller rides on the LCD header and overhangs the east edge, with
    its plugs at the front.
  - The stand screws the LCD down through the holes the controller leaves
    free, plus the controller's own overhang hole.
  - Two rest posts stop the controller rocking on the header.
  - The 7" leaves its north-east LCD hole empty, because a boss there would
    hit the controller.
- DuetScreen 7:
  - Six M3 screws go from behind into its tapped posts.
  - Nothing of the stand sits behind its connectors.
  - A 2 mm relief under the USB-A lets 8 mm posts fit as well.

## Not covered

- Daughterboards that plug onto a main board: PT100, thermocouple, Maestro
  dual-driver module.
- Smart Effector and filament monitors: they mount on the printer.
- The laser filament monitor, which is discontinued.
- Duet 0.6 / 0.8.5 (Duet 1), the accelerometer and the tool boards.

## Assumptions

- The controller position comes from two sources:
  - the header position on Duet's LCD drawings;
  - the controller's Eagle layout (`dc42/PanelDue`, `PCB/V3.0`).
- The 11 mm header stack and all part heights are estimates.
- DuetScreen posts: Duet's STEP model gives 10.09 mm, its page says 8 mm.
  The stand is built for 10.09 mm; the relief covers 8 mm.
- The M2.5 insert is 4.0 OD × 4.0 long, in a 3.6 mm hole.

## Verification

- OCC export passed for the 6 new modules plus the 5i and 7i, with 0 mm³
  reference-board overlap.
- Blender renders were inspected.
- The site builds 72 pages, and the site check finds 0 problems.
- All 22 tests pass.
- No module has been print-proven yet.
- The 5i and 7i stands must be reprinted.

## Resolution

Merged in [PR #35](https://github.com/Q-Bot2021/BowTieBench/pull/35) (2f54975), CI green.
