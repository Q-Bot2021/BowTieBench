# Ticket 14: Reduce bowtie key interference to 0.1 mm

- [Issue #14](https://github.com/Q-Bot2021/BowTieBench/issues/14)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #12. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_14`.

## Acceptance progress

- [x] The printed 0.5 mm interference key was a little too tight (maintainer
  report, [record](https://github.com/Q-Bot2021/BowTieBench/issues/14#issuecomment-8208394085)).
  It is recorded on the key page as a failed fit, marked superseded: it
  tested the earlier geometry, so it does not count against the new key.
- [x] `DT.key_interference = 0.1`: 0.05 mm per face on both flanks and both
  ends. The key is 13.7 mm long in the 13.6 mm socket pair (was 14.1 mm).
  The sockets do not change.
- [x] All parts re-exported in Fusion with `export_all`: 7 modules OK, one
  solid per part, key 0.82 cm³. Only the key STL and the ESP32 cover STL
  changed. The cover's key notches are the key outline plus 0.3 mm, so they
  follow the key. Every other STL is byte-identical.
- [ ] Assembly validation (`bench_tray`): **Not run**. The maintainer was
  using Fusion. The change can only shrink the key and the notches that clear
  it by a fixed margin, so no new interference or blocked key path is
  expected; re-run when convenient.
- [ ] Trial fit of the 0.1 mm key: **Not run**.
- [x] Code, docs, renders and site updated; the drawing tests measure the
  new key STL against the code.

## Validation evidence

- `blender -b --factory-startup --python docs/site/tools/render_cad.py`,
  `python docs/site/tools/build_site.py --images`, then
  `python -m unittest discover -s tests`: 15 tests pass. Before the
  re-export, four key tests failed against the old STL, as intended.

## Resolution

- PR #15 merged (cb62d29); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/14#issuecomment-8208572809)
