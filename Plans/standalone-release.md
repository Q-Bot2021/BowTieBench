# Standalone release

The [module specification](../docs/requirements.md) defines the build and
export contract. The [mechanical catalog](../mechanical/README.md) lists
the published modules.

1. [#1: Specification](../docs/tickets/ticket01.md) records the interface
   and public release boundary.
2. [#2: Existing tray modules](../docs/tickets/ticket02.md) provides six
   board modules and the key, with exports and assembly validation. The
   key now has a 0.5 mm interference fit.
3. [#3: Elegoo tile](../docs/tickets/ticket03.md) adds a 3?2 tile for the
   ELEGOO 30-row A?J breadboard.

## Release gate

- CAD: each export pair has one solid, and the assembly validates. This is
  done; see the breadcrumbs.
- Physical: trial-fit the new key interference and the ELEGOO tile. These
  checks are **Not run**. Record them on the ticket when printed.
- Do not list a missing check as a pass.
