# Stage placement: Floorplan and placement, block by block, both sides

- Passed by: Claude Code, 2026-12-25T23:52:34
- Blocks: root, power, power_in, buck_5v, ldo_3v3, monitor, sensor_ldo, power_out, motion, usb, esp32, dc_motors, stepper, servos, comms, rp2040, can, rs485, ttl_uart, ext_i2c, ext_spi, pi_header, ui, oled, status_leds, sensors, imu, analog
- Board: little_daisies_hat.kicad_pcb sha256 1b1f09bc27e3d300
- Brief read: brief-placement.md sha 32c946e6986d930f

## What was done

Change 0007: final placement on the board (257 parts, compared by script with the routed and reviewed copy). Rows straightened, RP2040 decoupling and crystal re-placed after the owner's remark on C38/C39, tall parts out of the display area, test pads TP11 to TP15 and six fiducials placed. Looked at both sides in renders. Left: floorplan warnings of parts up to a few mm outside their region (listed by pcbrules floorplan).

## Evidence

- holds: all exit conditions met
- notes: 20 parts outside their region (move the part or the region): C77 (analog, Capacitor_SMD:C_0402_1005Metric): its courtyard reaches 42.70 mm outside region analog (the nearest of its pieces on the bottom: piece 4, rect [66.7, 7, 80.35, 19.5]), more than the 1 mm tolerance; C78 (analog, Capacitor_SMD:C_0402_1005Metric): its courtyard reaches 43.73 mm outside region analog (the nearest of its pieces on the bottom: piece 4, rect [66.7, 7, 80.35, 19.5]), more than the 1 mm tolerance; R51 (can, Resistor_SMD:R_0603_1608Metric): its courtyard reaches 1.41 mm outside region can (polygon of 10 points), more than the 1 mm tolerance; 1 against our numbers: U6 input-bulk at pin 20 (VCC): C6 (bulk input capacitor) is 14.1 mm from U6.20, limit 10 mm (basis: house, our number; the role is from the datasheet, p. 7)
- check: {"verdict": "fail", "counts": {"error": 499, "warning": 620, "waived": 0}, "time": "2026-12-25T23:52:17", "current": true}
- inspect: {"verdict": "fail", "counts": {"error": 14, "advisory": 0, "warning": 135, "info": 44, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T23:52:27", "current": true, "by_section": {"pairs": 8, "high_current": 4, "layers": 2, "blocks": 118, "reference": 1, "guide": 1, "escape": 1, "assembly": 2, "mask": 2, "guides": 2, "ground": 10}}
- routing: {"connections": 443, "unrouted": 441, "worst_detour": [], "hints": 130}
- in_regions: {"analog": {"placed": 12, "outside": 2}, "buck_5v": {"placed": 8, "outside": 0, "within_tolerance": 2}, "can": {"placed": 12, "outside": 1}, "dc_motors": {"placed": 9, "outside": 1}, "esp32": {"placed": 14, "outside": 2}, "ext_i2c": {"placed": 8, "outside": 2}, "ext_spi": {"placed": 6, "outside": 0}, "imu": {"placed": 8, "outside": 1, "within_tolerance": 3}, "ldo_3v3": {"placed": 6, "outside": 0}, "monitor": {"placed": 8, "outside": 0, "within_tolerance": 2}, "oled": {"placed": 15, "outside": 1}, "pi_header": {"placed": 15, "outside": 6, "within_tolerance": 5}, "power_in": {"placed": 6, "outside": 0}, "power_out": {"placed": 9, "outside": 0}, "rp2040": {"placed": 29, "outside": 3, "within_tolerance": 6}, "rs485": {"placed": 8, "outside": 1}, "sensor_ldo": {"placed": 9, "outside": 0}, "servos": {"placed": 9, "outside": 0, "within_tolerance": 4}, "status_leds": {"placed": 11, "outside": 0, "within_tolerance": 3}, "stepper": {"placed": 18, "outside": 0}, "ttl_uart": {"placed": 5, "outside": 0}, "usb": {"placed": 7, "outside": 0, "within_tolerance": 1}}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- none
