# Firmware notes for little_daisies_hat (v4)

This file says what the firmware of the ESP32-S3, the RP2040 and the Raspberry Pi must do, and what it must not do.
Pin tables are in `pinout.md`. Page numbers are pages of the datasheet PDF of the part.

"Start value" means: a safe value to begin with. The owner has not decided it. Test it and change it.

## 1. The most important rules

1. Configure the stepper driver over its UART **before** you switch it on. Without this it holds the full current at standstill and gets hot.
2. Ramp the DC motors. Do not jump from 0 to full speed, and do not reverse a running motor at once.
3. Stop all motors when MON_ALERT_N or PWR_FAIL_N is low. Both are also low when there is no 12 V.
4. The RP2040 must program the current limits of the INA3221. Before that, MON_ALERT_N never warns.
5. Never drive BNO_NRST or MON_ALERT_N high. Never switch on the internal pull-ups on SDA, SCL, BNO_NRST or MON_ALERT_N.
6. RP2040: set CAN_CS and OLED_CS high before you start SPI1. Both are low after reset.
7. RP2040: keep PI_RX, PI_MISO and PI_IRQ switched off (high impedance) until the Pi is seen.
8. RP2040: stop sending on the ESP32 link while the ESP32-S3 is in download mode. See section 12.
9. ESP32-S3: use IO13 (stepper UART) as open drain.
10. Do not use IO3, IO45 and IO46 of the ESP32-S3.

## 2. Which chip does what

| Job | Chip |
| --- | --- |
| DC motors, stepper, servos, 5 V TTL UART, external SPI, USB, Wi-Fi | ESP32-S3 |
| CAN, RS-485, OLED, RGB LEDs, IMU, current monitor, analog in and out, external I2C, Pi links | RP2040 |
| Reset of both MCUs, programming of the RP2040 | Raspberry Pi |

The ESP32-S3 has no I2C on this board. It cannot read the currents, the battery voltage or the IMU itself. The RP2040 must send these values over the link.
The RP2040 does not see PWR_FAIL_N. It can read the battery voltage from the INA3221. The Pi sees neither; an MCU must tell it.

## 3. What works with which supply

| Function | 12 V on | Only USB-C |
| --- | --- | --- |
| ESP32-S3, RP2040, OLED, CAN chips, RS-485 chip, analog in and out | yes | yes |
| External SPI (J11) | yes | only with SW5 at 3.3 V |
| DC motors, stepper, servos | yes | no |
| 5 V TTL port (J25), +5V pins of J23, J24, J25 | yes | no |
| RGB LEDs | yes | no |
| I2C bus, IMU, current monitor, external I2C (J14) | yes | no |
| PWR_FAIL_N, MON_ALERT_N | work | always low |

- How to see "no 12 V": both PWR_FAIL_N and MON_ALERT_N are low (ESP32-S3), or MON_ALERT_N is low and 0x40 does not answer (RP2040).
- When 12 V comes later, start these parts again from zero: TMC2209, INA3221, BNO055. They lose all their settings without 12 V. In the TMC2209, bit 0 of GSTAT tells you that it was reset (page 22).
- While 12 V is absent, keep LED_DATA low. Otherwise the pin feeds the unpowered LEDs.
- When a USB cable is plugged in, the ESP32-S3, the RP2040 and the OLED take their current from USB, **also when 12 V is on**. USB gives 0.5 A at most. The worst-case budget of the 3.3 V supply is 0.51 A. So limit the Wi-Fi transmit time and the load on the 3.3 V pins while USB is plugged in.

## 4. Safe states at boot of the motor pins

During reset the ESP32-S3 pins are inputs. Resistors on the board and inside the drivers keep the motors off. The same happens after a crash and a watchdog reset.

| Net | ESP32-S3 | Level before firmware runs | Held by | Effect |
| --- | --- | --- | --- | --- |
| MOTOR_STBY | IO6 | low | R11, 10k to GND | both DC motors off, outputs open |
| PWMA | IO4 | low | 200k inside U6 | motor A stopped |
| AIN1 | IO5 | low | 200k inside U6 | motor A stopped |
| AIN2 | IO8 | low | 200k inside U6 | motor A stopped |
| PWMB | IO16 | low | 200k inside U6 | motor B stopped |
| BIN1 | IO7 | low | 200k inside U6 | motor B stopped |
| BIN2 | IO15 | low | 200k inside U6 | motor B stopped |
| STEP_EN_N | IO10 | high | R33, 10k to +3V3 | stepper driver off, motor free |
| STEP | IO9 | floating | nothing | no effect while the driver is off |
| DIR | IO11 | low | pull-down inside U13 | no effect while the driver is off |
| STEP_UART | IO13 | high | R90, 22k to +3V3 | line idle |
| STEP_DIAG | IO12 | driven by U13 | U13 | input only: never make it an output |
| SERVO_1 | IO38 | floating | nothing | a servo can twitch at power-on |
| SERVO_2 | IO37 | floating | nothing | a servo can twitch at power-on |
| SERVO_3 | IO36 | floating | nothing | a servo can twitch at power-on |
| SERVO_4 | IO35 | floating | nothing | a servo can twitch at power-on |

- At power-on many ESP32-S3 pins, IO10 among them, go low for about 60 us (ESP32-S3 Hardware Design Guidelines, table 10). STEP_EN_N is active low, so the driver can be enabled for this short time. There are no steps then, so the motor does not run.
- Order for the setup code: first write the safe level, then make the pin an output. Set MOTOR_STBY low and STEP_EN_N high first of all.
- Drive the servo pins low early in the setup code, before anything slow (Wi-Fi, file system).

## 5. DC motors (TB6612FNG, U6)

| IN1 | IN2 | PWM | MOTOR_STBY | Result |
| --- | --- | --- | --- | --- |
| high | low | high | high | runs, output pin 1 of the connector is plus |
| low | high | high | high | runs the other way, pin 2 is plus |
| high | low | low | high | short brake |
| low | high | low | high | short brake |
| high | high | any | high | short brake |
| low | low | high | high | stop, outputs open |
| any | any | any | low | off, outputs open |

- PWM frequency: 100 kHz at most (page 3). Start value: 20 kHz.
- Limit: **0.7 A continuous per motor** with both motors running. The chip is hot at this load. The peak limit of the part is 3.2 A for 10 ms.
- The board cannot measure the current of one motor. It only measures the sum of everything on 12 V. So choose motors that stay below the limit, or limit the PWM.
- The chip has a thermal cut-out, but no over-current protection you can trust. Stop the motor yourself when it is blocked.
- Ramp the speed. Brake with a ramp too. A motor that brakes hard pushes current back into +12V. The motor supply must never go above **15 V**. The TVS diode D11 does not protect the driver: it starts to conduct at 14.4 to 15.9 V.

## 6. Stepper (TMC2209, U13)

Facts of the board:

- UART address 0. One wire: IO13, R62 (1k) in series, R90 (22k) pull-up. 8 microsteps per full step by the pins. StealthChop on. Internal clock.
- Sense resistors R35 and R36: **0.11 ohm**. Reference pin VREF: 1.65 V (R37, R38 from +3V3).

Current formula (pages 51 and 52):

```
I_rms = (CS + 1) / 32 x 0.325 V / (Rsense + 0.02 ohm) / sqrt(2) x VREF / 2.5 V

      = (CS + 1) / 32 x 1.17 A        with Rsense = 0.11 ohm and VREF = 1.65 V
```

CS is the value of IRUN (motor runs) or IHOLD (motor stands), 0 to 31.

| CS | 31 | 27 | 23 | 19 | 15 | 10 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I_rms | 1.17 A | 1.02 A | 0.88 A | 0.73 A | 0.58 A | 0.40 A | 0.29 A |

Rules:

- The limit of this board is 1.2 A RMS per coil.
- Keep the bit `I_scale_analog` in GCONF at 1 (this is the default). If you set it to 0, the driver ignores VREF and full scale is 1.77 A: too much for this board. In that case IRUN must stay at 20 or below (1.16 A).
- Some libraries calculate the current for VREF = 2.5 V. Then the real current is only 66 % of the value you ask for. Check it with a current clamp.
- Keep `internal_Rsense` at 0. Keep `vsense` at 0 for the formula above.
- Set `pdn_disable` (GCONF bit 6) to 1. The UART line is high when idle, and this level **switches off** the automatic current reduction (pages 14 and 17).
- Then program IHOLD. Start value: IRUN = 31 and IHOLD = 10 (0.40 A). The motor and the driver then stay much cooler at standstill. TPOWERDOWN must be 2 or more (page 26).
- If the axis does not need a holding torque, set STEP_EN_N high at standstill.

Setup order:

1. Keep STEP_EN_N high. Wait until PWR_FAIL_N is high (12 V present).
2. Clear GSTAT. Write GCONF, IHOLD_IRUN and TPOWERDOWN. Read IFCNT: it counts every good write.
3. Only now set STEP_EN_N low.
4. Wait at least 130 ms with the driver on before the first step. StealthChop tunes itself in this time (page 33).

UART details:

- 8 bits, no parity. 9000 baud or more (page 16). Start value: 115200 baud. The pull-up is only 22k, so do not go much faster.
- IO13 is TX and RX together and must be **open drain**. If the pin drives high while the TMC2209 answers, both fight on the line.
- The ESP32-S3 receives its own bytes back. Throw them away before you read the answer.

STEP_DIAG is high for a driver error. Set STEP_EN_N high to clear the error (page 9). It is also high for a stall when StallGuard is set up (TCOOLTHRS and SGTHRS, page 27). StallGuard4 works only in StealthChop.

## 7. Servos

- 50 Hz, pulse about 1.0 to 2.0 ms. This is the usual servo standard; check your servo. The signal is 3.3 V behind 330 ohm.
- All four servos together may take 2 A for a short time, and about 1.2 A for long. Do not start all four at the same moment: start them one after the other.
- The servo supply is the same +5V that feeds the logic. A blocked servo can pull the logic supply down.
- When a servo does not need to hold, stop its pulses.

## 8. Battery warning (PWR_FAIL_N)

- Input of the ESP32-S3, IO39, active low. The pull-up is on the board (to +3V3_SENS).
- It goes low when +12V falls below about **9.2 V** and goes high again above about **9.6 V**. With part tolerances: 9.0 to 9.5 V falling, 9.3 to 9.8 V rising.
- C84 filters short dips of about 1 ms. A motor start can still trigger it. Ask for the low level again after some 10 ms before you call the battery empty, but stop accelerating at once.
- The board works from 9.0 V, but between 9.0 V and about 9.2 V the warning is always on.
- What to do: ramp the motors down, set STEP_EN_N high and MOTOR_STBY low, stop the servos, tell the RP2040 and the Pi.
- There is no hardware cut-off. A 3S LiPo pack is damaged if nobody switches it off.

## 9. Current monitor (INA3221, U10, I2C 0x40)

| Channel | Shunt | Supply | What it measures |
| --- | --- | --- | --- |
| 1 | R24, 0.010 ohm | +12V | everything on the board that takes 12 V, and the output J28 |
| 2 | R25, 0.010 ohm | +5V | servos, RGB LEDs, 5 V connectors, and the logic when USB is not plugged in |
| 3 | R26, 0.010 ohm | +3V3 | the 3.3 V logic supply |

Scaling. The registers are signed 16-bit values. The lowest 3 bits are not used (page 28).

```
shunt voltage = register / 8 x 40 uV
current (A)   = register / 8 x 40 uV / 0.010 ohm  =  register x 0.0005
bus voltage   = register / 8 x 8 mV               =  register x 0.001   (V)
```

- One step is 4 mA. The range is +-16.38 A. The offset can be 80 uV, that is 8 mA.
- The bus voltage is measured behind the shunt.
- Alarm limits: `register = current in A x 2000`. The default (0x7FF8) means no alarm.

| Channel | Limit of the supply | Register value |
| --- | --- | --- |
| 1, +12V | 5.0 A | 10000 = 0x2710 |
| 2, +5V | 3.0 A | 6000 = 0x1770 |
| 3, +3V3 | 0.8 A | 1600 = 0x0640 |

- Critical alarm: compares every single measurement. Warning alarm: compares the average (page 31). Set both.
- With the default times one round over all three channels takes about 6.6 ms. The alarm is not faster than this. It does not protect against a short circuit; the fuse does.
- The pins WARNING and CRITICAL are joined on the net **MON_ALERT_N**. It is open drain, active low, and goes to RP2040 GPIO23 and ESP32-S3 IO2. The ESP32-S3 must stop the motors at once, without waiting for a message.
- With the latch bits WEN and CEN = 1 the line stays low until the RP2040 reads the register Mask/Enable (0x0F, page 34). Without them it goes high again by itself. Only the RP2040 can release a latched alarm; the ESP32-S3 has to ask for it.

## 10. I2C bus

- The RP2040 is the master: I2C0, SDA GPIO4, SCL GPIO25. Use the pull-ups on the board, not the internal ones. The internal pull-downs must be off.
- 400 kHz at most. Start value: 100 kHz. The BNO055 stretches the clock (page 100), so the master must allow this.
- The Raspberry Pi is wired to the same bus. Two masters without a rule will disturb each other. **This project has no rule yet.** Until there is one, let only the RP2040 use the bus, and let the Pi ask the RP2040 over UART or SPI. Do not run a bus scan on the Pi while the RP2040 works.
- The bus is cut from the Pi while the Pi is off. A Pi that is off does not block the bus.
- Devices on J14 are on the same bus. They must not use 0x28 or 0x40.

IMU (BNO055, address 0x28):

- After power-on or reset wait at least 650 ms before the first access (page 14).
- BNO_NRST (GPIO7): drive it low for a reset, then switch the pin to input. The chip U8 also holds this line low at power-on.
- There is no 32 kHz crystal. Leave the bit CLK_SEL at 0 (page 76).
- IMU_INT (GPIO6) goes high and stays high until you clear it with RST_INT (page 40).
- **Use the fusion mode without the compass: OPR_MODE = 0x08 (IMU, pages 22 and 24).** The supply current of the servos flows in the board under the sensor. At 2 A it makes a field of about 80 uT (calculated), more than the field of the earth, so NDOF (0x0C), COMPASS and M4G give a wrong heading. Tilt and turning are correct in IMU mode, but the heading is relative to the start and drifts slowly (page 24). If you need north, read the magnetometer only while the servos and motors are off, or connect a separate compass away from the board at J14.

## 11. Links to the Raspberry Pi

- UART: RP2040 UART0, TX GPIO0, RX GPIO1.
- SPI: the Pi is the master, the RP2040 is the slave (SPI0). Use **SPI mode 1 or 3** on the Pi. In mode 0 the chip select must go high after every word (RP2040 datasheet, page 485). At 133 MHz the limit is 11 Mbit/s (page 482). Start value: 1 MHz.
- The RP2040 does not release MISO when the chip select is high (page 485). So nothing else may share SPI0 of the Pi on MISO.
- PI_IRQ (GPIO18): an output of the RP2040. The active level is not decided.
- Resets: Pi GPIO27 high holds the RP2040 in reset. Pi GPIO22 high holds the ESP32-S3 in reset. Both are low by default, so a booting Pi resets nothing. **High means reset**; in v3.1 it was low.
- Programming the RP2040: SWD with Pi GPIO24 (SWDIO) and GPIO25 (SWCLK). Do not use the Pi and a probe on J17 at the same time.
- When the Pi does not use SWD, switch off its internal pull-downs on GPIO24 and GPIO25. The RP2040 has pull-ups on these lines; the two together put the clock line at a half level.

When the Pi is off or not fitted:

- No reset is active and the I2C bus works.
- PI_TX is low. The UART receiver sees this as a break. Ignore it, do not fill a buffer with it.
- Every RP2040 output that is high pushes current into the Pi: about 3 mA through 1k, up to 10 mA through 330 ohm. So keep GPIO0, GPIO18 and GPIO19 as inputs until the Pi is seen.
- There is no "Pi is on" signal on the board. A way to see it: switch on the pull-down on GPIO1 (PI_TX). When the UART of the Pi is running, the line idles high. Low for a long time means: Pi off or its UART not started.

When the Pi is on and the board has no supply: the lines from the Pi pass through resistors, and the RP2040 pins on them accept 3.3 V in this state. It is still better to leave the Pi UART and SPI unused then.

## 12. Link between the ESP32-S3 and the RP2040

- ESP32-S3: TX IO41, RX IO40. RP2040: UART1, RX GPIO21, TX GPIO20.
- The baud rate and the message format are not decided. Add a checksum and a time-out: if the link is silent, both sides must go to a safe state (motors stopped).
- **Download mode.** When the ESP32-S3 starts in download mode (BOOT held), its ROM can make some pins outputs: IO40 high, IO39 low, IO38 low (ESP32-S3 Hardware Design Guidelines, table 12). IO40 is the line on which the RP2040 sends. There is no resistor between them. If the RP2040 sends, the two outputs fight.
  - The RP2040 should send only after it has heard the ESP32-S3. When the ESP32-S3 is silent for a second, make GPIO20 an input with pull-up and wait.
  - The guidelines give another way: burn the fuse `EFUSE_DIS_USB_OTG_DOWNLOAD_MODE`. A fuse cannot be undone. Ask the owner first. Download over USB Serial/JTAG is a separate mode.
- IO39 is PWR_FAIL_N. In download mode this line is low. That does no harm.

## 13. SPI1 of the RP2040: CAN and OLED

- One bus, two devices. Change the clock for each: MCP2515 10 MHz at most, OLED **1.6 MHz** at most.
- Set both chip selects high as the first thing. Never select both.
- If two tasks use the bus, use a lock.

CAN (MCP2515, U14):

- The crystal is **16 MHz**. Many example programs use 8 MHz; then the bit rate is wrong.
- Send the SPI RESET command after power-on (page 57). The RESET pin only has a pull-up. Then set CLKEN = 0 in CANCTRL, because CLKOUT is not used (page 55).
- CAN_INT (GPIO29) is active low and stays low until all interrupt flags are cleared (page 51).
- Up to 1 Mbit/s. The termination is set by SW6, not by firmware.

OLED (DISP1, SSD1306, 128 x 32, write only):

1. OLED_RST is low at power-on. This also keeps the 3.8 V supply of the panel (U20) off.
2. After +3V3 is stable set OLED_RST high. This ends the reset and switches on U20. Wait 100 ms.
3. Send the setup commands of the panel datasheet (pages 17 to 19) with the display off (0xAE). Multiplex is 0x1F. The charge pump must be on: 0x8D, 0x14.
4. Clear the display memory. Wait 100 ms. Then display on: 0xAF.
5. To switch off: 0xAE, then 0x8D, 0x10, wait 100 ms, then OLED_RST low.

## 14. RS-485 (RP2040, PIO)

- Both hardware UARTs of the RP2040 are in use (Pi, ESP32-S3). So RS-485 needs **PIO** programs: TX on GPIO2, RX on GPIO5, direction on GPIO3.
- RS485_DE high = send. Low = receive. One line drives DE and RE together, so you do not hear your own bytes.
- Set RS485_DE high before the first start bit. Set it low only after the last stop bit has left the pin, not when the FIFO is empty. The PIO program can do this with its side-set pin.
- After reset the driver is off (R96).
- PIO use on the board: RS-485 TX, RS-485 RX and the RGB LEDs, one state machine each. The RP2040 has eight.

## 15. Ports of the ESP32-S3

- The ESP32-S3 has three UARTs. This board has three jobs for them: RP2040 link, TTL port, stepper. So use the USB Serial/JTAG port for log messages, not UART0. The ROM still prints its boot messages on IO43 (TP7).
- TTL port (J25): IO17 sends, IO18 receives. The level shifter U17 finds the direction itself. It needs +5V.
- External SPI (J11): the ESP32-S3 is the master. Start value: 1 MHz. Short wires, small capacitance.

## 16. RGB LEDs and analog pins

- RGB LEDs: 4 x WS2812B, data on GPIO8, 146 mA at full white. Use a low brightness; the heat and the current come from the 5 V supply.
- Analog in: ADC_1 = GPIO26 (ADC0), ADC_2 = GPIO27 (ADC1). Switch off the internal pull-down and the digital input of these pins. The input filter has a corner of 1.6 kHz. `voltage = value / 4096 x 3.3 V`. The reference is the +3V3 supply.
- Do not go above 3.3 V on the inputs, and put no voltage on them while the board is off.
- Analog out: DAC_1 = GPIO12 (PWM6 A), DAC_2 = GPIO9 (PWM4 B). `voltage = duty x 3.3 V`. The filter has a corner of 1.6 kHz, so use a PWM frequency of 100 kHz or more. The output has 1k: connect only high-impedance inputs.

## 17. Loading the firmware

| Chip | Normal way | If it does not start |
| --- | --- | --- |
| ESP32-S3 | USB-C (J1) | hold BOOT, press and release RST, then load over USB-C. Or UART0 on TP7 and TP8 |
| RP2040 | SWD from the Pi (GPIO24, GPIO25) or a probe on J17 | the same. SWD works also with an empty flash |

The Pi can reset the ESP32-S3, but it cannot put it into download mode. The BOOT button is needed.
The flash of the RP2040 is a W25Q16JV, 16 Mbit (2 MB). Set the flash size in the project.

## 18. Heat

The board cannot run everything at full load for a long time without a fan. In still air the losses must stay under about 4 W up to 30 C air, and under about **3 W at 45 C air**. At 4 W and 45 C the copper under the ESP32-S3 module would reach about 99 C, under the RP2040 95 C and under the BNO055 83 C, but the module, the display and the BNO055 are rated for 85 C (calculated by the layout review, not measured). The 3 W limit leaves only about 2 C of margin, with the ESP32-S3 itself at about 0.5 W. A fan removes this limit. The firmware must help:

- stepper: reduce the hold current (section 6), use the run current only as high as needed;
- DC motors: ramps, 0.7 A continuous per motor, no blocked motors;
- servos: no long blocking, no pulses when not needed;
- RGB LEDs: low brightness;
- read the temperature flags of the TMC2209 (register DRV_STATUS, 0x6F, page 35) and reduce the current at the pre-warning.

There is no temperature sensor for the regulators on the board.

## 19. Not decided yet

- Who is the I2C master while the Pi is on (section 10).
- Baud rate and message format of the Pi UART, the Pi SPI and the ESP32-S3 link; active level of PI_IRQ.
- The time of the motor ramps, the hold current of the stepper, the alarm limits.
- What the board does when the Pi is silent.
