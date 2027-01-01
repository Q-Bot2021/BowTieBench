# Ticket 30: Every listed board fits its tile; NVIDIA Jetson tiles

- [Issue #30](https://github.com/Q-Bot2021/BowTieBench/issues/30)
- Native parent: #1. Follows #28. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_30`.

## Request

- A board may reuse a tile only if its holes match. A board whose holes do
  not match gets a tile made for it, so builders can add their hardware
  without reworking anything.
- Add NVIDIA's Jetson line in its own section of the page tree.

## Changes

- New test `test_every_listed_board_fits_as_printed`:
  - Screwed tiles need each board's holes checked against the maker's CAD.
  - Clamp cradles need each board's outline and pin rows checked.
  - The `form` (form-factor only) check level is gone.
- Audited every board that had been listed on a form-factor claim against
  the maker's CAD ([research/board-fit-audit.md](../research/board-fit-audit.md)).
  All of them fit their current tiles, so no board needed a tile of its own.
  - LattePanda 3 Delta: its STEP model confirms the holes. The "measure
    first" warning is gone.
- New **NVIDIA Jetson** category:
  - `jetson_orin_nano`:
    - a 3×3 standoff tile for the Orin Nano, Orin Nano Super and Nano 2GB
      developer kits;
    - the carrier mounts on 7 mm columns with M2 × 14 screws, in place of
      the kit's plastic base;
    - no cover, because the fan needs open air.
  - `jetson_agx_thor`:
    - a 3×4 end cradle with a screwed strap. Print two and place them end to
      end: 6×4 cells in all.
    - Corner stops, side guides and strap are line to line with NVIDIA's CAD.
- Fixed the `×`, `°` and `≤` characters that earlier edits had turned into
  `?` in the two catalogue tables.

## Verification

- OCC export: one solid per part. Reference overlap is 0 mm³ for both Jetson
  modules.
- Renders checked. Site rebuilt.
- 22 tests pass.

## Assumptions

- Jetson AGX Orin, Xavier NX and Nano B01 are not yet listed. Their STEP
  models need an NVIDIA developer login.
- Thor: the strap covers the first 6 mm of the top vent at the non-I/O end.
  The corner stops assume the chassis end faces are solid up to 4 mm.

## Resolution

Merged in [PR #31](https://github.com/Q-Bot2021/BowTieBench/pull/31) (7354bea), CI green.
