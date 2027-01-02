# BowTieBench module and exchange-file specification

Issue: [#1](https://github.com/Q-Bot2021/BowTieBench/issues/1).

## Problem statement

Builders need to find and reproduce a single bench mount without editing a
full assembly or depending on the source project.

## Solution

Ship a mechanical catalog with one Python entry per unique tile-and-cover
configuration or standalone printable part. Ship matching STL and STP files
for every printable solid. Include a dedicated Elegoo 30-row A–J breadboard
tile.

## User stories

1. As a builder, I want to find the module for my exact board, so that I print the right part.
2. As a builder, I want cover availability listed, so that I know what hardware and parts I need.
3. As a builder, I want widely usable exchange files, so that I can inspect the solid or slice it.
4. As a builder, I want independent tile and cover exports, so that I can reprint one part.
5. As a builder, I want a common mating key, so that I can rearrange the bench.
6. As an Elegoo owner, I want an exact-variant tile, so that I can mount the board without losing access to rows or rails.
7. As a maintainer, I want local coordinates and stable module IDs, so that moving a board in the assembly does not change its export.
8. As a maintainer, I want the assembly to reuse module builders, so that I maintain geometry once.
9. As a contributor, I want a single-module build in a new CAD document, so that I do not overwrite the active design.
10. As a reviewer, I want an explicit printable-part list, so that hardware and reference boards are not published as print files.
11. As a reviewer, I want source and export identities recorded, so that I can trace and reproduce a release.
12. As a builder, I want physical fit distinguished from CAD validation, so that I know whether to print a trial part.

## Implementation decisions

- **Catalog interface:** A module has a stable ID, exact hardware
  identification, declared output part IDs, and one build entry script.
  IDs are lowercase ASCII with underscores. A repeated assembly instance
  reuses the module; a distinct tile-and-cover configuration gets its
  own entry. A coverless tile declares only a tile.
- **Build interface:** The entry point accepts an explicit destination for
  exports and creates geometry in a fresh Fusion design. It delegates to
  a builder that accepts a caller-owned CAD component, uses the module's
  local datum, and returns the named printable solids. The builder does
  not select the active document, write files, or clear other geometry.
- **Mechanical interface:** Dimensions are specified in millimetres.
  Share the grid, tile origin, and mating-key/socket geometry as one
  interface. Preserve the approved baseline dimensions and tolerances.
  Board-specific retention, insert bores and access geometry belong to
  the module. The assembly alone owns placement transforms and reference
  display; it must not add printable geometry specific to a module.
- **Export interface:** Validate that each reported part has one closed
  solid. Export the same solid as `<module_id>_<part_id>.stl` and
  `<module_id>_<part_id>.stp`. Report failures explicitly and do not
  report an incomplete pair as a successful build. Keep references,
  screws, inserts, and placeholders out of the export set.
- **Elegoo:** Identify the variant by exact board dimensions and underside
  features, not by the hole count alone. Preserve access to all rows and
  rails and use the common mating geometry. Do not infer fit from another
  board's dimensions.

## Module interface (as implemented)

Each module is a Fusion 360 script folder
`mechanical/components/<module_id>/` that contains `<module_id>.py`,
`<module_id>.manifest`, and the exported `<module_id>_<part_id>.stl/.stp`.
The shared library in `mechanical/lib/` provides `benchlib.py` (CAD
primitives, `Dovetail`, appearances) and `bench.py` (grid, tile, key,
insert, mount, label and export plumbing).

| Symbol | Contract |
|---|---|
| `MODULE` | `dict(id, title, hardware, cells=(nx, ny), parts={part_id: component_name}, hardware_kit=[dict(qty, kind, thread, length, use)])`. `id` equals the folder name. `kind` is `insert` (size from `bench.INSERT`) or `screw` (`length` in mm). |
| `build_parts(parent, m=None, inserts=None, hw=None)` | Builds every printable part in the module frame and returns `{part_id: component}`. `parent` is either a component or a `{part_id: component}` mapping, which is resolved by `bench.part_parent`. `m` is an optional placement matrix. `inserts`/`hw` are optional reference-hardware components; when omitted, no hardware is placed. |
| `build_refs(parent, ox=0, oy=0)` | Optional. Places non-printable reference hardware for a tile whose origin is at `(ox, oy)` mm. |
| `run(context)` | Fusion entry point: `bench.run_module` builds the module in a new design named `BowTieBench - <id>`, exports each part, then leaves the design open for inspection. |

### Shared mechanical interface

| Parameter | Value |
|---|---|
| Grid pitch `G` | 45 mm; tiles are `nx×G − 2×GAP` square cells, `GAP` = 0.20 mm |
| Tile base `TB` | 7 mm thick |
| Socket | Dovetail neck 10 mm, wide end 15 mm, depth 6.5 mm per side, clearance 0.20 mm per flank, end clearance 0.30 mm (reaches 6.8 mm from the joint line); 5 mm deep from the tile top; R0.8 mouth and R1.0 inner corners |
| Key | 4.8 mm high double dovetail, 13.675 mm long. **Every face sits 0.0375 mm outside its socket face** (flanks and ends), so the key is 0.075 mm larger than the socket pair across and along. Bottom edges only: lead-in chamfer rising 1.44 mm (30% of the height) and cutting in 0.72 mm (1:2 run:rise). R1.2 end and R1.0 waist corners |
| Labels | Cover markings debossed 0.01 mm (Impact, 5.5 mm), for an optional second colour |
| Inserts | M2/M3 heat-set bores from `bench.INSERT` |

The key interference replaces the earlier 0.4 mm total clearance after a
re-printed key was found to be loose; it now applies to the key ends as well
as the flanks. It is a module-library constant
(`Dovetail(key_interference=0.075, key_chamfer_frac=0.30, key_chamfer_ratio=0.5)`).
Tune it for your printer instead of editing the socket. **`key_interference`
changes the key and nothing else**: sockets, tiles and covers are sized from
the socket outline. Cover key-access notches (`bench.socket_notches`) reach
0.35 mm past the socket end and 0.37 mm past its sides (`NOTCH_END`,
`NOTCH_SIDE`). A test changes the interference and checks that no tile,
socket or notch moves. The dimensioned
drawings are on the site's
[specification page](https://q-bot2021.github.io/BowTieBench/site/spec.html#joint);
`tests/test_site.py` checks them against the exported STL files.

### Export and validation

- `bench.build_and_export(mod, out_dir, close)` builds the module and
  checks that each part has exactly one solid body. It writes binary STL
  (high refinement) and STP, then returns a per-part report with body
  count, volume, file sizes and `ok`. It closes the design in a `finally`
  block when `close` is set, so a failed build cannot leave a stray
  document behind.
- `mechanical/tools/export_all/export_all.py` runs every module with
  `close=True` and writes `export_report.txt`.
- `mechanical/assembly/bench_tray/bench_tray.py` places every module on
  the grid with reference hardware and keys, then runs interference
  validation. It is optional and adds no printable geometry.
- Fusion appearances belong to one document. Look them up per design and
  do not cache them across documents.

### Board tiles (shared styles)

Most board modules are generated from two shared builders in `bench.py`.
Each module script holds only its `BOARD` data (board frame: origin at the
PCB's lower-left corner seen from above, +X along the long edge, Z=0 on the
PCB top) and its `PLACE = (x, y, rot)` on the tile.

| Builder | Contract |
|---|---|
| `standoff_tile(...)` | Ø4 mm columns (`BOARD_COL_OD`) under every mounting hole, `BOARD_STANDOFF` = 6 mm high, M2 heat-set inserts pressed in from below. The module's `SCREW` length is checked so the tip stays inside the column. Optional `tails` cut reliefs for through-hole pins under the board. |
| `cradle_tile(...)` | For boards with two pins-down header rows. The PCB underside sits `CRADLE_GALLERY` = 28 mm above the tile top, so a female Dupont housing fits on every pin. Two rails touch the PCB underside beside the header strips, with `CRADLE_STRIP_CLR` = 0.15 mm each side. Rails sit on a hollow spine (`CRADLE_SPINE_WALL` = 2 mm). Each rail steps back to half width under the strip bottom with a 45° chamfer, so it prints without a flat overhang. `retain='clamp'` (default): the rails meet the strips line to line and `snap_hooks` clips at both PCB ends touch the ends and the PCB top line to line. `clamp_spans` places the clips automatically (or checks a given `clamp_y`) in gaps at least `CLAMP_MIN_W` = 1.8 mm wide, up to `CLAMP_W` = 3 mm. The gaps avoid the PCB corner radius, a ±`SOLDER_KEEP` = 1.05 mm square round every through-hole solder joint under the lip, and any top-side part, with `CLAMP_SIDE_CLR` = 0.3 mm. The spine and rails stop `CLAMP_GAP` = 1 mm short of the clip posts, so each post flexes free above the web and never fuses to them. `retain='screws'`: columns under the mounting holes carry M2 inserts pressed into their tops (`top_insert_columns`, `cradle_screw`), rails keep 0.15 mm clearance and end posts stop sliding. Each PCB length gets its own module: one clip pair grips exactly one length. |
| `snap_hooks(...)` | Snap clamp: a post touching the device edge and a lip over its top face, both line to line (no wiggle, no preload), with a 45° lead-in. The lip reaches `CLAMP_LIP` = `PRINT_FLAT_MAX` = 0.5 mm, the longest flat overhang allowed (a longer one raises). Every post is checked as a cantilever from its free root to the lip: root strain 3·t·d/(2·L²) ≤ `CLAMP_MAX_STRAIN` = 0.6 % (it bends across its layer lines) and push ≤ `CLAMP_MAX_PUSH` = 5 N, or the build raises. `well=` sinks short posts into floor wells to lengthen them. |
| `breadboard_clamps(...)` | Side pads for the nominal board width and 1.2 mm end clamps in slots through the rim, rooted 4.5 mm down in floor wells. The pocket keeps its clearance for boards that vary. |
| `sbc_cover(...)` | Optional SBC cover: a plate `COVER_CLR` = 1 mm above the tallest part and a skirt floating 0.3 mm above the tile, open over every connector. Tubes land on the PCB round the mounting holes; a longer M2 screw (`cover_screw`) goes through cover and board into the board's insert. Windows may not cut a screw boss or pin tube, and the plate stays one piece. |
| `standoff_tile(..., size=)` | `size` = 'M2' (default), 'M2.5', 'M3' or 'M4' for boards whose holes take it: the insert, column (`COL_OD`) and screw length (`SCREW_LENGTHS`) follow. `sbc_cover` takes the same `size`. |
| `DisplayStand(...)` | Inclined display stand (72°): leg strips under the hole columns, a boss with a 45° underside wedge on each hole (prints without supports), an insert pressed into the boss top from the front, and a screw through the PCB into it. A hole `(x, y, d, back)` is in a PCB stacked `back` mm behind the display (the PanelDue Controller); `rests` are plain posts under such a PCB. `mount='posts'`: the display's own tapped posts rest on the legs and screws go in from the back of the leg, heads in counterbores, no inserts. `notches` cut a leg where a back-side plug passes, `reliefs` pocket a leg under a deep part, and `gussets` keep the braces clear of plugs and screw heads. `bars` are cross bars between the legs that carry holes lying between them (`bar_t` thins them to clear ports behind); a leg given as `(u0, u1, y_top)` stops below a plug that passes above it. In posts mode `reach` caps how far a screw tip may pass the leg front (for shallow threads; at least 2 mm engaged), `cb_depth` sets the counterbore depth, and `fit_parts` keeps a computer hanging behind the display inside the free band. Two stands can share a display wider than one tile. The screw length is computed and checked against the module's kit. |
| `check_key_band(...)` | Every raised feature stays at least 7.15 mm (socket reach plus `NOTCH_END`) inside each grid edge, so keys drop in from above. |
| `build_board_ref(...)` | Non-printed reference board (PCB, holes, part envelopes, headers and optional Dupont housings) for the fit checks and renders. |

`mechanical/tools/occ_export/occ_export.py <module ids>` builds a module
with CadQuery/OpenCascade instead of Fusion. It runs the same script
through stand-ins for the `benchlib` calls, writes the STL/STP, and places
the reference board. It reports any overlap between the board and the
printed parts (`ref_check` in `export_report.txt`). A Fusion re-export with
`export_all` replaces its files with identical geometry.

### Catalog

Modules are grouped into categories (`CATEGORIES` in
`docs/site/tools/site_data.py`). A category can also list a module again
under another board family's name (an alias) without a second page.

Every board listed on a module must fit that tile as printed. Tiles that
screw the board down need its mounting holes checked against the maker's
CAD (`cad='holes'`). Clamp cradles need its outline and pin rows checked
(`cad='rows'`). A form-factor claim is not enough: such a board gets its
own tile. The audit is in
[research/board-fit-audit.md](research/board-fit-audit.md).

| Category | Module | Cells | Parts |
|---|---|---|---|
| Joint | `dovetail_key` | — | key |
| Raspberry Pi | `raspberry_pi_b` (Pi 5, 4B, 3B+, 3B; also Libre Computer boards) | 3×2 | tile, optional cover |
| Raspberry Pi | `raspberry_pi_3a_plus` | 2×2 | tile, optional cover |
| Raspberry Pi | `raspberry_pi_zero` (Zero, Zero W, Zero 2 W) | 2×2 | tile, optional cover |
| Raspberry Pi | `raspberry_pi_pico` (Pico, Pico W, Pico 2, Pico 2 W) | 2×1 | cradle tile |
| Arduino | `arduino_uno_r3` (UNO R3/R4 footprint; also Adafruit Metro ESP32-S3/S2) | 2×2 | tile |
| Arduino | `arduino_mega` | 3×2 | tile |
| Arduino | `arduino_nano` | 2×1 | cradle tile |
| Arduino | `arduino_nano_33_iot` | 2×1 | cradle tile |
| Arduino | `arduino_micro` | 2×1 | cradle tile |
| Arduino | `arduino_mkr` | 2×1 | cradle tile |
| ESP32 | `esp32_devkitc_32e` | 1×2 | tile, cover |
| ESP32 | `esp32_devkitc_cradle`, `esp32_s3_devkitc_1`, `esp32_c6_devkitc_1`, `esp32_c6_devkitm_1`, `esp32_c5_devkitc_1`, `esp32_c3_devkitm_1`, `esp32_devkitm_1` | 2×1 | cradle tile |
| ESP32 | `adafruit_feather` | 2×1 | cradle tile |
| ESP32 | `adafruit_qt_py` | 1×1 | cradle tile |
| Other SBC | `beaglebone_black` | 3×2 | tile, optional cover |
| Other SBC | `lattepanda_3_delta` | 4×3 | tile, optional cover |
| NVIDIA Jetson | `jetson_orin_nano` (Orin Nano, Orin Nano Super, Nano 2GB developer kits) | 3×3 | tile |
| NVIDIA Jetson | `jetson_agx_thor` (print two, end to end) | 3×4 each | end cradle, strap |
| Duet 3 | `duet3d_100x123` (Mini 5+; also Duet 2 WiFi/Ethernet/Maestro, DueX5/DueX2) | 3×4 | tile |
| Duet 3 | `duet3_mb6hc`, `duet3_mb6xd` | 4×4 | tile |
| Duet 3 | `duet3_exp3hc` | 3×3 | tile |
| Duet 3 | `duet3_exp1hcl` | 2×3 | tile |
| Duet 3 | `duet3_exp1xd`, `duet3_tool_distribution` | 2×2 | tile |
| Duet 3 | `duet3_szp` | 2×1 | tile |
| Duet 2 | `duet3d_100x123` (alias: Duet 2 WiFi/Ethernet, Maestro, DueX5/DueX2) | 3×4 | tile |
| Duet 2 | `duet2_expansion_bob` | 3×1 | tile |
| Duet 2 | `duet_ir_probe` | 1×1 | tile |
| PanelDue and DuetScreen | `paneldue_43`, `paneldue_5` (PanelDue with separate controller) | 4×2 | stand |
| PanelDue and DuetScreen | `paneldue_7` (west and east stands, side by side) | 3×2 each | stand pair |
| PanelDue and DuetScreen | `paneldue_5i` | 4×2 | stand |
| PanelDue and DuetScreen | `paneldue_7i` (west and east stands, side by side) | 3×2 each | stand pair |
| PanelDue and DuetScreen | `duetscreen_7` | 4×2 | stand |
| Raspberry Pi displays | `rpi_touch_display_2_5` | 3×2 | stand |
| Raspberry Pi displays | `hosyond_dsi_5` | 3×2 | stand |
| Raspberry Pi displays | `hosyond_dsi_7` | 5×2 | stand |
| Air quality sensors | `adafruit_5190_scd41` | 2×1 | tile |
| Air quality sensors | `sensirion_sen55` | 2×2 | tile |
| Air quality sensors | `dfrobot_sen0466` | 2×2 | tile |
| Other microcontrollers | `nucleo_h723zg` | 2×4 | tile, cover |
| UI and displays | `adafruit_938_oled` | 1×2 | tile, cover |
| Prototyping | `sparkfun_prt12615_breadboard` | 4×2 | tile |
| Prototyping | `elegoo_30row_breadboard` | 3×2 | tile ([research](research/elegoo-400-breadboard.md)) |
| Prototyping | `adafruit_64_breadboard` | 3×2 | tile |
| Test equipment | `usb_logic_analyzer_8ch` | 2×1 | tile |
| Connectivity | `rshtech_rsh_a37s` | 4×2 | tile, clamp |
| Connectivity | `adafruit_5625_qt_hub` | 1×1 | tile |
| Cable streets | `cable_street_1x1` through `cable_street_4x1` | 1×1 through 4×1 | tile |
| Cable streets | `cable_street_cross` | 1×1 | tile (four-way junction) |
| Cable streets | `cable_clip` | — | d4, d6, d8, d10, d12 (clips for the street slot) |

## Testing decisions

- Drive the public single-module export entry and check exact filenames,
  expected part IDs, nonempty and re-importable outputs, millimetre-scale
  extents, and one solid per STP. Check STL mesh closure and bounds against
  the paired solid within the documented tessellation tolerance.
- Compare each migrated configuration to the approved source baseline.
  Check mount positions, clearances, mating paths, and cover alignment. Run
  the optional full assembly and compare the component placements and
  interference checks to the baseline.
- Verify an unrelated active document is unchanged and check that a failed
  export cannot be mistaken for a successful pair.
- For the Elegoo tile, record measured clearances and a physical trial fit
  separately. Log checks that were not run and why.

## Out of scope

Bench electronics, firmware, wiring, redistribution of vendor CAD, and a
redesign of existing mating geometry.

## Further notes

See the [release plan](../Plans/standalone-release.md) for sequencing and
release gates.
