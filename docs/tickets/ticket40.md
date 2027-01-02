# Ticket 40: Free-flexing cradle clips, printable overhangs, solder-joint clearance

- [Issue #40](https://github.com/Q-Bot2021/BowTieBench/issues/40)
- Native parent: #1. Follows #36. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_40`.

## Request

- The owner printed a clip cradle and found that the clips were too rigid.
  They were bonded to the "mounting boss".
- The design did not account for how steep the overhangs are when printing.
- It also did not allow for the solder joints of the header through-hole
  pins.

## Cause

- The cradle rails and hollow spine ran the full PCB length, right up to the
  clip posts at the PCB ends.
  - On the DevKitC they touched the posts.
  - On the S3 and C6 they left a 0.3 mm gap, which fuses when printed.
  - So each post bent as part of the spine, not as a free cantilever.
- Flat overhangs:
  - the rail step under each header strip was 1.2 mm;
  - the clip lip was 0.8 mm;
  - the two-length Nano far lip was 1.32 mm.
- The corner clips sat on the solder fillets of the header end pins.

## Design

All changes are in `mechanical/lib/bench.py`, so every clip cradle is
regenerated.

- **Free posts.**
  - When the cradle is clamped, the spine and rails stop
    `CLAMP_GAP` = 1 mm short of the clip posts.
  - Each post flexes freely above the 5 mm web: about 24.6 mm free length,
    0.31 % root strain and about 1.4 N push for a 3 mm post.
- **Overhangs.**
  - New `PRINT_FLAT_MAX` = 0.5 mm.
  - `CLAMP_LIP` is now 0.5 mm (was 0.8). `snap_hooks` raises if a lip would
    reach further.
  - The rails step back to half width under the strip bottom with a 45°
    chamfer (a `prism_on` YZ profile), not a flat ledge.
  - `CRADLE_RELIEF` is now 3.7 mm, so the chamfer ends on the spine top.
- **Solder joints.**
  - New `clamp_gaps` / `clamp_spans` place the clips automatically in free
    gaps at each PCB end. A given `clamp_y` is checked against those gaps.
  - Each gap is at least `CLAMP_MIN_W` = 1.8 mm wide, and a post is up to
    `CLAMP_W` = 3 mm.
  - The gaps avoid:
    - the PCB corner radius (a post may stand where the end recedes by
      0.1 mm or less, `CLAMP_CORNER_SET`);
    - a ±`SOLDER_KEEP` = 1.05 mm square around every solder pad under the
      lip band;
    - header strips that pass the PCB end;
    - top-side parts, with `CLAMP_SIDE_CLR` = 0.3 mm.
  - `build_board_ref` now models the solder joints as cylinders, r 0.85 mm
    and 1.5 mm high, on the PCB top. The reference-fit check therefore
    proves every lip misses them.
- **Nano 33 IoT split.**
  - A far clip that fits both 43.18 mm and 44 mm PCBs needed a 1.32 mm
    flat lip, so `stop_l` was removed.
  - `arduino_nano` now takes the 43.18 mm Nanos only.
  - The new `arduino_nano_33_iot` module takes the 44 mm board.
- `arduino_mkr` and `usb_logic_analyzer_8ch` were re-exported for the
  library change (the logic analyser lip is now 0.5 mm).

## Assumptions

- Header pads are 1.7 mm with 0.2 mm clearance.
- A solder fillet stands at most 1.5 mm above the PCB top.
- A 0.5 mm flat lip (about one extrusion width) prints cleanly without
  support.
- The DevKitC far end has two narrow clips, because the WROOM module
  overhangs most of that end.

## Verification

- All 15 re-exported modules have a reference-fit overlap of 0 mm³ against
  the board, including the solder joints.
- The renders show each post standing clear of the chamfered rails and
  spine.
- The site builds 74 pages, and the site check finds 0 problems.
- All 22 tests pass.
- Not yet print-proven. Reprint the clip cradles to confirm the flex and
  the overhangs.

## Resolution

Merged in [PR #41](https://github.com/Q-Bot2021/BowTieBench/pull/41) (2208508), CI green.
