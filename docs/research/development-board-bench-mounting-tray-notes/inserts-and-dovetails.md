# FDM design rules: brass heat-set inserts and sliding dovetail joints for modular printed trays (PLA/PETG, 0.4 mm nozzle)

## 1. Hole diameter, depth, and minimum wall/boss OD for M2, M2.5, M3 heat-set inserts (plus insert OD and length)

### Takeaway
CNC Kitchen's published table is the most complete primary-vendor data I found: M2 × 3.0 (OD 3.6, hole 3.2, min wall 1.3), M2.5 × 4.0 (OD 4.6, hole 4.0, min wall 1.6), M3 × 5.7 standard (OD 4.6, hole 4.0, min wall 1.6), and M3 short × 3.0 (same OD, hole, and wall as M3 standard). In CAD, start the M3 hole at about 4.1 to 4.2 mm rather than the nominal 4.0, because printed holes come out undersize. CNC Kitchen's own hole-size test runs from 4.0 to 4.4 mm, and 4.2 mm was reported as "convenient". Blind holes should be the insert length plus about 1 mm.

### Cited Findings
- CNC Kitchen comparison table (as reproduced on the 3DJake product page). Columns: thread, length L, insert ⌀D1, centre-tip ⌀D2, hole ⌀D3, minimum wall W, all in mm. Rows:
  - M2: L 3.0, D1 3.6, D2 3.1, D3 3.2, W 1.3
  - **M2.5: L 4.0, D1 4.6, D2 3.9, D3 4.0, W 1.6**
  - **M3 standard: L 5.7, D1 4.6, D2 3.9, D3 4.0, W 1.6**
  - **M3 Short: L 3.0, D1 4.6, D2 3.9, D3 4.0, W 1.6**
  - M3 "Voron": L 4.0, D1 5.0, D2 4.25, D3 4.4, W 1.3
  - M4: L 8.1, D1 6.3, D3 5.6, W 2.1
  - M4 Short: L 4.0, D1 6.3, D3 5.6, W 2.1
  - M5: L 9.5, D1 7.1, D3 6.4, W 2.6

  — [3DJake / CNC Kitchen M2.5 listing](https://www.3djake.com/cnc-kitchen/threaded-inserts-m25-standard?sai=15444)
- Note on M3 × 4 mm: the CNC Kitchen line has no M3 × 4 standard-OD insert. The 4 mm-long M3 is the "Voron" variant, which is fatter (OD 5.0, hole 4.4). The short M3 is 3.0 mm long. — [3DJake / CNC Kitchen table](https://www.3djake.com/cnc-kitchen/threaded-inserts-m25-standard?sai=15444)
- Prusa sells CNC Kitchen-style kits: "Set standard" includes M3 × 5.7 mm and "Set short" includes M3 × 3 mm. M2 short and M2.5 standard are also sold, but the hole dimensions are only in an image. — [Prusa M3 standard inserts](https://www.prusa3d.com/en/product/heat-set-inserts-m3-standard-100-pcs/)
- The QIDI guide reproduces CNC Kitchen dimensions: M2 × 3 (L 3.0, OD 3.6, hole 3.2), M3 × 5.7 (L 5.7, OD 4.6, hole 4.0), M4 × 8.1 (OD 6.3, hole 5.7; the CNC Kitchen table above says 5.6, a minor conflict), and M5 × 9.5 (OD 7.1, hole 6.5; CNC Kitchen says 6.4). — [QIDI heat-set insert guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)
- A 4.0 mm CAD hole "may print smaller than 4.0 mm". QIDI suggests testing CAD diameters of 4.0, 4.1, 4.2 and 4.3 mm. It also reports that, in CNC Kitchen's M3 experiment (printed and drilled holes from 3.6 to 4.6 mm with pull-out tests), a 4.2 mm CAD hole gave convenient installation for an insert specified at 4.0 mm. That result held only for the tested printer, material and insert. — [QIDI guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)
- CNC Kitchen's hole-size test part has M3 holes from 4.0 to 4.4 mm in three orientations. Exact dimensions for M2 to M10 are in a "Dimensions & Design Guidelines" poster, published as an image only. — [CNC Kitchen tips & tricks](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey)
- Blind-hole depth: about 1 mm deeper than the insert. Through holes need not be longer than the insert. — [CNC Kitchen tips & tricks](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey). QIDI gives the worked M3 × 5.7 example: 6.7 mm starting depth, deeper if the screw protrudes further. — [QIDI guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)
- Accu Components lists an M3 non-flanged insert with a 4.0 mm pilot hole (−0/+0.1 mm) for PLA, ABS, PETG and nylon, and a typical 3.0 to 3.2 mm hole for M2 brass inserts. — [Accu Components hole-size chart (via search snippet)](https://accu-components.com/au/p/488-threaded-insert-hole-size-charts-for-3d-printing-pla-petg-resin)
- Ruthex: I did not find a primary Ruthex datasheet. One retailer lists a Ruthex M2.5 insert (RX-M2.5x5.7) with an outer diameter of 5.7 mm, a much larger body than CNC Kitchen's M2.5 (4.6 OD). The two brands are not interchangeable, so verify against whichever brand is purchased. — [Digitec Ruthex M2.5 listing (search snippet)](https://www.digitec.ch/en/s1/product/ruthex-m25-gewindeeinsatz-70-stueck-rx-m25x57-gewindebuchsen-aus-messing-3d-printer-accessories-42703714)

### Inferences
- Recommended Fusion parameters, assuming CNC Kitchen-style inserts. These are a starting point to verify with a test coupon.
  - M2 × 3: hole ⌀3.3, depth 4.0
  - M2.5 × 4: hole ⌀4.1, depth 5.0
  - M3 × 5.7: hole ⌀4.1 to 4.2, depth 6.7 (use 7.0)
  - M3 short × 3: hole ⌀4.1 to 4.2, depth 4.0
- M2.5 × 4 and M3 share the same OD and hole (4.6 / 4.0). One hole feature can therefore serve both. Only the depth changes.
- Make hole diameter a user parameter (e.g. `insert_hole_d`) so one coupon result can update every insert in the bench design.

### Gaps
- I could not read CNC Kitchen's poster or the Ruthex datasheet directly; the first returned an image and the second a 429 error. The table values come from a reseller's reproduction of the CNC Kitchen table, with column order confirmed by its headers.
- The McMaster 94180A tapered-insert drawings were not retrieved, so I have no McMaster hole or taper numbers.
- I found no M3 × 4 mm insert with a 4.6 mm OD in the CNC Kitchen range.

## 2. Chamfer, taper, and extra hole depth

### Takeaway
For CNC Kitchen-style knurled inserts, use a straight (untapered) hole with normally no chamfer, about 1 mm deeper than the insert for blind holes. The hole should be just large enough for the iron's centring tip to enter and for no burr to remain under the insert.

### Cited Findings
- Holes should be **straight, not tapered**, and normally **no chamfer** is needed at the hole edge. — [CNC Kitchen tips & tricks](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey)
- "The hole should be just large enough so that the insert can be easily pushed in and that no burr remains under the insert after melting." — [Prusa (via search results)](https://www.prusa3d.com/en/product/heat-set-inserts-m3-standard-100-pcs/)
- Blind holes should be about 1 mm deeper than the insert. — [CNC Kitchen](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey)
- Leave room above the opening for the installation tip. — [QIDI guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)

### Inferences
- If the screw is longer than the insert, extend the blind hole by the screw overhang plus about 0.5 mm, or make it a through hole, so the screw does not bottom out on plastic.
- Keep the area around the hole clear: no adjacent walls within about 2 mm above the boss top, so the soldering-iron tip has room.
- Tapered holes are only appropriate for inserts sold as tapered, such as the McMaster 94180A series. Follow that vendor's drawing rather than these rules.

### Gaps
- I found no tested data on whether a small (0.3 to 0.5 mm) entry chamfer improves alignment without hurting pull-out. CNC Kitchen's guidance is qualitative.

## 3. Boss design for PCB standoffs (5–8 mm tall bosses holding inserts)

### Takeaway
Minimum boss OD is the insert OD plus twice the minimum wall: about 6.2 mm for M2 and about 7.8 mm for M2.5/M3 (CNC Kitchen-style). A practical rounded figure is 6.5 mm for M2 and 8 mm for M2.5/M3. QIDI's example uses a 10 mm boss around a 4.6 mm insert (2.7 mm per side) as a robust option.

### Cited Findings
- Minimum wall W from CNC Kitchen: M2 1.3 mm, M2.5/M3 1.6 mm, M3 Voron 1.3 mm. — [3DJake / CNC Kitchen table](https://www.3djake.com/cnc-kitchen/threaded-inserts-m25-standard?sai=15444)
- QIDI's formula is remaining radial wall = (boss OD − insert OD) / 2. Its example is a 10 mm boss around a 4.6 mm insert, giving about 2.7 mm per side. — [QIDI guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)
- PEM (different insert family, for comparison): M2.5 TWZ insert with ⌀4.40, hole 4.00, minimum boss wall 1.60. PEM notes that boss walls are "for reference and may vary depending on the type of plastic". — [search snippet, PEM/McMaster results](https://www.pemnet.com/products/product-finder/nfpc-m2-5/)

### Inferences
- Boss OD, worked from insert OD 4.6 plus 2 × 1.6 = 7.8 mm, gives 8.0 mm as the minimum for M2.5/M3. For tall standoffs (5 to 8 mm) that see side loads from cable insertion, 9 to 10 mm OD gives more perimeters. At 0.4 mm nozzle with 0.45 mm line width, a 2.7 mm wall is about 6 perimeters, enough to make the boss solid.
- M2: 3.6 + 2 × 1.3 = 6.2 mm, so use 6.5 to 7 mm OD.
- Print standoff bosses vertically (axis along Z) so the hole is round in XY and the insert's pull-out load crosses the full perimeter shells. Add a 0.5 to 1 mm fillet where the boss meets the tray floor to reduce snapping at the layer interface.
- Many dev boards (e.g. M2.5/M3 holes on 2.5–3.2 mm pads) have keep-out rings around their holes. The boss top should be no larger than that ring, or the standoff top can be stepped down, for example to a 5–6 mm OD pad.

### Gaps
- I found no published test data on minimum boss OD versus standoff height, or on lateral strength of tall printed standoffs with inserts.

## 4. Installation temperature for PLA vs PETG

### Takeaway
Set the iron 10 to 20 °C above the filament's print temperature: about 225 °C for PLA and 245 °C for PETG, per CNC Kitchen. Melt in about 90% of the depth with the iron, then press the last 10% flush with a flat tool and hold for a few seconds.

### Cited Findings
- CNC Kitchen: iron 10 to 20 °C above print temperature, PLA about 225 °C, PETG about 245 °C, ABS about 265 °C. Melt in about 90% with the iron, then press the rest in with a tool and hold for a few seconds. — [CNC Kitchen tips & tricks](https://www.cnckitchen.com/blog/tipps-amp-tricks-fr-gewindeeinstze-im-3d-druck-3awey)
- Prusa: "printing temperature +10 °C" in its bullet list and "+10–20 °C" in its installation section (a minor internal inconsistency). — [Prusa M3 inserts](https://www.prusa3d.com/en/product/heat-set-inserts-m3-standard-100-pcs/)
- QIDI: for PLA printed at 210 °C, start trials at 220 °C on a spare sample. — [QIDI guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)

### Inferences
- PETG strings and pulls up a collar more than PLA. The 90%-then-flat-tool step matters more for PETG, which leaves a flush seat for PCBs.

### Gaps
- None material.

## 5. Dovetail clearance, angle, neck/depth, and vertical drop-in vs horizontal sliding

### Takeaway
For a sliding printed dovetail, use 0.20 to 0.30 mm clearance per side on the sliding (angled and side) faces only. Start at 0.20 mm for PLA and 0.25 mm for PETG, and validate with a coupon stepped at 0.15/0.20/0.25/0.30 mm. I found no source giving a tested optimal dovetail angle or neck width for FDM, so the geometry numbers below are inferences.

### Cited Findings
- Sliding dovetail or linear rail: **0.20 to 0.30 mm per side**. "Friction rises sharply below 0.20 mm because layer ridges act as interference." Drop-in lid or tray without latch: 0.30 to 0.50 mm per side. Orient the direction of travel parallel to the layer lines, since layers running across the sliding face create grab. — [QIDI interlocking parts guide](https://qidi3d.com/en-br/blogs/news/how-to-3d-print-interlocking-parts-and-assemblies)
- Per-side FDM fits: press 0.10 to 0.15, slip 0.20 to 0.30, moving 0.30 to 0.40 mm. Suggested coupon steps are 0.15, 0.25, 0.35 and 0.45 mm per side; after a failed coupon, add 0.05 to 0.10 mm per side. Chamfer or taper the first 1 to 2 mm of the insertion edge as a lead-in. Apply clearance only to the sliding faces and leave shoulders and roots nominal. — [Position Is Everything, dovetail/mortise for 3D printing](https://www.positioniseverything.net/how-to-adapt-dovetail-and-mortise-and-tenon-joints-for-3d-printing/)
- Sovol lists a sliding fit at 0.2 to 0.3 mm. Snapmaker recommends 0.3 to 0.5 mm for sliding parts. A Prusa forum user found that a 0.2 mm all-round offset (0.4 mm total) gave a tight joint in PLA and PETG. — [search summary: Sovol](https://www.sovol3d.com/blogs/news/fdm-3d-printing-tolerances-clearances-how-to-design-parts-that-fit), [Snapmaker](https://www.snapmaker.com/blog/3d-printing-tolerances), [Prusa forum](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/designing-and-printing-interlocking-parts-first-time-advice-please)
- The neck is the usual failure point (in shear), so keep the neck generous relative to the lobe. Blunt the tip slightly and keep a broad shoulder. — [Rapidmade interlocking joints (search summary)](https://rapidmade.com/advanced-interlocking-joints-for-additive-manufacturing/)
- Dovetails have "proven themselves for 3d-printing, as they are well-printable in most orientations". — [rahix, Design for 3D-Printing (search summary)](https://blog.rahix.de/design-for-3d-printing/)
- A 2026 PLA study (Springer, *Progress in Additive Manufacturing*, reported by All3DP, Oct 2026) found that C-shaped joints outperformed dovetails in tensile strength. Increasing the C-joint neck thickness to 7 mm reduced strength. I could not access the full text for dovetail geometry. — [All3DP teaser](https://all3dp.com/4/ditch-the-glue-researchers-find-c-shaped-joints-outperform-dovetails-in-pla-prints/?omhide=true), [Springer DOI 10.1007/s40964-026-01565-3](https://link.springer.com/article/10.1007/s40964-026-01565-3)
- Avoid building a long thin tail vertically from a tall stack of layers. Route pull-out loads through continuous in-layer material. — [Position Is Everything](https://www.positioniseverything.net/how-to-adapt-dovetail-and-mortise-and-tenon-joints-for-3d-printing/)

### Inferences
- **Vertical drop-in (jigsaw-style, dovetail axis along Z) is the better fit for flat-printed trays.** Trays print flat, so the whole dovetail profile lies in the XY plane. That means any flank angle prints cleanly with no overhangs, the tail is made of continuous in-layer perimeters (the strongest direction for shear and tension), and modules lift out vertically for reconfiguration without sliding the neighbours. A horizontal sliding dovetail would put the profile in XZ, which forces overhang-limited flank angles (≥45° from horizontal) and layer-line weakness in the tail, and modules must slide in from the end.
- The drawback of vertical drop-in is that the travel direction (Z) crosses layer lines, which QIDI warns causes grab. Over a short 6 to 10 mm tray thickness this is manageable at 0.20 to 0.25 mm per side, with a 0.5 to 1 mm chamfer lead-in on the top edge of the female socket and the bottom edge of the male tail.
- Suggested starting geometry for a 6 to 10 mm thick tray. These are engineering judgement, not sourced:
  - Flank angle: 15° from the joint axis (a jigsaw-style flare; equivalent to about a 1:3.7 slope). Woodworking 1:6 to 1:8 slopes (about 7 to 9.5°) are too shallow for printed tolerances. A 0.25 mm clearance then lets the joint pull apart only about 0.9 mm. 15 to 20° gives positive lateral lock while keeping the neck thick.
  - Neck width: 10 to 12 mm minimum, about 25 to 30 shell lines.
  - Tail head width: neck + 2 × depth × tan(flank). For depth 8 mm at 15°, the head is about neck + 4.3 mm.
  - Depth (projection from the edge): 6 to 10 mm.
  - Joint height: full tray thickness. Optionally stop the socket 1 mm short of the bottom to form a floor that the tail rests on for Z registration. Alternatively make it through-height and rely on a flat bench.
  - Fillets: 0.5 to 1 mm at the neck-to-shoulder roots to reduce stress concentration.
  - Use two dovetails per side on long edges, so modules cannot rotate.
- Apply clearance to the female socket only, so the male geometry stays nominal and the clearance is controlled by one parameter, e.g. `dt_clear = 0.2`.
- Elephant's foot on the bottom layer will bind vertical joints. Add a 0.4 to 0.5 mm × 45° chamfer on the bottom edges of the tail and socket, or use slicer elephant-foot compensation.

### Gaps
- I found no source with tested pull-out or fit data versus dovetail angle for FDM, and no source with a minimum dovetail neck width for a given plate thickness. The Springer C-joint vs dovetail paper might, but the full text was paywalled and redirected.
- The 3DNett "dovetail tolerance test" on MakerWorld was referenced but not retrieved.

## 6. Design patterns in modular printed systems and fewest-unique-parts approach

### Takeaway
Community Gridfinity baseplate systems use two main patterns. In the first, every edge carries a male or female dovetail: a 1×1 tile with an "MMFF" arrangement (two male edges, two female) can build any grid, and a small separate connector joins two female edges. In the second, every edge is a female socket and identical bowtie/butterfly keys drop in to join them. Only the second lets any module join any other on any side with one universal part. Its cost is a loose key, which can be fragile in PETG.

### Cited Findings
- Gridfinity "Pressure Fit Collection": 1×1 baseplates "snap together with dovetail joints". Each edge is Male, Female, or Nothing, and using only the MMFF version lets you build any grid size. Other variants give smooth outside edges. A small standalone connector joint can join two female slots. Grid pitch is 42 × 42 mm. — [Printables 432024](https://www.printables.com/model/432024-gridfinity-pressure-fit-collection)
- Gridfinity "Fancy" base is "infinitely extendable" and uses bowties instead of screws. Commenters report that it snaps together well but that the bowties were fragile in PETG and needed scaling up slightly. — [search summary: Printables 371371](https://printables.com/model/371371-gridfinity-fancy-base/comments)
- Clickfinity baseplates use screw holes plus dovetail extensions. GRIPS is an interlocking-baseplate generator. — [search summary: Printables 452675](https://printables.com/model/452675-gridfinity-clickfinity-baseplate-no-magnets-univer), [MakerWorld GRIPS](https://makerworld.com/ru/models/704997-grips-gridfinity-interlocking-baseplate-system)
- GridFlock (baseplate generator) splits large plates into segments joined by an "intersection puzzle" connector (fixed SVG shape, with an `intersection_puzzle_fit` parameter from 0 = loosest to 1 = tightest; intentionally tight, may need a mallet) or an "edge puzzle" connector. The edge puzzle has a configurable female height, and the male is shorter by a delta. With defaults the male can only be pushed in from below; at 10 mm female height it is full height and can be pushed from either side. — [GridFlock GitHub](https://github.com/yawkat/gridflock)
- openGrid (28 mm grid; Full tiles 6.8 mm thick, Lite tiles 3.4 mm): tiles and accessories join via snaps and the openConnect slot (17 × 10.6 mm, sized to fit within one 28 mm tile). A dual-sided snap joins two tiles back-to-back. In January 2026 openConnect became the recommended connector over MultiConnect. — [MakerWorld openGrid dual-sided snap](https://makerworld.com/en/models/2448748-opengrid-dual-sided-snap), [openConnect](https://makerworld.com/models/2257440), [snap generator update notes](https://makerworld.com/models/1412027)

### Inferences
- **Fewest unique parts with any-to-any reconfiguration: all-female edges plus a universal bowtie/butterfly key (two male tails joined at the neck).** Every module carries identical female sockets at fixed pitch on all four sides. One key part (printed in bulk) joins any two modules on any side, and an edge with no key is automatically smooth, so no edge variants are needed. This matches the user's "jigsaw" re-arrangeable intent, and the right-side power-module interface is just more sockets.
- The alternative is fixed male/female edges, e.g. male on right and bottom, female on left and top, as in the MMFF tile. It needs no loose parts, but a module can only meet a neighbour male-to-female. Rotating a module changes which sides can mate, and a module may need edge variants for clean outside edges.
- Put sockets on a fixed pitch along each edge (e.g. one per 40 to 50 mm, centred) so modules of different sizes still line up, similar to Gridfinity's 42 mm and openGrid's 28 mm grids. Making tray dimensions a multiple of the pitch guarantees alignment.
- For bowtie keys in PETG, scale up the neck (≥ 8 to 10 mm) given the fragility report. Print the key flat so the neck is made of in-layer perimeters.

### Gaps
- I found no official openGrid tile-to-tile edge connector dimensions; the MakerWorld tile generator returned 403. No Multiboard documentation was retrieved.
- I found no quantitative comparison (strength, time to reconfigure) between bowtie-key and integral male/female approaches.

## 7. Retention: friction only, detents, or locking pin/screw

### Takeaway
A dovetail resists separation only in-plane. Sources note it is "inherently directional" and recommend a latch, cross-pin or screw where the joint must hold in both directions. A friction fit at 0.20 mm per side is generally adequate for a bench that only sits on a table. For a positive lock, an M3 screw into a heat-set insert through the key, or a small detent, is the recommended addition.

### Cited Findings
- "A conventional dovetail is inherently directional." For pull-out in both directions, add a latch, cross-pin, or screw. Adhesive is a supplement only. — [Position Is Everything](https://www.positioniseverything.net/how-to-adapt-dovetail-and-mortise-and-tenon-joints-for-3d-printing/)
- Snap-hook rules at a 0.4 mm nozzle: length-to-thickness ratio ≥ 2:1 (3:1 if repeatedly opened). Minimum hook thickness is 1.2 mm for PLA and 0.8 to 1.0 mm for PETG. Snap hook-to-catch clearance is 0.10 to 0.20 mm. Deepen engagement rather than shrinking clearance for pull-out resistance. — [QIDI interlocking guide](https://qidi3d.com/en-br/blogs/news/how-to-3d-print-interlocking-parts-and-assemblies)
- GridFlock's puzzle connectors rely on a tight friction fit only (may need a mallet). The docs note that this can leave gaps between segments. — [GridFlock GitHub](https://github.com/yawkat/gridflock)
- Gridfinity "Fancy" bowties hold by friction and snap fit, with no screws. — [search summary: Printables 371371](https://printables.com/model/371371-gridfinity-fancy-base/comments)

### Inferences
- For vertical drop-in bowtie keys, the main failure mode is the key lifting out in +Z. Options include:
  1. A countersunk M3 screw through the key into an M3 heat-set insert in the tray floor beneath the socket (most positive; reuses the insert standard).
  2. A small detent: a 0.3 to 0.5 mm bump on the key flank engaging a matching dimple in the socket.
  3. A socket that stops 1 mm above the bottom with a mating step on the key, so the key bottoms out and is retained from above by any cover that overlaps it.
- For a desk bench, friction at 0.15 to 0.20 mm per side (PLA) is likely sufficient. Add the screw option only on the power-module interface, which carries cable loads.

### Gaps
- I found no tested data on detent sizes for repeated-use printed dovetails, or on friction-fit hold force versus clearance.
