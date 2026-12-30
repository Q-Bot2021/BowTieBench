# BowTieBench

BowTieBench is a modular, 3D-printed bench for electronics. Development
boards and breadboards sit on 45 mm grid tiles that are joined with
bowtie keys, so you can rearrange the bench, swap a board, or reprint one
part.

![The reference tray with its boards, rendered from the exported STL files](docs/site/img/bench_tray_iso.webp)

- **[Documentation site](https://q-bot2021.github.io/BowTieBench/site/)**: the module catalogue, one page per
  module with renders and hardware, and the dimensioned specification.
- [Mechanical catalog](mechanical/README.md): one Fusion 360 script per
  board, with ready-to-print STL and CAD STP files.
- [Module interface specification](docs/requirements.md)
- [Plans and tickets](Plans/README.md)

The site in `docs/site/` is generated from the CAD scripts and their exports.
`python -m unittest discover -s tests` checks that it still matches them;
CI runs the same tests on every push.
