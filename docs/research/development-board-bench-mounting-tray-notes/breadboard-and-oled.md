# Mechanical specs: SparkFun PRT-12615 830-point breadboard and Adafruit #938 1.3" 128x64 OLED

All dimensions are in mm unless stated. "EST" marks an estimate or inference that no source states directly.

---

## Breadboard: outer dimensions of PRT-12615, power rails (fixed or detachable) and adhesive backing

### Takeaway
SparkFun gives PRT-12615 as **165.1 × 54.29 × 9.68 mm** (6.5 × 2.1 × 0.38 in). DigiKey gives the width as 53.3 mm. The board has 830 tie points, a self-adhesive back and "interlocking parts". SparkFun does not say whether the power rails detach, and no dimension drawing is published.

### Cited Findings
- SparkFun lists the dimensions as "6.5 x 2.1 x 0.38" (165.1 x 54.29 x 9.68mm)" without saying which value is height. 0.38 in / 9.68 mm is the third value, so it is presumably the height. — [SparkFun PRT-12615](https://www.sparkfun.com/products/12615)
- Layout: "2 split power buses, 10 columns, and 63 rows - with a total of 830 tie in points". The pitch is 0.1 in (2.54 mm). The centre channel is about 0.3 in (7.62 mm) wide, sized to straddle a DIP. Accepts 20–29 AWG wire. — [SparkFun product page](https://www.sparkfun.com/breadboard-full-size-bare.html)
- Adhesive: "This board also has a self-adhesive on the back." Interlocks: "The boards also have interlocking parts, so you can hook as many together as you'd like." — [SparkFun product page](https://www.sparkfun.com/breadboard-full-size-bare.html)
- The SparkFun page links no datasheet or dimension drawing. The Documentation section contains only a Prop 65 warning. — [SparkFun product page](https://www.sparkfun.com/breadboard-full-size-bare.html)
- DigiKey part 1568-12615-ND gives "6.50" L x 2.10" W (165.1mm x 53.3mm)". It gives no height, and describes the part as "Terminal Strip (No Frame)" with 2 distribution buses, 1 terminal strip and 126 five-point terminals. — [DigiKey 12615](https://www.digikey.com/en/products/detail/sparkfun-electronics/12615/17828247)
- Neither SparkFun nor DigiKey says whether the power rails are removable. — [SparkFun](https://www.sparkfun.com/products/12615); [DigiKey](https://www.digikey.com/en/products/detail/sparkfun-electronics/12615/17828247)
- Adafruit sells an equivalent generic full-size board (#239) with "foam double-sided tape" on the back. Adafruit says: "You can pull the power rails off easily to make the breadboard as thin as 1.4" (3.5cm)." It also says the boards "snap" together lengthwise or widthwise. — [Adafruit #239](https://www.adafruit.com/product/239)
- A build guide says the power rails on MB-102-type boards "can be unplugged": fold them down, then cut through the shared adhesive backing with a knife. — [Breadboard Base Project (Instructables mirror), via search snippet](https://structables.lunar.icu/Breadboard-Base-Project) (the page itself could not be fetched because of an expired TLS certificate)

### Inferences
- EST: PRT-12615 looks to be the common MB-102-style board, with a centre terminal strip and two snap-on power-rail strips held together by the adhesive backing. That would explain DigiKey's "Terminal Strip (No Frame)" description and SparkFun's "interlocking parts". Check this against the physical part before relying on the rails coming off.
- EST: SparkFun's 9.68 mm height is about 1.2 mm more than the 8.5 mm usually quoted for 830-point boards. The difference is probably the foam adhesive plus release liner, which would put the foam at roughly 0.8–1.2 mm. If the liner is peeled and the board stuck to the pocket floor, expect about 9.5 mm. If the foam is left with its liner on, design for up to 10 mm.
- Recommended pocket, EST:
  - Interior 166.5 × 56.0 mm, which leaves about 0.7 mm per side over SparkFun's nominal and absorbs the 53.3 / 54.29 / 54.6 / 55 mm width spread.
  - Depth 4–6 mm, so the top surface and its contacts sit well above the walls and the board can be lifted out with finger notches.
  - Two finger-pull notches about 15 mm wide on the long walls.
  - Optional 0.3 mm crush ribs, if a friction fit is wanted instead of the adhesive.
- The rails may detach, so the pocket should hold all three pieces (rail, terminal strip, rail) together. Full-perimeter walls do this. A floor-only plate does not.

### Gaps
- No published drawing for PRT-12615 was found. The exact height with and without foam, the foam thickness, and the width of the rail strips and centre strip are all unconfirmed.
- Whether the PRT-12615 rails detach is unconfirmed by SparkFun.
- The underside could not be confirmed. Generic boards usually have a flat foam back with no mounting holes, and nothing found shows otherwise.

---

## Breadboard: side interlocks (tabs/slots) and bottom features

### Takeaway
SparkFun confirms the board has "interlocking parts". No source gives dimensions for the tabs or slots. The pocket needs either relief for the protruding tabs or enough wall clearance to absorb them, and the tabs should be measured on the physical part.

### Cited Findings
- "The boards also have interlocking parts, so you can hook as many together as you'd like." — [SparkFun](https://www.sparkfun.com/breadboard-full-size-bare.html)
- Generic boards of the same format "snap" together lengthwise and widthwise. — [Adafruit #239](https://www.adafruit.com/product/239)
- The BusBoard BB830 page mentions no interlocks. It ships with peelable adhesive tape and a metal back plate. — [BusBoard BB830](https://www.busboard.com/BB830)
- Other 830-point boards ship with "a thin aluminum plate that can be adhered to the back". — [Protosupplies 830 Pro Series](https://protosupplies.com/product/solderless-breadboard-830-pro-series/)
- No published dovetail-slot dimensions for MB-102 rail holders were found in 3D-printing community designs. Holders such as Printables #1261424 cut slots to clear the board "ears" instead. — [Printables dual breadboard holder](https://www.printables.com/model/1261424-dual-breadboard-holder-for-esp-32-arduino-even-nan)

### Inferences
- EST: On MB-102-style boards the male dovetail tabs typically stand about 1–2 mm proud of the body, on one long side and one short end, with matching female slots opposite. The 165.1 / 54.29 mm figures probably exclude the tabs. Either add about 2 mm relief pockets where the tabs fall, or measure the tabs and cut matching slots into the tray wall. A wall slot would also let the tray hold the board without adhesive.
- A plain rectangular pocket with 0.7–1.0 mm clearance per side, plus local tab reliefs, is the most robust option across vendors.

### Gaps
- No source gives the tab count, positions or sizes, so measure the physical board with calipers before finalising the pocket.

---

## Breadboard: tolerance spread among generic 830-point boards

### Takeaway
Published 830-point boards range from **165–165.5 mm long, 53.3–56.5 mm wide and 8–10 mm tall**. A pocket of about 166.5 × 56.5 mm interior accommodates almost all of them. The 56.5 mm Velleman outlier is the main exception and would need wider walls.

### Cited Findings
| Board | L | W | H | Source |
|---|---|---|---|---|
| SparkFun PRT-12615 | 165.1 | 54.29 | 9.68 | [SparkFun](https://www.sparkfun.com/products/12615) |
| SparkFun 12615 (DigiKey) | 165.1 | 53.3 | – | [DigiKey](https://www.digikey.com/en/products/detail/sparkfun-electronics/12615/17828247) |
| BusBoard BB830 | 165.1 | 54.6 | 8.5 | [BusBoard](https://www.busboard.com/BB830) (its imperial "6.5 x 2.2 x 0.3 in" does not convert to these mm values) |
| Protosupplies 830 Pro (EIC-102) | 165 | 55 | 8.5 | [Protosupplies](https://protosupplies.com/product/solderless-breadboard-830-pro-series/) |
| Arduino Store 830 | 165 | 55 | 10 | [search snippet, Arduino Store](https://store.arduino.cc/en-pl/collections/breadboards/products/breadboard-830-contacts) |
| Maplin 830 | 165 | 55 | 9.4 | [search snippet, Maplin](https://pro.maplin.co.uk/products/830-point-solderless-pcb-breadboard) |
| Velleman VTBB2N | 165.5 | 56.5 | – | [RS listing title](https://uk.rs-online.com/web/p/breadboards/0839090) |
| Adafruit #239 | 163 (spec) / ~170 (text) | 53 / 55 | 10 | [Adafruit #239](https://www.adafruit.com/product/239) (its own figures disagree with each other) |

### Inferences
- Length is consistently about 165 mm (±0.5 mm). Width varies by about 3 mm and height by about 2 mm. Base the pocket on the SparkFun part, with about 1.4 mm total length clearance and about 1.7 mm total width clearance. Make the width parametric in Fusion (user parameter `bb_w`) so a different vendor's board can be accommodated by editing one value.

### Gaps
- No manufacturer publishes a ± tolerance. The spread above is between vendors, not part-to-part variation within one vendor.

---

## OLED #938: PCB outline, thickness and mounting holes

### Takeaway
The current STEMMA QT revision (Nov 2019 onward) has a PCB bounding box of **35.56 × 33.02 mm**. It has four Ø2.5 mm plated holes at **30.48 × 27.94 mm spacing**, 2.54 mm in from each edge. The board is about 1.6 mm thick (1.5 mm core) and **6.2 mm overall**. The bottom edge has a 25.4 mm-wide notch, 5.08 mm deep, where the display flex wraps around.

### Cited Findings
- Adafruit: PCB "35.6 × 33 × 6.2 mm (1.4" × 1.3" × 0.25")". Mounting hole spacing "30.5 × 28 mm". Mounting hole diameter "2.5 mm". Weight 6 g. — [Adafruit #938](https://www.adafruit.com/product/938)
- Adafruit publishes EAGLE files for both revisions ("Adafruit 1.3in 128x64 OLED STEMMA QT.brd" and "Adafruit_1.3_128x64_OLED_Original.brd"). — [GitHub adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB). The learn guide notes that after the 2019 redesign "the board size, mounting holes and layout has changed slightly". — [Learn guide downloads](https://learn.adafruit.com/monochrome-oled-breakouts/downloads)
- **The coordinates below are taken directly from the STEMMA QT `.brd` file** ([source](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)).
  - **Origin**: lower-left corner of the PCB bounding box, viewed from the **component (back) side**, which is EAGLE "top".
  - **Axes**: +X to the right; +Y toward the 8-pin header edge.
  - **Front view**: viewed from the display side, X is mirrored (x_front = 35.56 − x).
  - Board outline (Dimension layer 20):
    - The left edge is x = 0 and the right edge is x = 35.56. The top edge is y = 33.02, with R2.54 corners centred at (2.54, 30.48) and (33.02, 30.48).
    - The bottom edge is not straight. It has two semicircular "ears" of R2.54 centred on the bottom mounting holes at (2.54, 2.54) and (33.02, 2.54), which reach y = 0.
    - Between x = 5.08 and x = 30.48 the edge is cut back to **y = 5.08**. This forms a notch 25.4 mm wide and 5.08 mm deep.
  - Mounting holes (`MOUNTINGHOLE_2.5_PLATED`): drill 2.5 mm, copper pad Ø3.2 mm, silkscreen keep-out circle Ø4.0 mm. Centres:
    - (2.54, 2.54)
    - (33.02, 2.54)
    - (2.54, 30.48)
    - (33.02, 30.48)

    The spacing is therefore **30.48 × 27.94 mm**, consistent with Adafruit's rounded 30.5 × 28.
  - PCB stack-up in the design rules: mtIsolate core = 1.5 mm with 0.035 mm copper, so about 1.57 mm finished. Treat it as 1.6 mm nominal.
- Original (pre-2019) revision, from its `.brd`, for reference if older stock turns up:
  - Outline 35.0 × 35.5 mm, with an R4 top-left corner and the FPC notch at x = 6..29, y = 2..6.
  - Holes at (3, 3), (32, 3), (3, 32.5) and (32, 32.5), giving 29.0 × 29.5 mm spacing.
  - Header at y = 32.43.
  - [Source](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)

### Inferences
- Make the PCB pocket or ledge 36.2 × 33.7 mm (about +0.3 mm per side). Leave the notch region open, because the FPC wraps there (see below).
- The mounting plate can carry four bosses at the hole pattern above. Keep boss OD at or below 4.5 mm. Each bottom-hole ear is only R2.54, so a boss larger than 5 mm would overhang the PCB edge.

### Gaps
- The finished PCB thickness tolerance is not stated. The board house's standard ±10% on 1.6 mm applies (EST).

---

## OLED #938: glass panel, active area and overall height

### Takeaway
The glass panel is **34.5 × 23.0 × 1.45 mm**, centred in X on the PCB and spanning **y = 5.07 to 28.07** on the front (display) side. The active pixel area is **29.42 × 14.70 mm**, centred at (17.78, 18.62). It is therefore offset about 2 mm toward the header from the panel's centre.

### Cited Findings
- Panel size 34.50 × 23.00 × 1.45 mm. Active area 29.420 × 14.70 mm. Pixel pitch 0.23 mm. Module size 34.50 × 35.00 mm, including the FPC. Visible screen 34.5 × 23 mm. Construction COG. — [Adafruit #938](https://www.adafruit.com/product/938)
- From the `.brd` file ([source](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)): the display footprint `UG-2864HSWEG01_1.3_WRAPAROUND` is placed at (17.78, 12.573) with rotation MR0, meaning it is mirrored onto the EAGLE bottom side, which is the front face of the product.
  - Package outline: x ±17.25, y −7.5 to +15.5. In board coordinates the **panel spans x 0.53 → 35.03 and y 5.073 → 28.073**.
  - Active-area outline (dashed, layer 51): x ±14.7, y −1.3 to +13.4. In board coordinates the **active area spans x 3.08 → 32.48 and y 11.27 → 25.97**.
  - The panel overhangs the PCB edge by nothing. It sits 0.53 mm inside each side edge.
- The datasheet for the panel is UG-2864HSWEG01. [Adafruit's link](http://www.adafruit.com/datasheets/UG-2864HSWEG01.pdf) was listed but not fetched. — [Learn guide downloads](https://learn.adafruit.com/monochrome-oled-breakouts/downloads)

### Inferences
- Height stack, EST:
  - Front side: about 1.45 mm of glass plus about 0.1–0.2 mm of mounting tape, so the glass top is about 1.6 mm above the PCB front face.
  - Back side: the tallest SMD part is a STEMMA QT JST-SH connector at 2.9 mm (see below).
  - The PCB is 1.6 mm thick.
  - Total: 1.6 + 1.6 + 2.9 ≈ 6.1 mm. This matches Adafruit's 6.2 mm overall figure, which therefore excludes the pin header.
- Bezel design:
  - **Window**: open at least to the active area plus a margin, e.g. 31.0 × 16.5 mm centred at (17.78, 18.62). Alternatively expose the whole glass, 35.0 × 23.5 mm.
  - **Glass pocket**: about 35.2 × 23.6 mm, 1.8 mm deep on the cover's underside.
  - **Contact**: the bezel should bear on the PCB perimeter or the glass edges only. It must not press on the glass centre.

### Gaps
- The glass-to-PCB adhesive thickness and the exact panel height above the PCB were not published. Verify with calipers. Estimate 1.55–1.7 mm.

---

## OLED #938: header, STEMMA QT connectors, back-side jumpers and the fragile FPC region

### Takeaway
An **8-pin 0.1 in header runs along the top edge** (y = 30.48) and is sent loose. Two **STEMMA QT (JST-SH 4-pin) connectors** sit on the back side at the left and right edges (y ≈ 16.5), with their openings facing outward. The **FPC wraps around the bottom notch** (y = 5.08) and is soldered to pads on the back at y ≈ 11.3–13.5. That region is fragile and must stay clear.

### Cited Findings
- Interface: I2C by default (address 0x3C/0x3D via jumper). For SPI, "cut two jumpers". The board has 2 STEMMA QT / Qwiic connectors, an onboard 3.3 V regulator, and auto-reset (added in the Nov 2019 redesign). The PCB silkscreen font was updated on 9 Feb 2024. — [Adafruit #938](https://www.adafruit.com/product/938)
- From the `.brd` file ([source](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)), in the same back-view coordinates as above:
  - **JP2 header** (`1X08_ROUND_70`, Ø1.0 mm drill, Ø1.78 mm pads, 2.54 mm pitch), all pins at **y = 30.48**:

    | Pin | Signal | x |
    |---|---|---|
    | 1 | SDA / Data | 26.67 |
    | 2 | SCL / Clk | 24.13 |
    | 3 | DC / SA0 | 21.59 |
    | 4 | RST | 19.05 |
    | 5 | CS | 16.51 |
    | 6 | 3Vo | 13.97 |
    | 7 | VIN | 11.43 |
    | 8 | GND | 8.89 |

    The 8-pin row spans x 7.62–27.94 (20.32 mm) and is centred at x = 17.78. Viewed from the **front** (display up, header at top), the order left-to-right reads Data, Clk, DC/A0, Rst, CS, 3Vo, Vin, GND. Derived by mirroring, then confirmed by the owner's photo of the delivered board on [issue #38](https://github.com/Q-Bot2021/Bluetooth_Audio_Hub/issues/38) (2026-12-28).
  - **STEMMA QT CONN4** (left, back view, JST_SH4, rotation R270): body about x 0.45–4.70 and y 13.4–19.5, with the opening facing the x = 0 edge.
  - **STEMMA QT CONN1** (right, rotation R90): body about x 30.86–35.11 and y 13.5–19.6, with the opening facing the x = 35.56 edge.
  - **FPC solder pads**: 30 pads, 0.35 × 2.2 mm at 0.7 mm pitch, on the back (component) side. They span x ≈ 7.46–28.11 and y ≈ 11.27–13.47. Two Ø0.4 mm alignment holes sit at (9.78, 8.12) and (25.78, 8.12).
  - The flex leaves the glass at the panel's lower edge (y ≈ 5.07), bends around the notch edge at y = 5.08, and runs on the back from y = 5.08 up to the pads. **Fragile keep-out, back side: x 5.08–30.48, y 5.08–14.0.** Also keep clear the bend at the notch edge on both faces.
  - **Back-side solder jumpers**:
    - SJ1 at (13.09, 20.70) and SJ2 at (10.77, 20.70). These are the "J1/J2", cut to switch to SPI.
    - SJ3 at (23.50, 21.21), the I2C address jumper (0x3D).
  - **Other back-side parts**:
    - AP2112K-3.3 regulator (SOT23-5) at (5.33, 24.51).
    - 0805 capacitors at (2.54, 24.77), (8.38, 24.64), (27.36, 18.1), (24.95, 18.1), (23.04, 18.1), (7.75, 16.03) and (9.65, 16.03).
    - BSS138 level shifter (SOT-363) at (25.65, 23.88).
    - APX803 reset IC (SOT23) at (16.00, 19.94).
    - Green power LED at (2.03, 11.68).
  - All passive and IC parts are on the back. Only the glass and the header-label silkscreen are on the front.
- JST SH side-entry SMD header (SM04B-SRSS-TB) height: 2.9 mm. — [JLCPCB part C160404 (search snippet)](https://jlcpcb.com/partdetail/C160404). Element14 quotes 2.95 mm "mounting height for side entry type". — [Element14 1830839 (search snippet)](https://sg.element14.com/jst-japan-solderless-terminals/sm04b-srss-tb-lf-sn/connector-header-smt-r-a-1mm-4way/dp/1830839)

### Inferences
- **Mounting orientation**: the back-side parts reach 2.9 mm, and the 0805 parts are about 1.3 mm tall (EST). Mount the PCB on **standoffs at least 4 mm tall** from the plate, plus extra length for the header pins if a header is soldered with pins down. EST: a standard male header has a 2.5 mm plastic spacer and a ~6 mm long tail, so the long-tail side needs about 9 mm.
- **Cover access**:
  - A slot about 22 × 4 mm centred at (17.78, 30.48) exposes the header pins for Dupont jumpers.
  - Side cut-outs of about 8 × 5 mm at y = 16.5 on both short edges, flush with the back face, let STEMMA QT plugs (body about 6 mm wide) enter from the sides.
  - A window or cut-out over SJ1–SJ3 is optional, if jumper changes are expected.
- **Do not put a boss, rib or clip across the bottom notch** (x 5–30.5, y 0–5.5). The FPC bends there.

### Gaps
- No official 3D model or fab-print dimensions were read from images. The fab-print PNGs are at the learn-guide links but were not analysed.
- Header pin length and spacer height depend on the loose header supplied, and Adafruit does not specify them.

---

## OLED #938: recommended screw size

### Takeaway
The Ø2.5 mm plated holes give clearance to **M2** (or #2-56) screws. M2.5 is too tight for a plated 2.5 mm hole. Use **M2 brass heat-set inserts** in the printed plate's standoffs.

### Cited Findings
- Mounting hole diameter is 2.5 mm per Adafruit. — [Adafruit #938](https://www.adafruit.com/product/938)
- The board file confirms drill 2.5 mm with a Ø3.2 mm copper annulus and a Ø4.0 mm silkscreen keep-out ring. — [GitHub `.brd`](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)

### Inferences
- A plated 2.5 mm drill typically finishes at about 2.4 mm after plating (EST). That leaves about 0.4 mm of clearance for an M2 screw (Ø2.0) and none for an M2.5 (Ø2.5).
- Head size:
  - A screw head of about Ø3.8 mm (M2 pan/cap head) on the front fits within the Ø4.0 keep-out.
  - The upper holes are 1.16 mm from the hole edge to the glass edge (hole edge y = 29.23 vs glass top edge y = 28.07). Use M2 low-profile or wafer heads there.
- Suggested hardware stack (EST): M2 × 8–10 mm screw through the PCB, into a printed standoff at least 4 mm tall containing an M2 heat-set insert. Insert size is covered elsewhere.

### Gaps
- Adafruit does not state a recommended screw size for #938. The M2 recommendation is inferred from the hole geometry.
