# Ticket 28: Publish cable streets and the RSHTECH USB hub tile

- [Issue #28](https://github.com/Q-Bot2021/BowTieBench/issues/28)
- Native parent: #1. Follows #26. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_28`.

## Request

The published site had neither the cable streets nor the USB hub.

- The cable streets were in commit eb4ea01 on branch `ticket_24`. That branch
  was pushed, but no PR was opened and it was never merged.
- The RSHTECH RSH-A37S hub tile existed only as uncommitted work in the main
  checkout.

## Changes

- Merged `ticket_24` (eb4ea01) onto current main:
  - the `cable_street_1x1`–`4x1` and `cable_street_cross` tiles;
  - `lib/cable_rail.py`;
  - the street key-path test.
- Resolved conflicts in favour of main's categorised catalogue. Added two
  new categories: **Connectivity** (the hub) and **Cable streets**.
- Added `rshtech_rsh_a37s`: a 4×2 tile with a removable H-frame clamp (M3
  inserts and screws).
  - Per the ticket 26 retention rule, its side guides, corner stops and
    straps now touch the measured 140 × 47.5 × 25 mm case line to line
    (`CLEARANCE` = 0, `PRELOAD` = 0).
  - Before this change the clamp pressed 0.3 mm onto a case with 0.5 mm
    play per side.
- Site: a module with a `clamp` part gets a "clamp lifted" view, the same
  as a cover gets "cover lifted".
- `occ_export` gains the YZ construction plane used by the street slots.
- The retention test skips tiles that carry no device (the cable streets).

## Verification

- OCC export: one solid per part. The hub reference-case overlap is 0 mm³.
- Renders checked.
- 21 tests pass.

## Assumptions

- The hub envelope comes from the owner's measurements. The street clip
  slots are sized from Ravenex's clips and have not been printed yet.

## Resolution

Merged in [PR #29](https://github.com/Q-Bot2021/BowTieBench/pull/29) (b84c4e0), CI green.
