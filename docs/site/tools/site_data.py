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

# The module catalogue as a tree: (slug, title, blurb, members). A member is a module id, or ('alias', module id,
# title) to list a module a second time where another board family also fits it (it keeps one page).
CATEGORIES = [
    ('cat-joint', 'Joint', 'The bowtie key that joins any two tiles.', ['dovetail_key']),
    ('cat-raspberry-pi', 'Raspberry Pi', 'Raspberry Pi boards from the Pi 3 on: Model B, A+, Zero and Pico.',
     ['raspberry_pi_b', 'raspberry_pi_3a_plus', 'raspberry_pi_zero', 'raspberry_pi_pico']),
    ('cat-arduino', 'Arduino', 'Arduino boards Arduino sells now, one tile per footprint.',
     ['arduino_uno_r3', 'arduino_mega', 'arduino_nano', 'arduino_nano_33_iot', 'arduino_micro', 'arduino_mkr']),
    ('cat-esp32', 'ESP32', 'Espressif DevKits and Adafruit ESP32 boards.',
     ['esp32_devkitc_32e', 'esp32_devkitc_cradle', 'esp32_s3_devkitc_1', 'esp32_c6_devkitc_1', 'esp32_c6_devkitm_1', 'esp32_c5_devkitc_1',
      'esp32_c3_devkitm_1', 'esp32_devkitm_1', 'adafruit_feather', 'adafruit_qt_py',
      ('alias', 'arduino_uno_r3', 'Adafruit Metro ESP32-S3 / S2 (UNO tile)')]),
    ('cat-other-sbc', 'Other SBC', 'Single-board computers stocked by Micro Center, other than Raspberry Pi.',
     ['beaglebone_black', 'lattepanda_3_delta', ('alias', 'raspberry_pi_b', 'Libre Computer boards (Pi B tile)')]),
    ('cat-jetson', 'NVIDIA Jetson', 'NVIDIA Jetson developer kits, measured from NVIDIA\u2019s own STEP models. '
     'The AGX Orin, Xavier NX and original Nano kits follow once their CAD is checked.',
     ['jetson_orin_nano', 'jetson_agx_thor']),
    ('cat-duet3', 'Duet 3', 'Duet 3 main boards, CAN expansion boards and the Scanning Z Probe, from Duet3D\u2019s '
     'open KiCad files and drawings. Expansions that plug straight onto a main board (Mini 2+, Mini 2XD), the tool '
     'boards and the accelerometer need no tile.',
     ['duet3d_100x123', 'duet3_mb6hc', 'duet3_mb6xd', 'duet3_exp3hc', 'duet3_exp1hcl', 'duet3_exp1xd',
      'duet3_tool_distribution', 'duet3_szp']),
    ('cat-duet2', 'Duet 2', 'Duet 2 controllers and the boards around them. The Duet 2 WiFi, Ethernet and Maestro '
     'and the DueX5 / DueX2 share the Duet 3 Mini 5+ footprint and its tile. Daughterboards that plug onto a main '
     'board (PT100, thermocouple, Maestro dual-driver) need no tile; the Smart Effector and filament monitors mount '
     'on the printer.',
     [('alias', 'duet3d_100x123', 'Duet 2 WiFi / Ethernet (100 x 123 tile)'),
      ('alias', 'duet3d_100x123', 'Duet 2 Maestro (100 x 123 tile)'),
      ('alias', 'duet3d_100x123', 'DueX5 / DueX2 (100 x 123 tile)'),
      'duet2_expansion_bob', 'duet_ir_probe']),
    ('cat-duet-displays', 'PanelDue and DuetScreen', 'Duet3D touch displays on inclined stands: the PanelDue with the '
     'separate controller (4.3", 5", 7"), the integrated PanelDue 5i and 7i, and the DuetScreen 7.',
     ['paneldue_43', 'paneldue_5', 'paneldue_7', 'paneldue_5i', 'paneldue_7i', 'duetscreen_7']),
    ('cat-other-mcu', 'Other microcontrollers', 'Microcontroller boards from other makers.', ['nucleo_h723zg']),
    ('cat-ui', 'UI and displays', 'Displays and controls.', ['adafruit_938_oled']),
    ('cat-pi-displays', 'Raspberry Pi displays', 'DSI touch displays on inclined stands, each carrying a Raspberry Pi '
     'on its back. The 7" Touch Display 2 follows once Raspberry Pi publishes its drawing.',
     ['rpi_touch_display_2_5', 'hosyond_dsi_5', 'hosyond_dsi_7']),
    ('cat-sensors', 'Air quality sensors', 'The sensors of the Air Quality Monitor bench. Its Raspberry Pi 4, ESP32-S3 TFT Feather, '
     'breadboard and STEMMA QT hub use the tiles listed here and under their own families.',
     ['adafruit_5190_scd41', 'sensirion_sen55', 'dfrobot_sen0466',
      ('alias', 'raspberry_pi_b', 'Raspberry Pi 4 Model B (Pi B tile)'),
      ('alias', 'adafruit_feather', 'Adafruit ESP32-S3 Reverse TFT Feather (Feather tile)'),
      ('alias', 'adafruit_64_breadboard', 'Adafruit half-size breadboard'),
      ('alias', 'adafruit_5625_qt_hub', 'Adafruit STEMMA QT 5 Port Hub')]),
    ('cat-prototyping', 'Prototyping', 'Breadboards.',
     ['sparkfun_prt12615_breadboard', 'elegoo_30row_breadboard', 'adafruit_64_breadboard']),
    ('cat-test', 'Test equipment', 'Bench instruments.', ['usb_logic_analyzer_8ch']),
    ('cat-connectivity', 'Connectivity', 'USB hubs, I2C hubs and other bench connectivity.',
     ['rshtech_rsh_a37s', 'adafruit_5625_qt_hub']),
    ('cat-cable-streets', 'Cable streets', 'Straight runs, junctions and the clips that hold cables in their slots.',
     ['cable_street_1x1', 'cable_street_2x1', 'cable_street_3x1', 'cable_street_4x1', 'cable_street_cross',
      'cable_clip']),
]

# Order of the module pages in the navigation tree and the catalogue.
MODULE_ORDER = [m for _, _, _, ms in CATEGORIES for m in ms if isinstance(m, str)]

# How far a listed board's fit is checked (the module page shows it per board):
#   'pass'  the reference board model sits in the tile in CAD with no interference (the default)
#   'holes' / 'rows'  its mounting holes / pin rows match the official CAD files; its parts are not modelled
# A maker's form-factor claim is not enough: a board is listed on a tile only once its CAD is checked against it
# (tests/test_site.py: test_every_listed_board_fits_as_printed); otherwise it gets its own tile.
CAD_CHECK = {'pass': ('ok', 'pass'), 'holes': ('ok', 'holes match'), 'rows': ('ok', 'pin rows match')}


def brd(board, pn, size, source, link=None, digikey=None, cad='pass', **kw):
    """A board a module takes. digikey: a DigiKey or manufacturer part number (the page links a DigiKey search)."""
    return dict(board=board, pn=pn, size=size, source=source, link=link, digikey=digikey, cad=cad, **kw)


STANDOFF_FEATURES = [
    'Printed &Oslash;{col} mm columns carry the board on its mounting holes. {size} inserts press into the floor from '
    'below, and {size} screws go down through the board into them.',
    'The board and everything that overhangs it stay clear of every socket, so keys drop in from above.',
    'The board screws down through its own mounting holes, so it cannot lift or slide.',
]
COVER_FEATURES = [
    'An <b>optional cover</b>, like the Nucleo cover, sits 1 mm above the tallest part. Its skirt and plate are open '
    'over every connector, so each one stays reachable with the cover on.',
    'The cover stands on the PCB, not the tile: its tubes land round the mounting holes and longer M2 screws '
    'go through the cover and the board into the same inserts. The skirt floats 0.3 mm above the tile.',
    'Without the cover, use the short board screws and every connector is open.',
]
CRADLE_FEATURES = [
    'The board sits pins down on two rails 28 mm above the tile. Under every pin there is room for the header plastic, '
    'a Dupont housing and the wire bend.',
        'The rails touch the PCB underside beside the header strips and locate the strips sideways. Below the strips '
    'they step back at 45&deg;, so a housing fits on every pin and nothing overhangs when printed.',
    'The board and its clamps stay clear of every socket, so keys drop in from above.',
]
CLAMP_FEATURES = [
    '<b>Snap clamps</b> at both PCB ends hold it down: flexible posts with a 45&deg; lead-in and a 0.5 mm lip '
    'over the PCB top. Press the board in and it clicks home; spread a post to lift it out.',
    'The clamps stand between the header solder joints and clear of the USB and module overhangs: nothing rests '
    'on a solder joint. The lip is a 0.5 mm flat overhang, about one extrusion width, so it prints clean.',
    'Every contact face, rails to strips and clamps to PCB ends and top, is line-to-line with the nominal board: '
    'no wiggle room, and no compression on the board.',
    'Each post stands free from a 5 mm web to its lip, 1 mm clear of the rails and spine so the print cannot '
    'fuse it to them. It springs aside under about 1.4 N; bending its lip clear strains the root about 0.3 %, '
    'across the layer lines, against about 2 % for PLA layer bonds.',
]
SCREW_CRADLE_FEATURES = [
    'The board screws down through its four mounting holes into M2 inserts pressed into the tops of printed '
    'columns, so it cannot lift or slide.',
    'The rails clear the strips by 0.15 mm per side; the screws locate the board.',
]


def standoff_features(size='M2'):
    """The shared standoff-tile features for a screw size (the column grows with it: bench.COL_OD)."""
    col = {'M2': '4', 'M2.5': '5', 'M3': '6', 'M4': '8.5'}[size]
    text = STANDOFF_FEATURES[0].format(col=col, size=size)
    return [text] + STANDOFF_FEATURES[1:]


def family(nav, short, headline, lead, boards, style, extra=(), print_notes=None, retain='clamp', cover=False,
           size='M2', **kw):
    """A board-family module entry: the style's shared features follow the module's own. The first board is the
    module's CAD reference model, so its check is a full pass.
    retain: how a cradle holds its board ('clamp' or 'screws'); style 'standoff+cover' (or cover=True): a standoff
    tile with an optional cover."""
    boards[0]['cad'] = 'pass'
    if style == 'standoff+cover':
        style, cover = 'standoff', True
    if style == 'standoff':
        feats = list(extra) + standoff_features(size) + (COVER_FEATURES if cover else [])
        notes = print_notes or ['Print flat on its underside, with no supports.',
                                f'Press the {size} inserts in from the underside of the floor.']
        if cover:
            notes = notes + ['Print the cover top face down. The skirt openings need no supports.']
        kind = 'Tile + cover' if cover else 'Tile'
    else:
        feats = list(extra) + CRADLE_FEATURES + (CLAMP_FEATURES if retain == 'clamp' else SCREW_CRADLE_FEATURES)
        notes = print_notes or (['Print flat on its underside, with no supports. The rails and clamp posts print '
                                 'upright; the lip lead-ins are 45&deg;.'] if retain == 'clamp' else
                                ['Print flat on its underside, with no supports. The rails and columns print upright.',
                                 'Press the M2 inserts into the column tops from above.'])
        kind = 'Cradle'
    return dict(nav=nav, short=short, kind=kind, headline=headline, lead=lead, features=feats, boards=boards,
                fits=[], print_notes=notes, retain='cover' if cover else ('screws' if style == 'standoff' else retain),
                **kw)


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
             'and <b>presses in: it is 0.075 mm larger than its socket pair on every side</b>.',
        features=[
            'One key per shared cell edge. Any tile joins any other tile on the 45 mm grid.',
            'Every key face sits 0.0375 mm outside its socket face: both flanks and both ends. The key is 13.675 mm '
            'long in a 13.6 mm socket pair, and 0.075 mm wider than the sockets across the flanks.',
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
                   note='fits, but a little less interference was wanted', superseded=True),
              dict(board='Bowtie key, 0.05 mm interference (earlier geometry)',
                   print='printed key and tiles; printer and material not recorded', result='fail',
                   date='2027-01-01', ref='https://github.com/Q-Bot2021/BowTieBench/issues/38',
                   note='owner: "insufficient clearance"', superseded=True)],
        proof_note='The 0.5 mm interference key was a little too tight in print '
                   '(<a href="https://github.com/Q-Bot2021/BowTieBench/issues/14">#14</a>). The 0.1 mm key fitted, but '
                   'a little less interference was wanted '
                   '(<a href="https://github.com/Q-Bot2021/BowTieBench/issues/20">#20</a>). The 0.05 mm key then '
                   'did not fit as wanted (\u201cinsufficient clearance\u201d), so it is now 0.075 mm, halfway between the two '
                   '(<a href="https://github.com/Q-Bot2021/BowTieBench/issues/38">#38</a>). The 0.075 mm key has not '
                   'been printed yet. ',
        print_notes=[
            'Print flat, with the chamfered face on the bed, and no supports.',
            'Tap the key home with a soft mallet or press it in with a flat block.',
            'If the key is too tight or too loose, change <code>key_interference</code> in '
            '<code>mechanical/lib/bench.py</code> and re-export <code>dovetail_key</code>. The sockets do not change.',
        ],
        history='A key printed with 0.4 mm total clearance fell out. A later reprint was also too small, so the key '
                'was made 0.5 mm larger than the socket pair on every side, with a 1:2 lead-in chamfer on the bottom '
                'edges. That key printed a little too tight. A 0.1 mm key fitted, but a little less was wanted. A 0.05 mm key '
                'then did not fit as wanted, so the interference is now 0.075 mm (0.0375 mm per face), halfway '
                'between the last two.',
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
        nav='Arduino UNO R3 / R4 (UNO footprint)',
        short='Arduino UNO',
        kind='Tile',
        headline='An open tile for every board on the Arduino UNO footprint',
        lead='The board is turned so the <b>USB and DC jack face east</b>, out of the bench. It has no cover: '
             'wire it from its headers. Any board with the UNO\'s four holes fits: UNO R3 and R4, Leonardo, Zero and '
             'the Adafruit Metro ESP32-S3 and S2.',
        features=[
            'Four printed columns support the board on M2 x 14 screws into inserts pressed in from below.',
            'The columns are relieved 0.3 mm around the DC-jack tails. The assembly check found the tails '
            'intersecting a column in the original BAH design.',
            'The board uses its four mounting holes, on the UNO pattern every board below shares.',
        ],
        boards=[dict(board='Arduino UNO R3', pn='A000066', size='68.58 x 53.34 mm PCB',
                     source='Arduino A000066 CAD files (UNO-TH_Rev3e.brd)',
                     link='https://store.arduino.cc/products/arduino-uno-rev3', digikey='A000066'),
                brd('Arduino UNO R4 Minima', 'ABX00080', '68.58 x 53.34 mm PCB, USB-C',
                    'Arduino ABX00080 CAD files: holes match the UNO R3', 'https://docs.arduino.cc/hardware/uno-r4-minima/',
                    'ABX00080', cad='holes'),
                brd('Arduino UNO R4 WiFi', 'ABX00087', '68.58 x 53.34 mm PCB, USB-C',
                    'Arduino ABX00087 CAD files (drill file): holes match the UNO R3',
                    'https://docs.arduino.cc/hardware/uno-r4-wifi/', 'ABX00087', cad='holes'),
                brd('Arduino UNO R3 SMD', 'A000073', '68.58 x 53.34 mm PCB',
                    'Arduino A000073 CAD files: holes match the UNO R3', 'https://docs.arduino.cc/hardware/uno-rev3-smd/',
                    'A000073', cad='holes'),
                brd('Arduino Leonardo', 'A000057', '68.58 x 53.34 mm PCB',
                    'Arduino A000057 CAD files: holes match the UNO R3', 'https://docs.arduino.cc/hardware/leonardo/',
                    'A000057', cad='holes'),
                brd('Arduino Zero', 'ABX00003', '68.58 x 53.34 mm PCB',
                    'Arduino ABX00003 CAD files: holes match the UNO R3', 'https://docs.arduino.cc/hardware/zero/',
                    'ABX00003', cad='holes'),
                brd('Arduino UNO Q', 'ABX00162', '68.58 x 53.34 mm PCB, bottom-side connectors',
                    'Arduino ABX00162 CAD files: holes match the UNO R3 (board file turned 90 degrees). Its bottom '
                    'parts stay under 2 mm, below the 6 mm columns, and its bottom connectors clear them by 2.9 mm',
                    'https://docs.arduino.cc/hardware/uno-q/', 'ABX00162', cad='holes'),
                brd('Adafruit Metro ESP32-S3', '5500', '68.58 x 53.34 mm PCB, USB-C',
                    'Adafruit Eagle files: the UNO hole pattern, board turned 180 degrees',
                    'https://www.adafruit.com/product/5500', 'Adafruit 5500', cad='holes'),
                brd('Adafruit Metro ESP32-S2', '4775', '68.58 x 53.34 mm PCB, USB-C',
                    'Adafruit Eagle files: the UNO hole pattern, board turned 180 degrees',
                    'https://www.adafruit.com/product/4775', 'Adafruit 4775', cad='holes')],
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
            'Two snap clamps stand in slots through the end rims and hold the board down. Pads on the long '
            'walls hold its nominal 54.29 mm width line-to-line: no wiggle room and no compression.',
            'Each 1.2 mm clamp post sinks 4.5 mm into a well in the floor, so it stands free for 14 mm and '
            'springs aside under about 3 N.',
            'The adhesive backing is optional: the clamps retain the board.',
        ],
        boards=[dict(board='Breadboard 830 position 63x10 SparkFun', pn='PRT-12615', size='165.10 x 54.29 x 9.68 mm',
                     positions='63 rows x 10 columns (630) + 4 rails x 50 (200)',
                     source='SparkFun product dimensions', link='https://www.sparkfun.com/products/12615', digikey='1568-12615-ND')],
        fits=[dict(FIT_2026_12_29, board='Breadboard 830 position 63x10 SparkFun', superseded=True)],
        proof_note='The pocket fitted in print (2026-12-29). The tile now adds wall pads and end snap clamps '
                   '(ticket 26), so it needs a new print and trial fit. ',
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
            'Two snap clamps stand in slots through the end rims and hold the board down. Pads on the long '
            'walls hold its nominal 55 mm width line-to-line: no wiggle room and no compression.',
            'Each 1.2 mm clamp post sinks 4.5 mm into a well in the floor, so it stands free for 12.5 mm and '
            'springs aside under about 4 N.',
            'It uses 3 x 2 cells, not 2 x 2. An 84 mm board would cross the socket key paths in a 90 mm tile, '
            'which leaves a 76 mm free band.',
        ],
        boards=[dict(board='Breadboard 400 position 30x10 ELEGOO', pn='ELEGOO 400-point',
                     positions='30 rows x 10 columns (300) + 4 rails x 25 (100)',
                     size='84 x 55 x 8 mm (published)', source='ELEGOO listing; not yet measured',
                     link=None)],
        fits=[dict(FIT_2026_12_29, board='Breadboard 400 position 30x10 ELEGOO', superseded=True)],
        proof_note='The pocket fitted in print (2026-12-29). The tile now adds wall pads and end snap clamps '
                   '(ticket 26), so it needs a new print and trial fit. ',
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
             'in an open-ended cradle held by four snap clamps. The USB plug and the probe cable stay connected.',
        features=[
            'Sized from the measured case: 49 x 27.65 x 14.2 mm, plus a 2 x 5 box header 20.3 mm wide and 8.8 mm '
            'thick that protrudes 7.2 mm. The walls are line-to-line with the 27.65 mm case (<code>LA_CLR</code> = 0). '
            'Case plus header is centred on the tile.',
            'Two 3 mm side walls sit between the north and south sockets. Four snap clamps, one at each case '
            'corner, hold the case ends and top line-to-line: no wiggle room and no compression.',
            'The 1.6 mm clamp posts sink 4.5 mm into wells in the floor, so each stands free for 20.5 mm: '
            'it springs aside under about 3 N at 0.46 % root strain.',
            'The clamps are sized for the case on 2 mm foam tape (<code>LA_TAPE</code>). The tape is optional, '
            'but without it fit a 2 mm shim so the lips meet the case top.',
            'Both ends stay open. The clamps beside the header reach in only 2.6 mm, clear of the shroud, a '
            'mated IDC plug and a mini-USB plug overmold.',
        ],
        boards=[dict(board='USB logic analyzer 24MHz 8CH', pn='Saleae Logic clone (CY7C68013A)',
                     size='49 x 27.65 x 14.2 mm + 7.2 mm box header',
                     source='maintainer measurement, 2026-12-30 (issue #18)',
                     link='https://www.amazon.com/dp/B0HFG89V92')],
        fits=[],
        print_notes=['Print flat on its underside.',
                     'Cut the foam tape a little smaller than the case floor so it does not touch the walls.',
                     'Press the case down between the clamps until the lips click over its top.'],
    ),
    'rshtech_rsh_a37s': dict(
        nav='RSHTECH RSH-A37S USB hub',
        short='RSHTECH USB hub',
        kind='Tile',
        headline='A 4 x 2 cradle for the RSHTECH RSH-A37S USB hub',
        lead='The <b>RSHTECH RSH-A37S</b> 7-port powered USB 3.0 hub sits ports-up, with its USB upstream '
             'and 12 V inputs facing out of the cradle. A removable H-frame clamp holds it down; no tape.',
        features=[
            'End stops at the corners resist cable pull. Both short ends are open between the stops for connectors.',
            'Two 8 mm straps cross the full case width within 8.5 mm of each end, clear of the top ports. Each strap '
            'screws to a tower on both sides of the case, and a spine south of the case ties them into one part.',
            'The towers stop exactly at the case top, so the tightened straps touch it line-to-line: no wiggle '
            'room and no compression. The side guides and corner stops touch the measured case line-to-line too.',
            'The side strip uses the same clip interface as the cable street tiles.',
            RAIL_FEATURE,
        ],
        boards=[brd('RSHTECH 7-port powered USB 3.0 hub', 'RSH-A37S', '140 x 47.5 x 25 mm case',
                    'Owner measurements; Amazon UK ASIN B083QJ87JJ identifies the model and port layout',
                    'https://www.amazon.co.uk/dp/B083QJ87JJ')],
        fits=[],
        print_notes=['Print the tile and clamp flat with supports off.',
                     'Press four M3 heat-set inserts into the tower tops. Place the hub ports-up and secure the clamp '
                     'with four M3 x 10 screws. Undo the screws to lift out the hub.',
                     'Check that the end straps clear the first and last ports, and test plug clearance on the first '
                     'print.'],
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

PI_DRAW = 'https://datasheets.raspberrypi.com/'
ESP_GUIDE = 'https://docs.espressif.com/projects/esp-dev-kits/en/latest/'
ARD = 'https://docs.arduino.cc/hardware/'

MODULES.update({
    'raspberry_pi_b': family(
        'Raspberry Pi 5 / 4B / 3B+ / 3B', 'Pi Model B', 'One tile for every 85 x 56 mm Raspberry Pi Model B',
        'The <b>Raspberry Pi 5, 4 Model B, 3 Model B+ and 3 Model B</b> share the 85 &times; 56 mm outline and the '
        '58 &times; 49 mm hole pattern. So do the Libre Computer boards listed below. The USB and Ethernet end faces '
        'east.',
        [brd('Raspberry Pi 5', 'SC1111 (4 GB)', '85 x 56 mm PCB', 'Raspberry Pi 5 mechanical drawing',
             PI_DRAW + 'rpi5/raspberry-pi-5-mechanical-drawing.pdf', 'SC1111'),
         brd('Raspberry Pi 4 Model B', 'SC0193 (4 GB)', '85 x 56 mm PCB', 'Raspberry Pi 4 Model B mechanical drawing',
             PI_DRAW + 'rpi4/raspberry-pi-4-mechanical-drawing.pdf', 'SC0193', cad='holes'),
         brd('Raspberry Pi 3 Model B+', 'SC0073', '85 x 56 mm PCB', 'Raspberry Pi 3 Model B+ mechanical drawing',
             PI_DRAW + 'rpi3/raspberry-pi-3-b-plus-mechanical-drawing.pdf', 'SC0073', cad='holes'),
         brd('Raspberry Pi 3 Model B', 'SC0022', '85 x 56 mm PCB', 'Raspberry Pi 3 Model B mechanical drawing',
             PI_DRAW + 'rpi3/raspberry-pi-3-b-mechanical-drawing.pdf', 'SC0022', cad='holes'),
         brd('Libre Computer Le Potato', 'AML-S905X-CC', '84 x 56 mm PCB', 'Libre Computer STEP model: Pi B hole pattern',
             'https://libre.computer/products/aml-s905x-cc/', 'AML-S905X-CC', cad='holes'),
         brd('Libre Computer Sweet Potato', 'AML-S905X-CC-V2', '85 x 56 mm PCB',
             'Libre Computer STEP model: Pi B hole pattern', 'https://libre.computer/products/aml-s905x-cc-v2/',
             'AML-S905X-CC-V2', cad='holes'),
         brd('Libre Computer Tritium', 'ALL-H3-CC', '84 x 56 mm PCB', 'Libre Computer STEP model: Pi B hole pattern',
             'https://libre.computer/products/all-h3-cc/', 'ALL-H3-CC', cad='holes'),
         brd('Libre Computer Renegade', 'ROC-RK3328-CC', '85 x 56 mm PCB',
             'Libre Computer STEP model: Pi B hole pattern', 'https://libre.computer/products/roc-rk3328-cc/',
             'ROC-RK3328-CC', cad='holes'),
         brd('Libre Computer Alta', 'AML-A311D-CC', '85 x 56 mm PCB', 'Libre Computer STEP model: Pi B hole pattern',
             'https://libre.computer/products/aml-a311d-cc/', 'AML-A311D-CC', cad='holes'),
         brd('Libre Computer Solitude', 'AML-S905D3-CC', '85 x 56 mm PCB',
             'Libre Computer STEP model: Pi B hole pattern', 'https://libre.computer/products/aml-s905d3-cc/',
             'AML-S905D3-CC', cad='holes')],
        'standoff+cover',
        ['3 &times; 2 cells: the USB and Ethernet overhang makes the board 88 mm long, more than the 76 mm between two '
         'sockets on a 2-cell tile.',
         'The reference model is a Raspberry Pi 5. Its connector envelopes are approximate; the tile uses only the '
         'outline and the holes.']),
    'raspberry_pi_3a_plus': family(
        'Raspberry Pi 3 Model A+', 'Pi 3 A+', 'A 2 x 2 tile for the Raspberry Pi 3 Model A+',
        'The <b>Raspberry Pi 3 Model A+</b> is 65 &times; 56 mm on the Model B hole pattern. Its USB-A socket faces '
        'east.',
        [brd('Raspberry Pi 3 Model A+', 'SC0130', '65 x 56 mm PCB', 'Raspberry Pi 3 Model A+ mechanical drawing',
             PI_DRAW + 'rpi3/raspberry-pi-3-a-plus-mechanical-drawing.pdf', 'SC0130')],
        'standoff+cover'),
    'raspberry_pi_zero': family(
        'Raspberry Pi Zero / Zero W / Zero 2 W', 'Pi Zero', 'A tile for the 65 x 30 mm Raspberry Pi Zero boards',
        'The <b>Raspberry Pi Zero 2 W, Zero W and Zero</b> share the 65 &times; 30 mm outline and its four holes.',
        [brd('Raspberry Pi Zero 2 W', 'SC0510', '65 x 30 mm PCB', 'Raspberry Pi Zero 2 W mechanical drawing',
             PI_DRAW + 'rpizero2/raspberry-pi-zero-2-w-mechanical-drawing.pdf', 'SC0510'),
         brd('Raspberry Pi Zero W', 'SC0020', '65 x 30 mm PCB', 'Raspberry Pi Zero form factor (same outline and holes)',
             'https://www.raspberrypi.com/products/raspberry-pi-zero-w/', 'SC0020', cad='holes'),
         brd('Raspberry Pi Zero', 'SC0019', '65 x 30 mm PCB', 'Raspberry Pi Zero form factor (same outline and holes)',
             'https://www.raspberrypi.com/products/raspberry-pi-zero/', 'SC0019', cad='holes')],
        'standoff+cover',
        ['2 &times; 2 cells: a 30 mm board with its connectors is wider than the 30.7 mm between the north and south '
         'sockets of a 1-cell-deep tile.']),
    'raspberry_pi_pico': family(
        'Raspberry Pi Pico / Pico 2', 'Pico', 'A header cradle for the Raspberry Pi Pico family',
        'The <b>Pico, Pico W, Pico 2 and Pico 2 W</b> stand pins down on their headers, with a Dupont housing on every '
        'pin. Use the H and WH versions, or solder the headers pins down.',
        [brd('Raspberry Pi Pico 2 W', 'SC1633', '51 x 21 mm PCB, two 20-pin rows', 'Raspberry Pi Pico 2 W datasheet',
             PI_DRAW + 'picow/pico-2-w-datasheet.pdf', 'SC1633', cad='rows'),
         brd('Raspberry Pi Pico 2', 'SC1631', '51 x 21 mm PCB, two 20-pin rows', 'Raspberry Pi Pico 2 datasheet',
             PI_DRAW + 'pico/pico-2-datasheet.pdf', 'SC1631', cad='rows'),
         brd('Raspberry Pi Pico W', 'SC0918', '51 x 21 mm PCB, two 20-pin rows', 'Raspberry Pi Pico W datasheet',
             PI_DRAW + 'picow/pico-w-datasheet.pdf', 'SC0918', cad='rows'),
         brd('Raspberry Pi Pico', 'SC0915', '51 x 21 mm PCB, two 20-pin rows',
             'Raspberry Pi Pico datasheet, mechanical drawing', PI_DRAW + 'pico/pico-datasheet.pdf', 'SC0915')],
        'cradle',
        ['Its holes sit too close to the pin housings for an insert column, so it is clamped beside them.']),
    'arduino_mega': family(
        'Arduino Mega 2560 / Due / GIGA', 'Arduino Mega', 'A 3 x 2 tile for the Arduino Mega footprint',
        'The <b>Mega 2560 Rev3, Due and GIGA R1 WiFi</b> share the 101.6 &times; 53.34 mm outline. Six columns carry '
        'them, relieved around the USB and DC-jack tails as on the UNO tile.',
        [brd('Arduino Mega 2560 Rev3', 'A000067', '101.6 x 53.34 mm PCB', 'Arduino A000067 CAD files',
             ARD + 'mega-2560/', 'A000067'),
         brd('Arduino Due', 'A000062', '101.6 x 53.34 mm PCB', 'Arduino Due CAD files: holes match within 0.03 mm',
             ARD + 'due/', 'A000062', cad='holes'),
         brd('Arduino GIGA R1 WiFi', 'ABX00063', '101.6 x 53.34 mm PCB', 'Arduino ABX00063 CAD files: holes match within 0.03 mm',
             ARD + 'giga-r1-wifi/', 'ABX00063', cad='holes')],
        'standoff',
        ['The six columns are relieved 0.3 mm around the USB-B and DC-jack tails, which sit where they do on the '
         'UNO.']),
    'arduino_nano': family(
        'Arduino Nano family', 'Arduino Nano', 'A header cradle for the 43.18 mm Arduino Nanos',
        'Every 43.18 mm <b>Arduino Nano</b> has two 15-pin rows 15.24 mm apart. The cradle takes them pins down, with a Dupont '
        'housing on every pin.',
        [brd('Arduino Nano', 'A000005', '43.18 x 17.78 mm PCB', 'Arduino A000005 CAD files', ARD + 'nano/', 'A000005'),
         brd('Arduino Nano Every', 'ABX00028', '43.18 x 17.78 mm PCB',
             'Arduino ABX00028 DXF: same outline and pin rows', ARD + 'nano-every/',
             'ABX00028', cad='rows'),
         brd('Arduino Nano 33 BLE Rev2', 'ABX00071', '43.18 x 17.78 mm PCB',
             'Arduino ABX00071 CAD files: same outline and pin rows',
             ARD + 'nano-33-ble-rev2/', 'ABX00071', cad='rows'),
         brd('Arduino Nano 33 BLE Sense Rev2', 'ABX00069', '43.18 x 17.78 mm PCB',
             'Arduino ABX00069 CAD files: same outline and pin rows',
             ARD + 'nano-33-ble-sense-rev2/', 'ABX00069', cad='rows'),
         brd('Arduino Nano RP2040 Connect', 'ABX00052', '43.18 x 17.78 mm PCB',
             'Arduino ABX00052 CAD files: same outline and pin rows',
             ARD + 'nano-rp2040-connect/', 'ABX00052', cad='rows'),
         brd('Arduino Nano ESP32', 'ABX00083', '43.18 x 17.78 mm PCB',
             'Arduino ABX00083 CAD files: same outline and pin rows', ARD + 'nano-esp32/',
             'ABX00083', cad='rows'),
         brd('Arduino Nano Matter', 'ABX00112', '43.18 x 17.78 mm PCB',
             'Arduino ABX00112 CAD files: same outline and pin rows', ARD + 'nano-matter/',
             'ABX00112', cad='rows'),
         brd('Arduino Nano R4', 'ABX00142', '43.18 x 17.78 mm PCB',
             'Arduino ABX00142 CAD files: same outline and pin rows', ARD + 'nano-r4/',
             'ABX00142', cad='rows')],
        'cradle',
        ['For the 43.18 mm Nanos. The 44 mm Nano 33 IoT has its own cradle.']),
    'arduino_nano_33_iot': family(
        'Arduino Nano 33 IoT', 'Nano 33 IoT', 'A header cradle for the 44 mm Arduino Nano 33 IoT',
        'The <b>Arduino Nano 33 IoT</b> has the Nano\u2019s two 15-pin rows on a PCB 0.82 mm longer, so it has its '
        'own cradle: the clamps touch its ends.',
        [brd('Arduino Nano 33 IoT', 'ABX00027', '44 x 17.78 mm PCB', 'Arduino ABX00027 CAD files',
             ARD + 'nano-33-iot/', 'ABX00027')],
        'cradle'),
    'arduino_micro': family(
        'Arduino Micro', 'Arduino Micro', 'A header cradle for the Arduino Micro',
        'The <b>Arduino Micro</b> stands pins down on its two 17-pin headers, with a Dupont housing on every pin.',
        [brd('Arduino Micro', 'A000053', '48.26 x 17.78 mm PCB', 'Arduino A000053 CAD files', ARD + 'micro/',
             'A000053')],
        'cradle'),
    'arduino_mkr': family(
        'Arduino MKR WiFi 1010 / MKR Zero', 'Arduino MKR', 'A header cradle for the 61.5 mm Arduino MKR boards',
        'The <b>MKR WiFi 1010 and MKR Zero</b> stand pins down on their two 14-pin headers, 20.32 mm apart.',
        [brd('Arduino MKR WiFi 1010', 'ABX00023', '61.5 x 25 mm PCB', 'Arduino ABX00023 CAD files', ARD + 'mkr-wifi-1010/',
             'ABX00023'),
         brd('Arduino MKR Zero', 'ABX00012', '61.5 x 25 mm PCB', 'Arduino ABX00012 CAD files: same outline, rows and holes',
             ARD + 'mkr-zero/', 'ABX00012', cad='holes')],
        'cradle',
        ['The MKR WAN 1310 and MKR NB 1500 share the pin rows but are 67.7 mm long, so they do not fit the cradle.',
         'Its four &Oslash;2.25 mm corner holes sit clear of the pins, so it screws down with M2 &times; 6 screws '
         'instead of clamps. The far columns are narrowed to 5.4 mm because those holes are 2.8 mm from the last '
         'pins.'],
        retain='screws'),
    'beaglebone_black': family(
        'BeagleBone Black', 'BeagleBone', 'A 3 x 2 tile for the BeagleBone Black',
        'The <b>BeagleBone Black</b> sits on four columns. Its P8 and P9 expansion headers stay open on top.',
        [brd('BeagleBone Black', 'BBONE-BLACK-4G', '86.36 x 54.61 mm PCB',
             'BeagleBone Black System Reference Manual, board dimensions',
             'https://docs.beagleboard.org/boards/beaglebone/black/', 'BBONE-BLACK-4G')],
        'standoff+cover',
        ['The manual gives the hole positions in inches; the 0.125 in (3.18 mm) hole diameter is the BeagleBone '
         'convention. M2 screws fit with room to spare.']),
    'lattepanda_3_delta': family(
        'LattePanda 3 Delta', 'LattePanda', 'A 4 x 3 tile for the LattePanda 3 Delta',
        'The <b>LattePanda 3 Delta</b> sits on four 10 mm columns, clear of the M.2 slot underneath.',
        [brd('LattePanda 3 Delta 864', 'DFR0981', '125 x 78 mm PCB',
             'LattePanda 3 Delta STEP model (LattePandaTeam/LattePanda-3D-Models): holes 3.5 mm from each edge',
             'https://docs.lattepanda.com/content/3rd_delta_edition/specification/', 'DFR0981')],
        'standoff+cover',
        ['The official STEP model puts the four holes on a 118 &times; 71 mm pattern, 3.5 mm from each edge of the '
         '125 &times; 78 mm PCB. Its underside parts are 5.1 mm tall.',
         'The columns are 10 mm tall, for the M.2 slot and the parts on the underside.',
         '4 &times; 3 cells, 179.6 mm long: the largest tile that fits a 180 mm bed.']),
    'jetson_orin_nano': family(
        'Jetson Orin Nano / Nano 2GB', 'Jetson Orin Nano', 'A 3 x 3 tile for the Jetson Orin Nano developer kits',
        'The <b>Jetson Orin Nano Super, Orin Nano and Nano 2GB developer kits</b> share the 100 &times; 79 mm carrier '
        'outline and its four corner holes. The carrier screws to the tile in place of the kit&rsquo;s plastic base; '
        'its USB, Ethernet, DisplayPort and power edge faces south.',
        [brd('NVIDIA Jetson Orin Nano Developer Kit', 'P3766', '100 x 79 mm carrier, 2.75 mm holes on 86 x 58 mm',
             'NVIDIA STEP model P3766-P3768SKU4-P3767ENVELOPE.stp',
             'https://developer.nvidia.com/embedded/learn/get-started-jetson-orin-nano-devkit', '945-13766-0000-000'),
         brd('NVIDIA Jetson Orin Nano Super Developer Kit', '945-13766-0005-000',
             '100 x 79 mm carrier, 2.75 mm holes on 86 x 58 mm',
             'NVIDIA: the same P3766 kit hardware as the Orin Nano Developer Kit',
             'https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/',
             '945-13766-0005-000', cad='holes'),
         brd('NVIDIA Jetson Nano 2GB Developer Kit', 'P3541', '100 x 79 mm carrier, 2.75 mm holes on 86 x 58 mm',
             'NVIDIA STEP model 675_13541_batuu_dev_kit_top_ass_asm.stp: same outline and holes',
             'https://developer.nvidia.com/embedded/learn/get-started-jetson-nano-2gb-devkit', '945-13541-0000-000',
             cad='holes')],
        'standoff',
        ['3 &times; 3 cells: the carrier and its connector overhang are 100 &times; 80.7 mm, more than the 75.7 mm '
         'between two sockets on a 2-cell tile.',
         'The columns are 7 mm tall, clear of the 4.8 mm parts under the carrier.',
         'No cover: the module&rsquo;s heatsink fan needs open air.']),
    'jetson_agx_thor': dict(
        nav='Jetson AGX Thor',
        short='Jetson AGX Thor',
        kind='Tile + strap',
        headline='Two 3 x 4 end cradles for the Jetson AGX Thor developer kit',
        lead='The <b>Jetson AGX Thor Developer Kit</b> is a 243 mm enclosed box, longer than one tile. Print two '
             'cradles and place them end to end, the second turned 180&deg;: each holds one chassis end, and '
             'together they span 6 &times; 4 cells.',
        features=[
            'The kit stands on its own rubber feet on the tile tops. The middle feet straddle the joint between the '
            'cradles, which is flush, so all six land on flat floor.',
            'Two corner stops touch each chassis end face and two side guides touch each long side, line to line with '
            'NVIDIA&rsquo;s CAD: no wiggle room and no compression. The two chassis ends are symmetric, so one cradle '
            'fits either end.',
            'A removable 8 mm strap crosses the top 0.5&ndash;8.5 mm in from each chassis end and screws to a tower on '
            'each side. The towers stop exactly at the top face, so the tightened strap touches it line to line.',
            'At the I/O end the strap clears the top buttons by 4.7 mm. At the other end it covers the first 6 mm of '
            'the 109 mm top vent; the rest stays open for airflow.',
        ],
        boards=[brd('NVIDIA Jetson AGX Thor Developer Kit', '945-14070-0080-000', '243 x 112.4 x 56.9 mm enclosure',
                    'NVIDIA STEP model Jetson_Thor_DevKit_V01.stp',
                    'https://developer.nvidia.com/embedded/jetson-thor', '945-14070-0080-000')],
        fits=[],
        print_notes=['Print two cradles and two straps, all flat with supports off.',
                     'Press two M3 heat-set inserts into each cradle&rsquo;s tower tops.',
                     'Join the cradles with bowtie keys, the second turned 180&deg;, then set the kit between the '
                     'stops and guides. Fit each strap with two M3 &times; 10 screws.'],
    ),
    'esp32_s3_devkitc_1': family(
        'ESP32-S3-DevKitC-1 / S2-DevKitC-1', 'ESP32-S3 DevKitC', 'A header cradle for the 62.9 mm ESP32 DevKitC boards',
        'The <b>ESP32-S3-DevKitC-1, ESP32-S3-DevKitM-1 and ESP32-S2-DevKitC-1</b> have two 22-pin rows 22.86 mm '
        'apart on the same outline.',
        [brd('Espressif ESP32-S3-DevKitC-1', 'ESP32-S3-DEVKITC-1-N8R8', '62.87 x 25.4 mm PCB, two 22-pin rows',
             'Espressif DXF (v1.1)', ESP_GUIDE + 'esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html',
             'ESP32-S3-DEVKITC-1-N8R8', cad='rows'),
         brd('Espressif ESP32-S3-DevKitM-1', 'ESP32-S3-DEVKITM-1-N8', '62.87 x 25.4 mm PCB, two 22-pin rows',
             'Espressif DXF: rows within 0.01 mm', ESP_GUIDE + 'esp32s3/esp32-s3-devkitm-1/user_guide.html',
             'ESP32-S3-DEVKITM-1-N8', cad='rows'),
         brd('Espressif ESP32-S2-DevKitC-1', 'ESP32-S2-DEVKITC-1-N8R2', '62.87 x 25.4 mm PCB, two 22-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32s2/esp32-s2-devkitc-1/user_guide.html', 'ESP32-S2-DEVKITC-1-N8R2',
             cad='rows')],
        'cradle',
        ['The S3 DXF outline measures 62.865 mm; its dimension text reads 62.74 mm. The posts follow the outline.']),
    'esp32_devkitc_cradle': family(
        'ESP32-DevKitC-32E (clips)', 'ESP32-DevKitC cradle', 'A clip-on header cradle for the ESP32-DevKitC-32E',
        'The <b>ESP32-DevKitC-32E</b> has two 19-pin rows 25.4 mm apart on a 48.26 mm PCB. This cradle clips it in '
        'pins down, with no cover and no screws; the reversible tile and cover remain for pins-up use.',
        [brd('Espressif ESP32-DevKitC-32E', 'ESP32-DEVKITC-32E', '48.26 x 27.94 mm PCB (54.30 mm over the antenna), '
             'two 19-pin rows', 'Espressif DXF', 'https://www.espressif.com/en/products/devkits/esp32-devkitc',
             '1965-ESP32-DEVKITC-32E-ND', cad='rows')],
        'cradle',
        ['The clips sit at the four PCB corners, clear of the micro-USB and of the WROOM module, which overhangs '
         'the antenna end by 6 mm.',
         'The EN and BOOT buttons and the micro-USB stay open from above.']),
    'esp32_c6_devkitc_1': family(
        'ESP32-C6-DevKitC-1 / C61', 'ESP32-C6 DevKitC', 'A header cradle for the ESP32-C6-DevKitC-1 and C61',
        'The <b>ESP32-C6-DevKitC-1 and ESP32-C61-DevKitC-1</b> have two 16-pin rows on a 51.8 mm PCB. The module '
        'antenna overhangs the far end.',
        [brd('Espressif ESP32-C6-DevKitC-1', 'ESP32-C6-DEVKITC-1-N8', '51.8 x 25.4 mm PCB, two 16-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32c6/esp32-c6-devkitc-1/user_guide.html', 'ESP32-C6-DEVKITC-1-N8',
             cad='rows'),
         brd('Espressif ESP32-C61-DevKitC-1', 'ESP32-C61-DEVKITC-1-N8R2', '51.8 x 25.4 mm PCB, two 16-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32c61/esp32-c61-devkitc-1/user_guide.html', 'ESP32-C61-DEVKITC-1-N8R2',
             cad='rows')],
        'cradle'),
    'esp32_c6_devkitm_1': family(
        'ESP32-C6-DevKitM-1 / H2', 'ESP32-C6 DevKitM', 'A header cradle for the ESP32-C6-DevKitM-1 and H2',
        'The <b>ESP32-C6-DevKitM-1 and ESP32-H2-DevKitM-1</b> have two 15-pin rows on a 48.26 mm PCB.',
        [brd('Espressif ESP32-C6-DevKitM-1', 'ESP32-C6-DEVKITM-1-N4', '48.26 x 25.4 mm PCB, two 15-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32c6/esp32-c6-devkitm-1/user_guide.html', 'ESP32-C6-DEVKITM-1-N4',
             cad='rows'),
         brd('Espressif ESP32-H2-DevKitM-1', 'ESP32-H2-DEVKITM-1-N4', '48.26 x 25.4 mm PCB, two 15-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32h2/esp32-h2-devkitm-1/user_guide.html', 'ESP32-H2-DEVKITM-1-N4',
             cad='rows')],
        'cradle'),
    'esp32_c5_devkitc_1': family(
        'ESP32-C5-DevKitC-1', 'ESP32-C5 DevKitC', 'A header cradle for the ESP32-C5-DevKitC-1',
        'The <b>ESP32-C5-DevKitC-1</b> has two 16-pin rows on a 53.6 mm PCB.',
        [brd('Espressif ESP32-C5-DevKitC-1', 'ESP32-C5-DEVKITC-1-N8R8', '53.6 x 25.4 mm PCB, two 16-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32c5/esp32-c5-devkitc-1/user_guide.html', 'ESP32-C5-DEVKITC-1-N8R8',
             cad='rows')],
        'cradle'),
    'esp32_c3_devkitm_1': family(
        'ESP32-C3-DevKitM-1', 'ESP32-C3 DevKitM', 'A header cradle for the ESP32-C3-DevKitM-1',
        'The <b>ESP32-C3-DevKitM-1</b> has two 15-pin rows on a 38.9 mm PCB. Its antenna overhangs the far end.',
        [brd('Espressif ESP32-C3-DevKitM-1', 'ESP32-C3-DEVKITM-1', '38.91 x 25.4 mm PCB, two 15-pin rows',
             'Espressif DXF', ESP_GUIDE + 'esp32c3/esp32-c3-devkitm-1/user_guide.html', 'ESP32-C3-DEVKITM-1',
             cad='rows')],
        'cradle'),
    'esp32_devkitm_1': family(
        'ESP32-DevKitM-1', 'ESP32 DevKitM', 'A header cradle for the ESP32-DevKitM-1',
        'The <b>ESP32-DevKitM-1</b> has two 17-pin rows on a 43.8 mm PCB.',
        [brd('Espressif ESP32-DevKitM-1', 'ESP32-DEVKITM-1', '43.82 x 25.4 mm PCB, two 17-pin rows', 'Espressif DXF',
             ESP_GUIDE + 'esp32/esp32-devkitm-1/user_guide.html', 'ESP32-DEVKITM-1', cad='rows')],
        'cradle'),
    'adafruit_feather': family(
        'Adafruit Feather ESP32', 'Feather', 'A header cradle for the Adafruit Feather ESP32 boards',
        'Every <b>Feather</b> has the same 50.8 &times; 22.86 mm outline with a 16-pin and a 12-pin row. The cradle '
        'uses only those, so it takes every ESP32 Feather below.',
        [brd('Adafruit ESP32-S3 Feather (8 MB flash)', '5323', '50.8 x 22.86 mm PCB, 16 + 12 pins',
             'Adafruit Eagle files', 'https://www.adafruit.com/product/5323', 'Adafruit 5323', cad='rows'),
         brd('Adafruit ESP32-S3 Feather (4 MB flash, 2 MB PSRAM)', '5477', '50.8 x 22.86 mm PCB, 16 + 12 pins',
             'Adafruit: same PCB design as 5323', 'https://www.adafruit.com/product/5477', 'Adafruit 5477', cad='rows'),
         brd('Adafruit ESP32 Feather V2', '5400', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/5400', 'Adafruit 5400', cad='rows'),
         brd('Adafruit ESP32-S2 Feather', '5000', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/5000', 'Adafruit 5000', cad='rows'),
         brd('Adafruit ESP32-S2 TFT Feather', '5300', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/5300', 'Adafruit 5300', cad='rows'),
         brd('Adafruit ESP32-S3 TFT Feather', '5483', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/5483', 'Adafruit 5483', cad='rows'),
         brd('Adafruit ESP32-C6 Feather', '5933', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/5933', 'Adafruit 5933', cad='rows'),
         brd('Adafruit HUZZAH32 ESP32 Feather', '3405', '50.8 x 22.86 mm PCB, 16 + 12 pins', 'Adafruit Eagle files: same outline and pin rows',
             'https://www.adafruit.com/product/3405', 'Adafruit 3405', cad='rows')],
        'cradle',
        ['The Reverse TFT Feather is not listed: its parts face the pins, so they would face down into the cradle.',
         'Its corner holes sit too close to the pin housings for an insert column, so it is clamped.']),
    'adafruit_qt_py': family(
        'Adafruit QT Py ESP32', 'QT Py', 'A 1 x 1 header cradle for the Adafruit QT Py ESP32 boards',
        'The <b>QT Py ESP32-S3, ESP32-S2, ESP32 Pico and ESP32-C3</b> share a 20.7 &times; 17.78 mm outline with two '
        '7-pin rows. This is the smallest tile: one cell.',
        [brd('Adafruit QT Py ESP32-S3', '5426', '20.7 x 17.78 mm PCB, two 7-pin rows', 'Adafruit Eagle files',
             'https://www.adafruit.com/product/5426', 'Adafruit 5426', cad='rows'),
         brd('Adafruit QT Py ESP32-S2', '5325', '20.7 x 17.78 mm PCB, two 7-pin rows', 'Adafruit Eagle files',
             'https://www.adafruit.com/product/5325', 'Adafruit 5325', cad='rows'),
         brd('Adafruit QT Py ESP32 Pico', '5395', '20.7 x 17.78 mm PCB, two 7-pin rows', 'Adafruit Eagle files',
             'https://www.adafruit.com/product/5395', 'Adafruit 5395', cad='rows'),
         brd('Adafruit QT Py ESP32-C3', '5405', '20.7 x 17.78 mm PCB, two 7-pin rows', 'Adafruit Eagle files',
             'https://www.adafruit.com/product/5405', 'Adafruit 5405', cad='rows')],
        'cradle',
        ['The QT Py has castellated pads: solder pin headers pins down. It has no mounting holes, so it is '
         'clamped.']),
})

DUET = 'https://docs.duet3d.com/Duet3D_hardware/'
DUET_GH = 'https://github.com/Duet3D/'
DUET_NOTE = ('Part heights are estimates: the tile uses only the outline and the holes, both from Duet3D\u2019s KiCad '
             'files.')
PANELDUE_NOTES = ['Print flat on its underside, with no supports: the legs lean back at 72&deg; and each boss has '
                  'a 45&deg; wedge underneath.',
                  'Press the M3 inserts into the boss tops from the front, flush, before you mount the display.']


def paneldue_features(extra, stack=False):
    held = ('Each mounting hole sits on a boss with an M3 insert pressed into its top from the front; an M3 &times; 6 '
            'screw goes through the PCB into it. The board cannot lift or slide.')
    if stack:
        return list(extra) + [
            'The display leans back at 72&deg; and faces south. The PanelDue Controller v3.0 plugs onto the LCD\u2019s '
            '2 &times; 20 header and rides on its back, so one stand takes both.',
            held + ' The controller is screwed down through its own hole in the overhang, and two rest posts meet its '
            'back under its other holes, so pressing the screen or a plug cannot rock it on the header.',
            'The controller overhangs the LCD\u2019s east edge with its connectors facing forward: the serial cable, '
            'SD ribbon and USB plug in from the front, clear of the stand.',
            'The LCD PCB back stands 16.5 mm off the legs, clear of the controller and its solder tails.',
        ]
    return list(extra) + [
        'The display leans back at 72&deg; and faces south. Its controller is on the display PCB, so the stand takes '
        'the whole unit: nothing else to mount.',
        held,
        'The PCB back stands 11.5 mm off the legs, clear of the back-side connectors with their pins. Nothing sits '
        'behind the connectors: the serial cable, SD ribbon and USB plug in from behind, and the leg is notched where '
        'a plug passes.',
    ]


PANELDUE_LINK = 'https://docs.duet3d.com/User_manual/Connecting_hardware/Display_PanelDue'
PANELDUE_STACK_NOTE = ('The controller position comes from the LCD drawing\u2019s header and the controller\u2019s Eagle '
                       'layout; the 11 mm header stack and the part heights are estimates.')


def paneldue_stack(size, pcb, cells, holes, extra=(), pair=False):
    kind = 'Stand pair' if pair else 'Stand'
    lead = (f'The <b>PanelDue {size}</b> with the separate <b>PanelDue Controller</b> on its back leans back at '
            f'72&deg; on {cells}, held by {holes}.')
    notes = PANELDUE_NOTES + (['Print both stands: the west (tile) and the east (tile_east) part.'] if pair else [])
    return dict(
        nav=f'PanelDue {size}', short=f'PanelDue {size}', kind=kind,
        headline=f'An inclined stand for the PanelDue {size} with its separate controller',
        lead=lead, features=paneldue_features(list(extra) + [PANELDUE_STACK_NOTE], stack=True),
        boards=[brd(f'Duet3D PanelDue {size} + PanelDue Controller v3.0', f'PanelDue {size} v3.0',
                    f'{pcb} LCD PCB, 53 x 73 mm controller', 'Duet3D LCD drawing and dc42/PanelDue Eagle layout (v3.0)',
                    PANELDUE_LINK, cad='pass')],
        fits=[], print_notes=notes, retain='screws')


MODULES.update({
    'duet3d_100x123': family(
        'Duet3D 100 x 123 boards', 'Duet 100 x 123', 'One tile for every Duet3D board on the 100 x 123 mm footprint',
        'The <b>Duet 3 Mini 5+, Duet 2 WiFi, Duet 2 Ethernet, Duet 2 Maestro, DueX5 and DueX2</b> share the '
        '100 &times; 123 mm outline and the 92 &times; 115 mm hole pattern. The USB and network edge faces south.',
        [brd('Duet 3 Mini 5+ WiFi', 'Mini 5+ WiFi v1.02', '100 x 123 mm PCB', 'Duet3D KiCad layout (v1.02)',
             DUET + 'Duet_3_family/Duet_3_Mini_5+_Hardware_Overview'),
         brd('Duet 3 Mini 5+ Ethernet', 'Mini 5+ Ethernet v1.03', '100 x 123 mm PCB',
             'Duet3D KiCad layout: same outline and holes', DUET + 'Duet_3_family/Duet_3_Mini_5+_Hardware_Overview',
             cad='holes'),
         brd('Duet 2 WiFi', 'Duet 2 WiFi v1.06', '100 x 123 mm PCB', 'Duet3D KiCad layout (Duet 2 v1.06): same holes',
             DUET + 'Duet_2_family/Duet_2_WiFi_Ethernet_Hardware_Overview', cad='holes'),
         brd('Duet 2 Ethernet', 'Duet 2 Ethernet v1.06', '100 x 123 mm PCB',
             'Duet3D KiCad layout (Duet 2 v1.06): same holes',
             DUET + 'Duet_2_family/Duet_2_WiFi_Ethernet_Hardware_Overview', cad='holes'),
         brd('Duet 2 Maestro', 'Maestro v1.0', '100 x 123 mm PCB', 'Duet3D KiCad layout: same holes',
             DUET + 'Duet_2_family/Duet_2_Maestro_Hardware_Overview', cad='holes'),
         brd('DueX5', 'DueX5 v0.11', '100 x 123 mm PCB', 'Duet3D KiCad layout: same holes',
             DUET + 'Duet_2_family/DueX2_and_DueX5', cad='holes'),
         brd('DueX2', 'DueX2 (DueX5 PCB)', '100 x 123 mm PCB', 'Duet3D: the DueX5 PCB, differently populated',
             DUET + 'Duet_2_family/DueX2_and_DueX5', cad='holes')],
        'standoff',
        ['3 &times; 4 cells. M4 screws, as Duet3D recommends for these 4.2&ndash;4.3 mm holes, so the board has no '
         'play on them.',
         'The columns are 8 mm tall, clear of the underside capacitors on the Mini 5+ WiFi and Duet 2.',
         'A Mini 2+ or Mini 2XD plugs onto the Mini 5+ on its own standoffs and needs no tile of its own.',
         DUET_NOTE], size='M4'),
    'duet3_mb6hc': family(
        'Duet 3 Main Board 6HC', 'Duet 3 6HC', 'A 4 x 4 tile for the Duet 3 Main Board 6HC',
        'The <b>Duet 3 Main Board 6HC</b> (v1.01 and v1.02) is 134 &times; 140 mm with an M4 hole in each corner. '
        'USB and Ethernet face south; the CAN socket faces east.',
        [brd('Duet 3 Main Board 6HC', '6HC v1.02', '134 x 140 mm PCB', 'Duet3D KiCad layout (v1.01 and v1.02)',
             DUET + 'Duet_3_family/Duet_3_Mainboard_6HC_Hardware_Overview')],
        'standoff',
        ['8 mm columns: Duet3D asks for at least 5 mm standoffs under the 6HC.', DUET_NOTE], size='M4'),
    'duet3_mb6xd': family(
        'Duet 3 Main Board 6XD', 'Duet 3 6XD', 'A 4 x 4 tile for the Duet 3 Main Board 6XD',
        'The <b>Duet 3 Main Board 6XD</b> is 115 &times; 140 mm with four M4 holes. USB and Ethernet face south; the '
        'CAN socket faces east.',
        [brd('Duet 3 Main Board 6XD', '6XD v1.01', '115 x 140 mm PCB', 'Duet3D KiCad layout (v1.01)',
             DUET + 'Duet_3_family/Duet_3_Mainboard_6XD_Hardware_Overview')],
        'standoff',
        ['4 &times; 4 cells, not 3 &times; 4: on 3 &times; 4 a connector more than 2.85 mm beyond the 115 mm PCB '
         'would block a key path.', 'The two small 2.5 mm holes are not used.',
         'Duet3D\u2019s v1.02 folder has no layout; the tile follows v1.01.', DUET_NOTE], size='M4'),
    'duet3_exp3hc': family(
        'Duet 3 Expansion 3HC', 'Duet 3 3HC', 'A 3 x 3 tile for the Duet 3 Expansion 3HC',
        'The <b>Duet 3 Expansion 3HC</b> is 100 &times; 100 mm with an M4 hole in each corner. Its two CAN sockets '
        'face north.',
        [brd('Duet 3 Expansion 3HC', '3HC v1.02', '100 x 100 mm PCB', 'Duet3D KiCad layout (v1.02)',
             DUET + 'Duet_3_family/Duet_3_Expansion_3HC')],
        'standoff', [DUET_NOTE], size='M4'),
    'duet3_exp1hcl': family(
        'Duet 3 Expansion 1HCL', 'Duet 3 1HCL', 'A 2 x 3 tile for the Duet 3 Expansion 1HCL',
        'The <b>Duet 3 Expansion 1HCL</b> closed-loop board (v1.0a and v2.0) is 58 &times; 86 mm with four M3 holes. '
        'Its two CAN sockets face west.',
        [brd('Duet 3 Expansion 1HCL', '1HCL v1.0a / v2.0', '58 x 86 mm PCB',
             'Duet3D KiCad layout (v1.0a) and STEP (v2.0)', DUET + 'Duet_3_family/Duet_3_Expansion_1HCL')],
        'standoff', [DUET_NOTE], size='M3'),
    'duet3_exp1xd': family(
        'Duet 3 Expansion 1XD', 'Duet 3 1XD', 'A 2 x 2 tile for the Duet 3 Expansion 1XD',
        'The <b>Duet 3 Expansion 1XD</b> is 50 &times; 55 mm with four M3 holes. Its two CAN sockets face west.',
        [brd('Duet 3 Expansion 1XD', '1XD v1.1', '50 x 55 mm PCB', 'Duet3D KiCad layout (v1.1)',
             DUET + 'Duet_3_family/Duet_3_Expansion_1XD')],
        'standoff', [DUET_NOTE], size='M3'),
    'duet3_tool_distribution': family(
        'Duet 3 Tool Distribution Board', 'Tool distribution', 'A 2 x 2 tile for the Duet 3 Tool Distribution Board',
        'The <b>Duet 3 Tool Distribution Board</b> is 70 &times; 55 mm with four M3 holes. The CAN pair faces south '
        'and the tool connectors face north.',
        [brd('Duet 3 Tool Distribution Board', 'v1.0', '70 x 55 mm PCB', 'Duet3D dimension drawing (v1.0)',
             DUET + 'Duet_3_family/Duet_3_Tool_Distribution_Board')],
        'standoff', ['Hole positions are from Duet3D\u2019s drawing; part heights are estimates.'], size='M3'),
    'duet3_szp': family(
        'Duet 3 Scanning Z Probe', 'Scanning Z probe', 'A 2 x 1 tile for wiring and setting up the Scanning Z Probe',
        'The <b>Duet 3 Scanning Z Probe</b> is 20 &times; 38 mm with three M2 holes. It lies flat for wiring and '
        'firmware setup; calibrate it on the printer.',
        [brd('Duet 3 Scanning Z Probe', 'SZP v1.0', '20 x 38 mm PCB', 'Duet3D KiCad layout (v1.0)',
             DUET + 'Duet_3_family/Duet_3_Scanning_Z_Probe')],
        'standoff', ['The coil faces the tile floor, 6 mm away.', DUET_NOTE]),
    'paneldue_5i': dict(
        nav='PanelDue 5i', short='PanelDue 5i', kind='Stand',
        headline='An inclined stand for the PanelDue 5i touch display',
        lead='The <b>PanelDue 5i</b> leans back at 72&deg; on a 4 &times; 2 tile, held by all five of its M3 holes.',
        features=paneldue_features(['The 5i is 145.45 &times; 75.8 mm; its hole x offset (2.6 mm) is read off '
                                    'Duet3D\u2019s drawing, whose 127.5 mm hole spacing is exact.']),
        boards=[brd('Duet3D PanelDue 5i', 'PanelDue 5i', '145.45 x 75.8 mm PCB, integrated controller',
                    'Duet3D dimension drawings (front, side, back)', 'https://docs.duet3d.com/User_manual/Connecting_hardware/Display_PanelDue',
                    cad='pass')],
        fits=[], print_notes=PANELDUE_NOTES, retain='screws'),
    'paneldue_7i': dict(
        nav='PanelDue 7i', short='PanelDue 7i', kind='Stand pair',
        headline='Two inclined end stands for the PanelDue 7i touch display',
        lead='The <b>PanelDue 7i</b> is 192 mm wide, wider than any tile, so it leans back at 72&deg; across two '
             '3 &times; 2 end stands placed side by side. Print both parts.',
        features=paneldue_features([
            'Its four holes are 174 mm apart, more than the 165 mm free band of a 4-cell tile. The west stand '
            'carries the two west holes and the east stand the two east holes; the hole pattern is centred on the pair, '
            'so the stands are mirror images.',
            'Fit the keys at the joint between the two stands before you mount the display: it covers them.']),
        boards=[brd('Duet3D PanelDue 7i', 'PanelDue 7i', '192 x 104 mm PCB, integrated controller',
                    'Duet3D dimension drawings (front, side, back)', 'https://docs.duet3d.com/User_manual/Connecting_hardware/Display_PanelDue',
                    cad='pass')],
        fits=[], print_notes=PANELDUE_NOTES + ['Print both stands: the west (tile) and the east (tile_east) part.'],
        retain='screws'),
    'paneldue_43': paneldue_stack(
        '4.3"', '120 x 74 mm', 'a 4 &times; 2 tile', 'its two west holes and the controller\u2019s overhang hole',
        ['The controller covers the LCD\u2019s two east holes, so the stand uses the two west holes and the '
         'controller\u2019s own hole; three legs carry them.']),
    'paneldue_5': paneldue_stack(
        '5"', '133.5 x 84 mm', 'a 4 &times; 2 tile', 'its two west holes and the controller\u2019s overhang hole',
        ['The LCD\u2019s east holes sit 2.4 mm from the controller edge, too close for a boss, so the stand uses the '
         'two west holes and the controller\u2019s own hole; three legs carry them.']),
    'paneldue_7': paneldue_stack(
        '7"', '181 x 108 mm', 'two 3 &times; 2 end stands placed side by side',
        'three LCD holes and the controller\u2019s overhang hole',
        ['With the controller overhang the unit is 197 mm wide, wider than any tile, so it stands across two '
         '3 &times; 2 tiles. Fit the keys at the joint between them before you mount the display: it covers them.',
         'The north-east LCD hole stays empty: a boss there would run into the controller, which holds that corner '
         'through its own screw.'], pair=True),
    'duetscreen_7': dict(
        nav='DuetScreen 7', short='DuetScreen 7', kind='Stand',
        headline='An inclined stand for the DuetScreen 7',
        lead='The <b>DuetScreen 7</b> leans back at 72&deg; on a 4 &times; 2 tile, screwed from behind into its six '
             'tapped posts.',
        features=[
            'The display leans back at 72&deg; and faces south. Its six M3 tapped posts rest on three legs; an '
            'M3 &times; 8 screw goes from the back of each leg, its head in a counterbore, into a post. No inserts.',
            'Snug the screws by hand: Duet3D rates the posts at 0.5 Nm and asks for no more than 0.2 Nm.',
            'The gussets sit beside the screws, so a hex key reaches each head straight from behind.',
            'Nothing of the stand sits behind the back-side connectors or either USB port. The east leg has a 2 mm '
            'pocket under the USB-A port, so the stand also takes posts as short as 8 mm.',
            'Duet3D\u2019s STEP model has 10.1 mm posts; its page says 8 mm. The stand takes either: only the posts '
            'touch the legs.',
        ],
        boards=[brd('Duet3D DuetScreen 7', 'DuetScreen 7 v1.0', '165 x 100 mm PCB, six M3 tapped posts',
                    'Duet3D STEP model and dimension drawing (v1.0)', DUET + 'Accessories/DuetScreen', cad='pass')],
        fits=[], print_notes=['Print flat on its underside, with no supports: the legs lean back at 72&deg;.'],
        retain='screws'),
    'duet2_expansion_bob': family(
        'Duet Expansion Breakout Board', 'Expansion breakout', 'A 3 x 1 tile for the Duet Expansion Breakout Board',
        'The <b>Duet Expansion Breakout Board</b> takes the Duet 2 WiFi / Ethernet expansion header on a 50-way '
        'ribbon and breaks it out to five external stepper drivers and two servo headers. It is 88.5 &times; 28 mm '
        'with four M4 holes.',
        [brd('Duet Expansion Breakout Board', 'v1.1', '88.5 x 28 mm PCB', 'Duet3D KiCad layout (v1.1)',
             DUET + 'Duet_2_family/Duet_Expansion_Breakout_Board')],
        'standoff', ['The 50-way ribbon header runs along the south edge and takes its ribbon from above.',
                     DUET_NOTE], size='M4'),
    'duet_ir_probe': family(
        'Duet3D IR probe', 'IR probe', 'A 1 x 1 tile for wiring and checking the Duet3D IR probe',
        'The <b>Duet3D IR probe</b> (dc42 mini differential IR height sensor) is 23.8 &times; 17.6 mm with two '
        'M2.5 holes. It lies component side up, so you can wire it and check its reading against a sheet held above '
        'it; set the trigger height on the printer.',
        [brd('Duet3D IR probe', 'Mini differential IR sensor', '23.8 x 17.6 mm PCB', 'Duet3D STEP model',
             DUET + 'Accessories/IR_Probe')],
        'standoff', ['M2.5, the size the probe ships with: an M2 screw would leave the board play in its 2.8 mm '
                     'holes.', 'Part heights are from Duet3D\u2019s STEP model.'], size='M2.5'),
    'rpi_touch_display_2_5': dict(
        nav='Raspberry Pi Touch Display 2 (5")', short='Touch Display 2 (5")', kind='Stand',
        headline='A portrait stand for the 5" Raspberry Pi Touch Display 2 with a Pi on its back',
        lead='The <b>Raspberry Pi Touch Display 2, 5 inch</b>, leans back at 72&deg; in portrait on a 3 &times; 2 '
             'tile, with a Raspberry Pi 4 or 5 on its back, as in the Air Quality Monitor housing.',
        features=[
            'The display\u2019s four case-mount brackets rest on two cross bars. An M2.5 &times; 6 screw goes from '
            'the back of each bar, its head in a counterbore, 3 mm into the bracket. No inserts.',
            'The brackets lie inside the Pi\u2019s width, so two outer legs carry the bars: one bar below the Pi and '
            'one above it. The bars are 6.5 mm thick, so the Pi\u2019s USB and Ethernet jacks pass behind the top '
            'bar.',
            'The west leg has no gusset, so the Pi\u2019s USB-C and micro-HDMI plugs pass behind it. The GPIO '
            'header faces east.',
            'Sized from the Raspberry Pi product brief drawing, which says its dimensions are approximate. Check '
            'the first print against the display.',
        ],
        boards=[brd('Raspberry Pi Touch Display 2 (5 inch)', 'Touch Display 2, 5 inch', '91.46 x 143.4 mm, four case-mount brackets',
                    'Raspberry Pi Touch Display 2 product brief (5" portrait drawing)',
                    'https://datasheets.raspberrypi.com/display/touch-display-2-product-brief.pdf'),
                brd('Raspberry Pi 4 Model B (on the display)', 'SC0193', '85 x 56 mm PCB on the 58 x 49 mm stand-offs',
                    'Raspberry Pi 4 Model B mechanical drawing',
                    PI_DRAW + 'rpi4/raspberry-pi-4-mechanical-drawing.pdf', 'SC0193')],
        fits=[], print_notes=['Print flat on its underside, with no supports: the legs lean back at 72&deg;.'],
        retain='screws'),
    'hosyond_dsi_5': dict(
        nav='Hosyond 5" DSI display', short='Hosyond 5" DSI', kind='Stand',
        headline='A stand for the Hosyond 5" DSI touch display with a Pi on its back',
        lead='The <b>Hosyond 5 inch 800 &times; 480 DSI</b> touch display leans back at 72&deg; on a 3 &times; 2 '
             'tile, with a Raspberry Pi 4 on its four inner stand-offs.',
        features=[
            'Two legs meet the display\u2019s 4 mm M2.5 corner stand-offs. An M2.5 &times; 6 screw goes from the back '
            'of each leg, its head in a counterbore, 3 mm into the stand-off. No inserts.',
            'The Pi\u2019s USB and Ethernet jacks face east at the height of the east leg, so that leg stops just '
            'above its bottom screw and the plugs pass over it. Three screws hold the display; the north-east '
            'stand-off is left free.',
            'The DSI ribbon loops round the west edge and runs behind the west leg, so neither leg has a gusset.',
            'Sized from the LCDwiki drawing (5-DSI-A, DSI5061); the ribbon path is from the product photos.',
        ],
        boards=[brd('Hosyond 5 inch 800 x 480 DSI touch display', 'Amazon B0CXTFN8K9 (DSI5061)',
                    '121.11 x 77.93 mm, M2.5 corner stand-offs', 'LCDwiki 5inch DSI Display drawing',
                    'https://www.lcdwiki.com/5inch_DSI_Display'),
                brd('Raspberry Pi 4 Model B (on the display)', 'SC0193', '85 x 56 mm PCB on the inner stand-offs',
                    'Raspberry Pi 4 Model B mechanical drawing',
                    PI_DRAW + 'rpi4/raspberry-pi-4-mechanical-drawing.pdf', 'SC0193')],
        fits=[], print_notes=['Print flat on its underside, with no supports: the legs lean back at 72&deg;.'],
        retain='screws'),
    'hosyond_dsi_7': dict(
        nav='Hosyond 7" DSI display', short='Hosyond 7" DSI', kind='Stand',
        headline='A stand for the Hosyond 7" DSI touch display with a Pi on its back',
        lead='The <b>Hosyond 7 inch 800 &times; 480 DSI</b> touch display leans back at 72&deg; on a 5 &times; 2 '
             'tile, with a Raspberry Pi 4 on its driver board.',
        features=[
            'Two legs meet the four raised M3 bosses on the metal back. An M3 &times; 6 screw goes from the back of '
            'each leg, its head in a counterbore, 2 mm into the boss: the bosses are stamped with a shallow thread. '
            'No inserts.',
            'The Pi\u2019s USB and Ethernet plugs pass behind the east leg, so only the west leg has a gusset.',
            'Sized from the LCDwiki drawing (7-DSI-A, DSI7A01). The Pi\u2019s height behind the glass is read off '
            'the side view and photos, and is the least certain figure.',
        ],
        boards=[brd('Hosyond 7 inch 800 x 480 DSI touch display', 'Amazon B0D3QB7X4Z (DSI7A01)',
                    '192.96 x 110.76 mm glass, four M3 bosses', 'LCDwiki 7inch DSI Display drawing',
                    'https://www.lcdwiki.com/7inch_DSI_Display'),
                brd('Raspberry Pi 4 Model B (on the display)', 'SC0193', '85 x 56 mm PCB on the driver board',
                    'Raspberry Pi 4 Model B mechanical drawing',
                    PI_DRAW + 'rpi4/raspberry-pi-4-mechanical-drawing.pdf', 'SC0193')],
        fits=[], print_notes=['Print flat on its underside, with no supports: the legs lean back at 72&deg;.',
                              'The tile is 225 mm long: check your print area.'],
        retain='screws'),
    'adafruit_64_breadboard': dict(
        nav='Breadboard 400 position 30x10 Adafruit',
        short='Adafruit half breadboard',
        kind='Tile',
        headline='A 3 x 2 pocket for the Adafruit half-size breadboard',
        lead='The <b>Adafruit half-size breadboard</b> (product 64), used by the Air Quality Monitor bench, drops '
             'into an open pocket with finger notches to lift it out.',
        features=[
            'The pocket is 83.3 x 55.9 mm: the 82.3 x 54.9 mm board from Adafruit\u2019s drawing plus 0.5 mm per '
            'side. It is the ELEGOO tile resized; an ELEGOO board does not fit it.',
            'A 4 mm rim rises 5 mm above the tile top. Two snap clamps in the end rims and pads on the long walls '
            'hold the board line-to-line: no wiggle room and no compression.',
            'Two R9 finger notches in the long rims let you lift the board out.',
        ],
        boards=[dict(board='Breadboard 400 position 30x10 Adafruit', pn='Adafruit 64',
                     positions='30 rows x 10 columns (300) + 4 rails x 25 (100)',
                     size='82.3 x 54.9 x 8.3 mm', source='Adafruit dimension drawing',
                     link='https://www.adafruit.com/product/64')],
        fits=[],
        print_notes=['Measure your board with callipers before a long print, then edit <code>ELG_POCKET</code> '
                     'if needed.', 'Print flat on its underside.'],
    ),
    'adafruit_5625_qt_hub': family(
        'Adafruit STEMMA QT 5 Port Hub', 'QT 5 port hub', 'A 1 x 1 tile for the Adafruit STEMMA QT 5 Port Hub',
        'The <b>Adafruit STEMMA QT 5 Port Hub</b> (product 5625) fans one I2C bus out to five JST-SH sockets. It is '
        '25.4 &times; 17.78 mm with four 2.5 mm holes.',
        [brd('Adafruit STEMMA QT 5 Port Hub', 'Adafruit 5625', '25.4 x 17.78 mm PCB', 'Adafruit Eagle board file',
             'https://www.adafruit.com/product/5625', '1528-5625-ND')],
        'standoff', ['The sockets are modelled as top entry, so the cables leave upward. Check the first print '
                     'against the board.']),
    'adafruit_5190_scd41': family(
        'Adafruit SCD-41 CO2 sensor', 'SCD-41', 'A 2 x 1 tile for the Adafruit SCD-41 CO2 sensor',
        'The <b>Adafruit SCD-41</b> (product 5190) measures true CO<sub>2</sub>, temperature and humidity. It is '
        '25.4 &times; 22.86 mm with four 3.0 mm holes and a STEMMA QT socket at each end.',
        [brd('Adafruit SCD-41 CO2 sensor', 'Adafruit 5190', '25.4 x 22.86 mm PCB', 'Adafruit Eagle board file',
             'https://www.adafruit.com/product/5190', '1528-5190-ND')],
        'standoff', ['2 &times; 1 cells: with a STEMMA QT plug at each end the board needs 37.4 mm, more than the '
                     '30.7 mm free square of a 1 &times; 1 tile.',
                     'The sensor stays open to the air. Leave the 5-pin breakout row empty, or fit its pins up.'],
        size='M2.5'),
    'sensirion_sen55': dict(
        nav='Sensirion SEN55', short='SEN55', kind='Tile',
        headline='A 2 x 2 cradle for the Sensirion SEN55 sensor node',
        lead='The <b>Sensirion SEN55</b> (and SEN54 / SEN50) lies on its flat face in a cradle with its fan end '
             'open, held by two snap clamps. No screws.',
        features=[
            'Two side walls hold the 52.3 mm width over the thick half, with 0.1 mm to spare each side for the '
            '&plusmn;0.4 mm tolerance. Four corner stops hold the fan end and leave its inlet, outlet and fan open.',
            'Two snap clamps hook over the 13.2 mm thin end. Their 2 mm posts sink 4.5 mm into wells in the floor, '
            'so they spring aside at about 0.5 % root strain.',
            'The connector side stays open from the chamfer to the thin end, so the GH cable leaves south.',
            'The box length tolerance (+0.2 / &minus;0.6 mm) is not taken up: a short box may move up to 0.6 mm '
            'along its length.',
            'Sized from the Sensirion SEN5x datasheet outline drawing (figure 7).',
        ],
        boards=[brd('Sensirion SEN55 environmental sensor node', 'SEN55-SDN-T', '52.3 x 43.3 x 22.3 mm',
                    'Sensirion SEN5x datasheet, figure 7', 'https://sensirion.com/products/catalog/SEN55',
                    'SEN55-SDN-T')],
        fits=[], print_notes=['Print flat on its underside, with no supports.',
                              'Slide the box in fan end first, then press its thin end down until the clamps click.'],
        retain='clamp'),
    'dfrobot_sen0466': family(
        'DFRobot SEN0466 CO sensor', 'SEN0466', 'A 2 x 2 tile for the DFRobot Gravity CO sensor, probe up',
        'The <b>DFRobot SEN0466</b> Gravity electrochemical CO sensor mounts probe up. Its parts face, PH2.0 '
        'connector and I2C/UART switch hang between the columns.',
        [brd('DFRobot SEN0466 Gravity CO sensor', 'SEN0466', '37 x 32 mm PCB, M3 holes', 'DFRobot wiki and product '
             'photos', 'https://wiki.dfrobot.com/SKU_SEN0466')],
        'standoff', ['The board stands 8 mm up, which clears the 6 mm connector under it. The Gravity cable leaves '
                     'east, under the board.',
                     'DFRobot publishes only the 37 &times; 32 mm outline: the hole centres, probe size and connector '
                     'position are read off the product photos. Check the first print against the board.'],
        size='M3'),
})


# Navigation tree: (slug, title, children). build_site.py puts the categories and their modules under 'catalogue'.
NAV = [
    ('index', 'Home', []),
    ('spec', 'Specification', [('interface', 'Script interface', [])]),
    ('printing', 'Printing and assembly', []),
    ('catalogue', 'Module catalogue', []),
    ('contributing', 'Contributing', [('checks', 'Release checks', [])]),
]
