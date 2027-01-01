"""Editable content for the BowTieBench documentation site. build_site.py reads this file.

Mechanical numbers are not repeated here: build_site.py reads them from mechanical/lib/bench.py, each module's
MODULE dict and mechanical/tools/export_all/export_report.txt, so the drawings follow the CAD.

To link a module's Bambu MakerWorld model page, add makerworld='https://makerworld.com/en/models/...' to its entry;
the module page then shows the link under Download and rebuild.

To record a board that has been physically trial-fitted, add an entry to that module's 'fits' list:
    dict(board='...', print='printer, material, layer height', result='pass' | 'fail', date='YYYY-MM-DD',
         ref='https://github.com/Q-Bot2021/BowTieBench/issues/NN', note='...')
"""

FIT_2026_12_29 = dict(print='printed tile; printer and material not recorded', result='pass', date='2026-12-29',
                      ref='https://github.com/Q-Bot2021/BowTieBench/issues/9#issuecomment-8207813244',
                      note='Maintainer report: the board fits with mechanical correctness.')

REPO = 'https://github.com/Q-Bot2021/BowTieBench'
SITE = 'https://q-bot2021.github.io/BowTieBench/site/'

# Order of the module pages in the navigation tree and the catalogue.
MODULE_ORDER = ['dovetail_key', 'esp32_devkitc_32e', 'nucleo_h723zg', 'arduino_uno_r3', 'adafruit_938_oled',
                'sparkfun_prt12615_breadboard', 'elegoo_30row_breadboard', 'usb_logic_analyzer_8ch',
                'cable_street_1x1', 'cable_street_2x1', 'cable_street_3x1', 'cable_street_4x1', 'cable_street_cross',
                'cable_clip']

RAIL_FEATURE = ('Flush top-facing 20x20 aluminium-profile slot: 6.2 mm opening through 2 mm lips, 11 mm wide below '
                'and 5.5 mm deep. The lip undersides are 45&deg; chamfers rather than flat ledges, so no overhang in '
                'the tile exceeds 45&deg;. Use the matching <a href="module-cable_clip.html">cable clips</a>: their '
                'barbs are cut to the same angle. Physical fit is not yet tested.')
STREET_CAD = ('The slot passes the CAD checks only: its section and 45&deg; overhang limit are measured on the STL, '
              'and every clip size fits it with no interference.')


def cable_street(cells, junction=False):
    name = 'Four-way cable junction' if junction else f'{cells} x 1 cable street'
    return dict(nav=name, short=name, kind='Street', headline=name, cad_note=STREET_CAD,
                lead=('Join straight runs at right angles, as a T, or as a four-way crossing.' if junction else
                      'Chain end-to-end with standard bowtie keys, or turn through a four-way cable junction.'),
                features=[
                    RAIL_FEATURE,
                    'Slots end 8.2 mm short of the joint line so keys can still drop in. Cables bridge the joint; '
                    'clips do not slide across it.',
                    'Place clips on the arms, not across the open centre.' if junction else
                    'The slot is centred on the cell so it aligns with the next street.',
                ],
                boards=[], fits=[], print_notes=['Print flat. Check one clip on a 1 x 1 tile before a long print.'])

MODULES = {
    'dovetail_key': dict(
        nav='Bowtie key',
        short='Bowtie key',
        kind='Joint',
        headline='One bowtie key joins any two tiles',
        lead='Every tile edge has a female socket at each cell. The key drops in from above, with covers fitted, '
             'and <b>presses in: it is 0.05 mm larger than its socket pair on every side</b>.',
        features=[
            'One key per shared cell edge. Any tile joins any other tile on the 45 mm grid.',
            'Every key face sits 0.025 mm outside its socket face: both flanks and both ends. The key is 13.65 mm '
            'long in a 13.6 mm socket pair, and 0.05 mm wider than the sockets across the flanks.',
            'The key is 4.8 mm tall and sits 0.2 mm below the tile top. Cover notches leave every socket open.',
            'Its bottom edges carry a lead-in chamfer: 1.44 mm up the side (30% of the height) and 0.72 mm in '
            '(1:2). It also clears elephant\'s foot. The top edges stay sharp.',
        ],
        boards=[],
        fits=[dict(board='Bowtie key, 0.5 mm interference (earlier geometry)',
                   print='printed key and tiles; printer and material not recorded', result='fail',
                   date='2026-12-29', ref='https://github.com/Q-Bot2021/BowTieBench/issues/14#issuecomment-8208394085',
                   note='a little too much interference', superseded=True),
              dict(board='Bowtie key, 0.1 mm interference (earlier geometry)',
                   print='printed key and tiles; printer and material not recorded', result='pass',
                   date='2026-12-30', ref='https://github.com/Q-Bot2021/BowTieBench/issues/20#issuecomment-8236929343',
                   note='fits, but a little less interference was wanted', superseded=True)],
        proof_note='The 0.5 mm interference key was a little too tight in print '
                   '(<a href="https://github.com/Q-Bot2021/BowTieBench/issues/14">#14</a>). The 0.1 mm key fitted, but '
                   'a little less interference was wanted, so it is now 0.05 mm '
                   '(<a href="https://github.com/Q-Bot2021/BowTieBench/issues/20">#20</a>). The 0.05 mm key has not '
                   'been printed yet. ',
        print_notes=[
            'Print flat, with the chamfered face on the bed, and no supports.',
            'Tap the key home with a soft mallet or press it in with a flat block.',
            'If the key is too tight or too loose, change <code>key_interference</code> in '
            '<code>mechanical/lib/bench.py</code> and re-export <code>dovetail_key</code>. The sockets do not change.',
        ],
        history='A key printed with 0.4 mm total clearance fell out. A later reprint was also too small, so the key '
                'was made 0.5 mm larger than the socket pair on every side, with a 1:2 lead-in chamfer on the bottom '
                'edges. That key printed a little too tight. A 0.1 mm key fitted, but a little less was wanted, so the interference is '
                'now 0.05 mm (0.025 mm per face).',
    ),
    'esp32_devkitc_32e': dict(
        nav='ESP32-DevKitC-32E',
        short='ESP32 radio',
        kind='Tile + cover',
        headline='A radio tile that takes the DevKitC either way up',
        lead='The same tile and cover hold an <b>ESP32-DevKitC-32E</b> pins-down, into Dupont housings, or pins-up '
             'for jumper wires.',
        features=[
            'Reversible: one tile and one cover fit both orientations. The board datum (pad A) is the same either way.',
            'Pins-down: a 28 mm gallery under the board fits the header plastic, a 14.5 mm Dupont housing and the '
            'wire bend.',
            'Pins-up: a shield pocket and a USB pad carry the module and the micro-USB shell.',
            'The cover has open access lanes along both pin rows, so you can rewire it without removing the cover.',
            'Connector designators and corner pin numbers are debossed 0.01 mm into the cover, ready for a second '
            'colour.',
            'The two south cover screws sit low, more than 15 mm from the antenna.',
        ],
        boards=[dict(board='Espressif ESP32-DevKitC-32E', pn='ESP32-DEVKITC-32E',
                     size='27.94 x 48.26 mm PCB (54.30 mm over the antenna), 38 pins',
                     source='Espressif board outline (DXF)',
                     link='https://www.espressif.com/en/products/devkits/esp32-devkitc', digikey='1965-ESP32-DEVKITC-32E-ND')],
        fits=[dict(FIT_2026_12_29, board='Espressif ESP32-DevKitC-32E')],
        print_notes=['Print the tile flat on its underside.', 'Print the cover top face down.'],
    ),
    'nucleo_h723zg': dict(
        nav='NUCLEO-H723ZG',
        short='Nucleo-144',
        kind='Tile + cover',
        headline='A 2 x 4 tile and labelled cover for the NUCLEO-H723ZG',
        lead='The board stands <b>10 mm</b> above the tile so the Zio connector tails clear the floor. The cover '
             'labels every connector.',
        features=[
            'Four printed columns support the board on M2 screws. Each M2 insert is pressed into the floor from '
            'below, because no hole has room for an insert boss.',
            'H3 is a locating pin with no screw: solder bridge SB64 limits that support to 4.0 mm.',
            'The cover clears the tallest top-side part (8.56 mm) by 10 mm and screws to four M3 floor bosses.',
            'The cover footprint stays clear of every dovetail socket, so keys fit with the cover on.',
            'Connector and jumper designators are debossed into the cover.',
        ],
        boards=[dict(board='ST NUCLEO-H723ZG', pn='NUCLEO-H723ZG (MB1364 E01)', size='70.00 x 133.34 mm PCB',
                     source='ST CAD resources (pick-and-place, ODB++, STEP)',
                     link='https://www.st.com/en/evaluation-tools/nucleo-h723zg.html', digikey='497-NUCLEO-H723ZG-ND')],
        fits=[dict(FIT_2026_12_29, board='ST NUCLEO-H723ZG')],
        print_notes=['Print the tile flat on its underside.', 'Print the cover top face down.',
                     'Press the M2 inserts in from the underside of the floor.'],
    ),
    'arduino_uno_r3': dict(
        nav='Arduino UNO R3',
        short='Arduino UNO',
        kind='Tile',
        headline='An open tile for the Arduino UNO R3',
        lead='The board is turned so the <b>USB-B and DC jack face east</b>, out of the bench. It has no cover: '
             'wire it from its headers.',
        features=[
            'Four printed columns support the board on M2 x 14 screws into inserts pressed in from below.',
            'The columns are relieved 0.3 mm around the DC-jack tails. The assembly check found the tails '
            'intersecting a column in the original BAH design.',
            'The board uses its four mounting holes.',
        ],
        boards=[dict(board='Arduino UNO R3', pn='A000066', size='68.58 x 53.34 mm PCB',
                     source='Arduino A000066 CAD files (UNO-TH_Rev3e.brd)',
                     link='https://store.arduino.cc/products/arduino-uno-rev3', digikey='A000066')],
        fits=[dict(FIT_2026_12_29, board='Arduino UNO R3')],
        print_notes=['Print flat on its underside.', 'Press the M2 inserts in from the underside of the floor.'],
    ),
    'adafruit_938_oled': dict(
        nav='Adafruit 938 OLED',
        short='OLED stand',
        kind='Tile + bezel',
        headline='An inclined stand and bezel for the Adafruit 938 OLED',
        lead='The display leans back at <b>72&deg;</b> and faces the viewer. The bezel frames the glass and labels '
             'the header pins.',
        features=[
            'A 6 mm plate is inclined 72&deg; from horizontal, with the display facing south.',
            'The board sits 4 mm off the plate, which clears the 2.9 mm STEMMA QT sockets.',
            'Four M2 screws pass through the bezel and the board into inserts pressed into the back of the plate.',
            'The bezel stops below the header and carries the JP2, pin 1 and pin 8 markings.',
        ],
        boards=[dict(board='Adafruit monochrome 1.3" 128x64 OLED', pn='Adafruit 938', size='35.56 x 33.02 mm PCB',
                     source='Adafruit board file', link='https://www.adafruit.com/product/938', digikey='1528-1512-ND')],
        fits=[dict(FIT_2026_12_29, board='Adafruit monochrome 1.3" 128x64 OLED')],
        print_notes=['Print the tile flat on its underside. The inclined plate needs no supports.',
                     'Print the bezel face down.'],
    ),
    'sparkfun_prt12615_breadboard': dict(
        nav='Breadboard 830 position 63x10 SparkFun',
        short='Full breadboard',
        kind='Tile',
        headline='A 4 x 2 pocket for a full-size breadboard',
        lead='A <b>SparkFun PRT-12615</b> drops into an open-top pocket. Every row and rail stays reachable.',
        features=[
            'The pocket is 166.5 x 56.0 mm for a 165.1 x 54.29 mm board. Vendors vary from 53.3 to 56.5 mm wide, '
            'so measure your board and edit <code>BB_POCKET</code>.',
            'A 3 mm rim rises 5 mm above the tile top.',
            'The 6.5 mm dovetail lobes keep every key path clear of the board. The 165.1 mm body leaves 7.45 mm.',
            'The adhesive backing is optional.',
        ],
        boards=[dict(board='Breadboard 830 position 63x10 SparkFun', pn='PRT-12615', size='165.10 x 54.29 x 9.68 mm',
                     positions='63 rows x 10 columns (630) + 4 rails x 50 (200)',
                     source='SparkFun product dimensions', link='https://www.sparkfun.com/products/12615', digikey='1568-12615-ND')],
        fits=[dict(FIT_2026_12_29, board='Breadboard 830 position 63x10 SparkFun')],
        print_notes=['Print flat on its underside.',
                     'The tile is 179.6 mm long, which fits a 180 mm bed with no margin. Check the print area '
                     'first.'],
    ),
    'elegoo_30row_breadboard': dict(
        nav='Breadboard 400 position 30x10 ELEGOO',
        short='Half breadboard',
        kind='Tile',
        headline='A 3 x 2 pocket for the ELEGOO 30-row A-J breadboard',
        lead='The <b>ELEGOO 400-point</b> half-size breadboard drops into an open pocket with finger notches to '
             'lift it out.',
        features=[
            'The pocket is 85.0 x 56.0 mm: the published 84 x 55 mm board plus 0.5 mm per side.',
            'A 4 mm rim rises 5 mm above the tile top. The board stands 3 mm proud of the rim.',
            'Clip reliefs 1.5 mm deep and 70 mm long in the long rims are for the joining clips. They are not '
            'yet checked against a real board.',
            'Two R9 finger notches in the long rims let you lift the board out.',
            'It uses 3 x 2 cells, not 2 x 2. An 84 mm board would cross the socket key paths in a 90 mm tile, '
            'which leaves a 76 mm free band.',
        ],
        boards=[dict(board='Breadboard 400 position 30x10 ELEGOO', pn='ELEGOO 400-point',
                     positions='30 rows x 10 columns (300) + 4 rails x 25 (100)',
                     size='84 x 55 x 8 mm (published)', source='ELEGOO listing; not yet measured',
                     link=None)],
        fits=[dict(FIT_2026_12_29, board='Breadboard 400 position 30x10 ELEGOO')],
        print_notes=['Measure your board with callipers before a long print, then edit <code>ELG_POCKET</code> '
                     'if needed.', 'Print flat on its underside.'],
        research='docs/research/elegoo-400-breadboard.md',
    ),
    'usb_logic_analyzer_8ch': dict(
        nav='USB logic analyzer 24MHz 8CH',
        short='Logic analyzer',
        kind='Tile',
        headline='A 2 x 1 cradle for a USB logic analyzer',
        lead='The common <b>24 MHz 8-channel USB logic analyzer</b>, a Saleae Logic clone in a black case, sits '
             'on 2 mm foam tape in an open-ended cradle. The USB plug and the probe cable stay connected.',
        features=[
            'Sized from the measured case: 49 x 27.65 x 14.2 mm, plus a 2 x 5 box header 20.3 mm wide and 8.8 mm '
            'thick that protrudes 7.2 mm. The cradle is 49.8 x 28.45 mm: 0.4 mm clearance per side '
            '(<code>LA_CLR</code>). Case plus header is centred on the tile.',
            'Stick the case down with 2 mm double-sided foam tape (<code>LA_TAPE</code>). The case then sits '
            '2 mm above the floor and the 6 mm walls still cover 4 mm of its sides.',
            'Two 3 mm side walls sit between the north and south sockets. Four corner posts stop the case '
            'sliding. They reach only 2.2 mm in from the case sides.',
            'Both ends stay open. In CAD the header shroud clears the posts by 1.5 mm each side, a mated IDC plug '
            'by 3.5 mm and a mini-USB plug overmold by 5.3 mm.',
            'No screws and no cover.',
        ],
        boards=[dict(board='USB logic analyzer 24MHz 8CH', pn='Saleae Logic clone (CY7C68013A)',
                     size='49 x 27.65 x 14.2 mm + 7.2 mm box header',
                     source='maintainer measurement, 2026-12-30 (issue #18)',
                     link='https://www.amazon.com/dp/B0HFG89V92')],
        fits=[],
        print_notes=['Print flat on its underside.',
                     'Cut the foam tape a little smaller than the case floor so it does not touch the walls.',
                     'These STL and STP files were exported with OpenCascade from the same build operations as the '
                     'Fusion script, which reproduces Fusion\'s volumes. A Fusion re-export is still pending.'],
    ),
    **{f'cable_street_{n}x1': cable_street(n) for n in range(1, 5)},
    'cable_street_cross': cable_street(1, junction=True),
    'cable_clip': dict(
        nav='Cable clips',
        short='Snap-in clips for the street slot, 4 to 12 mm bundles',
        kind='Clip',
        headline='Cable clips for the 45° street slot',
        lead='Five clips, one per bundle size from 4 to 12 mm. Each one snaps into any cable street slot, and its '
             'barbs hook under the 45&deg; lip chamfers.',
        features=[
            'A closed loop holds the bundle. Its bottom is split into two legs; pushed into the 6.2 mm opening, the '
            'lead-in ramps close the legs and the barbs spring out 1.2 mm under each lip.',
            'The barb faces are cut at 45&deg;, parallel to the lip chamfers and 0.14 mm clear of them, so the clip '
            'seats without rattling and pulls out with a firm tug.',
            'The 12 mm shoulder sits on the tile top. The feet stop 0.2 mm above the slot floor.',
            'Thread the cables through the loop before you clip it in.',
            'Extrusion clips with flat-topped barbs, such as Ravenex&rsquo;s '
            '<a href="https://www.thingiverse.com/thing:4612080">2020 cable clips</a>, do not fit: the 45&deg; '
            'chamfers leave no flat ledge for them.',
        ],
        boards=[], fits=[],
        cad_note=('The clips pass the CAD checks only: every size fits inside the slot section with no interference '
                  'and hooks 1.2 mm under each lip.'),
        hw_note='The clips hold cables, not a board. Physical fit and pull-out force have not been recorded.',
        buy_note='snap into any street slot',
        size_note='fits every street slot',
        drawing_title='Clip in the slot',
        print_notes=['Print flat on the loop face, as exported, with no supports: the legs flex along the layers.',
                     'Print one clip and test it in a street before printing a set.',
                     'PETG springs back better than PLA if the legs crack.'],
    ),
}

# Navigation tree: (slug, title, children). Module pages are added under 'catalogue' by build_site.py.
NAV = [
    ('index', 'Home', []),
    ('spec', 'Specification', [('interface', 'Script interface', [])]),
    ('catalogue', 'Module catalogue', []),
    ('printing', 'Printing and assembly', []),
    ('contributing', 'Contributing', [('checks', 'Release checks', [])]),
]
