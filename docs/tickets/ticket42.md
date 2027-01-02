# Ticket 42: Tiles for the Air Quality Monitor bench parts and Hosyond DSI screens

- [Issue #42](https://github.com/Q-Bot2021/BowTieBench/issues/42)
- Native parent: #1. Dependents: none.
- Branch: `tickets/mechanical/Implementation/ticket_42`.

## Request

- Design tiles for every part in the
  [Air Quality Monitor hardware list](https://q-bot2021.github.io/AirQualityMonitor/hardware.html).
- Design tiles for two screens the owner bought: Amazon B0D3QB7X4Z and
  B0CXTFN8K9.

## Parts and tiles

| Part | Tile |
|---|---|
| Raspberry Pi 4 Model B | existing `raspberry_pi_b` |
| Adafruit ESP32-S3 Reverse TFT Feather (5483) | existing `adafruit_feather` |
| Raspberry Pi Touch Display 2, 5" | new `rpi_touch_display_2_5`, 3×2 stand |
| Adafruit half-size breadboard (64) | new `adafruit_64_breadboard`, 3×2 |
| Adafruit STEMMA QT 5 Port Hub (5625) | new `adafruit_5625_qt_hub`, 1×1 |
| Adafruit SCD-41 (5190) | new `adafruit_5190_scd41`, 2×1 |
| Sensirion SEN55 | new `sensirion_sen55`, 2×2 clamp cradle |
| DFRobot SEN0466 CO sensor | new `dfrobot_sen0466`, 2×2, probe up |
| Hosyond 5" DSI (B0CXTFN8K9, DSI5061) | new `hosyond_dsi_5`, 3×2 stand |
| Hosyond 7" DSI (B0D3QB7X4Z, DSI7A01) | new `hosyond_dsi_7`, 5×2 stand |

No tile is needed for these parts:

- the T-Cobbler, which plugs into the breadboard;
- the Pi power supply, which stays off the bench;
- the cables.

The 7" Touch Display 2 is left out: Raspberry Pi publishes a drawing for
the 5" only.

## Design

- **`DisplayStand` (`mechanical/lib/bench.py`)** gains these options. The
  defaults leave every existing stand unchanged, and their STLs re-export
  byte-identical.
  - `bars` / `bar_t`: cross bars between the legs that carry holes lying
    between them.
  - `(u0, u1, y_top)` legs that stop below a plug.
  - `reach` and `cb_depth` for shallow post threads (at least 2 mm
    engaged).
  - `fit_parts`, which keeps a Pi hanging behind the display inside the
    free band.
  - The leg-versus-part check skips parts wholly behind the legs or above
    a short leg.
- **`PI_B_PARTS` / `pi_b_parts`** place a Pi 4's envelopes on the back of a
  display.
- **Touch Display 2 (5")** stands in portrait.
  - Two outer legs carry two 6.5 mm bars, so the Pi's jacks pass behind
    the top bar.
  - An M2.5 × 6 screw goes into each case-mount bracket.
  - Only the east leg has a gusset: the Pi's USB-C and HDMI plugs pass
    behind the west leg.
- **Hosyond 5"**
  - The legs meet the M2.5 corner stand-offs, with M2.5 × 6 screws.
  - The Pi's USB jacks face east at the east leg's height, so that leg stops
    above its bottom screw. Three screws hold the display.
  - There are no gussets, because the DSI ribbon runs behind the west leg.
- **Hosyond 7"**
  - The legs meet the four M3 bosses with M3 × 6 screws, 2 mm engaged.
  - Only the west leg has a gusset; the USB plugs pass behind the east leg.
- **SEN55**
  - The fan end faces west, with corner stops only, and side walls hold
    the thick half.
  - Two snap clamps (2 mm posts, 4.5 mm wells, 7 mm wide) hook over the
    13.2 mm thin end.
  - The connector side stays open.
- **Standoff tiles:**
  - QT hub, with M2 × 14 screws;
  - SCD-41, with M2.5 × 14 screws, on 2×1 cells to fit the QT plugs;
  - SEN0466, with M3 × 16 screws, mounted probe up on 8 mm columns.
- **Adafruit 64 breadboard:** the ELEGOO tile with an 83.3 × 55.9 pocket.

## Assumptions

Every tile is CAD-checked only. None has been printed.

- **SEN0466:** hole centres, probe size and connector position are read off
  the product photos.
- **Hosyond 7":** the Pi's height behind the glass is read off the drawing's
  side view and the photos.
- **Hosyond 5":** the DSI ribbon's path comes from the photos.
- **QT hub:** the sockets are taken as top entry.
- **Touch Display 2:** the bracket threads are taken as M2.5, at least 3 mm
  deep.

## Verification

- Every new module exports with OpenCascade, one solid per part and 0 mm³
  of reference overlap.
- `duetscreen_7` and all five PanelDue stands re-export to byte-identical
  STLs.
- The site builds with 85 pages and `check_site` reports 0 problems.
- `python -m unittest discover -s tests` passes all 23 tests. The
  breadboard count is now 3.

## Resolution

Merged in [PR #43](https://github.com/Q-Bot2021/BowTieBench/pull/43). The eight modules, their site
pages and the `DisplayStand` options are on `main`. Every tile is CAD-checked
only; a trial print of each is still to do.
