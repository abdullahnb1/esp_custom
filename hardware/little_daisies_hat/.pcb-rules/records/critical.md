# Stage critical: Critical routing by hand, then protected: power areas, high-current loops, pairs, analog

- Passed by: Claude Code, 2026-12-25T23:58:27
- Blocks: (the stage is not done by block)
- Board: little_daisies_hat.kicad_pcb sha256 05fcfe930d0f140c
- Brief read: brief-critical.md sha b772c8161877d67c

## What was done

Critical copper drawn by hand on a copy first (stepper, DC motor, USB 90 ohm pairs, CAN, RS-485, buck switch node, all supply copper and the inner planes), reviewed there, then put on the board in batches through Copperpour: 321 tracks, 116 vias, 26 zones, compared by script with the copy: no difference. inspect 0 errors.

## Evidence

- holds: 14 critical net(s) not locked (/comms/can/CANH, /comms/can/CANL, /comms/rs485/RS485_A, /comms/rs485/RS485_B, /motion/USB_DN_MCU, /motion/USB_DP_MCU): passing this stage records their copper, which protects it (left out of router jobs; inspect reports changes); 2 pad(s) have no free escape (U10.17, U11.34): free them before the router and the pours (inspect, section escape)
- notes: 14 critical net(s) not locked (/comms/can/CANH, /comms/can/CANL, /comms/rs485/RS485_A, /comms/rs485/RS485_B, /motion/USB_DN_MCU, /motion/USB_DP_MCU): passing this stage records their copper, which protects it (left out of router jobs; inspect reports changes); 2 pad(s) have no free escape (U10.17, U11.34): free them before the router and the pours (inspect, section escape)
- check: {"verdict": "fail", "counts": {"error": 444, "warning": 622, "waived": 0}, "time": "2026-12-25T23:58:16", "current": true}
- inspect: {"verdict": "pass", "counts": {"error": 0, "advisory": 0, "warning": 193, "info": 92, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T23:58:26", "current": true, "by_section": {"pairs": 7, "routing": 14, "planes": 10, "craft": 15, "layers": 2, "blocks": 95, "reference": 3, "guide": 29, "escape": 2, "returns": 1, "assembly": 2, "mask": 2, "guides": 11, "ground": 2}}
- routing: {"connections": 443, "unrouted": 268, "worst_detour": [["/comms/can/CANH", 2.41], ["/comms/rs485/RS485_B", 1.7], ["/comms/rs485/RS485_A", 1.52], ["/comms/rs485/RS485_A", 1.45], ["/motion/stepper/STEP_OB2", 1.29]], "hints": 103}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 12e13ec52b4e7542

## Deviations

- none

## Protected copper (fingerprint)

Recorded 2026-12-25T23:58:27 (sha256 3a38030ce646e1b5, 1 um). Router jobs leave these nets out; `inspect` reports any change as `critical-changed` until this stage is passed again.

- /comms/can/CANH: 10 items (sha256 8c964f07b9d269d8)
- /comms/can/CANL: 11 items (sha256 d82b1a053d9b1803)
- /comms/rs485/RS485_A: 15 items (sha256 24f6f696976772e7)
- /comms/rs485/RS485_B: 13 items (sha256 eaaf684ac1b10b1f)
- /motion/USB_DN_MCU: 3 items (sha256 ab07aa925d0bb167)
- /motion/USB_DP_MCU: 3 items (sha256 b33077d39c0b68ed)
- /motion/stepper/STEP_OA1: 7 items (sha256 5f63d74bacc40ec6)
- /motion/stepper/STEP_OA2: 5 items (sha256 d7b842d6185bec5a)
- /motion/stepper/STEP_OB1: 3 items (sha256 a996f4e5a200e167)
- /motion/stepper/STEP_OB2: 5 items (sha256 9f3570b04b87c14f)
- /motion/usb/USB_DN: 9 items (sha256 dcf1203c39df9920)
- /motion/usb/USB_DN_CON: 7 items (sha256 5c4b8109a192bd54)
- /motion/usb/USB_DP: 9 items (sha256 b622674538372ca7)
- /motion/usb/USB_DP_CON: 10 items (sha256 ac915a8202f74cc7)
