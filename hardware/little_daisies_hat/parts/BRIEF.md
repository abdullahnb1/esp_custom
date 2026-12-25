# Brief for the part-card work (stage `parts`)

Project folder PRJ = /home/zado/Projects/esp_custom/hardware/little_daisies_hat
Tool PCB = /home/zado/agent-dotfiles/repos/pcb-rules/bin/pcbrules (run inside PRJ)

You own only the blocks named in your task. Read first, in this order:
1. PRJ/docs/connection_plan.yaml: your blocks (parts, values, nets). This is the design to check, not a given truth.
2. /home/zado/agent-dotfiles/repos/pcb-rules/agents/parts-engineer.md (your role).
3. /home/zado/agent-dotfiles/repos/pcb-rules/kb/SCHEMA.md, sections "Parts list (parts.yaml)" and "Part card" (from line 1490; also
   "Schematic fields", "Layout notes", "Reference design"). kb/parts/families/<family>.yaml lists the facts each family needs.
4. PRJ/docs/requirements.md and `rails:` in PRJ/.pcb-rules/project.yaml.

Do, for each part that needs a card (every IC, transistor, diode, LED, crystal, connector with ratings, switch, fuse):
- `PCB datasheet list` shows the cached PDFs, `PCB datasheet text MPN` gives the text path; `PCB datasheet fetch MPN|LCSC [--url URL]` gets a
  missing one. If no datasheet can be had, choose a pin- and footprint-compatible orderable part whose datasheet can, and say so.
- `PCB parts card new MPN --family F`, fill it from the PDF: every fact with page and verbatim quote. Pin table complete, by number.
- `PCB parts card validate FILE`, then `PCB datasheet verify --mark-checked --by <your task name> FILE`.
- `reference:` from the maker's layout section where there is one, else `source: none published` as the schema says.
Generic R, C, L, ferrite: no card; the row gives `family:` and `rating:` with a source.

Write the rows of your blocks to PRJ/parts/rows/<block>.yaml, one file per block, each file exactly the YAML that belongs under
`blocks:` (`<block>:` then a list of rows). Never write PRJ/parts.yaml: the caller merges. Use the refs of the connection plan. Footprints must
exist in /usr/share/kicad/footprints (Lib:Name); where none fits, write the wanted name as `little_daisies:<Name>` and give the full
land pattern from the datasheet (pads, sizes, positions, courtyard, page) in your report.
Symbols: note in your report the stock KiCad symbol (/usr/share/kicad/symbols) whose pin numbers match the datasheet, or "none".

Sourcing (requirement T-02): prefer ROMER stock (in /home/zado/Projects/esp_custom/manufacturing/bom_jlcpcb.csv and the purchase list), then generic
parts common at Turkish distributors (Ozdisan carries Samsung, Yageo, Uniroyal, Hottech), then Mouser/DigiKey. Put lcsc / mouser
numbers only when you saw them; never invent one.

Rules: do not touch KiCad files, project.yaml, docs/ or other blocks. Do not pass stages. Do not run git. Do not start subagents.

Report (under 700 words): cards written and checked; for every block the ERRORS IN THE CONNECTION PLAN you found (wrong strap, missing part,
wrong value, rating exceeded, pin misuse) each with the datasheet page and the exact correction; footprints and symbols; what is unverified.
Say plainly when a number could not be found. Do not soften problems.
