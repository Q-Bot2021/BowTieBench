# Ticket 03: Elegoo 30-row A?J breadboard tile

- [Issue #3](https://github.com/Q-Bot2021/BowTieBench/issues/3)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Native blocker: #2. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_02`. It is delivered with
  #2 because it shares the library and the assembly.
- Research: [ELEGOO 400-point breadboard](../research/elegoo-400-breadboard.md).

## Acceptance progress

- [x] The variant (ELEGOO 400 tie-point, 30 rows A?J, two rail pairs, published
  84 ? 55 ? 8 mm) and the mounting method (open pocket with 0.5 mm
  clearance, clip reliefs, finger notches) are recorded. A calliper
  measurement is **Not run**.
- [x] Module `elegoo_30row_breadboard` provides a single 3 ? 2 tile and no
  cover, with a paired STL and STP (83.8 cm?, 1 solid).
- [x] CAD: the tile places at cells (2,4) in the assembly; 3 added keys join
  it to the SparkFun tile; all key paths are clear; the board sits on the tile
  floor (`elegoo_board_to_tile` 0.0 mm).
- [ ] Physical trial fit: **Not run**.

## Resolution

- PR #5 merged; issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/3#issuecomment-8204462428)
