# ESP32-DevKitC-32E (ESP32-DevKitC V4 + ESP32-WROOM-32E): Mechanical Specifications for a 3D-Printed Tray (x3 boards)

**Coordinate frame used throughout (all units mm):** Top view, component side up, antenna pointing +Y. Origin (0,0) = the PCB corner at the **USB end, J2 side** (the J2 header, 3V3...5V, is on the left in top view). X runs across the width (0 → 27.94). Y runs along the length (0 = USB-end PCB edge → 48.26 = antenna-end PCB edge). Z = 0 at the PCB **top** surface, + up.

The X/Y coordinates below come from Espressif's own dimension DXF (`esp32_devkitc_v4_dimensions.dxf`). I parsed its DIMENSION and outline entities directly. In the DXF, the PCB corner sits at drawing coordinate (500.0, 400.0); I subtracted that offset. Values marked **(DXF-derived)** are my extraction from that file, not a printed dimension. Values marked **(ESTIMATE)** have no primary source.

---

## 1. PCB outline, thickness, mounting holes, and retention approach

### Takeaway
The PCB is **27.94 × 48.26 mm** with ~1.0 mm corner radii. The overall length with the module antenna overhang is **54.30 mm**. Espressif's drawing and PCB layout show **no mounting holes**, so retention has to come from the pin headers, the PCB edges, or a lid/clamp. Espressif does not publish the PCB thickness.

### Cited Findings
- Espressif dimension drawing, printed dimensions: PCB width **27.94**, PCB length **48.26**, module antenna overhang beyond the PCB edge **6.04**, module width **18.00**, header row-to-row **25.40**, pitch **2.54**, first pin centre to USB-end edge **1.29**, pin centre to right (J3) edge **1.30** (1.2954 in the DXF), "Unit: mm". — [ESP32-DevKitC V4 Dimensions PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf); [DXF source](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.dxf)
- The PCB layout drawing labels the board **48.2 mm × 27.9 mm**. On all 6 layers (top/bottom copper, silkscreen, assembly) the only through-holes are the 38 header holes, the USB shell tabs, and vias. There are no mounting holes. The bottom layer has no components, only vias and header pads. — [ESP32-DevKitC V4 PCB Layout PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf)
- **(DXF-derived)** Board-outline polylines: straight edges run 1.0 → 26.94 (X) and 1.0 → 47.26 (Y), with corner segments spanning 1.0 mm. That means **~R1.0 mm corners**. The DXF draws them as straight chords, so they could be chamfers. Treat them as R1.0 in CAD. — [DXF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.dxf)
- Distributor listings give the overall size (PCB + antenna) as **54.4 mm × 27.9 mm**. — [Mouser 356-ESP32-DEVKITC32E](https://www.mouser.fr/en/ProductDetail/356-ESP32-DEVKITC32E); [Grid Connect](https://www.gridconnect.com/products/esp32-devkitc-32e-wroom-module-development-kit)
- Adafruit's "ESP32 Development Board – Developer Edition" ships with the ESP32-WROOM-32E since 6 Oct 2023 and links a DevKitC pinout. It lists **55.3 × 28.0 × 12.9 mm** and **9.6 g**. — [Adafruit 3269](https://www.adafruit.com/product/3269)
- The board ships with "male or female pin headers". — [Espressif DevKitC V4 user guide (via search summary)](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
- Community cases for the 38-pin DevKitC V4 use **snap-fit lids with no screws/glue** and **slots for the 25.4 mm pin rows**. — [MakerWorld 3041804](https://makerworld.com/models/3041804); [MakerWorld TurboPark remix](https://makerworld.com/en/@TurboPark/posts). An OpenSCAD case keeps the board in place only with a **press-fit lid**, and comes in a "thin" variant where the header pins stick out of the bottom. — [Printables 73924](https://www.printables.com/model/73924-esp32-devkit-v4-case-openscad)
- Mouser's unit-weight field (272,160 g) is clearly a data error. Do not use it. — [Mouser](https://www.mouser.fr/en/ProductDetail/356-ESP32-DEVKITC32E)

### Inferences
- Use the PCB nominal **27.94 × 48.26**. For a printed pocket, add +0.3–0.4 mm per side: **≈28.6 × 48.9 mm** pocket, plus an antenna-end opening (see §3).
- The 54.30 mm overall from the drawing (48.26 + 6.04) agrees with the distributors' 54.4 mm. Adafruit's 55.3 mm probably also counts the ~0.95 mm USB lip (54.30 + 0.95 = 55.25).
- The header pins sit very close to both long edges: pad edge to PCB edge is ≈0.4 mm (see §2), and the top surface has no free margin along the long sides. **Edge clamps along the long sides can't grip copper-free PCB.** Better retention options:
  1. **Seat on the header plastic and drop the pins into slots.** The bottom is component-free, so the board can sit on its two header plastic bodies on the tray floor while the pin tails drop into two slots.
  2. **A cover/lid that presses down** on the PCB at the USB-end corners (outside the buttons) and on the module's metal shield. The shield is the tallest flat surface, so a soft pad there works well.
  3. **Corner fences / end stops** at the four PCB corners and the USB-end edge to stop XY movement.
- **(ESTIMATE)** PCB thickness: assume **1.6 mm** (FR-4 standard) for CAD, and measure before printing. Adafruit's 12.9 mm overall height backs this up: ≈6 mm pin tail + 2.5 mm header plastic + 1.6 mm PCB + 3.1 mm module ≈ 13.2 mm.
- Weight: ≈**9–10 g** per board (Adafruit, same board family with WROOM-32E). Gravity alone won't hold it; any jumper pull will move it unless it is captured.

### Gaps
- Espressif does not publish the PCB thickness. Measure it with calipers.
- No Espressif STEP model of the whole DevKitC V4 was found. Espressif publishes a STEP for the WROOM-32E module only (linked from the module datasheet §11.1).

---

## 2. Header layout (J2/J3), pin positions, and below-board clearance

### Takeaway
There are **2 × 19 pins** (38 total) at **2.54 mm pitch**, and the rows are **25.40 mm (1.000 in) apart** centre-to-centre. The J2 row centreline is at **X = 1.245** and the J3 row at **X = 26.645**. Pin centres run from **Y = 1.29** (USB end) to **Y = 47.01** (antenna end). Espressif does not publish the header pin length or plastic height.

### Cited Findings
- J2 has pins 1–19 and J3 has pins 1–19 (38 total). Some pins are 3V3/GND/5V. Pins J2 16–18 and J3 16–19 (SPI flash D0–D3, CMD, CLK) should not be used and are "grouped on both sides near the USB connector". — [Espressif DevKitC V4 user guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
- Pitch is **2.54**, row-to-row **25.40**, first pin centre to the USB-end edge **1.29**, J3 pin centre to the right edge **1.30**. — [Dimensions PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf)
- **(DXF-derived)** Exact centres: J2 at X = **1.2446**, J3 at X = **26.6446** (so the left margin is 1.245 and the right margin is 1.295, slightly asymmetric). The bottom pin row is at Y = **1.2903**. The top pin row is at Y = 1.2903 + 18 × 2.54 = **47.0103**, which leaves 1.25 mm to the antenna-end edge. — [DXF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.dxf)
- Silkscreen pin order (top view, from the antenna end down to the USB end). J2 (left, X=1.245): 3V3, EN, VP, VN, 34, 35, 32, 33, 25, 26, 27, 14, 12, GND, 13, D2, D3, CMD, **5V** (at Y=1.29). J3 (right, X=26.645): GND, 23, 22, TX, RX, 21, GND, 19, 18, 5, 17, 16, 4, 0, 2, 15, D1, D0, **CLK** (at Y=1.29). — [PCB Layout PDF, silkscreen pages 5–6](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf)
- A remixed 38-pin case calls out slot spacing of "25.4 mm and 22.86 mm". The 22.86 mm figure is for the narrower 30-pin DevKit V1 clones, not the DevKitC. — [MakerWorld TurboPark](https://makerworld.com/en/@TurboPark/posts)

### Inferences
- Pin positions (X, Y): J2 pin *n* = (1.245, 47.010 − (n−1)·2.54). J3 pin *n* = (26.645, 47.010 − (n−1)·2.54). Pin 1 of each header is at the antenna end.
- **(ESTIMATE; generic 2.54 mm male header, not Espressif-published)** The male pins point down. The plastic spacer under the PCB is **≈2.5 mm** tall and **≈2.5 mm** wide, centred on each row. With 19 positions it is **≈48.3 mm long**, essentially the full PCB length. The pin tail below the plastic is **≈6 mm** (0.64 mm square), and the short end pokes through the top by **≈1–1.5 mm** plus a solder fillet. This matches Adafruit's 12.9 mm overall height. **Measure your boards.** Some vendors ship "long" headers or loose headers.
- Tray geometry (recommended):
  - Two **slots 3.2 mm wide × ~49.5 mm long**, centred at X = 1.245 and X = 26.645 (25.40 apart), Y from about −0.4 to 48.7. Make them **≥ 7 mm deep**, or through-slots, so the pin tails never bottom out.
  - The board then rests on the **header plastic bodies**. The PCB underside sits ≈2.5 mm above the slot rim. Add a central support rib or pad (X ≈ 6–22, any Y) at the same height (+2.5 mm) so the board can't rock. The underside has no components, only vias, so it is safe to support anywhere between the rows.
  - **To keep jumpers attachable:** a Dupont female housing is ~2.5 × 2.5 × ~14 mm (ESTIMATE, generic). To plug jumpers onto the downward pins, use a **raised cradle with open channels** below the rows, ≥15 mm deep and open on the outer sides. Alternatively, mount the board pins-down into **two 1×19 female socket strips** (2.54 mm) pressed into the tray. That also gives easy board removal, but the pins are then no longer reachable for jumpers.
- Keep the long-side walls of the pocket at least ~0.3 mm clear of the PCB edge, because the header pads reach within ~0.4 mm of the edge (ESTIMATE: pad Ø ≈1.7 mm, from the layout image).

### Gaps
- Espressif publishes no header part number, plastic height, or pin length. Measure these on the actual boards (Adafruit's overall 12.9 mm height is the only cross-check found).

---

## 3. WROOM-32E module position, height, antenna overhang, and keep-out

### Takeaway
The module sits centred across the width at **X 5.00–23.00** and extends from **Y 28.80 to Y 54.30**. Its PCB antenna (top **6.19 mm** of the module) hangs **6.04 mm past the DevKitC PCB edge**, so the overhang is unsupported. The module is **3.1 ± 0.15 mm** tall. Espressif says to keep the antenna clear of the base board and recommends **≥15 mm housing clearance in all directions**.

### Cited Findings
- WROOM-32E module size is **18.0 × 25.5 × 3.1 mm**. — [ESP32-WROOM-32E/32UE Datasheet v2.1, Table 1](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf)
- Module drawing: **18 ± 0.15** wide, **25.5 ± 0.15** long, **3.1 ± 0.15** tall. The side view shows **0.8** (module PCB thickness). The antenna region is **6.19** from the module's antenna end. The shield can is **15.8 × 17.6**. — [WROOM-32E datasheet §10.1, Fig. 10](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf)
- The land pattern marks an "Antenna Area" 18 wide × 6.19 deep (7.49 to the first pad row). The pin-layout figure shows a dotted **antenna keepout zone**, and Espressif refers readers to the Hardware Design Guidelines "Positioning a Module on a Base Board". — [WROOM-32E datasheet §3.1 & §11.1](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf)
- Espressif HW design guidelines say "**A clearance of at least 15 mm is recommended in all directions**" (PCB antenna inside the product housing). Place the antenna **outside the base board**, with the feed point near the board edge. If that isn't possible, cut away the base board on both sides of and below the antenna. Don't put the module in the centre of the board with clearance hollowed out on all four sides. — [ESP32 Hardware Design Guidelines – PCB Layout Design](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/pcb-layout-design.html)
- DevKitC drawing: module width 18.00, and the module overhangs the DevKitC PCB by **6.04**. — [Dimensions PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf)
- **(DXF-derived)** Module outline is X 5.00–23.00, Y 28.80–54.30. Module land/courtyard outline is X 4.04–23.96, Y 23.14–47.65. — [DXF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.dxf)

### Inferences
- The antenna trace zone spans module Y 48.11–54.30. The DevKitC PCB ends at 48.26, so effectively the **whole antenna sits off the DevKitC board**.
- The overhanging part is only the **0.8 mm module PCB**: the metal shield ends before the antenna area. It sits at roughly Z = 0 to +0.8 above the DevKitC top surface (ESTIMATE: solder standoff ~0.05–0.1). Underneath it is open air at the PCB's bottom-surface level. **Do not let tray walls or ribs press on or support the antenna tab.** It is thin and not designed to take load.
- Tray/cover keep-out recommendations, applying Espressif's guidance to a plastic bench tray:
  - **No metal (heat-set inserts, screws, magnets, wiring) within 15 mm** of the antenna region (X 5–23, Y 48.1–54.3). That box is X −10 → 38, Y 33 → 69.3 in board coordinates. Inserts for the cover should sit at the USB end or well beside the board.
  - Keep **printed plastic** out of the volume directly above and below the antenna where practical. Open-ended pocket at the antenna end, cover window or cut-back over Y > 47. Thin PLA/PETG has a small detuning effect at 2.4 GHz, but this is ESTIMATE/general RF practice, not Espressif text.
  - With three boards side by side, point all antennas the same way, toward an open tray edge rather than toward each other or toward a metal power module (inference).
- Clamp surface: the **shield can top (15.8 × 17.6 at Z ≈ +3.1)** is the best flat area for a cover to press on. Use a 0.5 mm gap plus a TPU/foam pad, or a light rib.

### Gaps
- The figure dimensions of the keep-out zone itself (beyond "≥15 mm housing clearance") were not extracted from the HW design guidelines figure text.
- Espressif gives no guidance specific to dielectric (plastic) proximity.

---

## 4. Micro-USB, EN/BOOT buttons, and other top-side components (cover cut-outs)

### Takeaway
The micro-USB sits at the **USB end (Y = 0)** and is **centred across the width** (X ≈ 10.24–17.64, centre ≈13.94 vs board centre 13.97). It sticks out up to **≈0.95 mm** past the PCB edge. **EN** is centred at **(6.0, 3.86)** and **BOOT** at **(22.0, 3.86)**, each with a ≈3 × 4 mm body. Espressif publishes no component heights. The WROOM module (3.1 mm) is the tallest specified part.

### Cited Findings
- The micro-USB port (USB-to-UART) gives power and serial. EN = reset; Boot = download. Hold Boot, then press EN, to enter firmware download mode. — [Espressif DevKitC V4 user guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
- The drawing and layout show the USB receptacle (J1) on the short edge opposite the antenna, centred between the EN (left) and Boot (right) buttons. The USB shell outline extends past the PCB edge. — [Dimensions PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf); [PCB Layout PDF p.5](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf)
- **(DXF-derived silkscreen outlines)**:
  - USB body: X **10.24–17.64** (7.40 wide), Y **−0.30 → 5.72**. Front flange/lip: X 10.64–17.24 at Y **−0.80 / −0.95**.
  - EN button body: X **4.5–7.5**, Y **1.86–5.86**.
  - BOOT button body: X **20.5–23.5**, Y **1.86–5.86**.
  - LDO (SOT-223-style outline): X 9.72–16.20, Y 15.83–22.53.
  - USB-UART QFN area: X 11.42–16.58, Y 9.67–14.82.
  - Two small 3-pin parts (Q1/Q2 auto-reset): X 19.79–23.39, Y 9.66–13.46 and Y 17.53–21.33.
  - All silkscreen fits within X 2.54–25.40, Y −0.95–54.30.
  - Source: [DXF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.dxf)
- Adafruit gives overall height **12.9 mm** (pins + PCB + tallest top component). — [Adafruit 3269](https://www.adafruit.com/product/3269)

### Inferences
- **USB cut-out in the end wall/cover:** centre X = 13.97. Opening **≥ 12 × 8 mm** (W × H) to clear typical micro-USB plug overmoulds. Its centre should sit ≈1.5 mm above the PCB top (ESTIMATE: receptacle ~2.5–3.0 mm tall, generic micro-B). The pocket end wall at Y = 0 needs a **≥1.2 mm relief** for the 0.95 mm lip, or simply leave the USB end open.
- **Button access holes in the cover:** Ø **5–6 mm** holes centred at (6.0, 3.9) and (22.0, 3.9). Alternatively, use printed flexure "plungers". Button height is ESTIMATE ~1.5–2.5 mm (generic 3 × 4 mm SMD tact); set plunger travel to suit after measuring. The holes sit 4.75 mm inboard of the header rows. Header stubs on the top side (pins 17–19, Y 1.3–6.4) are close by, so keep the hole edges ≥1 mm from the pin centre lines (X ≤ 2.3 or ≥ 25.6).
- **Cover inner clearance:** the module top is at Z ≈ +3.1 and the USB/LDO are lower. A cover underside at **Z ≈ +4.0 to +4.5** above the PCB top clears everything with margin. If the cover also has to clear jumper wires on top-side header stubs, raise it. Top-side stubs are only ~1–1.5 mm (ESTIMATE).
- **Clamp points for a cover:** the module shield (see §3) and the PCB corners at the USB end (X 0–4, Y 0–1.5 and X 24–27.94, Y 0–1.5). These are small. Corner fences in the tray plus a shield pad in the cover are more reliable.
- A red power LED and other small SMDs are on the top side (page 5 of the layout shows "D" parts near EN). A light-pipe or a small window near X ≈ 8–9, Y ≈ 8–9 is optional (ESTIMATE position from the layout image).

### Gaps
- Espressif doesn't give the micro-USB receptacle part number or height, the EN/BOOT switch height, or the LDO height. Measure them, or use generic values (micro-B ≈2.5–3 mm, 3×4 tact ≈2 mm, SOT-223 ≈1.8 mm).

---

## 5. Variant differences (32E vs 32D / VE / UE)

### Takeaway
Currently orderable V4 variants are **32E, 32UE, VE, VIE**. They share the same DevKitC V4 PCB outline (27.94 × 48.26) and header layout, so the pocket and slots are common. Only the module, and therefore antenna overhang and height, changes. A WROVER-E (VE) module is **31.4 mm** long and **3.3 mm** tall, versus 25.5 × 3.1 mm for the WROOM-32E. That makes the antenna overhang longer, so leave a longer open antenna end if VE boards might be used.

### Cited Findings
- Ordering table: ESP32-DevKitC-32E (WROOM-32E, PCB antenna), -32UE (WROOM-32UE, external connector), -VE (WROVER-E, PCB antenna, 8 MB PSRAM), -VIE. No 32D variant is listed now. — [Espressif DevKitC V4 user guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
- WROOM-32UE is 18.0 × **19.2** × 3.2 mm (no PCB antenna; has a U.FL/IPEX connector). — [WROOM-32E/32UE datasheet Table 2](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf)
- WROVER-E is (18.00 ± 0.15) × (31.40 ± 0.15) × (3.30 ± 0.15) mm. — [WROVER-E datasheet v1.4 copy](https://cdn.eicom.ru/media/PDF/113441.pdf); [Espressif WROVER-E datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-wrover-e_esp32-wrover-ie_datasheet_en.pdf)
- The user guide flags component **C15** as possibly causing issues on early V4 boards (electrical, not mechanical). — [Espressif DevKitC V4 user guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
- A Printables case designed for the "ESP32-WROOM-32D ... DevKitC V4" fits the same 38-pin board, which supports a common PCB between 32D and 32E. — [Printables 73924](https://www.printables.com/model/73924-esp32-devkit-v4-case-openscad)

### Inferences
- **(ESTIMATE)** WROOM-32D also measures 18 × 25.5 × 3.1 (from memory, not verified this session). If so, a tray built for 32E fits 32D unchanged.
- VE overhang: if the WROVER-E sits with its pins aligned like the WROOM, it would overhang ≈6 + (31.4 − 25.5) ≈ **12 mm** (ESTIMATE). For future-proofing, leave ≥15 mm open past Y = 48.26.

### Gaps
- No Espressif dimension drawing specific to the VE variant was retrieved, and the WROOM-32D datasheet was not checked this session.

---

## Quick CAD summary table (board frame above; Z=0 at PCB top)

| Feature | Value | Source/Status |
|---|---|---|
| PCB W × L | 27.94 × 48.26, corners ≈R1.0 | Espressif drawing/DXF |
| PCB thickness | 1.6 (assume) | ESTIMATE, measure |
| Overall L incl. antenna | 54.30 (55.25 incl. USB lip) | Drawing; distributors 54.4 |
| Header rows | X = 1.245 and 26.645 (25.40 c-c), 19 pins each, Y = 1.29 → 47.01 @ 2.54 | Drawing + DXF |
| Header plastic (below PCB) | ≈2.5 H × 2.5 W × 48.3 L per row | ESTIMATE |
| Pin tail below plastic | ≈6 | ESTIMATE (Adafruit 12.9 overall corroborates) |
| Module | X 5.0–23.0, Y 28.8–54.3, H 3.1 ± 0.15; shield 15.8 × 17.6 | Datasheet + DXF |
| Antenna | X 5–23, Y 48.1–54.3, 0.8 thick tab, unsupported | Datasheet + drawing |
| Antenna keep-out | ≥15 mm housing clearance; no metal/inserts within 15 mm | Espressif HW guidelines |
| USB micro-B | X 10.24–17.64 (centre 13.94), Y −0.95 → 5.72 | DXF silkscreen |
| EN button | centre (6.0, 3.86), body 3 × 4 | DXF silkscreen |
| BOOT button | centre (22.0, 3.86), body 3 × 4 | DXF silkscreen |
| Overall height | 12.9 (Adafruit) | Secondary |
| Weight | 9.6 g | Adafruit (secondary) |
| Mounting holes | None | Espressif layout |
