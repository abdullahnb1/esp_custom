# How the board works

This page explains the little daisies HAT v4 from the outside to the inside: what it does, where things are, and what happens between the 12 V plug and a turning motor.
You do not need to read the schematic for it. Exact pins are in [pinout.md](pinout.md), rules for programmers in [firmware_notes.md](firmware_notes.md).

![The finished board, seen from the front](images/board_angle_top.jpg)

*Computer picture of the released board (revision A). The display, the RGB LEDs, the coil L1, the fuses and the chips U10 and U13 are drawn as simple stand-in shapes, because KiCad has no 3D model for them.*

## 1. The idea

A Raspberry Pi is good at thinking: cameras, maps, planning. It is bad at two things a robot needs: driving motors, and answering within a fixed time.
This board sits on top of the Pi and does those jobs. It has two small computers of its own:

- the **ESP32-S3** moves things: motors, servos, Wi-Fi, USB;
- the **RP2040** talks and measures: CAN, RS-485, sensors, display, and the link to the Pi.

If the Pi is busy or restarts, the two chips can keep the motors under control. This is the reason for the design. The firmware must make use of it: **no firmware is written yet.**

```mermaid
flowchart TB
  PI["Raspberry Pi 4B, own supply"]
  subgraph HAT["little daisies HAT v4"]
    direction LR
    RP["RP2040<br/>talks and measures"] <-->|"serial link"| ESP["ESP32-S3<br/>moves things"]
  end
  PI <-->|"serial, SPI, I2C, interrupt,<br/>reset, programming"| HAT
  RP <--> C["CAN, RS-485, external I2C<br/>orientation sensor, current monitor<br/>display, RGB LEDs<br/>2 analog in, 2 analog out"]
  ESP --> M["2 DC motors<br/>1 stepper<br/>4 servos"]
  ESP <--> T["5 V serial<br/>external SPI"]
  ESP <--> U["USB-C, Wi-Fi<br/>Bluetooth LE"]
```

## 2. Where things are

**Top side:** the two computers, everything you plug in, press or look at.

![Top side with names](images/map_top.png)

**Bottom side:** the power parts, the motor drivers and the socket for the Raspberry Pi. They are here because the hot and tall parts need room and a large copper area.

![Bottom side with names](images/map_bottom.png)

## 3. How the power flows

```mermaid
flowchart TB
  J16["J16: 9 to 12.6 V"] --> F1["F1 fuse, Q1 reverse protection"] --> R24["R24 measures the 12 V current"] --> V12(["+12V"])
  V12 --> MOT["DC motors U6<br/>stepper U13"]
  V12 --> J28["fuse F2<br/>12 V output J28"]
  V12 --> U8["U8 sensor supply"] --> V33S(["+3V3_SENS<br/>sensors, I2C"])
  V12 --> U4["U4 and L1<br/>5 V converter"] --> R25["R25 measures the 5 V current"] --> V5(["+5V"])
  V5 --> SRV["servos, RGB LEDs<br/>5 V output J32<br/>plugs J23, J24, J25"]
  V5 --> Q8["Q8: only while no USB is there"] --> SYS(["+5V_SYS"])
  USB["J1: USB-C 5 V"] --> D10["diode D10"] --> SYS
  SYS --> OLED["U20<br/>display supply"]
  SYS --> U2["U2<br/>3.3 V regulator"] --> R26["R26 measures the 3.3 V current"] --> V33(["+3V3<br/>both computers, logic"])
```

1. **Input.** 12 V comes in at J16. The fuse F1 opens when something is short-circuited. The transistor Q1 blocks the current if plus and minus are exchanged. The diode D11 cuts short voltage spikes.
2. **12 V** goes straight to the motor drivers. Motors need much current, but not a clean voltage.
3. **5 V** is made by U4 with the coil L1. U4 switches the 12 V on and off very fast and the coil makes a smooth 5 V from it. About 80 % of the energy arrives; the rest becomes heat. That is why this part sits on a large copper area.
4. **3.3 V for the logic** is made from 5 V by U2. It is a simple regulator and turns the difference into heat; it is the hottest part of the board.
5. **3.3 V for the sensors** is separate and comes from U8, directly from 12 V. So the motors and the computers disturb the sensors less.
6. **With a USB cable** the logic and the display take their 5 V from USB, also when 12 V is on. Q8 switches over by itself. USB never feeds motors, servos or sensors, so a laptop port cannot be overloaded by them.

What works with which supply:

| | 12 V on | only USB |
| --- | --- | --- |
| both computers, display, CAN, RS-485, analog | yes | yes |
| motors, stepper, servos, RGB LEDs | yes | no |
| orientation sensor, current monitor, I2C | yes | no |
| 5 V pins of the plugs, 5 V serial port | yes | no |

**The Raspberry Pi always needs its own supply.** The 5 V pins of its header are not connected here, so neither board feeds the other.

## 4. How it moves things

**DC motors (U6, plugs J15 and J10).** The chip U6 holds two bridges of four switches each. Two signals choose the direction; a third signal is switched on and off about 20 000 times a second. The longer it is on, the faster the motor. 0.7 A per motor all the time.

**Stepper motor (U13, plug J27).** The ESP32-S3 gives one pulse per small step and one signal for the direction. U13 shapes the current in the two coils so that the motor runs quietly. The ESP32-S3 also has a one-wire serial line to U13. It must use it at every start to set the current, because the chip gets hot otherwise. 1.2 A per coil.

**Servos (plugs J2, J4, J5, J3 for servo 1 to 4).** The board gives 5 V and a pulse 50 times a second. The length of the pulse is the angle. All four together: 2 A for a short time, about 1.2 A for long.

**Safe by default.** During a reset or a crash, resistors hold the DC motors and the stepper off. Nothing runs until the firmware asks for it. Only the servos can twitch once at power-on.

## 5. How it talks

| Port | Plug | Way through the board | Good for |
| --- | --- | --- | --- |
| CAN | J23 | RP2040, SPI, U14 (controller), U15 (line driver) | motor controllers, vehicles; many devices on two wires |
| RS-485 | J24 | RP2040, U16 (line driver) | long cables, industrial sensors |
| 5 V serial | J25 | ESP32-S3, U17 (3.3 V to 5 V) | Arduino boards, GPS, older modules |
| external I2C | J14 | the I2C bus, U18 | small sensors; SW4 selects 3.3 or 5 V |
| external SPI | J11 | ESP32-S3, U19 | fast modules; SW5 selects 3.3 or 5 V |
| USB-C | J1 | directly into the ESP32-S3, protected by U1 | loading firmware, messages to a computer |
| Wi-Fi, Bluetooth LE | antenna of U3 | - | remote control, telemetry |

- CAN and RS-485 use **two wires with opposite signals**. A disturbance hits both wires in the same way, and the receiver only looks at the difference.
- A CAN line needs 120 ohm at both ends. SW6 adds it here when this board is at an end. The resistor for RS-485 is always fitted.
- The level shifters U17, U18 and U19 are there because the computers only accept 3.3 V. **Set SW4 and SW5 before you plug a module in**, with the power off.
- The camera cable of the Pi goes through the long slot.

## 6. How it measures

- **Orientation (U9).** The chip measures turning and acceleration and calculates the tilt by itself. The compass inside cannot be used while the servos run: their current flows in the board below it. Keep strong magnets away.
- **Current and voltage (U10).** Three very small resistors (R24, R25, R26, 0.01 ohm) sit in the 12 V, 5 V and 3.3 V lines. The current makes a tiny voltage across them, and U10 reads it. When a limit is passed, it pulls one alarm line that goes to **both** computers.
- **Battery (U8).** When the 12 V falls below about 9.2 V, U8 warns the ESP32-S3. A 3S battery is then nearly empty. The board does not switch off by itself; the firmware must stop the motors.
- **Analog.** Two inputs for 0 to 3.3 V (J6, J7) and two outputs for 0 to 3.3 V (J8, J9). The outputs are fast on-off signals made smooth by a filter.

## 7. What you see

- **Three supply LEDs:** blue D9 = 12 V, red D8 = 5 V, green D7 = 3.3 V. They need no firmware. The first look at a dead board goes here.
- **Display (DISP1):** 128 x 32 points. It is dark until the firmware starts it.
- **Four RGB LEDs (D3 to D6):** one data line, any colour, free for your own use.

## 8. The Raspberry Pi link

The Pi plugs into J13 on the bottom side. Over this plug it can:

- exchange data with the RP2040 over a serial line, or faster over SPI; the RP2040 can call the Pi with an interrupt line;
- reach the sensors on the I2C bus. Two transistors per line cut the bus off while the Pi is off, so a Pi without power does not block it;
- reset both computers;
- load new firmware into the RP2040.

It cannot load the ESP32-S3 over this plug: that needs the USB-C cable. After the first time, an update over Wi-Fi is possible if the firmware supports it.

## 9. What happens when you switch on

1. The three supply LEDs come on.
2. Both computers start. Motors and stepper stay off; the display stays dark; U8 holds the orientation sensor in reset for a moment.
3. The RP2040 starts the sensors and programs the current limits. **Before that the current alarm never warns.**
4. The ESP32-S3 sees that 12 V is good, sets the stepper current, and only then switches the drivers on.
5. The two computers find each other over the serial link. If the link goes silent later, the ESP32-S3 should stop the motors.

And when something goes wrong:

| What happens | Who sees it | What stops it |
| --- | --- | --- |
| short circuit on 12 V | nobody has to | fuse F1 |
| plus and minus exchanged at J16 | nobody has to | Q1 blocks |
| too much current | U10, both computers | firmware stops the motors |
| battery nearly empty | U8, ESP32-S3 | firmware stops the motors |
| motor driver too hot | U6 or U13 themselves | the chip switches itself off |
| ESP32-S3 crashes | its watchdog, if the firmware uses it | DC motors and stepper are off during the restart |

Steps 3 to 5 and the firmware rows of the table are **what the firmware must do**. The board makes them possible; it does not do them alone.

## 10. How the circuit board is built

Four copper layers, 85 x 56 mm, 1.6 mm thick. 232 parts on both sides.

| Layer | What it does | Picture |
| --- | --- | --- |
| 1, top | parts and signals | [picture](review/traces_1_top.png) |
| 2 | ground only, without cuts: every signal has its return path directly below it | [picture](review/traces_2_ground.png) |
| 3 | 3.3 V, with areas for 12 V and 5 V | [picture](review/traces_3_power.png) |
| 4, bottom | power parts and signals | [picture](review/traces_4_bottom.png) |

- The 5 V converter, its coil and its capacitors sit close together, because the current there changes very fast.
- The antenna of the ESP32-S3 stands over the left edge, and there is no copper around it. Copper or cables near it make the Wi-Fi weak.
- The two USB lines run side by side with a calculated width, so that the signal is not reflected.
- Small holes under the hot chips carry the heat to the copper on the other layers.

## 11. The limits to remember

| | Limit |
| --- | --- |
| Input J16 | 9.0 to 12.6 V, 5 A. **Never above 15 V**, not even for a moment |
| Two DC motors | 0.7 A each |
| Stepper | 1.2 A per coil |
| All four servos | 2 A short, about 1.2 A long |
| 12 V output J28 / 5 V output J32 | 0.5 A / 0.1 A |
| Heat without a fan | 4 W of losses up to 30 C, 3 W at 45 C |

- Do not run everything at full load for a long time without a small fan.
- Switch the power off before you plug or unplug the stepper motor or the RS-485 cable.
- The numbers for heat, current and radio are calculated. They are measured for the first time on the first real board.

## 12. Read next

- First switch-on of a new board: [first_power.md](first_power.md)
- All plugs and pins: [pinout.md](pinout.md)
- Rules for the firmware: [firmware_notes.md](firmware_notes.md)
- The full schematic: [review/schematic_v4.pdf](review/schematic_v4.pdf)
- How to order: [ordering.md](ordering.md)
