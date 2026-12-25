# Requirements for little_daisies_hat

Written by `pcbrules new` on 2026-12-25. One row per requirement. Source: `owner Q-...` (the interview answer it
comes from, docs/interview.md) or `assumed Q-...` (an assumption the owner has not confirmed). Checked by: a
rule card id, `inspect:<section or code>`, `stage:<stage or step>`, `gate`, `erc`, or `review:<what the reviewer looks
at>`. No row without a check; `TBD` anywhere keeps the stage open. `pcbrules requirements` lists what is missing.
The owner approves this file at the `requirements` checkpoint; a later change needs the stage passed again.

## Functions and interfaces

IDs `F-01`, `F-02`, ...: what the board does; each function is covered by a block of docs/blocks.md.

| ID | Requirement | Source | Date | Checked by |
| --- | --- | --- | --- | --- |
| F-01 | ESP32-S3-WROOM-1-N16 motion MCU with native USB-C, RST and BOOT buttons | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-02 | RP2040 with W25Q16JV flash as communication and sensor MCU | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-03 | RP2040 can be programmed: SWD on a header and on the Pi 40-pin header (GPIO24 SWDIO, GPIO25 SWCLK) | assumed Q-FUN-3 | 2026-12-25 | review:SWCLK and SWDIO reach the header and the Pi pins |
| F-04 | Pi link over the 2x20 header: UART0, SPI0 with the RP2040 as hardware slave, I2C1, IRQ, resets of both MCUs | owner Q-FUN-1 | 2026-12-25 | review:each net on the right Pi pin and the right RP2040 peripheral pin |
| F-05 | CAN 2.0B with MCP2515 and SN65HVD230, termination open / 120 / 60 ohm by DIP switch, JST-GH 4P | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-06 | RS485 half duplex with SP3485EN, 120 ohm termination, idle bias of at least 200 mV, JST-GH 4P | owner Q-FUN-1 | 2026-12-25 | review:bias divider calculation |
| F-07 | 5 V TTL UART through TXS0102, JST-GH 4P | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-08 | External I2C and external SPI, each with its own 3.3 V / 5 V slide switch and level shifter | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-09 | Two DC motor channels with TB6612FNG on screw terminals | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-10 | One stepper channel with TMC2209-LA-T (STEP/DIR/EN/UART/DIAG) on JST-XH 4P | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-11 | Four RC servo headers GND / +5V / PWM | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-12 | Onboard ER-OLED0.91-3W display on 4-wire SPI, the only interface its datasheet gives | owner Q-FUN-1 | 2026-12-25 | review:pin table against the panel datasheet |
| F-13 | Four WS2812B-2020 status LEDs and one LED per rail 12 V / 5 V / 3.3 V | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-14 | BNO055 IMU, INA3221 monitor of 12 V / 5 V / 3.3 V, MAX6793 sensor rail and low-battery warning at 9.4 V | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-15 | Two analog inputs and two PWM-DAC outputs with RC filters on 3-pin headers | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-16 | One 12 V and one 5 V JST-XH power output | owner Q-FUN-1 | 2026-12-25 | stage:schematic |
| F-17 | The main parts of v3.1 (MCUs, drivers, transceivers, sensors, regulators, connectors) are kept | owner Q-FUN-2 | 2026-12-25 | review:BOM against manufacturing/bom_jlcpcb.csv of v3.1 |

## Power and signals

IDs `E-01`, `E-02`, ...: supply, rails with voltage and current, protection, speeds, pairs, analog.

| ID | Requirement | Source | Date | Checked by |
| --- | --- | --- | --- | --- |
| E-01 | Input 9.0 to 12.6 V (12 V supply or 3S LiPo), up to 5 A | assumed Q-PWR-1 | 2026-12-25 | CLR-002 |
| E-02 | Input protected by a fuse, a reverse-polarity MOSFET and a TVS diode | owner Q-PWR-3 | 2026-12-25 | review:protection parts present and rated |
| E-03 | +5V supplies up to 3 A, of which 2 A for the four servos together | owner Q-PWR-2 | 2026-12-25 | TRK-004 |
| E-04 | +3V3 supplies up to 0.8 A | assumed Q-PWR-2 | 2026-12-25 | TRK-004 |
| E-05 | Pi header pins 1, 17 (3.3 V) never carry board supply and pins 2, 4 (5 V) are not connected | owner Q-PWR-5 | 2026-12-25 | review:Pi header power pins in the netlist |
| E-06 | No Pi signal holds an MCU in reset or blocks the I2C bus while the Pi is off | assumed Q-PWR-5 | 2026-12-25 | review:reset and I2C isolation transistors |
| E-07 | LM2596 input and output capacitors are low-ESR electrolytic as its datasheet asks | assumed Q-PWR-2 | 2026-12-25 | review:capacitor choice against the LM2596 datasheet |
| E-08 | DC motor outputs carry 0.7 A continuous per channel with both running (package heat limit of the TB6612FNG), stepper phases 1.2 A RMS | assumed Q-PWR-4 | 2026-12-25 | inspect:high_current |
| E-09 | USB D+/D- is routed as a 90 ohm differential pair, +-10 % | assumed Q-SIG-4 | 2026-12-25 | PAR-004 |
| E-10 | CANH/CANL and RS485 A/B are routed as pairs | assumed Q-SIG-2 | 2026-12-25 | inspect:pairs |
| E-11 | RP2040 flash and crystal are placed and routed as the Raspberry Pi hardware guide shows | assumed Q-PRC-4 | 2026-12-25 | XTL-001 |

## Mechanical

IDs `M-01`, `M-02`, ...: outline, thickness, mounting holes, fixed parts, heights, sides, enclosure.

| ID | Requirement | Source | Date | Checked by |
| --- | --- | --- | --- | --- |
| M-01 | Outline 85.0 x 56.0 mm, corner radius 3.0 mm, 1.6 mm thick | owner Q-MEC-1 | 2026-12-25 | stage:mechanical |
| M-02 | Four 3.2 mm unplated holes at (3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5), no copper of any net under the hardware | assumed Q-MEC-2 | 2026-12-25 | stage:mechanical |
| M-03 | 2x20 socket on the bottom side; seen from the top, pin 1 at (8.37, 4.77) and pin 2 at (8.37, 2.23) | owner Q-MEC-4 | 2026-12-25 | review:pad coordinates against the Pi 4B drawing |
| M-04 | About 20 mm between the boards; right of x = 66 mm nothing on the bottom side stands out more than 2 mm | owner Q-MEC-4 | 2026-12-25 | review:floorplan checkpoint |
| M-05 | CSI cable slot 3.0 x 17.0 mm centred at x = 45.0 mm, y = 36.0 to 53.0 mm, no copper within 0.5 mm | assumed Q-MEC-1 | 2026-12-25 | review:floorplan checkpoint |
| M-06 | USB-C on the bottom edge, top side, centred at x = 25.2 mm; RST and BOOT between it and the ESP32-S3 | owner, change 0001 | 2026-12-25 | review:floorplan checkpoint |
| M-07 | CAN, USB-C, TTL, RS485 and stepper connectors on the bottom edge in this order from the left; 12 V input and motor terminals on the left edge; 12 V and 5 V outputs on the right edge | owner, change 0001 | 2026-12-25 | review:floorplan checkpoint |
| M-08 | ESP32-S3 antenna at the left edge with its clearance free of copper on all layers | assumed Q-MEC-6 | 2026-12-25 | ANT-001 |
| M-09 | Drivers and regulators that make heat sit on the bottom side in an area free of through-hole pins | assumed Q-MEC-5 | 2026-12-25 | review:floorplan checkpoint |

## Environment

IDs `N-01`, `N-02`, ...: temperature, coating, elevation, handling.

| ID | Requirement | Source | Date | Checked by |
| --- | --- | --- | --- | --- |
| N-01 | Works at 0 to 45 C ambient | assumed Q-ENV-1 | 2026-12-25 | review:part temperature grades and junction temperatures |
| N-02 | No conformal coating, below 3050 m | assumed Q-ENV-2 | 2026-12-25 | CLR-002 |

## Manufacturing and test

IDs `T-01`, `T-02`, ...: fab, layers, assembly, package limits, test access, process.

| ID | Requirement | Source | Date | Checked by |
| --- | --- | --- | --- | --- |
| T-01 | JLCPCB, 4 layers, 1 oz outer, 0.5 oz inner, 1.6 mm, ENIG, drills not below 0.3 mm | owner Q-MFG-1 | 2026-12-25 | gate |
| T-02 | Every part is in ROMER stock, at a Turkish distributor, or orderable from Mouser or DigiKey to Turkey | owner Q-FUN-2 | 2026-12-25 | review:supplier column of the BOM |
| T-03 | Smallest passive 0402; every package can be placed by the ROMER SMT line | assumed Q-MFG-2 | 2026-12-25 | review:BOM package sizes |
| T-04 | A test point or header pin on each supply rail | assumed Q-MFG-3 | 2026-12-25 | review:test points reachable |
| T-05 | House layout rules apply and the gate may refuse exports | assumed Q-PRC-2 | 2026-12-25 | gate |

<!-- pcbrules:generated -->

Below this line `pcbrules requirements --append` writes the rules that follow from the class, the fab, the
house profile and the declarations (stage `constraints`). Do not edit below it.
