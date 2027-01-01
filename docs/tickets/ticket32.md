# Ticket 32: Duet3D boards: tiles and PanelDue stands

- [Issue #32](https://github.com/Q-Bot2021/BowTieBench/issues/32)
- Native parent: #1. Follows #30. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_32`.

## Request

- Add every Duet3D board to the bench.
- Refinements from the owner:
  - Skip the accelerometer.
  - Skip the tool boards.
  - Expansions that fit headers on a main board need no tile.
  - A display and its daughter board share one tile.
- Rule from #30: a board reuses a tile only if its holes match.

## Design

- `bench.py` now handles M3 and M4 hardware as well as M2:
  - `INSERT['M4']`, `SCREW_LENGTHS`, `COL_OD` and `COVER_SIZES`.
  - `standoff_tile(..., size=)`, `m2_screw(..., size=)` and the cover helpers
    take a size. M2 output is unchanged: the OCC re-export of the existing M2
    modules is byte-identical.
- Duet recommends M4 screws for its Ø4.2–4.3 holes, so the big boards use M4
  inserts and screws with no play.
- New `DisplayStand` class: a display leaning back at 72°.
  - The display sits on leg strips with gussets.
  - It screws through bosses into inserts pressed in from the back of each leg.
  - Legs are notched where back-side plugs pass.
  - Built-in checks: key band, free depth, insert inside the leg, notches clear
    of inserts, screw engagement.
- The OCC exporter gained stand-ins for `planar_face`, `xform_axes` and
  circular `prism_on` profiles.

## Modules

| Module | Boards | Cells | Hardware |
|---|---|---|---|
| `duet3d_100x123` | Duet 3 Mini 5+ WiFi/Ethernet, Duet 2 WiFi/Ethernet, Duet 2 Maestro, DueX5, DueX2 | 3 × 4 | M4, 8 mm standoffs |
| `duet3_mb6hc` | Main Board 6HC | 4 × 4 | M4 |
| `duet3_mb6xd` | Main Board 6XD | 4 × 4 | M4 |
| `duet3_exp3hc` | Expansion 3HC | 3 × 3 | M4 |
| `duet3_exp1hcl` | Expansion 1HCL | 2 × 3 | M3 |
| `duet3_exp1xd` | Expansion 1XD | 2 × 2 | M3 |
| `duet3_tool_distribution` | Tool Distribution Board | 2 × 2 | M3 |
| `duet3_szp` | Scanning Z Probe | 2 × 1 | M2 |
| `paneldue_5i` | PanelDue 5i | 4 × 2 stand | 5 × M3 |
| `paneldue_7i` | PanelDue 7i | two 3 × 2 stands | 4 × M3 |

- The PanelDue 7i is 192 mm wide, so it spans two stands. Fit the keys at the
  joint between them before mounting the display.
- New site category **Duet3D**, with a page per module. The buy list now counts
  bumpers per tile part, so a stand pair gets 8.

## Not covered

- Tool boards: 1LC and Roto.
- Mini 2+ and Mini 2XD, which plug onto the Mini 5+.
- The LIS2DW accelerometer.
- The discontinued PanelDue with a separate controller board.

## Assumptions

- The Tool Distribution Board and the SZP are not tool boards, so they are kept.
- Part heights are estimates: the tiles use only the outline and the holes,
  both from Duet3D's KiCad files.
- The PanelDue 5i hole x offset is read off the drawing. Its 127.5 mm spacing
  is exact.
- The 6XD layout is from v1.01. No v1.02 layout is published.

## Verification

- The OCC export passed for all 10 modules, with 0 mm³ reference-board overlap.
- Blender renders were inspected.
- The site builds: 64 pages.
- All 22 tests pass.
- No module has been print-proven yet.

## Resolution

Merged in [PR #33](https://github.com/Q-Bot2021/BowTieBench/pull/33) (28ef585), CI green.
