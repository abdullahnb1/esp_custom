# Little daisies HAT

A robot controller board that sits on a Raspberry Pi 4B. It drives motors, talks to industrial buses, and measures position, current and battery voltage.
The current design is **v4, revision A**.

![The little daisies HAT v4](hardware/little_daisies_hat/docs/images/board_angle_top.jpg)

*Computer picture of the released board. The board has not been built yet.*

## What it can do

- **Moves:** 2 DC motors, 1 stepper motor, 4 small servos.
- **Talks:** CAN, RS-485, 5 V serial, external I2C and SPI at 3.3 or 5 V, USB-C, Wi-Fi, Bluetooth LE.
- **Measures:** orientation, current and voltage of three supplies, battery level, 2 analog inputs.
- **Shows:** a small display, 4 RGB LEDs, 3 supply LEDs.
- **Works with the Pi:** serial, SPI, I2C, interrupt, reset of both computers, programming of the RP2040.

Two small computers share the work, so the motors do not depend on a busy Raspberry Pi:

```mermaid
flowchart LR
  PI["Raspberry Pi 4B"] <--> RP["RP2040<br/>talks and measures"]
  RP <--> ESP["ESP32-S3<br/>moves things"]
  RP <--> A["CAN, RS-485, sensors,<br/>display, analog"]
  ESP <--> B["motors, servos, USB-C,<br/>Wi-Fi, 5 V serial, SPI"]
  P["12 V supply or 3S battery"] --> HAT["fuse and protection<br/>5 V and 3.3 V supplies"]
  HAT --> RP
  HAT --> ESP
```

**[How the board works](hardware/little_daisies_hat/docs/how_it_works.md)** explains everything step by step, with pictures.

## Where things are

![Top side with names](hardware/little_daisies_hat/docs/images/map_top.png)

![Bottom side with names](hardware/little_daisies_hat/docs/images/map_bottom.png)

## Main facts

| | |
| --- | --- |
| Size | 85 x 56 mm, same holes as the Raspberry Pi 4B, about 20 mm above it |
| Supply | 9.0 to 12.6 V at J16, 5 A at most. **Never above 15 V** |
| Raspberry Pi | needs its own supply; the two boards do not feed each other |
| DC motors | 0.7 A each, all the time |
| Stepper motor | 1.2 A per coil |
| Servos | 5 V, 2 A together for a short time |
| Circuit board | 4 layers, 1.6 mm, ENIG, 232 parts on both sides |
| Heat | without a fan, at most 4 W of losses up to 30 C and 3 W at 45 C |

## Status

| | |
| --- | --- |
| Schematic and layout | finished, rule check without errors, checked by an independent reviewer |
| Order files | made and frozen as revision A on 2026-12-26 |
| First real board | not built yet: heat, current and radio values are calculated, not measured |
| Firmware | not written yet; the rules for it are in the firmware notes |

## Documents

| You want to | Read |
| --- | --- |
| understand the board | [how_it_works.md](hardware/little_daisies_hat/docs/how_it_works.md) |
| connect something | [pinout.md](hardware/little_daisies_hat/docs/pinout.md) |
| write firmware | [firmware_notes.md](hardware/little_daisies_hat/docs/firmware_notes.md) |
| order boards and parts | [ordering.md](hardware/little_daisies_hat/docs/ordering.md), [purchase_list.md](hardware/little_daisies_hat/docs/purchase_list.md) |
| switch on a new board | [first_power.md](hardware/little_daisies_hat/docs/first_power.md) |
| see the schematic | [schematic_v4.pdf](hardware/little_daisies_hat/docs/review/schematic_v4.pdf) |
| change the design | [the README of the board](hardware/little_daisies_hat/README.md) |

## Folders

```text
esp_custom/
├── hardware/little_daisies_hat/     the current board, v4
│   ├── little_daisies_hat.kicad_pro   open this in KiCad 10
│   ├── docs/                          explanation, pinout, firmware notes, pictures
│   ├── release/A/                     files for JLCPCB (bare board), frozen
│   ├── romer_assembly/                files for ROMER (assembly)
│   └── parts.yaml                     every part, with the reason for it
├── hardware/little_daisies_dev_board.*, *.kicad_sch, libs/    the old board, v3.1
├── manufacturing/                     order files of the old board, v3.1
└── docs/                              documents of the old board, v3.1
```

## The old board, v3.1

The first design is kept for reference: [README_v3.1.md](docs/README_v3.1.md). **Do not order the files in `manufacturing/`.** Four tracks of that board were never finished, and its sensor, Raspberry Pi SPI and stepper circuits had errors. What changed and why: [differences_v3_to_v4.md](hardware/little_daisies_hat/docs/differences_v3_to_v4.md).
