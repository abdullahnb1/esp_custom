# Architecture of little_daisies_hat

Written by `pcbrules new` on 2026-12-25. Stage `architecture` (kb/workflow/stages/02-architecture.yaml): the
decisions the schematic follows, approved with the block plan. This document is for people; the numbers the
tool checks are in `rails:` of `.pcb-rules/project.yaml` (`pcbrules power` prints the tree). Replace each
line in parentheses with the text; a section with only that line counts as empty.

## Power tree

- **+12V** (nets VIN, VIN_FUSED, +12V_IN, +12V): 9.0 to 12.6 V from the terminal J16 through a 7 A fuse, a P-channel
  MOSFET and a shunt. Sustained worst case 3.9 A: DC motors 2 x 0.7 A, stepper 0.8 A, 12 V output 0.5 A, sensor LDO
  0.06 A, buck input about 1.2 A.
- **+5V** (nets +5V_BUCK, +5V): LM2596S-5.0, 3 A. Sustained 2.2 A: servos 1.2 A (4 x 0.3 A running), 3.3 V chain, LEDs,
  5 V output 0.1 A, the CAN, RS485 and TTL connectors 0.05 A each. Peak 3.0 A with the servos at the owner's 2 A budget: inside
  the 3 A rating, above the 80 % sustained margin, so the 2 A is a peak, not a continuous load.
- **+5V_SYS**: 5.0 V, the logic supply: a P-MOSFET (Q8) passes +5V while USB is absent; with USB plugged in it is off and an SS34
  brings VBUS (about 4.6 V, the regulator then runs near its dropout). USB therefore never charges the servo and output capacitors and never feeds the unpowered buck.
- **VBUS**: 5 V from USB-C, 0.5 A: programming, logic and display only.
- **+3V3** (nets +3V3_REG, +3V3_RAW, +3V3): AMS1117-3.3 from +5V_SYS, 0.51 A worst case (ESP32-S3 at 0.25 A: 283 mA transmitting, 60 % of the time; its peaks come from the capacitors).
- **+3V3_SENS**: MAX6793 output 1 from +12V: IMU, INA3221, I2C pull-ups, 0.03 A.
- **+5V_AUX**: MAX6793 output 2 from +12V: brought to a test point only, as in v3.1 (there it fed nothing).
- **LED_VDD** (4.7 V, behind D13), **OLED_VBAT** (3.78 V, U20), **RP_1V1** (inside the RP2040), **V_I2C** and **V_SPI** (3.3 or 5 V by
  slide switch): small supplies local to one block.
- The Pi's 5 V pins are not connected and its 3.3 V pins only drive two transistor gates (owner, Q-PWR-5).

## Interfaces

| Connector | Carries | Speed / level | Protection |
| --- | --- | --- | --- |
| J16 screw terminal | 12 V in | 5 A | fuse, reverse MOSFET, TVS |
| J1 USB-C | ESP32-S3 native USB | 12 Mbit/s | USBLC6-2SC6 |
| J13 2x20 socket | Pi UART0, SPI0, I2C1, IRQ, resets, SWD | 3.3 V | series resistors, transistor isolation |
| J15, J10 | DC motors A, B | 0.7 A continuous | thermal cut-out inside the TB6612FNG (its datasheet gives no over-current protection to rely on); the ESP32-S3 stops the motors on MON_ALERT_N |
| J27 JST-XH 4P | stepper | 1.2 A RMS per phase | driver protection |
| J2, J3, J4, J5 | servos GND / +5V / PWM | 3.3 V PWM | series resistors |
| J23 JST-GH | CAN: +5V, CANH, CANL, GND | up to 1 Mbit/s | ESD inside SN65HVD230 |
| J24 JST-GH | RS485: +5V, A, B, GND | up to 10 Mbit/s | only the ESD rating of the SP3485EN, 2 kV HBM (see below) |
| J25 JST-GH | TTL: +5V, TX, RX, GND | 5 V | ESD inside TXS0102 |
| J14 | external I2C: GND, V_I2C, SCL, SDA | 3.3 or 5 V | TXS0102 |
| J11 | external SPI: V_SPI, GND, SCK, MOSI, MISO, CS | 3.3 or 5 V | TXS0104E |
| J6 to J9 | ADC 1, 2 and DAC 1, 2 | 0 to 3.3 V | RC filters |
| J28, J32 JST-XH 2P | 12 V and 5 V out | 0.5 A / 0.1 A sustained | input fuse, buck current limit |
| J17 | RP2040 SWD: SWCLK, GND, SWDIO | 3.3 V | none, bench use |

J11 and J14 follow the pin order of the v3.1 documentation; the v3.1 schematic had another order on both.

**RS-485 port, ESD:** no protection part is fitted between J24 and the SP3485EN (U16). The port relies on the ESD protection inside
the SP3485EN, and its datasheet gives only +-2 kV human body model (HBM) for it (Rev. 2.0.2, page 2), with no other ESD rating. The
HBM test is made for handling a part, not for a cable that is plugged in and touched in use.

## Budget

- Input: 3.9 A at 12 V sustained, 47 W, almost all of it motors.
- LM2596 at 5 V 2.2 A and about 80 % efficiency: 2.7 W lost, in the IC and D2, on the bottom thermal area.
- AMS1117: (5.0 - 3.3) V x 0.51 A = 0.87 W at most. The layout gives its tab 95 mm2 of copper (78 on the bottom, 17 on the top, 7 vias). With about 4 W of losses on the whole board in still air at 45 C, the layout review estimates a junction near 117 C (limit 125 C). U2 is the hottest part of the board.
- TMC2209 at 1.2 A RMS: about 1.5 W. TB6612 at 2 x 0.7 A: about 0.7 W.
- MAX6793: (12.6 - 3.3) V x 0.03 A = 0.3 W.
- RP2040: all 30 GPIO used. ESP32-S3: IO1, IO42 free (IO3, IO45, IO46 are straps and stay open).
- Heat (owner, change 0001): everything at full load for a long time is too hot in still air. The firmware limits it: stepper hold
  current reduced, motors ramped, about 4 W of losses on the board. A small fan is needed only for full power all the time.
- Correction after the layout (final review, 2026-12-26): in still air 4 W holds up to about 30 C air. At 45 C the limit is about 3 W, because the
  ESP32-S3 module, the display and the BNO055 are rated for 85 C. Above that a fan is needed.

## Layers and size

Four layers: signal and parts / GND / +3V3 with power areas / signal and parts. The RP2040 (0.4 mm pitch), USB, the
buck and the motor currents need an unbroken ground under them. 85 x 56 mm is fixed by the Pi 4B. The parts of v3.1 need
about 4100 mm2 of courtyard against 2 x 4760 mm2; the additions here (fuse, MOSFET, TVS, three electrolytics, small
transistors) about 500 mm2. The small ICs move to the bottom where v3.1 crowded the top. Boards sit about 20 mm apart
(a normal socket plus a stacking header as riser), so low parts fit under the whole board left of x = 66 mm.

## Fab and assembly

Bare boards from JLCPCB, standard 4-layer process, ENIG, drills 0.3 mm and larger; ROMER assembles both sides on its SMT line
and solders the through-hole parts by hand. Parts: ROMER stock first, then Turkish distributors, then Mouser or DigiKey
delivered to Turkey. The OLED panel comes from BuyDisplay; its tail is a plug-in type with a stiffener, so it goes into a
soldered 15-pin 0.5 mm FPC connector and the glass is taped to the board: permanent, but not soldered directly.
