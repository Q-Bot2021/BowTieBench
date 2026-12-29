# Standalone release

The [module specification](../docs/requirements.md) defines the build and
export contract. The [mechanical catalog](../mechanical/README.md) tracks
module availability.

1. [#1: Specification](../docs/tickets/ticket01.md) records the interface
   and public release boundary.
2. [#2: Existing tray modules](../docs/tickets/ticket02.md) establishes
   the standalone build and export flow and verifies baseline CAD parity.
3. [#3: Elegoo tile](../docs/tickets/ticket03.md) uses that flow. Board
   identification and measurements can start before #2 is complete.

## Release gate

Confirm redistribution rights for the intended source and CAD files. Verify
each export pair and the assembled mating interfaces, then record any
physical fit checks separately. Publish versioned artifacts only when the
checked files can be traced to the tagged source. Do not list a missing
check as a pass.
