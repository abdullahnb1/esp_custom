# Points of the final review for the owner

The independent reviewer judged the board fit to manufacture (2026-12-26, board file sha256 5433d16e8b06e409). 52 of 67 required questions are answered yes.
These 15 are literally "no". The reviewer recommended to accept them. The owner accepted all of them, and D-004, on 2026-12-26. The conditions in the last column still apply.

| Exception | Question | What it means | Condition |
| --- | --- | --- | --- |
| D-007 | SCHREV-7956f3 | The RS-485 socket has no extra protection against static electricity; a spark from a hand or cable can destroy the RS-485 chip, but nothing else is likely to fail. | for the first boards: plug the RS-485 cable with the power off; add a protection part (SM712) in the next version |
| D-008 | SCHREV-922248 | With a poor or long USB cable the 3.3 V supply can fall slightly too low, and the ESP32 may restart; with 12 V alone there is no problem. | use a short, good USB cable and do not run the motors with USB plugged in |
| D-009 | N-01 | On a hot day (45 C) the board works only with reduced load, or with a small fan; at normal room temperature it works within the load limits of the README. | keep the limits of the README (4 W up to 30 C, 3 W at 45 C) and measure the ESP32 temperature on the first board |
| D-010 | DEC-001 | Some small supply capacitors of the RP2040 and of the display regulator sit on the other side of the board, directly behind the chip; this is common practice and works. | there is no room on the chip's own side |
| D-011 | PWR-005 | The capacitors and the diode of the 5 V converter stand close to its coil, because they belong to it; one of our guides would like more air. | the coil is a shielded type |
| D-012 | PLN-006 | The USB lines pass a 1 mm hole area in the ground layer right at the socket; at this USB speed it makes no difference. | - |
| D-013 | PWR-004 | The stepper tracks are a little narrower than one guide wishes; they get about 10 C warmer at full current, half of the allowed rise. | - |
| D-014 | RTE-003 | One stepper track runs near the board edge, and the flash memory lines pass above the coil; this can make slightly more radio noise, not a fault. | a full ground layer lies between the flash lines and the coil |
| D-015 | REF-001 | One support capacitor for the logic supply of the DC motor driver is 14 mm away instead of 10 mm; that supply takes only about 1 mA. | - |
| D-016 | RTE-004 | Some thin tracks pass under resistors and capacitors; the distances are within the rules, it only makes later repair by hand harder. | - |
| D-017 | CRF-001 | Some tracks do not end exactly in the middle of their pads; this matters only for later editing in KiCad, not for the finished board. | - |
| D-018 | MIX-001 | Two programming lines of the RP2040 pass between the analog sockets; they are silent while the board works. | do not trust analog readings while a debugger is connected |
| D-019 | PAR-003 | Some slow lines come closer to the USB lines than a guide for very fast signals asks; this USB port is slow enough. | - |
| D-020 | T-02 | No shop has confirmed stock of the sensor supply chip U8 (MAX6793); without it the motion sensor, the current monitor and the I2C bus do not work. | only if U8 (or MAX6795TPSD2+, which fits the same pads) is bought before the boards are ordered |
| D-021 | FLOW-ff09fc | The names of the test points TP3 and TP4 are printed above, not beside them, so one can mix up the two 3.3 V pads. | the pinout document says which is which; both carry 3.3 V, a mix-up does no harm |

D-004, confirmed again on 2026-12-26: the data cards of the transistors AO4407A and AO3401A stay marked "draft", because the checker cannot read currents that are printed with a minus sign.
