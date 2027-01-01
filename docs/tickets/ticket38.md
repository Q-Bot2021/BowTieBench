# Ticket 38: Bowtie key at 0.075 mm interference

- [Issue #38](https://github.com/Q-Bot2021/BowTieBench/issues/38)
- Native parent: #1. Follows #20. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_38`.

## Request

- The owner printed the 0.05 mm key and reported "insufficient clearance".
- Go halfway between the current value and the previous one.

## Design

- `DT.key_interference` changes from 0.05 to **0.075 mm**, which is
  0.0375 mm per face on the flanks and the ends.
- This is halfway between the 0.05 mm key just printed and the 0.1 mm key
  from #20.
- The change is to the key only. Sockets, tiles, covers and cover notches
  are sized from the socket outline.
  - `test_interference_changes_only_the_key` still passes.
  - Only `dovetail_key` was re-exported. Every tile and cover STL and STP
    is byte-identical. No tile needs reprinting.
- The key was re-exported with the OpenCascade stand-in, the same route
  #20 used. It now measures 13.675 mm long (was 13.65 mm) and 4.8 mm tall.
- The spec page and drawings now print the per-face value to 4 decimals
  and the key length to 3, so 0.0375 is not rounded to 0.04.
- The 0.05 mm print is added to the key's fit history as superseded.

## Assumptions

- "Where we were before" means the 0.1 mm key from #20.
- The tray render was not regenerated. This worktree has no reference-board
  exports, and a 0.0125 mm change per end is not visible at that scale.

## Verification

- The key is a single solid, 13.675 × 4.8 mm.
- The site builds 73 pages, and the site check finds 0 problems.
- All 22 tests pass.
- The 0.075 mm key has not been printed yet.

## Resolution

Merged in [PR #39](https://github.com/Q-Bot2021/BowTieBench/pull/39) (e1e95a8), CI green.
