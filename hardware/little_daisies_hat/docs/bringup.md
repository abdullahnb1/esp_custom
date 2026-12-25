# Bring-up plan: little_daisies_hat.kicad_pcb

Made by `pcbrules bringup plan` on 2026-12-26T01:12:33 from board sha256 5433d16e8b06e409. Do not edit: change the project and run the command again. Record a measurement with `pcbrules bringup record STEP --value V --by NAME [--board SN]`; `pcbrules bringup report` compares the records with this plan. Nothing here is guessed: an expected value or a probe point that is not known says so.

Settings: short_min 10 ohm (house-default, not approved, kb/parts/bringup.yaml short_min); current_limit_factor 1.2 (house-default, not approved, kb/parts/bringup.yaml current_limit_factor); rail_tolerance 0.05 (house-default, not approved, kb/parts/bringup.yaml rail_tolerance); probe_size 0.6 mm (house-default, not approved, kb/parts/bringup.yaml probe_size).

Ground probe (GND): test point TP6 pad 1 (top, 1.5 mm).

## Power-up order

Steps 1 onwards in this order: no rail is powered before the rail it is made from.

| # | Step | Block | What | Expected | Probe |
| --- | --- | --- | --- | --- | --- |
| 1 | `short:VBUS` | usb | resistance from VBUS to GND (power off) | above 10ohm | test point TP12 pad 1 (top, 1 mm) |
| 2 | `short:+12V` | dc_motors | resistance from +12V to GND (power off) | above 10ohm | test point TP1 pad 1 on +12V (top, 1.5 mm) |
| 3 | `short:+3V3_SENS` | sensor_ldo | resistance from +3V3_SENS to GND (power off) | above 10ohm | test point TP4 pad 1 (top, 1.5 mm) |
| 4 | `short:+5V` | buck_5v | resistance from +5V to GND (power off) | above 10ohm | test point TP2 pad 1 on +5V (top, 1.5 mm) |
| 5 | `short:LED_VDD` | status_leds | resistance from LED_VDD to GND (power off) | above 10ohm | test point TP13 pad 1 on /ui/status_leds/LED_VDD (top, 1 mm) |
| 6 | `short:+5V_SYS` | ldo_3v3 | resistance from +5V_SYS to GND (power off) | above 10ohm | test point TP11 pad 1 (top, 1 mm) |
| 7 | `short:+3V3` | ldo_3v3 | resistance from +3V3 to GND (power off) | above 10ohm | test point TP3 pad 1 on +3V3 (top, 1.5 mm) |
| 8 | `short:RP_1V1` | rp2040 | resistance from RP_1V1 to GND (power off) | above 10ohm | test point TP15 pad 1 on /comms/rp2040/RP_1V1 (bottom, 1 mm) |
| 9 | `short:OLED_VBAT` | oled | resistance from OLED_VBAT to GND (power off) | above 10ohm | test point TP14 pad 1 on /ui/oled/OLED_VBAT (bottom, 1 mm) |
| 10 | `short:V_I2C` | ext_i2c | resistance from V_I2C to GND (power off) | above 10ohm | R22 pad 1 on /comms/ext_i2c/V_I2C (top, 0.8 mm) |
| 11 | `short:V_SPI` | ext_spi | resistance from V_SPI to GND (power off) | above 10ohm | **none** |
| 12 | `short:+5V_AUX` | sensor_ldo | resistance from +5V_AUX to GND (power off) | above 10ohm | test point TP5 pad 1 (top, 1.5 mm) |
| 13 | `look:power_in` | power_in | by eye: 2 polarised parts fitted the right way round | every part as listed | - |
| 14 | `look:buck_5v` | buck_5v | by eye: 5 polarised parts fitted the right way round | every part as listed | - |
| 15 | `look:ldo_3v3` | ldo_3v3 | by eye: 4 polarised parts fitted the right way round | every part as listed | - |
| 16 | `look:monitor` | monitor | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 17 | `look:sensor_ldo` | sensor_ldo | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 18 | `look:power_out` | power_out | by eye: 3 polarised parts fitted the right way round | every part as listed | - |
| 19 | `look:usb` | usb | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 20 | `look:esp32` | esp32 | by eye: 2 polarised parts fitted the right way round | every part as listed | - |
| 21 | `look:dc_motors` | dc_motors | by eye: 2 polarised parts fitted the right way round | every part as listed | - |
| 22 | `look:stepper` | stepper | by eye: 2 polarised parts fitted the right way round | every part as listed | - |
| 23 | `look:servos` | servos | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 24 | `look:rp2040` | rp2040 | by eye: 4 polarised parts fitted the right way round | every part as listed | - |
| 25 | `look:can` | can | by eye: 3 polarised parts fitted the right way round | every part as listed | - |
| 26 | `look:rs485` | rs485 | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 27 | `look:pi_header` | pi_header | by eye: 4 polarised parts fitted the right way round | every part as listed | - |
| 28 | `look:oled` | oled | by eye: 2 polarised parts fitted the right way round | every part as listed | - |
| 29 | `look:status_leds` | status_leds | by eye: 5 polarised parts fitted the right way round | every part as listed | - |
| 30 | `look:imu` | imu | by eye: 1 polarised parts fitted the right way round | every part as listed | - |
| 31 | `supply:VBUS` | usb | bench supply on VBUS: 5 V, current limit 0.012 A; read the current drawn | at most 12mA | test point TP12 pad 1 (top, 1 mm) |
| 32 | `supply:+12V` | dc_motors | bench supply on +12V: 12.6 V, current limit 4.63 A; read the current drawn | at most 4.631A | test point TP1 pad 1 on +12V (top, 1.5 mm) |
| 33 | `rail:VBUS` | usb | VBUS: 4.75V to 5.25V (input) | 4.75V to 5.25V | test point TP12 pad 1 (top, 1 mm) |
| 34 | `rail:+12V` | dc_motors | +12V: 11.97V to 13.23V (input) | 11.97V to 13.23V | test point TP1 pad 1 on +12V (top, 1.5 mm) |
| 35 | `rail:+3V3_SENS` | sensor_ldo | +3V3_SENS: 3.135V to 3.465V (from +12V by U8 (linear)) | 3.135V to 3.465V | test point TP4 pad 1 (top, 1.5 mm) |
| 36 | `rail:+5V` | buck_5v | +5V: 4.75V to 5.25V (from +12V by U4 (switching)) | 4.75V to 5.25V | test point TP2 pad 1 on +5V (top, 1.5 mm) |
| 37 | `rail:LED_VDD` | status_leds | LED_VDD: 4.465V to 4.935V (from +5V by D13 (diode)) | 4.465V to 4.935V | test point TP13 pad 1 on /ui/status_leds/LED_VDD (top, 1 mm) |
| 38 | `rail:+5V_SYS` | ldo_3v3 | +5V_SYS: 4.75V to 5.25V (from +5V by Q8 (switch)) | 4.75V to 5.25V | test point TP11 pad 1 (top, 1 mm) |
| 39 | `rail:+3V3` | ldo_3v3 | +3V3: 3.201V to 3.399V (from +5V_SYS by U2 (linear)) | 3.201V to 3.399V | test point TP3 pad 1 on +3V3 (top, 1.5 mm) |
| 40 | `rail:RP_1V1` | rp2040 | RP_1V1: 1.045V to 1.155V (from +3V3 by U11 (linear)) | 1.045V to 1.155V | test point TP15 pad 1 on /comms/rp2040/RP_1V1 (bottom, 1 mm) |
| 41 | `rail:OLED_VBAT` | oled | OLED_VBAT: 3.667V to 3.893V (from +5V_SYS by U20 (linear)) | 3.667V to 3.893V | test point TP14 pad 1 on /ui/oled/OLED_VBAT (bottom, 1 mm) |
| 42 | `rail:V_I2C` | ext_i2c | V_I2C: 4.75V to 5.25V (from +5V by SW4 (switch)) | 4.75V to 5.25V | R22 pad 1 on /comms/ext_i2c/V_I2C (top, 0.8 mm) |
| 43 | `rail:V_SPI` | ext_spi | V_SPI: 4.75V to 5.25V (from +5V by SW5 (switch)) | 4.75V to 5.25V | **none** |
| 44 | `rail:+5V_AUX` | sensor_ldo | +5V_AUX: 4.75V to 5.25V (from +12V by U8 (linear)) | 4.75V to 5.25V | test point TP5 pad 1 (top, 1.5 mm) |

## Block power

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 79 | `net:/PWR_FAIL_N` | functional | block plan interface PWR_FAIL_N of power (/PWR_FAIL_N) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /PWR_FAIL_N: R32 pad 2 (bottom, 0.8 mm) |
| 80 | `net:/MON_ALERT_N` | functional | block plan interface MON_ALERT_N of power (/MON_ALERT_N) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /MON_ALERT_N: R29 pad 2 (bottom, 0.8 mm) |

## Block power_in

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 13 | `look:power_in` | look | by eye: 2 polarised parts fitted the right way round: D11 (protection: orientation (pin 1 or cathode) matches the silkscreen), Q1 (mosfet: orientation matches the footprint (gate, source, drain)) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

## Block buck_5v

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 4 | `short:+5V` | resistance | resistance from +5V to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP2 pad 1 on +5V (top, 1.5 mm) |
| 14 | `look:buck_5v` | look | by eye: 5 polarised parts fitted the right way round: C19 (capacitor-electrolytic: polarity mark matches the silkscreen), C20 (capacitor-electrolytic: polarity mark matches the silkscreen), C62 (capacitor-electrolytic: polarity mark matches the silkscreen), D2 (diode: cathode band matches the silkscreen), U4 (regulator-switching: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 36 | `rail:+5V` | voltage | +5V: 4.75V to 5.25V (from +12V by U4 (switching)); idle current at most 2.204A (power tree demand (worst case); the idle value is not known) | 4.75V to 5.25V (card LM2596S-5.0 vout_min / vout_max (page 6)) | test point TP2 pad 1 on +5V (top, 1.5 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 47 | `pin:U4:ON/OFF` | voltage | U4 5 (ON/OFF) (enable-n, card LM2596S-5.0): low (enabled) once its supply is up | low, 0 V to 0 V (low: under 5 % of the 0 V it is tied to ground (GND) (rail_tolerance, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | test point TP6 pad 1 (top, 1.5 mm) |

## Block ldo_3v3

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 6 | `short:+5V_SYS` | resistance | resistance from +5V_SYS to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP11 pad 1 (top, 1 mm) |
| 7 | `short:+3V3` | resistance | resistance from +3V3 to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP3 pad 1 on +3V3 (top, 1.5 mm) |
| 15 | `look:ldo_3v3` | look | by eye: 4 polarised parts fitted the right way round: C4 (capacitor-tantalum: polarity mark (anode band) matches the silkscreen), D10 (diode: cathode band matches the silkscreen), Q8 (mosfet: orientation matches the footprint (gate, source, drain)), U2 (regulator-linear: pin 1 (or the tab) matches the footprint) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 38 | `rail:+5V_SYS` | voltage | +5V_SYS: 4.75V to 5.25V (from +5V by Q8 (switch)); idle current at most 544mA (power tree demand (worst case); the idle value is not known) | 4.75V to 5.25V (as +5V, passed on by Q8 (switch): card LM2596S-5.0 vout_min / vout_max (page 6)) | test point TP11 pad 1 (top, 1 mm) |
| 39 | `rail:+3V3` | voltage | +3V3: 3.201V to 3.399V (from +5V_SYS by U2 (linear)); idle current at most 514mA (power tree demand (worst case); the idle value is not known) | 3.201V to 3.399V (card AMS1117-3.3 vout_min / vout_max (page 2)) | test point TP3 pad 1 on +3V3 (top, 1.5 mm) |

## Block monitor

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 16 | `look:monitor` | look | by eye: 1 polarised parts fitted the right way round: U10 (sensor: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

## Block sensor_ldo

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 3 | `short:+3V3_SENS` | resistance | resistance from +3V3_SENS to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP4 pad 1 (top, 1.5 mm) |
| 12 | `short:+5V_AUX` | resistance | resistance from +5V_AUX to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP5 pad 1 (top, 1.5 mm) |
| 17 | `look:sensor_ldo` | look | by eye: 1 polarised parts fitted the right way round: U8 (regulator-linear: pin 1 (or the tab) matches the footprint) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 35 | `rail:+3V3_SENS` | voltage | +3V3_SENS: 3.135V to 3.465V (from +12V by U8 (linear)); idle current at most 56mA (power tree demand (worst case); the idle value is not known) | 3.135V to 3.465V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance) | test point TP4 pad 1 (top, 1.5 mm) |
| 44 | `rail:+5V_AUX` | voltage | +5V_AUX: 4.75V to 5.25V (from +12V by U8 (linear)); idle current at most 10mA (power tree demand (worst case); the idle value is not known) | 4.75V to 5.25V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance) | test point TP5 pad 1 (top, 1.5 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 49 | `pin:U8:RESET` | voltage | U8 8 (RESET) (reset-n, card MAX6793TPSD2+): high (released) after power-on | high, 3.135V to 3.465V (pulled up by R28 to +3V3_SENS: the window of rail:+3V3_SENS (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | R28 pad 2 (top, 0.8 mm) |
| 50 | `pin:U8:EN2` | voltage | U8 15 (EN2) (enable, card MAX6793TPSD2+): high (enabled) once its supply is up | high, 11.97V to 13.23V (tied to +12V: the window of rail:+12V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | test point TP1 pad 1 (top, 1.5 mm) |
| 51 | `pin:U8:EN1` | voltage | U8 20 (EN1) (enable, card MAX6793TPSD2+): high (enabled) once its supply is up | high, 11.97V to 13.23V (tied to +12V: the window of rail:+12V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | test point TP1 pad 1 (top, 1.5 mm) |

## Block power_out

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 18 | `look:power_out` | look | by eye: 3 polarised parts fitted the right way round: D7 (led: cathode matches the silkscreen), D8 (led: cathode matches the silkscreen), D9 (led: cathode matches the silkscreen) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

## Block motion

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 81 | `net:/ESP_RST_REQ` | functional | block plan interface ESP_RST_REQ of motion (/ESP_RST_REQ) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 82 | `net:/TTL_TX` | functional | block plan interface TTL_TX of motion (/TTL_TX) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 83 | `net:/TTL_RX` | functional | block plan interface TTL_RX of motion (/TTL_RX) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 84 | `net:/EXT_SCK` | functional | block plan interface EXT_SCK of motion (/EXT_SCK) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 85 | `net:/EXT_MOSI` | functional | block plan interface EXT_MOSI of motion (/EXT_MOSI) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 86 | `net:/EXT_MISO` | functional | block plan interface EXT_MISO of motion (/EXT_MISO) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 87 | `net:/EXT_CS` | functional | block plan interface EXT_CS of motion (/EXT_CS) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |

## Block usb

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 1 | `short:VBUS` | resistance | resistance from VBUS to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP12 pad 1 (top, 1 mm) |
| 19 | `look:usb` | look | by eye: 1 polarised parts fitted the right way round: U1 (protection: orientation (pin 1 or cathode) matches the silkscreen) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### First power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 31 | `supply:VBUS` | current | bench supply on VBUS: 5 V, current limit 0.012 A; read the current drawn; voltage from the rail's nominal 5 V (its `max:` is 5.25 V); limit from demand 0.01 A (power tree, worst case) x 1.2 (house-default, not approved, kb/parts/bringup.yaml current_limit_factor) | at most 12mA (the current limit: the board draws less with nothing connected) | test point TP12 pad 1 (top, 1 mm) |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 33 | `rail:VBUS` | voltage | VBUS: 4.75V to 5.25V (input); idle current at most 10mA (power tree demand (worst case); the idle value is not known) | 4.75V to 5.25V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance; upper end the rail's declared `max:` 5.25 V) | test point TP12 pad 1 (top, 1 mm) |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 69 | `iface:USB` | functional | interface USB (/motion/usb/USB_DP_CON, /motion/usb/USB_DN_CON, /motion/usb/USB_DP, /motion/usb/USB_DN) | unknown: what to see is not stated: give interface USB a `kind:` (i2c, uart, usb, spi) or a `check:` in project.yaml | none |

## Block esp32

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 20 | `look:esp32` | look | by eye: 2 polarised parts fitted the right way round: Q2 (mosfet: orientation matches the footprint (gate, source, drain)), U3 (mcu: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 46 | `pin:U3:EN` | voltage | U3 3 (EN) (enable, card ESP32-S3-WROOM-1-N16): high (enabled) once its supply is up | high, 3.201V to 3.399V (pulled up by R4 to +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R4 pad 2 (bottom, 0.8 mm) |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 72 | `usb:U3` | functional | USB of U3 (ESP32-S3-WROOM-1-N16): 13 (IO19), 14 (IO20) | the host enumerates the device (its VID:PID shows on the host) (kb/parts/bringup.yaml buses.usb) | none |
| 73 | `uart:U3` | functional | UART of U3 (ESP32-S3-WROOM-1-N16): 36 (RXD0), 37 (TXD0) | data at the expected baud rate on TX; a loopback or the host reads it (kb/parts/bringup.yaml buses.uart) | /motion/esp32/ESP_RXD0: test point TP8 pad 1 (bottom, 1 mm); /motion/esp32/ESP_TXD0: test point TP7 pad 1 (bottom, 1 mm) |
| 88 | `net:/motion/PWMA` | functional | block plan interface PWMA of esp32 (/motion/PWMA) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 89 | `net:/motion/AIN1` | functional | block plan interface AIN1 of esp32 (/motion/AIN1) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 90 | `net:/motion/AIN2` | functional | block plan interface AIN2 of esp32 (/motion/AIN2) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 91 | `net:/motion/BIN1` | functional | block plan interface BIN1 of esp32 (/motion/BIN1) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 92 | `net:/motion/BIN2` | functional | block plan interface BIN2 of esp32 (/motion/BIN2) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 93 | `net:/motion/PWMB` | functional | block plan interface PWMB of esp32 (/motion/PWMB) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 94 | `net:/motion/STEP` | functional | block plan interface STEP of esp32 (/motion/STEP) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 95 | `net:/motion/DIR` | functional | block plan interface DIR of esp32 (/motion/DIR) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 96 | `net:/motion/STEP_UART` | functional | block plan interface STEP_UART of esp32 (/motion/STEP_UART) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 97 | `net:/motion/STEP_DIAG` | functional | block plan interface STEP_DIAG of esp32 (/motion/STEP_DIAG) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 98 | `net:/motion/SERVO_1` | functional | block plan interface SERVO_1 of esp32 (/motion/SERVO_1) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /motion/SERVO_1: R63 pad 1 (top, 0.8 mm) |
| 99 | `net:/motion/SERVO_2` | functional | block plan interface SERVO_2 of esp32 (/motion/SERVO_2) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /motion/SERVO_2: R64 pad 1 (top, 0.8 mm) |
| 100 | `net:/motion/SERVO_3` | functional | block plan interface SERVO_3 of esp32 (/motion/SERVO_3) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /motion/SERVO_3: R65 pad 1 (top, 0.8 mm) |
| 101 | `net:/motion/SERVO_4` | functional | block plan interface SERVO_4 of esp32 (/motion/SERVO_4) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /motion/SERVO_4: R66 pad 1 (top, 0.8 mm) |

## Block dc_motors

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 2 | `short:+12V` | resistance | resistance from +12V to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP1 pad 1 on +12V (top, 1.5 mm) |
| 21 | `look:dc_motors` | look | by eye: 2 polarised parts fitted the right way round: C11 (capacitor-electrolytic: polarity mark matches the silkscreen), U6 (motor-driver: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### First power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 32 | `supply:+12V` | current | bench supply on +12V: 12.6 V, current limit 4.63 A; read the current drawn; voltage from the rail's nominal 12.6 V; limit from demand 3.86 A (power tree, worst case) x 1.2 (house-default, not approved, kb/parts/bringup.yaml current_limit_factor) | at most 4.631A (the current limit: the board draws less with nothing connected) | test point TP1 pad 1 on +12V (top, 1.5 mm) |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 34 | `rail:+12V` | voltage | +12V: 11.97V to 13.23V (input); idle current at most 3.859A (power tree demand (worst case); the idle value is not known) | 11.97V to 13.23V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance) | test point TP1 pad 1 on +12V (top, 1.5 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 48 | `pin:U6:STBY` | voltage | U6 19 (STBY) (enable, card TB6612FNG): high (enabled) once its supply is up | high, 3.201V to 3.399V (its domain VCC on +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R11 pad 1 (bottom, 0.8 mm) |

## Block stepper

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 22 | `look:stepper` | look | by eye: 2 polarised parts fitted the right way round: C91 (capacitor-electrolytic: polarity mark matches the silkscreen), U13 (motor-driver: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 54 | `pin:U13:ENN` | voltage | U13 2 (ENN) (enable-n, card TMC2209-LA-T): low (enabled) once its supply is up | low, 0 V to 165mV (low: under 5 % of the 3.3 V it is pulled up by R33 to +3V3 (rail_tolerance, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | R33 pad 2 (bottom, 0.8 mm) |
| 66 | `set:U13:BRA-GND` | check | U13: the resistor between BRA and GND (R35 110mohm) | fitted as drawn; card TMC2209-LA-T asks this part (no value range on the card) (card TMC2209-LA-T required_parts (page 10)) | - |
| 67 | `set:U13:BRB-GND` | check | U13: the resistor between BRB and GND (R36 110mohm) | fitted as drawn; card TMC2209-LA-T asks this part (no value range on the card) (card TMC2209-LA-T required_parts (page 10)) | - |

## Block servos

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 23 | `look:servos` | look | by eye: 1 polarised parts fitted the right way round: C64 (capacitor-electrolytic: polarity mark matches the silkscreen) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

## Block comms

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 102 | `net:/IMU_INT` | functional | block plan interface IMU_INT of comms (/IMU_INT) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 103 | `net:/PI_IRQ` | functional | block plan interface PI_IRQ of comms (/PI_IRQ) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 104 | `net:/RP_RST_REQ` | functional | block plan interface RP_RST_REQ of comms (/RP_RST_REQ) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 105 | `net:/SWCLK` | functional | block plan interface SWCLK of comms (/SWCLK) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /SWCLK: R79 pad 2 (bottom, 0.8 mm) |
| 106 | `net:/SWDIO` | functional | block plan interface SWDIO of comms (/SWDIO) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /SWDIO: R78 pad 2 (bottom, 0.8 mm) |
| 107 | `net:/OLED_DC` | functional | block plan interface OLED_DC of comms (/OLED_DC) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 108 | `net:/LED_DATA` | functional | block plan interface LED_DATA of comms (/LED_DATA) | unknown: no card pin function and no `interfaces:` entry says what this net carries | /LED_DATA: R48 pad 1 (top, 0.8 mm) |
| 109 | `net:/ADC_1` | functional | block plan interface ADC_1 of comms (/ADC_1) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 110 | `net:/ADC_2` | functional | block plan interface ADC_2 of comms (/ADC_2) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 111 | `net:/DAC_1` | functional | block plan interface DAC_1 of comms (/DAC_1) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |
| 112 | `net:/DAC_2` | functional | block plan interface DAC_2 of comms (/DAC_2) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |

## Block rp2040

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 8 | `short:RP_1V1` | resistance | resistance from RP_1V1 to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP15 pad 1 on /comms/rp2040/RP_1V1 (bottom, 1 mm) |
| 24 | `look:rp2040` | look | by eye: 4 polarised parts fitted the right way round: Q3 (mosfet: orientation matches the footprint (gate, source, drain)), U11 (mcu: pin 1 matches the silkscreen dot), U12 (interface: pin 1 matches the silkscreen dot), Y2 (crystal: orientation (pin 1) matches the footprint) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 40 | `rail:RP_1V1` | voltage | RP_1V1: 1.045V to 1.155V (from +3V3 by U11 (linear)); idle current at most 50mA (power tree demand (worst case); the idle value is not known) | 1.045V to 1.155V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance) | test point TP15 pad 1 on /comms/rp2040/RP_1V1 (bottom, 1 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 53 | `pin:U11:RUN` | voltage | U11 26 (RUN) (reset-n, card RP2040): high (released) after power-on | high, 3.201V to 3.399V (pulled up by R43 to +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R43 pad 2 (top, 0.8 mm) |
| 62 | `xtal:U11` | frequency | U11 oscillates on /comms/rp2040/RP_XIN / /comms/rp2040/RP_XOUT (no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size) | unknown: no crystal with a frequency fact or a readable value between /comms/rp2040/RP_XIN and /comms/rp2040/RP_XOUT | **none** |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 74 | `uart:U11` | functional | UART of U11 (RP2040): 2 (GPIO0), 3 (GPIO1), 4 (GPIO2), 7 (GPIO5), 31 (GPIO20), 32 (GPIO21) | data at the expected baud rate on TX; a loopback or the host reads it (kb/parts/bringup.yaml buses.uart) | /comms/RS485_RX: R95 pad 2 (top, 0.8 mm) |
| 75 | `spi:U11` | functional | SPI of U11 (RP2040): 13 (GPIO10), 18 (GPIO15), 27 (GPIO16), 28 (GPIO17), 30 (GPIO19), 34 (GPIO22), 36 (GPIO24), 40 (GPIO28/ADC2) | the device answers its ID read; SCK toggles with CS low (kb/parts/bringup.yaml buses.spi) | /PI_MISO: R75 pad 2 (bottom, 0.8 mm); /PI_MOSI: R74 pad 2 (bottom, 0.8 mm); /PI_SCLK: R73 pad 2 (bottom, 0.8 mm) |
| 76 | `usb:U11` | functional | USB of U11 (RP2040): 46 (USB_DM), 47 (USB_DP) | the host enumerates the device (its VID:PID shows on the host) (kb/parts/bringup.yaml buses.usb) | none |
| 113 | `net:/comms/CAN_INT` | functional | block plan interface CAN_INT of rp2040 (/comms/CAN_INT) | unknown: no card pin function and no `interfaces:` entry says what this net carries | none |

## Block can

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 25 | `look:can` | look | by eye: 3 polarised parts fitted the right way round: U14 (interface: pin 1 matches the silkscreen dot), U15 (interface: pin 1 matches the silkscreen dot), Y3 (crystal: orientation (pin 1) matches the footprint) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 55 | `pin:U14:RESET` | voltage | U14 19 (RESET) (reset-n, card MCP2515-I/ST): high (released) after power-on | high, 3.201V to 3.399V (pulled up by R46 to +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R46 pad 2 (top, 0.8 mm) |
| 63 | `xtal:U14` | frequency | U14 oscillates on /comms/can/CAN_OSC1 / /comms/can/CAN_OSC2 at 16MHz (no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size) | 16MHz (Y3 value 16MHz) | **none** |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 77 | `spi:U14` | functional | SPI of U14 (MCP2515-I/ST): 14 (SCK), 16 (SI), 17 (SO), 18 (CS) | the device answers its ID read; SCK toggles with CS low (kb/parts/bringup.yaml buses.spi) | none |

## Block rs485

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 26 | `look:rs485` | look | by eye: 1 polarised parts fitted the right way round: U16 (interface: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 56 | `pin:U16:RE` | voltage | U16 2 (RE) (enable-n, card SP3485EN-L/TR): low (enabled) once its supply is up | low, 0 V to 165mV (low: under 5 % of the 3.3 V it is its domain VCC on +3V3 (rail_tolerance, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | R96 pad 1 (top, 0.8 mm) |
| 57 | `pin:U16:DE` | voltage | U16 3 (DE) (enable, card SP3485EN-L/TR): high (enabled) once its supply is up | high, 3.201V to 3.399V (its domain VCC on +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R96 pad 1 (top, 0.8 mm) |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 78 | `uart:U16` | functional | UART of U16 (SP3485EN-L/TR): 1 (RO), 4 (DI) | data at the expected baud rate on TX; a loopback or the host reads it (kb/parts/bringup.yaml buses.uart) | /comms/RS485_RX: R95 pad 2 (top, 0.8 mm) |

## Block ttl_uart

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 58 | `pin:U17:OE` | voltage | U17 6 (OE) (enable, card TXS0102DCUR): high (enabled) once its supply is up | high, 3.201V to 3.399V (pulled up by R56 to +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R56 pad 2 (top, 0.8 mm) |

## Block ext_i2c

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 10 | `short:V_I2C` | resistance | resistance from V_I2C to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | R22 pad 1 on /comms/ext_i2c/V_I2C (top, 0.8 mm) |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 42 | `rail:V_I2C` | voltage | V_I2C: 4.75V to 5.25V (from +5V by SW4 (switch)); idle current at most 30mA (power tree demand (worst case); the idle value is not known) | 4.75V to 5.25V (as +5V, passed on by SW4 (switch): card LM2596S-5.0 vout_min / vout_max (page 6)) | R22 pad 1 on /comms/ext_i2c/V_I2C (top, 0.8 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 59 | `pin:U18:OE` | voltage | U18 6 (OE) (enable, card TXS0102DCUR): high (enabled) once its supply is up | high, 3.135V to 3.465V (pulled up by R59 to +3V3_SENS: the window of rail:+3V3_SENS (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | R59 pad 2 (top, 0.8 mm) |

## Block ext_spi

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 11 | `short:V_SPI` | resistance | resistance from V_SPI to GND (power off) (no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | **none** |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 43 | `rail:V_SPI` | voltage | V_SPI: 4.75V to 5.25V (from +5V by SW5 (switch)); idle current at most 30mA (power tree demand (worst case); the idle value is not known) (no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size) | 4.75V to 5.25V (as +5V, passed on by SW5 (switch): card LM2596S-5.0 vout_min / vout_max (page 6)) | **none** |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 60 | `pin:U19:OE` | voltage | U19 8 (OE) (enable, card TXS0104EPWR): high (enabled) once its supply is up | high, 3.201V to 3.399V (pulled up by R53 to +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R53 pad 2 (top, 0.8 mm) |

## Block pi_header

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 27 | `look:pi_header` | look | by eye: 4 polarised parts fitted the right way round: Q4 (mosfet: orientation matches the footprint (gate, source, drain)), Q5 (mosfet: orientation matches the footprint (gate, source, drain)), Q6 (mosfet: orientation matches the footprint (gate, source, drain)), Q7 (mosfet: orientation matches the footprint (gate, source, drain)) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

## Block oled

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 9 | `short:OLED_VBAT` | resistance | resistance from OLED_VBAT to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP14 pad 1 on /ui/oled/OLED_VBAT (bottom, 1 mm) |
| 28 | `look:oled` | look | by eye: 2 polarised parts fitted the right way round: DISP1 (interface: pin 1 matches the silkscreen dot), U20 (regulator-linear: pin 1 (or the tab) matches the footprint) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 41 | `rail:OLED_VBAT` | voltage | OLED_VBAT: 3.667V to 3.893V (from +5V_SYS by U20 (linear)); idle current at most 30mA (power tree demand (worst case); the idle value is not known) | 3.667V to 3.893V (feedback divider R80 / R85: Vout 3.78V (SCH-FEEDBACK), card SPX3819M5-L/TR feedback tolerance 3 % (page 8)) | test point TP14 pad 1 on /ui/oled/OLED_VBAT (bottom, 1 mm) |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 45 | `pin:DISP1:RES#` | voltage | DISP1 9 (RES#) (reset-n, card ER-OLED0.91-3W): high (released) after power-on | high, 3.201V to 3.399V (its domain VDD on +3V3: the window of rail:+3V3 (card AMS1117-3.3 vout_min / vout_max (page 2))) | R57 pad 1 (top, 0.8 mm) |
| 61 | `pin:U20:EN` | voltage | U20 3 (EN) (enable, card SPX3819M5-L/TR): high (enabled) once its supply is up | unknown: high expected; the voltage is not known: no rail, pull-up or domain gives its level | R57 pad 1 (top, 0.8 mm) |
| 64 | `set:U20:feedback` | check | R80 / R85 set OLED_VBAT to 3.78V (U20 vref 1.235V) | the fitted values give Vout 3.78V; rail OLED_VBAT is 3.78V (SCH-FEEDBACK, card SPX3819M5-L/TR feedback (page 8)) | - |
| 65 | `set:DISP1:IREF-GND` | check | DISP1: the resistor between IREF and GND (R58 560kohm) | fitted as drawn; card ER-OLED0.91-3W asks 560k (card ER-OLED0.91-3W required_parts (page 10)) | - |
| 68 | `set:U20:ADJ-GND` | check | U20: the resistor between ADJ and GND (R85 33kohm) | fitted as drawn; card SPX3819M5-L/TR asks 22k to 47k (card SPX3819M5-L/TR required_parts (page 8)) | - |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 71 | `spi:DISP1` | functional | SPI of DISP1 (ER-OLED0.91-3W): 8 (CS#), 11 (SCLK), 12 (SDIN) | the device answers its ID read; SCK toggles with CS low (kb/parts/bringup.yaml buses.spi) | none |

## Block status_leds

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 5 | `short:LED_VDD` | resistance | resistance from LED_VDD to GND (power off) | above 10ohm (house-default, not approved, kb/parts/bringup.yaml short_min) | test point TP13 pad 1 on /ui/status_leds/LED_VDD (top, 1 mm) |
| 29 | `look:status_leds` | look | by eye: 5 polarised parts fitted the right way round: D3 (led: cathode matches the silkscreen), D4 (led: cathode matches the silkscreen), D5 (led: cathode matches the silkscreen), D6 (led: cathode matches the silkscreen), D13 (diode: cathode band matches the silkscreen) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Rails in tree order

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 37 | `rail:LED_VDD` | voltage | LED_VDD: 4.465V to 4.935V (from +5V by D13 (diode)); idle current at most 150mA (power tree demand (worst case); the idle value is not known) | 4.465V to 4.935V (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance) | test point TP13 pad 1 on /ui/status_leds/LED_VDD (top, 1 mm) |

## Block imu

### Before power

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 30 | `look:imu` | look | by eye: 1 polarised parts fitted the right way round: U9 (sensor: pin 1 matches the silkscreen dot) | every part as listed (kb/parts/bringup.yaml `polarised:`) | - |

### Parts (from their cards)

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 52 | `pin:U9:nRESET` | voltage | U9 11 (nRESET) (reset-n, card BNO055): high (released) after power-on | high, 3.135V to 3.465V (pulled up by R28 to +3V3_SENS: the window of rail:+3V3_SENS (rail_tolerance 5 %, house-default, not approved, kb/parts/bringup.yaml rail_tolerance)) | R28 pad 2 (top, 0.8 mm) |

### Interfaces and buses

| # | Step | Measure | What | Expected (source) | Probe |
| --- | --- | --- | --- | --- | --- |
| 70 | `i2c:/SDA` | functional | I2C /SDA / /SCL: U9 at 0x28; U10 at 1000000; U11 host | a bus scan answers at each address below; SDA and SCL idle high (kb/parts/bringup.yaml buses.i2c) | /SDA: R20 pad 2 (top, 0.8 mm); /SCL: R21 pad 2 (top, 0.8 mm) |

## Unknown

What the plan could not fill in (fill the card, the power tree or the board, then run the command again):

- `short:V_SPI`: no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size
- `rail:V_SPI`: no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size
- `pin:U20:EN`: high expected; the voltage is not known: no rail, pull-up or domain gives its level
- `xtal:U11`: no crystal with a frequency fact or a readable value between /comms/rp2040/RP_XIN and /comms/rp2040/RP_XOUT
- `xtal:U14`: no probe point: no test point; the pads of two-terminal parts on it are at most 0.56 mm, below the 0.6 mm probe size
- `iface:USB`: what to see is not stated: give interface USB a `kind:` (i2c, uart, usb, spi) or a `check:` in project.yaml
- `net:/PWR_FAIL_N`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/MON_ALERT_N`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/ESP_RST_REQ`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/TTL_TX`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/TTL_RX`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/EXT_SCK`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/EXT_MOSI`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/EXT_MISO`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/EXT_CS`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/PWMA`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/AIN1`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/AIN2`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/BIN1`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/BIN2`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/PWMB`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/STEP`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/DIR`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/STEP_UART`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/STEP_DIAG`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/SERVO_1`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/SERVO_2`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/SERVO_3`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/motion/SERVO_4`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/IMU_INT`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/PI_IRQ`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/RP_RST_REQ`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/SWCLK`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/SWDIO`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/OLED_DC`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/LED_DATA`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/ADC_1`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/ADC_2`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/DAC_1`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/DAC_2`: no card pin function and no `interfaces:` entry says what this net carries
- `net:/comms/CAN_INT`: no card pin function and no `interfaces:` entry says what this net carries
