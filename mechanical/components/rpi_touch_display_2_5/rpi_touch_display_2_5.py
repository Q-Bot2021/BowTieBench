"""BowTieBench module rpi_touch_display_2_5: 3 x 2 cell inclined stand for the Raspberry Pi Touch Display 2, 5 inch.

The display stands in portrait, as in the Air Quality Monitor's Stele housing, leaning back at 72 degrees and facing
south, with a Raspberry Pi 4 (or 5) screwed to its four Pi stand-offs. The display's four case-mount brackets rest on
the stand and an M2.5 x 6 screw goes from the back into each, its head in a counterbore, so there are no inserts. The
brackets lie inside the Pi's width, so two outer legs carry two bars, one below the Pi and one above it, and the
bars carry the screws. The bars are 6.5 mm thick, so the Pi's USB and Ethernet jacks pass behind the top bar. The west
leg has no gusset: the Pi's USB-C and micro-HDMI plugs pass behind it. The GPIO header faces east, toward the back.

Boards this tile takes: Raspberry Pi Touch Display 2 (5 inch) with a Raspberry Pi 4 Model B or Raspberry Pi 5 on its
back. The reference model is the display with a Raspberry Pi 4 Model B.

Board frame: origin at the lower-left corner of the cover glass seen from the FRONT, display in portrait, +X along
the 91.46 mm edge, +Y along the 143.4 mm edge (up the stand), Z = 0 the glass front; back-side parts have negative Z.
Dimension source: Raspberry Pi Touch Display 2 5" Portrait product brief, "Physical specification" page,
https://datasheets.raspberrypi.com/display/touch-display-2-product-brief.pdf
- glass 91.46 x 143.4 mm, R5 corners; back frame 72.96 x 122.74 mm, 9.25 mm in from each side, 12.8 mm up
- case-mount brackets on 51 x 103.7 mm, centred, 19.85 mm up; they stand 3 mm off the back frame, which is
  14.92 - 8.5 = 6.42 mm behind the glass front
- Pi stand-offs on 49 x 58 mm (the Pi pattern), centred, 33.91 mm up; their ends are 14.92 mm behind the glass front
The drawing says its dimensions are approximate. The bracket holes are taken as M2.5 threads at least 3 mm deep (the
display ships with eight M2.5 screws); the screw reaches 3 mm past the bracket face. The Pi's SD-card end faces down,
next to the display's DSI connector. Check the first print against the display.

Run from Fusion to build the module in a new design and export its STL and STP beside this file.
"""
import os
import sys
import importlib

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
_LIB = os.path.normpath(os.path.join(HERE, '..', '..', 'lib'))
if _LIB not in sys.path:
    sys.path.insert(0, _LIB)
import benchlib  # noqa: E402
import bench  # noqa: E402
if not bench.ASSEMBLY_BUILD:      # a standalone run picks up library edits; the assembly reloads them once itself
    importlib.reload(benchlib)
    importlib.reload(bench)
from bench import *  # noqa: E402,F401,F403  (shared grid, inserts, board tiles, key/socket interface)

MODULE = dict(
    id='rpi_touch_display_2_5',
    title='Raspberry Pi Touch Display 2 (5 inch) portrait stand with the Pi on its back',
    hardware='Raspberry Pi Touch Display 2, 5 inch (91.46 x 143.4 mm), portrait, with a Raspberry Pi 4 / 5 on its back',
    cells=(3, 2),
    parts={'tile': 'Tile - Touch Display 2 (5 inch) stand'},
    hardware_kit=[dict(qty=4, kind='screw', thread='M2.5', length=6, into='board',
                       use='from the back of the bars into the display case-mount brackets')],
)

BOARDS = ['Raspberry Pi Touch Display 2 (5 inch) with Raspberry Pi 4 Model B']

GLASS = (91.46, 143.4)
FRAME_BACK = 6.42       # glass front to the back frame
BRACKET_H = 3.0         # case-mount brackets stand this far off the back frame
PI_UNDER = 14.92        # glass front to the Pi's underside (the Pi stand-off ends)
BRACKETS = [(20.23, 19.85), (71.23, 19.85), (20.23, 123.55), (71.23, 123.55)]
PI_HOLES = [(21.23, 33.91), (21.23, 91.91), (70.23, 33.91)]   # Pi holes at Pi (3.5, 3.5), (61.5, 3.5), (3.5, 52.5)

BOARD = dict(
    l=GLASS[0],
    w=GLASS[1],
    t=FRAME_BACK,       # the glass, panel and back frame as one slab: conservative behind the glass border
    r=5.0,
    pcb='black',
    holes=[(x, y, 2.5) for x, y in BRACKETS],
    headers=[],
    parts=[('case-mount bracket', x - 4.5, y - 4.5, x + 4.5, y + 4.5, -FRAME_BACK - BRACKET_H, -FRAME_BACK, 'black')
           for x, y in BRACKETS] +
          [('Pi stand-off', x - 2.5, y - 2.5, x + 2.5, y + 2.5, -PI_UNDER, -FRAME_BACK, 'metal')
           for x, y in PI_HOLES + [(70.23, 91.91)]] +
          [('DSI ribbon loop round the Pi SD end', 37.7, 25.0, 53.7, 27.9, -PI_UNDER - 7.0, -FRAME_BACK, 'black')] +
          pi_b_parts(PI_HOLES[0], PI_HOLES[1], PI_HOLES[2], -PI_UNDER),
)

BX0 = (3 * G - GLASS[0]) / 2     # centred
LEGS = [(BX0 + 8.7, BX0 + 15.7), (BX0 + 74.9, BX0 + 82.9)]
BARS = [(15.6, 24.1), (119.3, 128.1)]
STAND = DisplayStand(3, 2, BOARD, BX0, legs=LEGS, holes=BOARD['holes'], standoff=BRACKET_H, mount='posts', size='M2.5',
                     gussets=[(BX0 + 76.5, BX0 + 82.9)], bars=BARS, bar_t=6.5, reach=3.0, cb_depth=5.0,
                     fit_parts=True)
SCREW = 6           # M2.5 x 6: 3 mm of bar under the head, 3 mm into the bracket


def build_parts(parent, m=None, inserts=None, hw=None):
    """Builder: the stand tile in the module frame. Returns {part_id: component}."""
    inserts = {} if inserts is None else inserts
    m = m or L.xform()
    return {'tile': STAND.build(part_parent(parent, 'tile'), m, inserts, MODULE['parts']['tile'], SCREW)}


def build_refs(parent, ox=0.0, oy=0.0):
    """Reference display and Pi (not printed) for a tile whose origin is at (ox, oy) mm."""
    return [build_board_ref(parent, STAND.ref_xform(ox, oy), BOARD, BOARDS[0])]


def run(_context: str = ''):
    """Fusion entry point: build this module in a NEW design and export every printable part next to this file."""
    bench.run_module(sys.modules[__name__], HERE)
