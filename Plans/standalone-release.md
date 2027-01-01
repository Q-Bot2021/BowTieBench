# Standalone release

The [module specification](../docs/requirements.md) defines the build and
export contract. The [mechanical catalog](../mechanical/README.md) lists
the published modules.

1. [#1: Specification](../docs/tickets/ticket01.md) records the interface
   and public release boundary.
2. [#2: Existing tray modules](../docs/tickets/ticket02.md) provides six
   board modules and the key, with exports and assembly validation. The
   key now has a 0.075 mm interference fit (0.5 mm printed too tight, #14; 0.1 mm fitted but a little less was wanted, #20; 0.05 mm did not fit as wanted, #38).
3. [#3: Elegoo tile](../docs/tickets/ticket03.md) adds a 3×2 tile for the
   ELEGOO 30-row A–J breadboard.
4. [#6: Documentation site and key fit](../docs/tickets/ticket06.md) applies
   the key interference to every face, adds the 30% bottom chamfer and the
   0.01 mm deboss, and replaces the wiki with the
   [documentation site](https://q-bot2021.github.io/BowTieBench/site/).

## Release gate

- CAD: each export pair has one solid, and the assembly validates. This is
  done; see the breadcrumbs.
- Physical: every board module has a recorded passing trial fit
  ([#9](https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244)). The enlarged key's press fit is **Not run**; record it on
  the ticket when printed.
- Do not list a missing check as a pass.
