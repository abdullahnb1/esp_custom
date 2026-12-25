# First power of a new board

Do these steps once for every new board, before the Raspberry Pi, motors, servos or the display are connected.
You need a bench supply with an adjustable current limit and a multimeter. Ground for all measurements is TP6.

`docs/bringup.md` is the full list (made by `pcbrules bringup plan`). For the first 12 V power use **this page** and not its step
`supply:+12V`: that step uses 12.6 V and a high current limit at once. Three more points of that list do not fit a board without
firmware: the 12 mA limit of `supply:VBUS` is too low (use 0.1 A), and the levels it expects at U6 STBY, U13 ENN and U16 DE are only
there when the firmware runs.

## 1. Look at the board, power off

- The plus marks of C11, C19, C20, C62, C64, C91 and the band marks of D2, D10, D11, D13 are the right way round.
- C4 is a tantalum capacitor: its band marks **plus**, not minus.
- Pin 1 of U3, U4, U6, U8, U10, U11, U13 is at the mark. No solder bridges at U11, U13 and J1.
- U4: all five pins and the tab are soldered. **An open joint at pin 4 (feedback) puts almost the full input voltage on the 5 V supply and destroys parts.**

## 2. Resistance to ground, power off

Every value must be above 10 ohm. A few seconds of rising value is normal (capacitors charge).

| Point | Net |
| --- | --- |
| TP1 | +12V |
| TP2 | +5V |
| TP3 | +3V3 |
| TP4 | +3V3_SENS |
| TP5 | +5V_AUX |
| TP11 | +5V_SYS |
| TP12 | VBUS |

Measure also from TP1 to TP2 and from TP2 to TP3: above 10 ohm too. This finds a short circuit between two supplies.

## 3. First power with a low voltage

1. Set the supply to **6.5 V** and the current limit to **0.3 A**. Connect it to J16, plus to "+".
2. Switch on and watch TP2 (+5V).

| TP2 shows | Meaning |
| --- | --- |
| 4.75 to 5.25 V | good |
| above 5.25 V (an open joint gives about 5.7 V) | switch off at once: check the joints of U4, first pin 4 |
| below 4.75 V, but not 0 V | raise the input to 7 V and measure again. If it stays low, switch off and check U4, L1 and D2 |
| 0 V, or the supply is in current limit | switch off: look for a short circuit |

3. TP3 must show 3.2 to 3.4 V, TP4 3.1 to 3.5 V.

At 6.5 V the low-battery warning is active. This is normal.

## 4. Up to 12 V

1. Raise the voltage slowly to 9 V and then to 12 V. TP2 must stay at 4.75 to 5.25 V all the time. If it rises with the input, switch off.
2. At 12 V measure TP1 to TP5 and TP11 again: 12 V, 5 V, 3.3 V, 3.3 V, 5 V, 5 V.
3. Leave the board on for some minutes and feel U4, U2, U8 and U13. Nothing may be too hot to touch without motors.

## 5. After that

**Switch the power off before you connect or disconnect anything.**

1. Switch off. Set SW4, SW5 and SW6 (see `pinout.md`, section 8).
2. Load a first program into the ESP32-S3 over USB-C, then into the RP2040 over J17 or the Pi.
3. Before you plug in the display: let the RP2040 set OLED_RST high and measure TP14 (bottom side). It must show 3.67 to 3.89 V. A higher value destroys the display: check R80, R85 and U20.
4. Switch off, plug in the display, switch on.
5. Connect servos and motors one at a time, each time with the power off. Raise the current limit step by step, never above 5 A.
