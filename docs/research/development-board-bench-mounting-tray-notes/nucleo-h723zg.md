# NUCLEO-H723ZG (Nucleo-144, MB1364 rev E01): mechanical envelope for a 3D-printed tray and cover

**Coordinate system for every number below, unless stated otherwise:**
- Units: millimetres.
- Origin (0, 0, 0): the lower-left corner of the PCB outline's bounding rectangle, seen from the **top (component) side**. The real corner is rounded (R2.0), so the origin is the virtual sharp corner.
- "Bottom edge" is Y = 0. This is the edge with the RJ45 (CN14), user USB (CN13), B1 and B2. "Top edge" is Y = 133.34, the ST-LINK USB (CN1) end.
- +X points right. +Y points toward the ST-LINK end.
- Z = 0 is the PCB top copper surface. The PCB bottom surface is Z = −1.600.
- This is the native origin of ST's Altium design. The pick-and-place file, ODB++ profile, Excellon drill files and ST's STEP model all use it, so the values agree across sources. For example, R32 is at (24.150, 94.450) in both the pick-and-place file and ODB++.

**How values were extracted:**
- The ODB++ board profile (`odb/steps/pcb/profile`, in inches) was converted to mm.
- The Excellon NPTH and PTH drill files (format 4:3, metric) were parsed with Python.
- The Altium pick-and-place file gave component centres.
- ODB++ `comp_height` attributes gave component heights.
- ST's STEP model `MB1364-H723ZG-E01.step` was parsed with a custom script. It resolved per-component world bounding boxes from B-rep vertex points, following the assembly transforms. Circular or B-spline bulges between vertices are not captured, so an envelope may be under-estimated by a few tenths of a mm on round features.

Local sources (all inside `electronics/development-bench/vendor-docs/nucleo-h723zg/`):
- [ODB++ archive](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz)
- [NPTH drill file](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-RoundHoles-NonPlated.TXT)
- [PTH drill file](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-RoundHoles-Plated.TXT)
- [Drill report](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E.DRR)
- [Pick-and-place](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Assembly/MB1364-E01_PickandPlace.txt)
- [STEP model](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step)
- [Board dimensions PDF](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364E_Dimensions.PDF)
- [UM2407 Rev 6](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf) (online: [st.com UM2407](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf))

## 1. Board outline, PCB thickness, corner radii, ST-LINK section

### Takeaway
The board is 70.00 × 133.34 mm, 1.60 mm thick, with R2.0 corners. A 14.0 mm wide × 8.2 mm deep notch in the bottom edge (X 37.369–51.369) holds the RJ45. MB1364 has **no snap-off ST-LINK section**: the outline is one closed contour. The ST-LINK circuitry occupies roughly Y > 107 mm of a single rigid board.

### Cited Findings
- Overall size is 70.00 × 133.34 mm. — [MB1364E_Dimensions.PDF, "M2-Board Dimensions"](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364E_Dimensions.PDF); also [UM2407 Fig. 6](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf), which gives 70,00 mm and 133,34 mm.
- ODB++ profile, inches converted to mm:
  - The outline spans X 0 → 2.7559046 in (70.000 mm) and Y 0 → 5.2496063 in (133.340 mm).
  - All four outer corners are arcs of radius 0.0787402 in = **2.000 mm**.
  - — [ODB++ `steps/pcb/profile`](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz)
- **Bottom-edge notch for the RJ45**, from the same ODB++ profile:
  - The straight notch walls are at X = 37.369 and X = 51.369, so the notch is 14.000 mm wide.
  - The notch's inner edge is at Y = 8.200, so it is 8.200 mm deep.
  - Each inner corner has a semicircular relief of R0.900 centred at (37.369, 7.300) and (51.369, 7.300). The reliefs reach out to X = 36.469 and X = 52.269.
- PCB thickness is **1.600 mm**: the STEP "Board" body runs from Z = −1.6001873 to 0. — [STEP model](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step)
- UM2407's block diagram labels an "ST-LINK part" and an "MCU part". However, the ODB++ profile is one closed contour with no internal slots, and the drill files have no perforation (mouse-bite) hole rows. The only non-plated slots are two 0.85 mm slots at X 18.448 / 23.198, Y 0.026–1.601: the CN13 USB shell pegs. — [UM2407 Fig. 3](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf); [ODB++ profile](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz); [MB1364E-SlotHoles-NonPlated.TXT](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-SlotHoles-NonPlated.TXT)
- ST-LINK region components, from STEP bounding boxes:
  - U7 STLINK-V3E MCU (UFBGA201): X 23.99–34.14, Y 114.83–124.98.
  - X1 crystal: Y 109.6–112.2.
  - U11: Y 107.8–110.9.
  - CN1, LD4, LD6: Y > 125.
  - — [STEP model](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step); [pick-and-place](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Assembly/MB1364-E01_PickandPlace.txt)
- Revision E01 changed only the ETH PHY supply domain and the morpho silkscreen relative to C01. No mechanical change is listed. — [UM2407 Table 24](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)

### Inferences
- Model the tray pocket as a 70.0 × 133.34 rectangle with R2.0 corners plus clearance. About 0.3–0.5 mm per side suits FDM; this margin is my estimate. Do not model the RJ45 notch as pocket material. The RJ45 hangs into and beyond the notch (section 4), so the pocket needs a larger relief there anyway.
- The ST-LINK end cannot be broken off, so the tray should support one rigid 133.34 mm board. "ST-LINK section" holes do not apply to MB1364. That applies to older MB1137 Nucleo-144 boards and is not verified here.

### Gaps
- No ST-published tolerance on the outline or thickness was found. The local files are nominal CAD values. Standard PCB fab tolerance, typically ±0.1–0.2 mm outline and ±10 % thickness, is general industry practice, not an ST statement.

## 2. Mounting holes: count, diameter, positions

### Takeaway
There are **five** non-plated Ø3.20 mm mounting holes, all in the main/MCU area. None is inside the ST-LINK circuitry area. The topmost two sit at the ST-LINK/MCU boundary (Y ≈ 104–105). Parts sit as close as 2.0–2.4 mm to the hole centres, so top-side screw heads or washers must be **≤ Ø4.0 mm** to avoid touching connectors and capacitors at holes H3 and H4.

### Cited Findings
- The drill report lists tool T14, Ø3.2 mm (126 mil), round, NPTH, count 5. — [MB1364E.DRR](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E.DRR)
- Hole centres, from Excellon `METRIC,LZ`, `FILE_FORMAT=4:3` (e.g. X0057856 = 57.856 mm): — [MB1364E-RoundHoles-NonPlated.TXT](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-RoundHoles-NonPlated.TXT)

| ID | X | Y | Location note |
|---|---|---|---|
| H1 | 12.136 | 29.209 | Lower-left, centred between the CN9 Zio rows (X 10.866/13.406), 3.81 below CN9's first pin row |
| H2 | 57.856 | 29.209 | Lower-right, centred between the CN10 Zio rows (X 56.586/59.126) |
| H3 | 43.886 | 53.339 | Interior, below and right of the MCU U14 |
| H4 | 59.126 | 104.139 | Upper-right, in line with the CN7 outer Zio row X; ST-LINK/MCU boundary |
| H5 | 10.866 | 105.409 | Upper-left, in line with the CN8 inner Zio row X; ST-LINK/MCU boundary |

- UM2407 Fig. 6 dimensions agree with the drill file:
  - 45.72 = H2 − H1 in X.
  - 48.26 = H4 − H5 in X.
  - 15.24 = H4 − H3 in X.
  - 50.80 = H4 − H3 in Y.
  - 3.81 = H5 above the CN11 top pin (Y 101.599).
  - 2.56 = H4 above the CN12 top pin (Y 101.574).
  - 16.51 = H1 above the CN16 pin row (Y 12.699).
  - — [UM2407 Fig. 6](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)
- Other NPTH holes, which are **not** for mounting:
  - Ø0.97 at (6.421, 115.569) and (6.421, 121.919).
  - Ø1.19 at (6.421, 113.299) and (6.421, 124.189). These four are CN5 MIPI-10 connector pegs.
  - Ø1.50 (±0.03) at (27.116, 71.304) and (43.116, 71.304). These two are inside the U14 LQFP144 footprint area; their purpose is not stated (likely tooling or fixture holes).
  - — [NPTH drill file](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-RoundHoles-NonPlated.TXT); [UM2407 Fig. 6](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)
- Nearest component bodies to each hole centre, as XY distance from the STEP bounding boxes, are listed below. The STEP bounding box of a Zio connector includes both its top-side socket body and its bottom-side pins. — [STEP model](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step)

| Hole | Nearest parts (distance to hole centre) |
|---|---|
| H1 | CN9 socket body 2.29 |
| H2 | CN10 socket body 2.29 |
| H3 | Top side: C65 2.06, C68 2.12, C64 2.14, C67 2.46, C66 2.88 (0402/0603 caps, ≤1.40 tall). Bottom side: SB64 2.17 (0.56 tall) |
| H4 | CN7 socket body 2.03; U11 3.69 |
| H5 | JP3 jumper body 2.41; R29 3.37; C41 3.77 |

### Inferences
- **Maximum top-side head or washer diameter**, as 2 × the nearest-body distance minus about 0.2 mm margin. The margin is my estimate.

| Hole | Max top-side Ø | Notes |
|---|---|---|
| H1 | ≈ 4.4 | |
| H2 | ≈ 4.4 | |
| H3 | ≈ 3.9 | The caps are only 1.4 tall, so a head that clears 1.4 mm in height, or no head, also works |
| H4 | ≈ 3.8 | |
| H5 | ≈ 4.6 | |

- A standard M3 socket-cap head (Ø5.5) or M3 button head (Ø5.7) would therefore hit the Zio sockets at H1, H2 and H4, and the caps at H3. Options:
  - **M2.5 screws** (DIN 912 head Ø4.5) work at H1, H2 and H5, but are marginal at H3 and H4.
  - **M2 screws** (head Ø3.8) clear all five holes. They run loose in the Ø3.2 hole, so a printed boss with a Ø3.0 locating shoulder can centre the board.
  - Use **4 screws (H1, H2, H4, H5) plus a locating pin at H3**. Alternatively, skip top-side screws and clamp the PCB edge with the cover.
- For brass heat-set inserts in the tray bosses, use the insert size that matches the chosen screw (M2 or M2.5). Insert hole sizes come from the insert vendor's data, not this board.
- **Maximum bottom-side boss diameter** at the PCB contact face:
  - H3 is limited by bottom-side SB64 at 2.17 mm, so the boss must be **≤ Ø4.0**. This value is cited.
  - H1, H2, H4 and H5 are limited only by Zio or JP pin tails and their solder pads. The nearest pin centre is about 3.56–4.0 mm away, minus about 0.85 mm pad radius, which gives about **Ø5.0–5.5 maximum**. This is an estimate: pad diameter was not measured.
  - A Ø4.0 boss tip at all five holes is a safe single value.

### Gaps
- ST publishes no recommended screw size, standoff, torque or keep-out ring for the mounting holes in UM2407 or the data brief. The Ø3.2 hole size suggests M3, but that is my inference, not an ST statement.
- Bottom-side pad diameters around the pin tails were not extracted from the Gerbers.

## 3. Component heights (top and bottom) and required standoff height

### Takeaway
- **Top side:** the tallest items are about **8.5 mm** above the PCB top: Zio sockets 8.51, the corner GND-pin tails 8.56 (per the STEP model), and morpho, jumper and DFU headers 8.38. Next are the pushbuttons at 7.55 and the RJ45 at 6.85.
- **Bottom side:** the Zio connectors are female on top and **male on the bottom**. Their tails reach **Z = −10.01**, which is **8.41 mm below the PCB bottom face**. The four corner GND headers reach 8.38 mm below the bottom face.
- So, with a flat tray floor under the board, the PCB bottom must sit **≥ ~9.5–10 mm above the floor**. Alternatively, use short (~3–4 mm) standoffs with through-slots or pockets in the floor under the Zio rows and the corner GND headers.

### Cited Findings
- UM2407: "CN7, CN8, CN9, and CN10 are female connectors on the top side and male connectors on the bottom side." — [UM2407 §9.1](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)

**Top side**, Z above the PCB top (Z = 0). Sources: STEP world Z-max, ODB++ `.comp_height`, and pick-and-place descriptions. — [STEP](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step); [ODB++](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz); [pick-and-place](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Assembly/MB1364-E01_PickandPlace.txt)

| Item | Height | Source / notes |
|---|---|---|
| CN3, CN4, CN15, CN16 (2-pin GND headers, Samtec TSW-102-09-G-S, **mounted on the bottom**) | Tails to **+8.56** | STEP. Pick-and-place description: "Height 5.84mm/10.16mm", i.e. 10.16 mm tail through the board. See the Gaps note on verifying this. |
| CN7, CN8, CN9, CN10 Zio sockets (Samtec SSW-1xx-23-G-D) | **8.51** | STEP and ODB++. Pick-and-place: "Height 8.51mm/10mm". |
| CN11, CN12 ST morpho (Samtec TSW-135-07-X-D, 2×35) | **8.38** | ODB++ comp_height. Pick-and-place: "Height 5.84mm/2.54mm". **Not present in the STEP model**: add these bodies manually. |
| CN2 DFU 4×1 header (TSW-104-07-G-S) | 8.38 | ODB++. Not present in the STEP model. |
| JP1–JP6 jumper headers with shunts | 8.38 | ODB++ / STEP |
| B1, B2 pushbuttons (Wealthmetal TD-0341) | **7.55** | STEP / ODB++ |
| CN14 RJ45 (DGKYD KRJ-CB4.2GYZNL, low profile) | **6.85** | STEP / ODB++ |
| CN5 MIPI-10 (STDC14, FTSH-105) | 6.60 | |
| U17 (KMS-1102NL Ethernet magnetics) | 6.30 | |
| CN13 user USB (Molex 47590-0001) | 3.00 | |
| CN1 ST-LINK USB (Molex 105017-0001) | 2.90 | |
| LD4 | 2.10 | |
| U12 SOT-223 LDO | 1.80 | |
| U14 MCU (LQFP144) | 1.60 | |
| All other parts | ≤ 1.45 | |

**Bottom side**, world Z, where the PCB bottom face is Z = −1.600. — [STEP](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step); [ODB++ comp_+_bot](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz)

| Item | Lowest Z | Below PCB bottom | XY extent |
|---|---|---|---|
| Zio male tails, CN8/CN9 | −10.008 | **8.41** | Bounding boxes X 9.66–14.61; CN9 Y 31.49–70.10, CN8 Y 72.13–92.96. Pin rows X 10.866 / 13.406, Y 33.019–68.579 (CN9) and 73.659–91.439 (CN8). |
| Zio male tails, CN10/CN7 | −10.008 | **8.41** | Bounding boxes X 55.38–60.33; CN10 Y 31.49–75.18, CN7 Y 76.20–102.11. Pin rows X 56.586 / 59.126, Y 33.019–73.659 (CN10) and 77.723–100.583 (CN7). |
| CN3, CN4 bottom GND headers | −9.982 | **8.38** | Pins at (3.246 / 66.746, 127.000 and 129.540). Bounding boxes X 1.95–4.55 and 65.45–68.05, Y 125.69–130.94. |
| CN16, CN15 bottom GND headers | −9.982 | **8.38** | Pins at (3.246 / 5.786, 12.699) and (64.206 / 66.746, 12.674). Bounding boxes X 1.85–7.10 and 62.81–68.06, Y 11.37–14.00. |
| CN14 RJ45 body (hangs through the board notch) | −4.200 | 2.60 | X 35.98–52.76, Y −4.10 to 11.90 |
| D1–D3 (BAT60J, bottom) | −2.770 | 1.17 | X 52.11–54.71, Y 113.51–120.16 |
| Q1–Q3, U24 (bottom) | −2.700 | 1.10 | Q: Y 104.90–107.40; U24 at X 7.84–10.14, Y 114.30–116.41 |
| JP1–JP6 pin tails (TSW-…-07) | −2.540 | 0.94 | |
| Bottom solder bridges / 0402 resistors | ≤ −2.16 | ≤ 0.56 | Scattered across the board |
| CN13, CN1 USB shell legs | −0.636 / −0.675 | 0 (above the bottom face; legs inside the board thickness) | |

- The bottom-layout photo shows the Zio male pins and the 2-pin GND headers CN3, CN4, CN15 and CN16 at the four corners on the bottom side. — [UM2407 Fig. 5](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)
- The morpho headers are "two male pin header footprints (CN11 and CN12, both soldered by default)". — [UM2407 §9.2](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)

### Inferences
- **Morpho tail protrusion is about 0.94 mm below the PCB bottom**, plus the solder fillet. This is inferred: CN11/CN12 use the same Samtec TSW "-07" lead style as JP1–JP6. In the STEP model the JP tails end at Z = −2.54, i.e. 2.54 mm below the top surface. The pick-and-place description "5.84mm/2.54mm" is consistent with that. The morpho bodies themselves are absent from the STEP model.
- **Standoff strategy A (flat floor):** PCB bottom to floor ≥ 8.41 + ~1.0 clearance ≈ **9.5–10 mm**. The clearance is my estimate. This clears everything, including the RJ45 at 2.6 mm below.
- **Standoff strategy B (lower profile):** use about 3–4 mm bosses and cut through-slots or pockets in the tray floor:
  - Under each Zio column: X 9.2–15.1 over Y 31.0–93.5, and X 54.9–60.8 over Y 31.0–102.6. These are the STEP bounding boxes + 0.5 mm.
  - Under the four corner GND headers.
  - Under the RJ45: X ≈ 35.5–53.3, extending past the bottom edge.

  Leaving the bottom male Zio pins reachable through floor slots also lets the user clip probes or jumper wires onto them, which is a side benefit.
- **Cover inner ceiling** must clear ≥ 8.56 mm above the PCB top, so ≥ 9.5 mm is a sensible minimum (my estimate). Over the Zio and morpho headers the cover must be **open**, not just clear, because the user plugs jumper wires there. Typical 2.54 mm Dupont housings are about 14 mm tall. That is a general-knowledge estimate, not from ST sources.

### Gaps
- The STEP model shows the bottom-mounted TSW-102-09 GND headers' tails protruding **8.56 mm above the top surface** at the four corners. UM2407's top-layout photo (Fig. 4) does not visibly show pins there. **Verify on the physical board before relying on that clearance.**
- Exact solder-fillet heights are not modelled. Allow about 0.5 mm extra beneath through-hole parts (estimate).
- The Zio SSW tail length was read only from the STEP model and the "8.51mm/10mm" pick-and-place description. The Samtec SSW "-23" lead-style datasheet was not consulted.

## 4. Connector, button and LED positions (for cover cut-outs)

### Takeaway
- **Bottom edge (Y = 0):** user USB micro-AB CN13 and Ethernet RJ45 CN14, both overhanging the edge, plus buttons B1 (USER, blue) and B2 (RESET, black).
- **Top edge (Y = 133.34):** ST-LINK USB **micro-B** CN1, also overhanging. MB1364 uses micro-USB, **not USB-C**, for both CN1 and CN13.
- **Long edges:** the Zio and morpho headers run along the left and right long edges. The left side is CN11 + CN9/CN8 and the right side is CN12 + CN10/CN7.

### Cited Findings
Positions come from the pick-and-place file (centre), the ODB++ components file, and STEP world bounding boxes. — [pick-and-place](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Assembly/MB1364-E01_PickandPlace.txt); [STEP](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step); [ODB++](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz); naming and function from [UM2407 Fig. 4, §6, §8](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)

**Edge connectors**

| Ref | Part | Centre (X, Y) | Body X | Body Y | Body Z | Faces | Overhang |
|---|---|---|---|---|---|---|---|
| CN1 ST-LINK USB | USB Micro-B, Molex 105017-0001, right-angle SMT | (48.966, 130.508), rot 180 | 44.87–53.07 | 128.65–134.46 | −0.68 to +2.90 | +Y (top edge) | **1.12** beyond top edge |
| CN13 user USB OTG | USB Micro-AB, Molex 47590-0001, right-angle SMT + DIP | (20.823, 2.639), rot 0 | 16.50–25.15 | −1.35 to 4.61 | −0.64 to +3.00 | −Y (bottom edge) | **1.35** beyond bottom edge |
| CN14 Ethernet | RJ45 with LEDs, metal-shielded "low profile", DGKYD KRJ-CB4.2GYZNL | (44.369, 7.950) per pick-and-place | 35.98–52.76 | **−4.10** to 11.90 | −4.20 to +6.85 | −Y (bottom edge) | **4.10** beyond bottom edge; drops 2.6 mm below the PCB bottom through the notch |

**Buttons**

| Ref | Function | Centre (X, Y) | Body X | Body Y | Top of actuator |
|---|---|---|---|---|---|
| B1 | USER, blue (PC13) | (7.767, 6.273) | 2.62–12.92 incl. SMD legs | 3.27–9.27 | Z +7.55 |
| B2 | RESET, black (NRST) | (62.403, 6.273) | 57.25–67.55 | 3.27–9.27 | Z +7.55 |

**LEDs** (0603 unless noted, all top side, ≤ 0.8 mm tall except LD4 at 2.1)

| Ref | Function | Colour | Centre (X, Y) |
|---|---|---|---|
| LD1 | User | Green | (40.141, 106.497) |
| LD2 | User | Yellow | (36.616, 106.497) |
| LD3 | User | Red | (33.208, 106.497) |
| LD4 | COM, bicolour | Red/green | (57.316, 129.529) |
| LD5 | Power | Green | (66.746, 121.119) |
| LD6 | ST-LINK over-current | Red | (62.091, 130.679) |
| LD7 | USB over-current | Red | (27.866, 2.729) |
| LD8 | USB VBUS | Green | (32.241, 2.729) |

**Header rows**, as pin-centre coordinates from the PTH drill file. Zio holes are Ø1.10; morpho, JP and CN2 holes are Ø1.00. — [PTH drill file](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Gerber/MB1364E-RoundHoles-Plated.TXT)

| Ref | Pin-row X | Pin Y range | Pins | Insulator / body |
|---|---|---|---|---|
| CN11 morpho, left | 3.246 / 5.786 | 15.239–101.599 | 2×35, 2.54 pitch | Insulator ≈ X 1.98–7.06, Y 13.97–102.87 (computed from pitch; see Inferences) |
| CN12 morpho, right | 64.206 / 66.746 | 15.214–101.574 | 2×35 | |
| CN9 Zio (2×15), left | 10.866 / 13.406 | 33.019–68.579 | | Body X 9.66–14.61, Y 31.49–70.10 |
| CN8 Zio (2×8), left | 10.866 / 13.406 | 73.659–91.439 | | Body Y 72.13–92.96 |
| CN10 Zio (2×17), right | 56.586 / 59.126 | 33.019–73.659 | | Body X 55.38–60.33, Y 31.49–75.18 |
| CN7 Zio (2×10), right | 56.586 / 59.126 | 77.723–100.583 | | Body Y 76.20–102.11 |
| CN2 DFU 4×1 | 17.216–24.836 | 130.809 | | |
| JP2 power select 4×2 | 59.126 / 61.666 | 114.299–121.919 | | Body X 57.85–62.94, Y 113.03–123.19 |

**Other features**

| Ref | Function | Location (X, Y) | Height / notes |
|---|---|---|---|
| CN5 | MIPI-10 debug | Centre (6.421, 118.744); body X 3.50–9.34, Y 112.44–125.04 | 6.60 |
| JP1 | ST-LINK reset | (31.186, 130.809) | |
| JP3 | MCU reset | (10.866, 100.329) | |
| JP4 | IDD | (33.726, 93.979) | |
| JP5 | VDD_MCU select | (34.996, 97.154) | |
| JP6 | | (45.156, 92.074) | |

- The Ethernet magnetics U17 are at X 35.00–47.70, Y 18.16–27.56, 6.3 tall. The MCU U14 occupies X 24.12–46.12, Y 60.30–82.30. — [STEP](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Mechanical/MB1364-H723ZG-E01.step)

### Inferences
- **Morpho insulator footprint:** about 5.08 × 88.9 mm. This is computed from 35 × 2.54 pitch and 2 rows, centred on (4.516, 58.419) for CN11 and (65.476, 58.394) for CN12. Verify on the physical board.
- **Cover cut-outs:**
  - Tray end walls need openings for:
    - CN13: plug overmold about 11 × 8 mm, centred X ≈ 20.8, Z ≈ +1.2.
    - CN14: about 17 × 14 mm, X 35.5–53.3, Z −4.5 to +7.5.
    - CN1: about 11 × 8 mm, centred X ≈ 49.0.

    The plug-overmold sizes are typical micro-USB and RJ45 values, which are estimates, not ST data.
  - The pocket wall must stop short of, or be relieved at, Y < 0 by ≥ 4.5 mm for the RJ45 and ≥ 1.5 mm for CN13, and at Y > 133.34 by ≥ 1.5 mm for CN1.
  - Buttons: Ø6–7 holes over B1/B2 centres, or printed flexure plungers reaching Z +7.55.
  - Light-pipe or window holes over LD1–LD3 (one 10 × 4 slot at X 31.5–42, Y 105–108) and over LD4/LD5/LD6 (ST-LINK status, power).
  - Open rectangular windows over all four Zio blocks and both morpho strips.
  - A window over JP1–JP6, CN2 and CN5 if those need to stay reachable.

### Gaps
- The exact plunger diameter of the TD-0341 switch and the RJ45 latch and plug clearances were not looked up in the component datasheets.
- The CN2 and morpho body outlines are not in the STEP model. Their values above are computed from pitch.

## 5. Manufacturer-recommended keep-outs

### Takeaway
ST's MB1364 documentation (UM2407 Rev 6, data brief, manufacturing package read-me) gives **no** mechanical keep-out, mounting-screw, standoff or enclosure guidance. All keep-outs must be derived from the CAD data above.

### Cited Findings
- UM2407 §7.2 provides only the mechanical drawing (Figures 6 and 7: outline, hole and header dimensions). The text has no keep-out, standoff or screw specification. A keyword search for "keep", "standoff", "mounting" and "screw" returned no such guidance. — [UM2407](https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1364-stmicroelectronics.pdf)
- The manufacturing-package Read-me contains only licence and history text: "2.0 - 14-Feb-2020: RevE added". — [Read-me.txt](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/Read-me.txt)
- The ODB++ `misc/attrlist` keep-in/keep-out attributes (`.drc_route_keepout_lyr`, etc.) are empty. — [ODB++](../../../electronics/development-bench/vendor-docs/nucleo-h723zg/manufacturing-MB1364E/ODB++/MB1364E.tgz)

### Inferences
Derived keep-outs for the tray and cover design:
1. **Top-side contact rings:** ≤ Ø3.8–4.4 depending on the hole (section 2).
2. **Bottom-side boss:** ≤ Ø4.0 at H3, and ≤ about Ø5.0 elsewhere.
3. **Zio and corner-GND-header bottom zones:** 8.41 mm deep.
4. **RJ45 below-board and beyond-edge zone.**
5. **USB overhangs:** 1.12 mm at the top edge and 1.35 mm at the bottom edge.
6. **Sharp corners:** no printed material may touch the R2.0 corners. That avoids stress at the corner GND headers, which sit only about 1.8 mm from the board edges.

Because ST published none of these, they should be treated as design-derived.

### Gaps
- No ST statement on permissible PCB support points, flex or clamping force.
- The STEP export contains no part-level keep-out volumes, for example for the RJ45 LED light paths or the USB plug body.
