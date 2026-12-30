# Module catalog

Each module is one Fusion 360 script. It builds its tile and cover (if the
module has one) in a new design and writes one STL and one STP per part
beside the script.

| Module | Board | Cells | Printable parts |
|---|---|---|---|
| [esp32_devkitc_32e](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/esp32_devkitc_32e) | ESP32-DevKitC-32E (reversible) | 1?2 | tile, cover |
| [sparkfun_prt12615_breadboard](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/sparkfun_prt12615_breadboard) | SparkFun PRT-12615 breadboard | 4?2 | tile |
| [elegoo_30row_breadboard](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/elegoo_30row_breadboard) | ELEGOO 400-point, 30 rows A?J | 3?2 | tile |
| [adafruit_938_oled](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/adafruit_938_oled) | Adafruit 938 OLED | 1?2 | tile, bezel cover |
| [nucleo_h723zg](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/nucleo_h723zg) | NUCLEO-H723ZG | 2?4 | tile, cover |
| [arduino_uno_r3](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/arduino_uno_r3) | Arduino UNO R3 | 2?2 | tile |
| [dovetail_key](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/components/dovetail_key) | Bowtie key | ? | key |

- Use STL files for slicing and STP files for CAD.
- Reference boards, heat-set inserts and screws are not printed. Each
  module lists them in its `hardware_kit`.
- The ELEGOO tile has not been trial-fitted. Measure your board first.

To rebuild a module, add its folder in **Utilities ? Scripts and Add-Ins**
and run it. To rebuild everything, run `mechanical/tools/export_all`. See
the [mechanical catalog](https://github.com/Q-Bot2021/BowTieBench/blob/main/mechanical/README.md) and the
[module specification](https://github.com/Q-Bot2021/BowTieBench/blob/main/docs/requirements.md).

[Visual edition](https://q-bot2021.github.io/BowTieBench/wiki/bowtiebench-module-map.html)
