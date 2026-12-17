# Little Daisies ESP32 Robotics HAT (`esp_custom`)

Custom **56 × 65 mm 4-layer** Raspberry Pi HAT-compatible ESP32-WROOM-32E robotics controller board designed in **KiCad 10** and validated/routed with [`kicad-tools`](https://github.com/rjwalters/kicad-tools) + [`michpro/kicad-tools`](https://github.com/michpro/kicad-tools) Agent Skill.

![PCB Top 3D Render](docs/images/pcb_top_3d.png)

---

## Key Hardware Features

| Subsystem | Component | RefDes | Key Details |
| :--- | :--- | :---: | :--- |
| **MCU** | ESP32-WROOM-32E | `U3` | Wi-Fi/BLE, antenna keepout zone on all copper layers |
| **9-DOF IMU** | Bosch **BNO055** (LGA-28) | `U9` | 9-axis absolute orientation sensor on I2C (`0x28`), `IMU_INT` → `GPIO36` (`SENSOR_VP`), `~RESET` driven by `U8` |
| **3-Ch Power Monitor** | TI **INA3221** (VQFN-16) | `U10` | I2C (`0x40`), `BMS_ALERT` → `GPIO39` (`SENSOR_VN`), monitors `+12V` (`R24`), `+5V` (`R25`), and `+3V3` (`R26`) via 10 mΩ 1206 shunts |
| **HV Dual LDO & Supervisor** | ADI **MAX6793TPSD2+T** (TQFN-20) | `U8` | 5–72 V input (`+12V`), clean `+3V3_SENS` (OUT1, 150 mA) for IMU & INA3221, `+5V_AUX` (OUT2, 150 mA), power-fail monitor (`PFI` @ ~9.44 V), active-low `~RESET` supervisor |
| **5V Buck Converter** | TI **LM2596S-5** (TO-263-5) | `U4` | 12V→5V 3A step-down with `L1` (33 µH), `D2` (SS34 Schottky), `C19`/`C20` (22 µF) |
| **3.3V Main LDO** | **AMS1117-3.3** (SOT-223) | `U2` | Main 3.3V rail for ESP32 & logic |
| **Dual DC Motor Driver** | Toshiba **TB6612FNG** (SSOP-24) | `U6` | Dual H-bridge (`J15` Motor A, `J10` Motor B), `+12V` VM, `+3V3` VCC |
| **USB-to-UART + ESD** | **CH340G** + **USBLC6-2SC6** | `U5`, `U1` | USB-C (`J1`), 12 MHz crystal (`Y1`), EN (`SW1`) & BOOT (`SW2`) buttons |
| **Level Shifters** | 6× **BSS138** (SOT-23) | `Q3`–`Q8` | Bidirectional 3.3V ↔ `+XV` (selectable 3.3V/5V via `J12`) for SPI (`J11`) & I2C (`J14`) |
| **Interfaces & I/O** | 4× Servo, 4× ADC/DAC, RPi 2×20 | `J2`–`J9`, `J13` | Raspberry Pi 4 40-pin HAT header (`J13`), 4× servo headers, 2× ADC, 2× DAC |

---

## Repository Structure

```text
esp_custom/
├── .agents/skills/kicad-tools/        # Integrated kicad-tools Agent Skill (michpro/kicad-tools)
├── hardware/                          # KiCad 10 project, schematics, 4-layer PCB & custom symbols
│   ├── little_daisies_dev_board.kicad_pro
│   ├── little_daisies_dev_board.kicad_sch
│   ├── esp_main_board.kicad_sch
│   ├── little_daisies_dev_board.kicad_pcb
│   ├── sym-lib-table
│   └── libs/
│       └── esp_custom.kicad_sym       # Custom MAX6793TPSD2+T symbol
├── manufacturing/                     # JLCPCB Gerbers, drill files, BOM, CPL & manifest
├── docs/
│   ├── SCHEMATIC_WIRING_GUIDE.md      # Wiring & pin allocation reference
│   ├── component_specifications.md    # Technical specifications
│   ├── DATASHEET_LINKS.md             # Manufacturer datasheet links
│   └── images/                        # 3D top/bottom PCB renders
└── README.md
```

---

## PCB Stackup (4-Layer JLCPCB)

* **Dimensions:** 56.0 × 65.0 mm (standard Raspberry Pi HAT outline, 4× M2.75 mounting holes)
* **Layer 1 (`F.Cu`):** Primary signal routing + SMD components
* **Layer 2 (`In1.Cu`):** Solid `GND` reference plane (with ESP32 antenna keepout)
* **Layer 3 (`In2.Cu`):** Power planes (`+3V3`, `+5V`, `+12V`, `VBUS`) with ESP32 antenna keepout
* **Layer 4 (`B.Cu`):** Secondary signal routing

---

## Using `kicad-tools` (`kct`)

This repository includes the `kicad-tools` Agent Skill under `.agents/skills/kicad-tools/`. To run validation or manufacturing exports locally:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install kicad-tools

# Validate schematic-to-PCB sync
kct validate --sync hardware/little_daisies_dev_board.kicad_sch hardware/little_daisies_dev_board.kicad_pcb

# Run JLCPCB DRC check
kct check hardware/little_daisies_dev_board.kicad_pcb --mfr jlcpcb

# Generate BOM
kct bom hardware/little_daisies_dev_board.kicad_sch --group --format table
```
