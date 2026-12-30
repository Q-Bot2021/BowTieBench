# Ticket 12: Breadboard naming, DigiKey links, key-joining animation

- [Issue #12](https://github.com/Q-Bot2021/BowTieBench/issues/12)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #9. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_12`.

## Acceptance progress

- [x] Breadboards are named `Breadboard [total] position [length]x[width]
  [Manufacturer]`: `Breadboard 830 position 63x10 SparkFun` (63 rows x 10
  columns = 630, plus 4 rails x 50 = 200, per the SparkFun PRT-12615 page) and
  `Breadboard 400 position 30x10 ELEGOO` (30 x 10 = 300, plus 4 rails x 25 =
  100). The board table shows the position breakdown under the size.
  `test_breadboard_names` checks the format and that the counts add up.
- [x] Board tables have a DigiKey column. Part numbers come from the BAH bench
  DigiKey order (`electronics/development-bench/digikey.csv`); the Uno links
  DigiKey's search for its manufacturer part number A000066. The ELEGOO board
  has no DigiKey part recorded. Buy-list rows link DigiKey size searches,
  since the fasteners and bumpers are generic. DigiKey's bot check blocked
  automated verification of the links.
- [x] The Reference tray page and its nav entry are removed, with
  `fig_tray` and the tray-only rear render. The home page keeps the tray
  render with the reference boards.
- [x] Printing and assembly shows `img/join_tiles.gif`: two generic 2 x 2
  tiles slide together and a key drops into each pair of sockets. The tiles
  are built in Blender from the operations the real `bench.tile_base` and
  `bench.tile_sockets` record (`cadgeom.py`); the keys are the exported STL.
  `test_join_animation` checks the page uses it and it animates.
- [x] A module's optional `makerworld` URL in `site_data.py` adds a Bambu
  MakerWorld link under Download and rebuild. None is set yet.

## Validation evidence

- `blender -b --factory-startup --python docs/site/tools/render_cad.py`,
  `python docs/site/tools/build_site.py --images`, then
  `python -m unittest discover -s tests`: 15 tests pass.

## Resolution

- PR #13 merged (bf6adeb); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/12#issuecomment-8208346634)
