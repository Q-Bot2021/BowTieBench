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
