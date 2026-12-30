# Ticket 02: Existing tray modules

- [Issue #2](https://github.com/Q-Bot2021/BowTieBench/issues/2)
- [Release plan](../../Plans/standalone-release.md)
- Native parent: #1. Technical blockers: none. Blocks #3.
- Branch: `tickets/mechanical/Implementation/ticket_02`.

## Acceptance progress

- [x] Unique printable configurations are enumerated as modules:
  `esp32_devkitc_32e` (tile+cover), `sparkfun_prt12615_breadboard`,
  `adafruit_938_oled` (tile+cover), `nucleo_h723zg` (tile+cover),
  `arduino_uno_r3`, and `dovetail_key`. The three radio placements reuse
  one module. Reference boards, inserts, screws, and the power placeholder
  are not exported.
- [x] Each module runs standalone in a new design (`run()`) without
  building the bench or modifying the active document.
- [x] Paired STL and STP files are stored beside each script. See
  [export_report.txt](../../mechanical/tools/export_all/export_report.txt).
- [x] Importability, one solid per part, and the optional assembly are verified in Fusion.

## Changes from the BAH baseline

- **Key interference fit.** A re-printed bowtie key was too small. Its
  flanks are now 0.25 mm per side wider than the nominal socket, which
  gives 0.5 mm total interference; the earlier geometry had 0.4 mm total
  clearance. The socket and the key length/end clearance are unchanged,
  and the change is set by `Dovetail(key_interference=0.5)`. Physical trial
  fit: **Not run**. Superseded by #6: the
  interference now applies to every face, ends included; see
  [ticket 06](ticket06.md).
- **Uno tail reliefs.** The assembly validation found that the Ø4 column
  under hole (13.97, 2.54) overlaps the DC-jack through-hole tail envelope.
  The tile now relieves each column by 0.3 mm around every tail envelope.
  The BAH baseline never validated the Uno, so this defect was present in
  the source.
- **Library.** The shared code moved into `mechanical/lib/bench.py`.
  Appearances are looked up per document; a cross-document cache caused
  "deleted object" failures during batch export. A failed build always
  closes its design.

## Validation (Fusion, 2026-12-29)

- Offline smoke test (stubbed `adsk`): ALL OK for 7 modules, the assembly
  (23 joints), and `export_all`.
- `export_all`: every module ok, with exactly 1 solid per part. Volumes
  (cm³) are listed below.

  | Part | Volume |
  |---|---|
  | OLED tile | 36.22 |
  | OLED cover | 2.25 |
  | Uno tile | 52.38 |
  | Key | 0.82 |
  | ESP tile | 35.72 |
  | ESP cover | 18.5 |
  | Nucleo tile | 107.85 |
  | Nucleo cover | 40.08 |
  | SparkFun tile | 112.09 |

- Assembly `validate()`: groups_off_home `[]`, 23 key paths, 0 blocked,
  48 key press-fit contacts (expected with interference),
  multi-body printed parts `[]`, label issues `[]`, and 4 mount points per
  cover. Clearances:

  | Check | Clearance |
  |---|---|
  | Zio tails to tile | 1.24 mm (baseline 1.24) |
  | Nucleo bottom headers | 1.62 mm (baseline 1.62) |
  | OLED glass to bezel | 0.41 mm |
  | Uno DC-jack tails to tile | 0.30 mm (was overlapping) |
  | Interferences | 0 |

- Physical fit of the new key: **Not run**.

## Resolution

- PR #5 merged; issue closed.
- [Resolution comment](https://github.com/Q-Bot2021/BowTieBench/issues/2#issuecomment-8204462181)
