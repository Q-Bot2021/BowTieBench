# Ticket 36: ESP32-DevKitC-32E clip cradle

- [Issue #36](https://github.com/Q-Bot2021/BowTieBench/issues/36)
- Native parent: #1. Follows #34. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_36`.

## Request

- Add a new version of the DevKitC tile that uses the snap clips of the
  other ESP32 cradles instead of the cover.

## Design

- New module `esp32_devkitc_cradle`: a 2 × 1 `cradle_tile` with
  `retain='clamp'`, the same format as the S3, C6 and C5 DevKitC cradles.
  - The board sits pins down on rails 28 mm above the tile, with a Dupont
    housing on every pin.
  - Snap clips sit at the four PCB corners. They touch the PCB ends and
    top line to line: no wiggle, no preload.
  - Each post stands free for 24.5 mm: about 2 N to spring aside, 0.5 %
    root strain. The library's clip check passes.
  - The clip bands are 3 mm wide, clear of the micro-USB and of the WROOM
    module, which overhangs the antenna end by 6 mm.
  - No cover, no screws, nothing to buy but the optional bumpers.
- The reversible `esp32_devkitc_32e` tile and cover stay. They are
  print-proven, and they are the only option for pins-up use.

## Assumptions

- The dimensions are the same Espressif DXF data as `esp32_devkitc_32e`.
- The pin x positions are 1.27 to 46.99 mm, not the 1.29 to 47.01 mm in
  that data. 19 × 2.54 mm = 48.26 mm puts the header strips flush with the
  PCB ends; the old positions pushed the strip 0.02 mm past the end, into
  the far clip.

## Verification

- OCC export passed with 0 mm³ reference-board overlap.
- The Blender renders were inspected.
- The site builds 73 pages, and the site check finds 0 problems.
- All 22 tests pass.
- The cradle has not been print-proven yet.

## Resolution

Merged in [PR #37](https://github.com/Q-Bot2021/BowTieBench/pull/37) (f2f6f71), CI green.
