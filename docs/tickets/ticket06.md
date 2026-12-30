# Ticket 06: Documentation site, key fit on every face and conventional drawings

- [Issue #6](https://github.com/Q-Bot2021/BowTieBench/issues/6)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Native blocker: #2. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_06`.
- Site: <https://q-bot2021.github.io/BowTieBench/site/>

## Acceptance progress

- [x] Key: 0.25 mm interference per face on both flanks and both ends
  (`Dovetail.key_interference = 0.5`, key length 14.1 mm). The bottom edges
  have a 1.44 mm rise × 0.72 mm run chamfer: 30% of the 4.8 mm key height,
  run : rise = 1 : 2. The top edges are square.
- [x] Label deboss depth is 0.01 mm (`LABEL['depth']`) on every part.
- [x] All 7 modules are re-exported from Fusion. The key is 0.88 cm³ and
  every export is one solid; see
  [export_report.txt](../../mechanical/tools/export_all/export_report.txt).
  The assembly check reports 0 interferences, 23 key paths with 0 blocked,
  and 48 press-fit contacts.
- [x] The site in `docs/site/` has a left navigation tree on every page,
  one page per module linked from the catalogue, CAD renders with the
  reference boards, and the hardware for each module.
- [ ] Hardware proven to work: **0 of 7 modules**. No real board has been
  trial-fitted in a print and recorded, and the BAH history holds no such
  record. The only physical result is negative: the previous key reprint
  was too small. Each module page states "Proven hardware: none yet", lists
  the designed-for board as "not yet proven", and the catalogue and home
  page list the unproven modules. A passing entry in a module's `fits` list
  (`docs/site/tools/site_data.py`, linked to its issue) flips it to proven;
  `test_proven_hardware_matches_fit_records` keeps the pages and records in
  step. Superseded by #9: the six board modules now have recorded passing
  fits; the key remains unproven.
- [x] The specification page has tile sizes with examples, the joint in
  plan, section A–A and details B and C, and multi-cell tiles. The drawings
  follow drafting conventions: every radius is given, the chamfer is shown
  as asymmetric, and the frame states "DIMENSIONS IN mm · ANGLES IN
  DEGREES".
- [x] `tests/test_site.py` slices the exported STL files and checks them
  against the geometry the drawings are made from, then checks that the
  regenerated site is byte-identical and that its renders match the STL
  hashes. `.github/workflows/site.yml` runs these tests on every push.
- [x] The wiki is replaced by the site. `docs/wiki/` now holds only
  redirects.
- [ ] Physical trial fit of the new key: **Not run**.

## Validation evidence

- `python -m unittest discover -s tests`: 11 tests pass locally and in the
  `site` CI workflow on PR #7.
- Fusion `BTB_ExportAll`: 7 of 7 modules ok. `BTB_Assembly`: 0
  interferences, 0 blocked key paths.

## Resolution

- PR #7 merged (7424ed5). Pages serves the site from `main` `/docs`; it is
  the repo homepage and the wiki is disabled.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/6#issuecomment-8205990454)
