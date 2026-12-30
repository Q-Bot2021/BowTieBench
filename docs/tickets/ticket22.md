# Ticket 22: Key interference changes only the key

- [Issue #22](https://github.com/Q-Bot2021/BowTieBench/issues/22)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #20. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_22`.

## Problem

`bench.socket_notches` sizes the ESP32 cover's key-access notches. It used
the key outline (`key_half_len`, `key_interference`), so every interference
change also moved the cover notches. The OLED stand's fit check used the same
width. The maintainer requires that an interference change touch only the
key.

## Fix

- The notches are now sized from the socket outline:
  - `bench.socket_reach()` and `bench.notch_half_w()`;
  - `NOTCH_END = 0.35` mm past the socket end;
  - `NOTCH_SIDE = 0.37` mm past its widest point.
- These margins reproduce the ESP32 cover exported and on the site (made at
  0.1 mm interference): reach 7.150 mm (unchanged), half-width 8.1854 mm
  against 8.1846 mm. The 0.0008 mm difference is below STL tolerance, so the
  cover needs no re-export or re-print.
- `key_interference` and `key_half_len` are now used only by the key
  builder.
- New test `test_interference_changes_only_the_key`. It rebuilds the generic
  tile at 0, 0.05 and 0.5 mm interference and requires identical sockets,
  edges and cover notches. It also requires that no component script except
  `dovetail_key` references the key size.

## Audit since the first commit (1901da4)

| What | Changed? | Evidence |
|---|---|---|
| Socket parameters (`neck` 10, `wide` 15, `depth` 6.5, `clr` 0.20, `end_clr` 0.30, `sock_z` 5, `r_sock_in`, `r_mouth`) | **No**, never | `DT` definition identical in all 4 library commits |
| Socket outline code (`socket_shape_local`, `tile_sockets`) | **No**, never | no diff lines in any library commit |
| Board tile STLs (6 modules) | **No**, byte-identical | blob ids equal at 1901da4 and HEAD |
| Tile STPs | Header only | 6 lines each: export timestamps (693db37) |
| ESP32 cover notches | **Yes**, followed the key until this fix | 693db37: reach +0.25 mm (at 0.5 mm interference); 6b1bd0f: back to +0.05 mm |
| Nucleo and OLED covers | Labels only | deboss 0.1 to 0.01 mm (693db37) |
| OLED stand position | **No** | its fit-check width cancels out of the position (`lo + hi = 2G`); tile STL unchanged |
| Key | Yes, as intended | 0.5 to 0.1 to 0.05 mm |

The key-to-socket fit depends only on the key and the sockets. The sockets
never changed, so the interference trials (0.4 mm clearance loose, 0.5 mm too
tight, 0.1 mm fits) were each a change of the key alone and remain valid. The
cover notches sit above the sockets and never touch a fitted key.

## Validation evidence

- `python -m unittest discover -s tests`: 16 tests pass, including the new one.

## Resolution

Merged in PR #23 (3176c7b). Cover notches are socket-based; `test_interference_changes_only_the_key` guards that `key_interference` changes only the key. Audit posted on issue #22.
