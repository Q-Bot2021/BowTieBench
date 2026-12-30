# Ticket 18: Resize the logic-analyzer cradle to the measured case

- [Issue #18](https://github.com/Q-Bot2021/BowTieBench/issues/18)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #16. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_18`.

## Acceptance progress

- [x] Maintainer measurements, 2026-12-30:
  - case 49 × 27.65 × 14.2 mm;
  - shrouded 2 × 5 box header 20.3 mm wide and 8.8 mm thick, protruding
    7.2 mm from roughly the middle of one end;
  - mini-USB on the opposite end;
  - 2 mm double-sided foam tape under the case.
- [x] The cradle is sized from the case, with 0.4 mm clearance per side
  (`LA_CLR`): 49.8 × 28.45 mm. Case plus header (56.2 mm) is centred on the
  tile.
- [x] The corner posts reach 2.2 mm in from the case sides (`LA_POST`
  2.6 mm). OpenCascade gaps to the tile:
  - header shroud: 1.47 mm each side;
  - a mated IDC plug (assumed 20.3 × 8.8 mm, 12 mm long): 3.46 mm;
  - a mini-USB overmold (assumed 11.5 × 7.5 mm, 20 mm long): 5.35 mm.
- [x] The reference model sits on 2 mm of tape (`LA_TAPE`) and includes the
  header shroud. Case-to-tile overlap 0 mm³, minimum gap 0.4 mm.
- [ ] Fusion export and `bench_tray`: **Not run**, as in #16. The STL and
  STP are the OpenCascade stand-in export of the same `bench.py` ops.
- [ ] Trial fit with the real analyzer: **Not run**.

## Validation evidence

- Re-rendered, rebuilt the site, then `python -m unittest discover -s tests`:
  15 tests pass.

## Resolution

- PR #19 merged (b8a3543); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/18#issuecomment-8236257532)
