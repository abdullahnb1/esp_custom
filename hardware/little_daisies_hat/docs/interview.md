# Interview for little_daisies_hat

Written by `pcbrules new` on 2026-12-25. One row per question; the answer is the owner's own words,
unedited. A question the owner did not answer gets `ASSUMED: <the assumption>` with the agent's name in
By, and the requirement written from it says `assumed` in its Source. Add rows for follow-up questions
(next free number in the topic). Rows marked `yes` under Needed must have an answer or an assumption
before the `requirements` stage can close. Questions and suggested choices: kb/playbooks/interview.yaml.

## Purpose and use

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-PUR-1 | yes | What does this board do, in one or two sentences? | ASSUMED: robotics controller HAT for a Raspberry Pi 4B: motion control (DC, stepper, servo), CAN / RS485 / 5 V TTL, IMU, power monitoring, OLED and RGB status (repo docs v3.1: README.md, docs/PCB_DESIGN_HANDOFF_SPEC.md) | Claude | 2026-12-25 |
| Q-PUR-2 | yes | What is it for: a one-off prototype, a small series, or a product that must be reliable? | ASSUMED: small series for a robotics team, dedicated service, IPC class 2 (the normal choice; the owner named no class) | Claude | 2026-12-25 |
| Q-PUR-3 | no | How many will be built, and by whom are they assembled? | PCB from JLCPCB, ROMER assembles. ASSUMED: 5 boards (the "5 Boards" columns of manufacturing/purchase_list.xlsx) | Zafer Doğan Budak | 2026-12-25 |

## Functions and interfaces

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-FUN-1 | yes | Which functions must the board have? List them; each becomes one block (power input, regulator, sensor connector, ...). | "The main idea of the board is there but the routing and shematic is just unacceptable. We need to fix it from start". ASSUMED: the function list is that of the repo docs v3.1, sections 2.1 to 2.12 of the handoff specification | Zafer Doğan Budak | 2026-12-25 |
| Q-FUN-2 | no | Are any parts, modules or connectors already decided (part numbers, families, what is in stock)? | "do not change components as much as possible"; "make sure we can find the components in turkey"; Local first, Mouser/DigiKey allowed (Recommended) | Zafer Doğan Budak | 2026-12-25 |
| Q-FUN-3 | yes | Which connectors and external interfaces does it have, and what plugs into each? | ASSUMED: connectors of v3.1: USB-C, 2x20 Pi header, 12 V screw terminal, 2 DC motor terminals, stepper JST-XH 4P, 12 V and 5 V JST-XH outputs, 4 servo headers, CAN / RS485 / TTL JST-GH 4P, external I2C and SPI headers, 2 ADC and 2 DAC headers (repo docs v3.1: README.md, docs/PCB_DESIGN_HANDOFF_SPEC.md); plus one RP2040 SWD header, without which the RP2040 cannot be programmed | Claude | 2026-12-25 |
| Q-FUN-4 | no | Which of the functions are the critical ones, to be designed first? | ASSUMED: 12 V input protection, 5 V buck, motor drivers, USB, RP2040 flash and crystal | Claude | 2026-12-25 |

## Power

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-PWR-1 | yes | Where does power come from, and over what voltage range? | ASSUMED: 12 V supply or 3S LiPo, 9.0 to 12.6 V, on a screw terminal; USB-C 5 V for programming and bench use (repo docs v3.1) | Claude | 2026-12-25 |
| Q-PWR-2 | yes | Which supply rails does the board need, and what is the highest current on each? | Small servos, SG90 class (Recommended): "Budget about 2 A for all four together". ASSUMED: the other currents as in docs/architecture.md; +12V 5 A, +5V 3 A, +3V3 0.8 A | Zafer Doğan Budak | 2026-12-25 |
| Q-PWR-3 | no | Which protection is wanted at the input: reverse polarity, fuse, over-voltage, ESD? | Fuse + reverse polarity + surge (Recommended) | Zafer Doğan Budak | 2026-12-25 |
| Q-PWR-4 | no | Does any net other than a rail carry more than about 0.5 A (motor, heater, LED string, pump)? | ASSUMED: DC motor outputs 1.0 A each, stepper phases 1.2 A RMS, buck switch node 3 A (driver datasheets, small robot motors) | Claude | 2026-12-25 |
| Q-PWR-5 | no | Should this board power the Raspberry Pi through the 40-pin header? | No, Pi has its own supply (Recommended) | Zafer Doğan Budak | 2026-12-25 |

## Signals

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-SIG-1 | yes | What is the fastest signal on the board (bus and its clock or bit rate)? | ASSUMED: RP2040 QSPI flash clock 62.5 MHz (133 MHz core max, divider 2); USB is full speed 12 Mbit/s on the ESP32-S3 | Claude | 2026-12-25 |
| Q-SIG-2 | no | Are there pairs that must run together or differential pairs (USB, CAN, I2C, RS-485)? | ASSUMED: USB D+/D-, CANH/CANL and RS485 A/B run as pairs; I2C SDA/SCL together | Claude | 2026-12-25 |
| Q-SIG-3 | no | Are there sensitive analog signals, or switching regulators and other noisy nets? | ASSUMED: ADC_1 and ADC_2 are analog; LM2596 at 150 kHz, both motor drivers and the servo outputs are noisy | Claude | 2026-12-25 |
| Q-SIG-4 | no | Which high-speed interfaces does the board carry (USB 2.0, Ethernet, HDMI, ...), and what impedance must each pair have, with what tolerance? | ASSUMED: USB 2.0 90 ohm differential +-10 %, full speed only | Claude | 2026-12-25 |

## Mechanical

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-MEC-1 | yes | What is the board outline: width, height, corner radius, or a given shape? | 85x56 at ~20 mm (Recommended). ASSUMED: 3.0 mm corner radius and the 17 x 3 mm CSI slot of v3.1 stay | Zafer Doğan Budak | 2026-12-25 |
| Q-MEC-2 | yes | Mounting holes: how many, which screw, and where (from the top-left corner of the outline)? | ASSUMED: 4 holes of 3.2 mm, unplated and isolated, on the Pi 4B pattern: (3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5) (repo docs v3.1: "enlarged from standard M2.75 per user requirement") | Claude | 2026-12-25 |
| Q-MEC-3 | no | Which parts have a fixed position or edge (connectors, switches, LEDs, sensors, modules)? | ASSUMED: USB-C with RST and BOOT on the right edge, ESP32-S3 antenna out of the left edge, 12 V and motor terminals on the left edge, CAN / RS485 / TTL on the bottom edge, 2x20 header on the Pi 4B position (repo docs v3.1) | Claude | 2026-12-25 |
| Q-MEC-4 | no | Is there an enclosure or a neighbouring board? Height limits per side, keep-out areas? | 85x56 at ~20 mm (Recommended): "Normal 2x20 socket under our board plus an ordinary stacking header as a riser. About 4 mm clear above the USB jacks". ASSUMED: no enclosure | Zafer Doğan Budak | 2026-12-25 |
| Q-MEC-5 | no | Which parts go on which side, and may both sides carry parts? | ASSUMED: both sides; displays, buttons, switches, LEDs and connectors on top, heat-making drivers and regulators below for a thermal pad (repo docs v3.1) | Claude | 2026-12-25 |
| Q-MEC-6 | no | Does the board carry a radio (a module with a PCB or chip antenna, an antenna connector)? Which part, which board edge does its antenna face, and where must the board stay free of copper? | ASSUMED: ESP32-S3-WROOM-1 module, PCB antenna facing the left edge, clearance as its datasheet draws it (repo docs v3.1) | Claude | 2026-12-25 |

## Environment

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-ENV-1 | no | Where will it run: temperature range, indoors or outdoors, humidity, vibration? | ASSUMED: indoors or sheltered robot, 0 to 45 C ambient, moderate vibration | Claude | 2026-12-25 |
| Q-ENV-2 | no | Is the board conformally coated, and what is the highest operating elevation? | ASSUMED: no coating, below 3050 m | Claude | 2026-12-25 |

## Manufacturing and test

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-MFG-1 | yes | Which fab, how many copper layers, and which copper weight and board thickness? | PCB from JLCPCB, ROMER assembles. ASSUMED: 4 layers, 1 oz outer, 0.5 oz inner, 1.6 mm, ENIG, as in the repo docs v3.1 | Zafer Doğan Budak | 2026-12-25 |
| Q-MFG-2 | no | Smallest part size and package limits (hand soldering: 0603 and leaded pitch 0.5 mm, for example)? | ASSUMED: 0402 smallest passive (ROMER feeder stock), 0.4 mm pitch QFN (RP2040) placed by ROMER SMT line | Claude | 2026-12-25 |
| Q-MFG-3 | no | What must be testable: test points, a debug header, indicator LEDs? | ASSUMED: RP2040 SWD header, ESP32-S3 over USB, a test point per rail, rail LEDs | Claude | 2026-12-25 |
| Q-MFG-4 | no | How far apart should copper of low-voltage nets (up to 15 V) be? | ASSUMED: what the spacing table of the chosen standard asks (0.13 mm) | Claude | 2026-12-25 |

## Process

| ID | Needed | Question | Answer | By | Date |
| --- | --- | --- | --- | --- | --- |
| Q-PRC-1 | yes | How often do you want to be asked during the design? | Don't ask | Zafer Doğan Budak | 2026-12-25 |
| Q-PRC-2 | no | Do the house layout rules of 2026-11-14 apply, and may the gate refuse exports (enforce)? | ASSUMED: house rules, enforce (pcb-rules default) | Claude | 2026-12-25 |
| Q-PRC-3 | yes | Which documents should the board follow? The default set is shown (`pcbrules sources show`); add or drop any? | ASSUMED: the default set plus the Espressif and Raspberry Pi vendor packs, because the board carries an ESP32-S3 and an RP2040 | Claude | 2026-12-25 |
| Q-PRC-4 | no | Is there a reference design or an earlier board whose placement this one should follow (how near capacitors, crystal and protection parts stand)? | ASSUMED: the datasheets' reference designs, and the documents above where a datasheet gives no number; v3.1 is a reference for the edge positions only | Claude | 2026-12-25 |
