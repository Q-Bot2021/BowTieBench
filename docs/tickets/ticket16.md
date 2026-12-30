# Ticket 16: 2 x 1 tile for the 24 MHz 8-channel USB logic analyzer

- [Issue #16](https://github.com/Q-Bot2021/BowTieBench/issues/16)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #14. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_16`.

## Acceptance progress

- [x] Module `usb_logic_analyzer_8ch`: one Fusion script with the standard
  interface, a 2 × 1 tile and no cover, plus its STL and STP.
- [x] Open-ended cradle: two 3 mm side walls, 6 mm tall, between the north
  and south sockets (x 31–59 mm; sockets reach x 14.22–30.78 and
  59.22–75.78) and four corner posts. Both ends stay open for the mini-USB
  plug and the 10-wire Dupont cable; the posts leave a 20.9 mm gap for a
  20.3 mm boxed header. Every wall and post stays clear of the socket
  footprints, and the sockets are cut last.
- [x] `LA_POCKET = (55.8, 28.8)`: the case plus 0.4 mm per side. The
  B0HFG89V92 listing gives no size; 55 × 28 × 14 mm is published for a
  matching listing (Ferwooh B0CYZG4WN4). Unmeasured.
- [x] Placed in the reference tray at cell (5, 4), east of the ELEGOO tile
  and north of the full breadboard. Module page, catalogue, nav tree,
  renders, specification table and mechanical README updated. Listed as
  not yet proven.
- [ ] Fusion export (`export_all`): **Not run**. Fusion's Scripts dialog
  could not be driven from the background and the maintainer was away.
  The STL and STP were instead exported with OpenCascade (CadQuery 2.8)
  from the same `bench.py` operations, recorded by `cadgeom`. The same
  path reproduces Fusion's ELEGOO tile volume exactly (83.8 cm³). The
  report entry is marked as a stand-in; re-run `tools/export_all` in
  Fusion to replace it.
- [ ] Assembly validation (`bench_tray`): **Not run** in Fusion. OpenCascade
  check instead: the reference case overlaps the tile by 0 mm³; it touches
  only the floor, and a case grown by 0.41 mm per side first touches the
  walls (0.4 mm side clearance).
- [ ] Trial fit with a real analyzer: **Not run**.

## Validation evidence

- `blender -b --factory-startup --python docs/site/tools/render_cad.py`,
  `python docs/site/tools/build_site.py --images`, then
  `python -m unittest discover -s tests`: 15 tests pass. They include the
  new tile's STL against the code and its page.

## Resolution

- PR #17 merged (bfe1ef0); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/16#issuecomment-8209634162)
