# Stage library: Symbols and footprints

- Passed by: Claude Code, 2026-12-25T18:36:57
- Blocks: (the stage is not done by block)
- Board: little_daisies_hat.kicad_pcb sha256 fb816f81feda5ee4
- Brief read: brief-library.md sha bfa0b359f9ed0cc4

## What was done

J1 on a project footprint: stock GCT USB4105 pattern with its four outer lands shortened by 0.01 mm (owner's answer in change 0004), 0.204 mm from the locating holes. All other parts unchanged.

## Evidence

- holds: all exit conditions met
- notes: 1 LIB-PROJECT warnings: oled: DISP1: footprint little_daisies:Hirose_FH19SC-15S-0.5SH_ER-OLED0.91-3W is from project library little_daisies; card ER-OLED0.91-3W has no package.land (source: datasheet with its page, or ipc-7351)
- check: {"verdict": "fail", "counts": {"error": 499, "warning": 574, "waived": 0}, "time": "2026-12-25T18:36:40", "current": true}
- inspect: {"verdict": "fail", "counts": {"error": 14, "advisory": 0, "warning": 139, "info": 43, "waived": 2, "waived_warnings": 0}, "time": "2026-12-25T18:36:55", "current": true, "by_section": {"pairs": 8, "high_current": 4, "layers": 2, "blocks": 118, "reference": 2, "guide": 1, "escape": 2, "assembly": 4, "mask": 2, "guides": 2, "ground": 10}}
- routing: {"connections": 438, "unrouted": 436, "worst_detour": [], "hints": 144}
- documents as recorded: requirements 2609fe443a0d4400, interview ed8c2f6c47a7b902, blocks 42bafdc7001f8cb2

## Deviations

- none

## Recorded again without new work

- 2026-12-25T19:31:38 by Claude Code: parts/power_in changed (bec7b99ac3bf -> 32e981ae7820), change 0005; parts/usb changed (41357f2ef24a -> 9fc40203f38e), change 0005; parts/rp2040 changed (4a2b6db12c73 -> aa437894df44), change 0005; parts/can changed (15f416ce67e5 -> c54d98bd08c0), change 0005; parts/rs485 changed (24b54c75b9a6 -> d3302f52e78a), change 0005; parts/oled changed (75a0197455af -> 3b6665da458b), change 0005. The exit evidence still holds; the answers above stand.
- 2026-12-25T22:55:42 by Claude Code: parts/ldo_3v3 changed (785e1dbd7372 -> c24d66ff5691), change 0006; parts/usb changed (9fc40203f38e -> a7dafc986c07), change 0006; parts/rp2040 changed (aa437894df44 -> 36f17922eb78), change 0006; parts/oled changed (3b6665da458b -> 55b489a16362), change 0006; parts/status_leds changed (cf5e531b048d -> ce3692706716), change 0006. The exit evidence still holds; the answers above stand.
