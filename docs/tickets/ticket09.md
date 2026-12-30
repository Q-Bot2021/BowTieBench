# Ticket 09: Hardware buy list and recorded trial fits

- [Issue #9](https://github.com/Q-Bot2021/BowTieBench/issues/9)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #6. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_09`.

## Acceptance progress

- [x] `MODULE['hardware_kit']` is a structured list in every module script
  (metadata only: no geometry or export changes). Screw lengths are the
  module's; insert sizes come from `bench.INSERT`. The OLED screw, which had
  no length, is M2 x 14: from the bezel counterbore through the board and
  standoff it engages 2.3 mm of the 3.0 mm insert without leaving the back
  of the stand plate.
- [x] Each module page's "Download and rebuild" section has a **Hardware to
  buy** table (quantity, item, size, where it goes), including four
  self-adhesive bumpers per tile sized from the underside recesses. The
  printing page totals the kit per module and links each buy list.
- [x] Trial fits recorded as passes for ESP32-DevKitC-32E, NUCLEO-H723ZG,
  Arduino UNO R3, Adafruit 938 OLED, SparkFun breadboard and ELEGOO
  breadboard, from the maintainer's report
  ([record](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244)). Printer and material
  were not recorded. The site shows 6 of 7 modules proven.
- [ ] The enlarged bowtie key's press fit: **Not run**. The key stays
  unproven.
- [x] `test_buy_list_matches_kit` checks every page lists its kit and every
  screw has an insert of its thread that is shorter than the screw.

## Validation evidence

- `python docs/site/tools/build_site.py` then
  `python -m unittest discover -s tests`: 13 tests pass.

## Resolution

- PR #10 merged (f964230); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207891229)
