# little_daisies_hat (v4)

A robot controller board that sits on a Raspberry Pi 4B. It drives motors, talks to CAN, RS-485 and serial devices, and measures position, current and battery voltage.
Two microcontrollers share the work: an ESP32-S3 for motion and Wi-Fi, and an RP2040 for communication and sensors.

![The finished board](docs/images/board_angle_top.jpg)

*Computer picture of revision A. The display, the RGB LEDs, the coil, the fuses, U10 and U13 are simple stand-in shapes.*

**New here? Read [docs/how_it_works.md](docs/how_it_works.md) first.** It explains the whole board with pictures.

| Status on 2026-12-26 | |
| --- | --- |
| Schematic, layout, independent review | finished, rule check without errors |
| Order files | revision A, frozen: see [docs/ordering.md](docs/ordering.md) |
| First real board | not built yet |
| Firmware | not written yet |

This is a new design. The old board (v3.1) is in the folders above this one. Its pin map is **not** valid here: see `docs/differences_v3_to_v4.md`.

## What the board does

| Function | Parts | Connector |
| --- | --- | --- |
| 2 DC motors | TB6612FNG (U6) | J15, J10 screw terminals |
| 1 stepper motor | TMC2209 (U13), step/direction and UART | J27 JST-XH |
| 4 small servos | ESP32-S3 PWM, 5 V supply | J2, J4, J5, J3 |
| CAN bus | MCP2515 and SN65HVD230 (U14, U15) | J23 JST-GH |
| RS-485 | SP3485EN (U16) | J24 JST-GH |
| 5 V serial port | TXS0102 (U17) | J25 JST-GH |
| External I2C, 3.3 or 5 V | TXS0102 (U18), switch SW4 | J14 |
| External SPI, 3.3 or 5 V | TXS0104E (U19), switch SW5 | J11 |
| 2 analog inputs, 2 analog outputs | RP2040 | J6, J7, J8, J9 |
| Orientation sensor | BNO055 (U9) | - |
| Current and voltage monitor for 12 V, 5 V, 3.3 V | INA3221 (U10) | - |
| Low-battery warning | MAX6793 (U8) | - |
| Display 128 x 32, 4 RGB LEDs, 3 supply LEDs | DISP1, D3 to D6, D7 to D9 | - |
| Raspberry Pi link: UART, SPI, I2C, interrupt, resets, programming of the RP2040 | RP2040 | J13, bottom side |
| USB-C of the ESP32-S3 | native USB | J1 |
| 12 V output and 5 V output | - | J28, J32 JST-XH |

## Where things are

![Top side with names](docs/images/map_top.png)

![Bottom side with names](docs/images/map_bottom.png)

Without names: [top](docs/images/board_top.jpg), [bottom](docs/images/board_bottom.jpg), [bottom from the side](docs/images/board_angle_bottom.jpg). The four copper layers: [top](docs/review/traces_1_top.png), [ground](docs/review/traces_2_ground.png), [supplies](docs/review/traces_3_power.png), [bottom](docs/review/traces_4_bottom.png).

## Block overview

```
 12 V (J16) -> fuse, reverse protection, TVS -> +12V -+-> DC motors, stepper, 12 V output (J28)
                                                      +-> 3.3 V sensor supply -> IMU, current monitor, I2C bus
                                                      +-> 5 V buck -> +5V -> servos, RGB LEDs, 5 V output (J32),
                                                                       |     5 V pins of J23, J24, J25
 USB-C 5 V (J1) ------------------------------------------------------+-> +5V_SYS -> 3.3 V -> both MCUs, logic, OLED

 USB-C ------- ESP32-S3 ------- UART link ------- RP2040 ------- Raspberry Pi (J13)
                  |                                  |
     DC motors, stepper, servos,       CAN, RS-485, I2C (IMU, current monitor, J14),
     5 V serial, external SPI          OLED, RGB LEDs, analog in and out
```

With USB plugged in, the logic takes its supply from USB, not from the 12 V input.

## Supply and limits

| Item | Limit |
| --- | --- |
| Input J16 | 9.0 to 12.6 V: a 12 V supply or a 3S LiPo battery |
| Input current | 5 A at most. The fuse F1 is a 7 A type; it carries about 5 A continuously at 45 C |
| Motor supply | never above 15 V, also not for a short time: this destroys the DC motor driver. The TVS diode at the input does not protect it |
| +5V | 3 A at most, as a peak. 2 A of it for all four servos together |
| +3V3 | 0.8 A at most |
| DC motor outputs | 0.7 A continuous per motor |
| Stepper output | 1.2 A RMS per coil |
| 12 V output J28 | 0.5 A (fuse F2, 2 A) |
| 5 V output J32 | 0.1 A |
| USB-C | 0.5 A: for programming, logic and display. No motors, servos, sensors or RGB LEDs from USB alone |
| Air temperature | 0 to 45 C |

- **The Raspberry Pi has its own supply.** This board does not feed the Pi, and the Pi does not feed this board. The 5 V pins of the header are open.
- **Heat.** The board cannot give full power on all outputs for a long time without a fan. In still air plan with at most 4 W of losses up to about 30 C air, and at most 3 W at 45 C: the ESP32-S3 module, the display and the orientation sensor are rated for 85 C. The firmware must limit the heat: reduce the hold current of the stepper at standstill, and ramp the current of the DC motors. See `docs/firmware_notes.md`.
- **No compass while servos run.** The servo current flows under the orientation sensor and disturbs its magnetometer. Tilt and turning still work. See `docs/firmware_notes.md`, section 10.
- Keep motor and power cables away from the antenna of the ESP32-S3 (left edge).
- Never connect or disconnect the stepper motor while the power is on.
- Before the first use set three switches with the power off: SW4 (voltage of J14), SW5 (voltage of J11) and SW6 (CAN termination; it is delivered with both switches on). See `docs/pinout.md`, section 8.

## Where to find what

For users and firmware writers:

- `docs/how_it_works.md`: the whole board explained, from the 12 V plug to the turning motor.
- `docs/pinout.md`: all connectors, GPIO tables, buses, switches, LEDs, test points.
- `docs/firmware_notes.md`: what the firmware must do and must not do.
- `docs/first_power.md`: how to switch on a new board for the first time.
- `docs/differences_v3_to_v4.md`: what changed since v3.1.

For the design:

- `docs/interview.md`: the questions and the answers of the owner, word for word.
- `docs/requirements.md`: the requirements, each with its source and its check.
- `docs/architecture.md`: power tree, interfaces, budgets, layers, manufacturing.
- `docs/blocks.md`: the plan of the schematic sheets.
- `parts.yaml`: every part with value, order number and the reason for it.
- `parts/cards/`: one card per part with facts from its datasheet and the page numbers.
- `parts/symbols.yaml`: symbol and net of every pin.
- `docs/images/`: pictures of the board for these documents.
- `docs/review/`: copper pictures, the PDF of the schematic and the points of the final review. `docs/review/wip/` and the floorplan pictures show earlier states of the work.
- `docs/ordering.md`: how to order: which file goes to JLCPCB and which to ROMER, and the settings.
- `release/A/`: the released files of revision A. `romer_assembly/`: the files for ROMER, with the script that makes them.
- `.pcb-rules/project.yaml`: board class, manufacturer, supplies, mechanical limits.
- `.pcb-rules/records/`: one record per design stage. `.pcb-rules/changes/`: the changes. `.pcb-rules/deviations.yaml`: accepted exceptions.

The schematic is always right. If a document and the schematic disagree, use the schematic and correct the document.

## How to look at the state of the design

The board is made with KiCad 10 and pcb-rules. Run these in this folder:

```
pcbrules status            # every stage: passed, open or out of date, and the next step
pcbrules requirements      # requirements without a check
pcbrules power             # the power tree
kicad-cli sch export pdf little_daisies_hat.kicad_sch -o /tmp/schematic.pdf
```

On 2026-12-26 the layout was complete: all parts placed, all tracks and copper areas drawn, rule check without errors, checked by an independent reviewer. The owner accepted the open points of that review on the same day; they and their conditions are in `docs/review/final_review_points.md`. The order files of revision A were made on the same day; **read `docs/ordering.md` before you send anything**. Buy U8 (MAX6793TPSD2+ or MAX6795TPSD2+) before ordering boards: no shop has confirmed stock. Revision A was frozen on 2026-12-26: do not change its files. A change to the board starts with `pcbrules change "TEXT" --by NAME`, which opens revision B. Pictures of the board and its copper layers are in `docs/review/`.

KiCad files are changed only through Copperpour, not with a text editor.
