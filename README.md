# Little Daisies Dual-MCU Robotics HAT v2 (`esp_custom`)

Custom **56 × 65 mm 4-layer double-sided** Raspberry Pi HAT-compatible **Dual-MCU (`ESP32-WROOM-32E` + `RP2040`)** robotics controller board designed in **KiCad 10**, validated and routed with [`kicad-tools`](https://github.com/rjwalters/kicad-tools) + [`michpro/kicad-tools`](https://github.com/michpro/kicad-tools) Agent Skill.

### 3D PCB Previews (Top & Bottom Thermal-Pad Side)

| Top Side (`F.Cu` — Dual MCU, Comms JST-GH, OLED, RGB LEDs, CSI Slot) | Bottom Side (`B.Cu` — Unified Thermal Pad Zone: Power & Motor Drivers) |
| :---: | :---: |
| ![PCB Top 3D Render](docs/images/pcb_top_3d.png) | ![PCB Bottom 3D Render](docs/images/pcb_bottom_3d.png) |

---

## v2 Architecture Highlights

* **Dual-MCU Pin & Workload Split (`ESP32-WROOM-32E` + `RP2040`):**
  * **`ESP32-WROOM-32E` (`U3`):** Real-time motion & wireless control — Dual DC motor driver (`TB6612FNG`), NEMA stepper motor driver (`TMC2209-LA`), 4× RC servo PWM headers, USB-C programming (`CH340G`), and high-speed inter-MCU UART (`ESP_RP_TX`/`ESP_RP_RX`).
  * **`RP2040` (`U11`) + `W25Q16JVSS` 16 Mbit QSPI Flash (`U12`):** Communications & peripheral hub — CAN bus, RS485, 5V TTL serial, direct Raspberry Pi HAT bridge (UART + SPI + I2C + IRQ + Reset), 9-DOF IMU (`BNO055`), 3-channel power monitor (`INA3221`), 0.91" OLED display, 4× WS2812B RGB status LEDs, and analog expansion (`ADC_1/2`, `DAC_1/2`).
* **Direct Raspberry Pi HAT Communication (Zero External USB Cable):**
  * 40-pin HAT header (`J13`) directly links the Raspberry Pi to `RP2040` and the board via **UART0 (`RPI_TX`/`RPI_RX`)**, **SPI0 (`RPI_MOSI`/`RPI_MISO`/`RPI_SCLK`/`RPI_CE0`)**, **I2C1 (`SDA`/`SCL`)**, **`RPI_IRQ`**, **`RP_RUN`** (RP2040 reset), and **`RPI_ESP_RST`** (ESP32 reset).
* **Industrial Serial Interfaces with Horizontal JST GH 1.25 mm Connectors:**
  * **CAN Bus (`J23`):** `MCP2515-I/ST` (`U14`) SPI CAN controller + `SN65HVD230` (`U15`) 3.3V CAN transceiver + `120 Ω` termination (`SM04B-GHS-TB` horizontal 4-pin JST GH).
  * **RS485 (`J24`):** `MAX3485` (`U16`) 3.3V half-duplex transceiver with `120 Ω` termination & fail-safe biasing (`SM04B-GHS-TB` horizontal 4-pin JST GH).
  * **TTL Serial (`J25`):** `TXS0102DCU` (`U17`) bidirectional 3.3V ↔ 5V level-shifted UART (`SM04B-GHS-TB` horizontal 4-pin JST GH).
* **NEMA Stepper Motor Driver (`U13` + `J27`):**
  * **Trinamic `TMC2209-LA`** silent Step/Dir/UART stepper driver (`B.Cu` thermal-pad cooled, up to 2 A RMS, StealthChop2 & StallGuard4 `STEP_DIAG`) driving a 4-pin **JST XH 2.50 mm** NEMA-17 motor header (`J27`).
* **User-Friendly Onboard UI:**
  * **0.91" 128×32 I2C OLED Socket (`J26`):** Plug-in 4-pin header (`GND`, `+3V3`, `SCL`, `SDA`).
  * **4× Addressable RGB Status LEDs (`D3`–`D6`):** Straight horizontal `WS2812B-2020` indicator bar directly beneath the OLED, plus dedicated `+3V3` green (`D7`) and `+5V` amber (`D8`) power LEDs, and tactile `RST` (`SW1`), `ESP BOOT` (`SW2`), and `RP2040 BOOTSEL` (`SW3`) buttons.
* **Double-Sided Thermal-Pad Layout (`B.Cu` Unified Thermal Zone):**
  * All heat-generating power regulators and motor drivers — **`LM2596S-5` (`U4`)**, **`AMS1117-3.3` (`U2`)**, **`MAX6793TPSD2+T` (`U8`)**, **`TB6612FNG` (`U6`)**, **`TMC2209-LA` (`U13`)**, **`INA3221` (`U10`)**, `L1`, `D2`, and current-sense shunts `R24`–`R26` — are grouped on the bottom side (`B.Cu`) inside a clearly marked `THERMAL PAD ZONE` silkscreen region so a single silicone thermal pad can bridge them directly to an aluminum heatsink or robot chassis.
* **Raspberry Pi CSI Camera Port Cutout:**
  * Milled rounded **17.0 × 3.0 mm** slot (`Edge.Cuts`) aligned to the official Raspberry Pi 4B CSI ribbon port with a full 4-layer copper keepout margin so a camera flex cable passes cleanly straight through the HAT.

---

## Key Hardware Subsystems

| Subsystem | Component | RefDes | Side | Key Details |
| :--- | :--- | :---: | :---: | :--- |
| **Motion / Wi-Fi MCU** | Espressif **ESP32-WROOM-32E** | `U3` | Top | Wi-Fi/BLE, DC motors, TMC2209 stepper, 4× servos, USB-C UART |
| **Comms / Sensor MCU** | Raspberry Pi **RP2040** + **W25Q16JVSS** | `U11`, `U12` | Top | Dual Cortex-M0+, 16 Mbit QSPI Flash, 12 MHz crystal, `SW3` BOOTSEL |
| **NEMA Stepper Driver** | Trinamic **TMC2209-LA** (QFN-28) | `U13`, `J27` | Bot / Top | Silent Step/Dir/UART/StallGuard driver, 4-pin JST-XH NEMA header |
| **Dual DC Motor Driver** | Toshiba **TB6612FNG** (SSOP-24) | `U6`, `J15`, `J10` | Bot / Top | Dual H-bridge (`+12V` VM), ESP32-controlled `MOTOR_STBY` |
| **CAN-to-Serial** | **MCP2515-I/ST** + **SN65HVD230** | `U14`, `U15`, `J23` | Top | SPI CAN 2.0B controller + 3.3V transceiver, JST GH 1.25mm horiz (`+5V/CANH/CANL/GND`) |
| **RS485-to-Serial** | **MAX3485** (SOIC-8) | `U16`, `J24` | Top | Half-duplex 3.3V RS485 transceiver (`120 Ω` term), JST GH 1.25mm horiz (`+5V/A/B/GND`) |
| **TTL-to-Serial** | TI **TXS0102DCU** (VSSOP-8) | `U17`, `J25` | Top | Auto-direction 3.3V ↔ 5V UART shifter, JST GH 1.25mm horiz (`+5V/TX/RX/GND`) |
| **Onboard Display & LEDs** | **0.91" I2C OLED** + 4× **WS2812B-2020** | `J26`, `D3`–`D8` | Top | I2C OLED socket, 4-LED RGB bar (`RP2040` driven), `+3V3` & `+5V` LEDs |
| **9-DOF IMU** | Bosch **BNO055** (LGA-28) | `U9` | Top | 9-axis fusion IMU on I2C (`0x28`), `IMU_INT` → `RP2040`, `BNO_NRST` |
| **3-Ch Power Monitor** | TI **INA3221** (VQFN-16) | `U10` | Bot | I2C (`0x40`), `BMS_ALERT` → `RP2040`, monitors `+12V`/`+5V`/`+3V3` via 10 mΩ shunts |
| **HV Dual LDO & Supv.** | ADI **MAX6793TPSD2+T** (TQFN-20) | `U8` | Bot | 5–72 V input, clean `+3V3_SENS` & `+5V_AUX`, ~9.44 V 3S PFI (`PWR_FAIL_N`) |
| **5V Buck & 3.3V LDO** | TI **LM2596S-5** + **AMS1117-3.3** | `U4`, `U2` | Bot | 12V→5V 3A buck (`L1` 33 µH, `D2` SS34) + 5V→3.3V 800 mA main LDO |
| **USB-to-UART + ESD** | **CH340G** + **USBLC6-2SC6** | `U5`, `U1`, `J1` | Top | USB-C (`J1`) for ESP32 flashing/debug, `SW1` RST & `SW2` BOOT |
| **RPi 40-Pin HAT + CSI** | **Raspberry Pi 2×20** + **CSI Slot** | `J13` | Top | Direct UART0, SPI0, I2C1, IRQ, Reset + 17 × 3 mm CSI camera flex slot |

---

## Verification Summary (KiCad 10 + `kicad-tools`)

* **Schematic ↔ PCB Sync (`kct validate --sync`):** `in_sync: true` — **0 errors, 0 warnings** (138 components, 195 nets).
* **KiCad 10 DRC (`kicad-cli pcb drc --severity-all`):**
  * **Unconnected items:** `0` (100% routed)
  * **Copper clearance / shorts / hole clearance / starved thermal / edge clearance / keepout / dangling tracks:** `0`
* **4-Layer JLCPCB Stackup (`56.0 × 65.0 mm`):**
  * `F.Cu`: Top signal routing + MCUs, comms transceivers, JST-GH ports, OLED, LEDs, connectors
  * `In1.Cu`: Solid `GND` plane (with ESP32 antenna & CSI slot keepouts)
  * `In2.Cu`: Solid `+3V3` plane & power distribution (with ESP32 antenna & CSI slot keepouts)
  * `B.Cu`: Bottom signal routing + unified **Thermal Pad Zone** (`U4`, `U2`, `U8`, `U6`, `U13`, `U10`, shunts)

---

## Repository Structure

```text
esp_custom/
├── .agents/skills/kicad-tools/             # Integrated kicad-tools Agent Skill (michpro/kicad-tools)
├── hardware/                               # KiCad 10 project, 2-sheet schematics, 4-layer PCB & custom symbols
│   ├── little_daisies_dev_board.kicad_pro
│   ├── little_daisies_dev_board.kicad_sch  # Root sheet
│   ├── esp_main_board.kicad_sch            # Sheet 1: ESP32, power tree, TB6612FNG, BNO055, INA3221, servos
│   ├── rp2040_comms_peripherals.kicad_sch  # Sheet 2: RP2040, Flash, CAN, RS485, TTL, TMC2209, OLED, RGB LEDs, RPi HAT
│   ├── little_daisies_dev_board.kicad_pcb  # 4-layer double-sided routed PCB with CSI cutout
│   ├── sym-lib-table
│   └── libs/
│       └── esp_custom.kicad_sym            # Custom symbols (MAX6793, RP2040, TMC2209, MCP2515, SN65HVD230, MAX3485, TXS0102)
├── manufacturing/                          # JLCPCB production outputs (double-sided SMD + THT)
│   ├── README.md                           # Step-by-step JLCPCB ordering, PCBA & thermal-pad guide
│   ├── gerbers/                            # 4-layer Gerber X2 + Excellon drill + drill maps
│   ├── gerbers_jlcpcb.zip                  # Ready-to-upload JLCPCB Gerber archive
│   ├── bom_jlcpcb.csv                      # Grouped JLCPCB BOM (138 components)
│   └── cpl_jlcpcb.csv                      # Both-sides (Top + Bottom) JLCPCB CPL
├── docs/
│   ├── SCHEMATIC_WIRING_GUIDE.md           # Complete v2 dual-MCU pinouts, RPi HAT bridge & connector pin maps
│   ├── component_specifications.md         # Technical specs for all v2 ICs & connectors
│   ├── DATASHEET_LINKS.md                  # Official manufacturer datasheet links
│   └── images/
│       ├── pcb_top_3d.png                  # High-res Top 3D render
│       └── pcb_bottom_3d.png               # High-res Bottom 3D render (Thermal Pad Zone)
└── README.md
```

---

## Using `kicad-tools` (`kct`)

This repository includes the `kicad-tools` Agent Skill under `.agents/skills/kicad-tools/`. To validate or export locally:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install kicad-tools

# Validate schematic-to-PCB sync
kct validate --sync hardware/little_daisies_dev_board.kicad_pro --format json

# Generate BOM
kct bom hardware/little_daisies_dev_board.kicad_sch --group --format table
```
