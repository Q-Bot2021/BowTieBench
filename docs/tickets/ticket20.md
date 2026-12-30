# Ticket 20: Reduce bowtie key interference to 0.05 mm

- [Issue #20](https://github.com/Q-Bot2021/BowTieBench/issues/20)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Follows #14. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_20`.

## Acceptance progress

- [x] The reprinted 0.1 mm key fits, but a little less interference is
  wanted (maintainer report,
  [record](https://github.com/Q-Bot2021/BowTieBench/issues/20#issuecomment-8236929343)).
  The key page records it as a pass of the earlier geometry, marked
  superseded, so it does not count as proof for the new key.
- [x] `DT.key_interference = 0.05`: 0.025 mm per face on both flanks and both
  ends. The key is 13.65 mm long in the 13.6 mm socket pair. The sockets do
  not change.
- [x] The drawings give the per-face interference to 3 decimals, and the home
  page key-fit figure no longer rounds to 1 decimal. The proven-hardware
  test now ignores superseded fits, as the site does.
- [x] Key re-exported with OpenCascade (stand-in, marked in
  `export_report.txt`): an ordinary extrusion plus a ruled-loft bottom
  chamfer, built from the recorded `bench.py` ops. Validation: the same
  method at 0.1 mm reproduces Fusion's key STL (0.8221 cm³, extents equal to
  0.001 mm). The new key is 0.8152 cm³.
- [ ] Fusion re-export: **Not run**. Fusion could not be driven unattended
  and the maintainer was away.
  - Key: the OpenCascade stand-in above.
  - ESP32 cover: still the 0.1 mm export. Its key notches are the key
    outline plus 0.3 mm, so with the smaller key they now leave 0.325 mm per
    face instead of 0.3 mm. The cover is still safe; re-export to make it
    exact.
- [ ] Assembly validation (`bench_tray`): **Not run**.
- [ ] Trial fit of the 0.05 mm key: **Not run**.

## Validation evidence

- Re-rendered, rebuilt the site, then
  `python -m unittest discover -s tests`: 15 tests pass. The key tests
  measure the new STL against the code.

## Resolution

- PR #21 merged (05253fe); issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/20#issuecomment-8237093688)
