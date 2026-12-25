#!/usr/bin/env python3
"""Make the assembly files for ROMER from the released board. Reads only; never writes a KiCad file.

Why this exists: release/<rev>/assembly/*-cpl-jlcpcb.csv holds angles turned to JLCPCB's own part drawings.
ROMER assembles this board, so these files hold the angles the parts have on the board.

Use:  python3 romer_assembly/make_romer_files.py [REV]      (needs KiCad's pcbnew module, PyYAML and pycairo)
"""
import collections, csv, hashlib, json, math, re, shutil, sys, tempfile, zipfile
from pathlib import Path
import cairo, pcbnew, yaml

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent
REV = sys.argv[1] if len(sys.argv) > 1 else "A"
NAME = "little_daisies_hat"
REL = PRJ / "release" / REV
OUT = HERE / REV
OUT.mkdir(exist_ok=True)

# --- the board, read from a copy; it must be the board the release was made from
board_file = PRJ / f"{NAME}.kicad_pcb"
sha = hashlib.sha256(board_file.read_bytes()).hexdigest()
if sha not in (REL / "manifest.yaml").read_text():
    sys.exit(f"the saved board {sha[:12]} is not the board of release {REV}: run `pcbrules release build` first")
tmp = Path(tempfile.mkdtemp())
shutil.copy(board_file, tmp / "b.kicad_pcb")
board = pcbnew.LoadBoard(str(tmp / "b.kicad_pcb"))
mm = pcbnew.ToMM
P = lambda v: (mm(v.x), -mm(v.y))                      # the Gerber coordinates: X right, Y up

natural = lambda r: (re.match(r"[A-Z]+", r)[0], int(re.search(r"\d+$", r)[0]))
parts = {}
for f in board.GetFootprints():
    side = "bottom" if f.IsFlipped() else "top"
    fab_layer = pcbnew.B_Fab if f.IsFlipped() else pcbnew.F_Fab
    lines = []
    for g in f.GraphicalItems():
        if g.GetLayer() != fab_layer or not isinstance(g, pcbnew.PCB_SHAPE):
            continue
        s = g.GetShape()
        if s == pcbnew.SHAPE_T_SEGMENT: lines.append([P(g.GetStart()), P(g.GetEnd())])
        elif s == pcbnew.SHAPE_T_RECT: c = [P(v) for v in g.GetRectCorners()]; lines.append(c + c[:1])
        elif s == pcbnew.SHAPE_T_ARC: lines.append([P(g.GetStart()), P(g.GetArcMid()), P(g.GetEnd())])
        elif s == pcbnew.SHAPE_T_POLY:
            o = g.GetPolyShape().Outline(0); c = [P(o.CPoint(k)) for k in range(o.PointCount())]; lines.append(c + c[:1])
        elif s == pcbnew.SHAPE_T_CIRCLE:
            (x, y), r = P(g.GetCenter()), mm(g.GetRadius())
            lines.append([(x + r * math.cos(a / 18 * math.pi), y + r * math.sin(a / 18 * math.pi)) for a in range(37)])
    pads = []
    for q in f.Pads():
        bb = q.GetBoundingBox()
        pads.append(dict(n=q.GetNumber(), pos=P(q.GetPosition()), fn=q.GetPinFunction(),
                         box=(mm(bb.GetLeft()), -mm(bb.GetBottom()), mm(bb.GetRight()), -mm(bb.GetTop())),
                         hole=q.GetAttribute() == pcbnew.PAD_ATTRIB_PTH))
    parts[f.GetReference()] = dict(side=side, rot=f.GetOrientationDegrees() % 360, fp=f.GetFPID().GetLibItemName().wx_str()
                                   if hasattr(f.GetFPID().GetLibItemName(), "wx_str") else str(f.GetFPID().GetLibItemName()),
                                   tht=bool(f.GetAttributes() & pcbnew.FP_THROUGH_HOLE), lines=lines, pads=pads, pos=P(f.GetPosition()))

# --- what is bought and fitted: the release BOM (checked by pcbrules against parts.yaml and the netlist)
bom = {}
for row in csv.DictReader(open(REL / f"assembly/{NAME}-bom-jlcpcb.csv")):
    for ref in re.split(r"[,\s]+", row["Designator"].strip()):
        bom[ref] = row
cpl = {r["Designator"]: r for r in csv.DictReader(open(REL / f"assembly/{NAME}-cpl-jlcpcb.csv"))}
info = {}
for block in yaml.safe_load(open(PRJ / "parts.yaml"))["blocks"].values():
    for row in block:
        for ref in row["refs"]:
            info[ref] = row
assert set(bom) <= set(parts) and set(bom) <= set(info) and set(bom) <= set(cpl)
fitted = sorted(bom, key=natural)

# --- placement list: SMD parts only
polar = lambda r: parts[r]["fp"].startswith("CP_")
diode = lambda r: r[0] == "D" and r[1].isdigit() and len({p["n"] for p in parts[r]["pads"]}) == 2
plain = lambda r: (re.match(r"[A-Z]+", r)[0] in ("R", "C", "L", "FB", "F") and not polar(r)) or r in ("SW1", "SW2", "SW3")
def first_pad(ref):                                     # USB-C sockets name their pads A1, B1, ...
    return next(p for n in ("1", "A1") for p in parts[ref]["pads"] if p["n"] == n)
def pin1(ref):
    return first_pad(ref)["pos"]
def meaning(ref):
    return "" if plain(ref) else "plus" if polar(ref) else "cathode" if diode(ref) else "pin " + first_pad(ref)["n"]
for r in fitted:                                       # pad 1 must really be the cathode
    if diode(r):
        assert next(p["fn"] for p in parts[r]["pads"] if p["n"] == "1").startswith("K"), r
smd = [r for r in fitted if not parts[r]["tht"]]
with open(OUT / f"{NAME}-placement-romer.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Designator", "MPN", "Value", "Package", "Side", "Mid X (mm)", "Mid Y (mm)", "Rotation (deg)",
                "Pad 1 X (mm)", "Pad 1 Y (mm)", "Pad 1 is"])
    for r in smd:
        assert cpl[r]["Layer"] == parts[r]["side"], r
        x, y = pin1(r)
        w.writerow([r, bom[r]["MPN"], bom[r]["Comment"], parts[r]["fp"], parts[r]["side"], f'{float(cpl[r]["Mid X"]):.3f}',
                    f'{float(cpl[r]["Mid Y"]):.3f}', f'{parts[r]["rot"]:g}', f"{x:.3f}", f"{y:.3f}", meaning(r)])

# --- parts list: one line per part number and package
groups = collections.OrderedDict()
for r in fitted:
    groups.setdefault((bom[r]["MPN"], parts[r]["fp"]), []).append(r)
with open(OUT / f"{NAME}-bom-romer.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Line", "Quantity per board", "Designators", "Value", "MPN", "Manufacturer", "Package", "Mounting", "Side",
                "Also accepted"])
    for n, ((mpn, fp), refs) in enumerate(groups.items(), 1):
        alt = list(dict.fromkeys(a for r in refs for a in (info[r].get("alternates") or [])))
        w.writerow([n, len(refs), " ".join(refs), " / ".join(dict.fromkeys(bom[r]["Comment"] for r in refs)), mpn,
                    " / ".join(dict.fromkeys(bom[r]["Manufacturer"] for r in refs if bom[r]["Manufacturer"])), fp,
                    "through-hole, by hand" if parts[refs[0]]["tht"] else "SMD",
                    " + ".join(sorted({parts[r]["side"] for r in refs}, reverse=True)), "; ".join(alt)])

# --- placement drawings, A3, one page a side; the bottom is seen from below
MMPT, W, H, K = 72 / 25.4, 420, 297, 4.4
BLACK, GREY, BLUE, RED = (.1, .1, .1), (.72, .72, .72), (.05, .3, .75), (.85, 0, 0)
edge = [d for d in board.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
pdf = cairo.PDFSurface(str(OUT / f"{NAME}-placement-romer.pdf"), W * MMPT, H * MMPT)
c = cairo.Context(pdf)
for side in ("top", "bottom"):
    c.save(); c.scale(MMPT, MMPT)
    ox = 36 if side == "top" else 23            # room for the antenna of U3, which stands over the edge
    T = (lambda p: (ox + (p[0] - 100) * K, 32 + (-50 - p[1]) * K)) if side == "top" else \
        (lambda p: (ox + (185 - p[0]) * K, 32 + (-50 - p[1]) * K))
    def path(pts, col, lw):
        c.set_source_rgb(*col); c.set_line_width(lw)
        for i, p in enumerate(pts): (c.move_to if i == 0 else c.line_to)(*T(p))
        c.stroke()
    def text(s, x, y, size, col=BLACK, centre=False, angle=0, bold=True):
        c.save(); c.select_font_face("DejaVu Sans", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
        e = c.text_extents(s); c.translate(x, y); c.rotate(angle)
        c.move_to(-e.x_bearing - e.width / 2 if centre else 0, -e.y_bearing - e.height / 2 if centre else 0); c.show_text(s); c.restore(); c.new_path()
    text(f"little daisies HAT rev {REV} - {side.upper()} side placement" + (" (seen from below, mirrored)" if side == "bottom" else ""), ox, 14, 6)
    text(f"board file sha256 {sha[:16]}. Scale {K}:1. Coordinates of the placement list are those of the Gerber files.", ox, 20, 3, bold=False)
    text("red + : plus pole      red bar : cathode      red dot : pin 1      blue : through-hole part, soldered by hand      F : fiducial", ox, 26, 3.6, RED)
    for d in edge:
        if d.GetShape() == pcbnew.SHAPE_T_ARC:
            m, (cx, cy) = [P(v) for v in (d.GetStart(), d.GetArcMid(), d.GetEnd())], P(d.GetCenter())
            r = mm(d.GetRadius()); a0, am, a1 = [math.atan2(y - cy, x - cx) for x, y in m]
            u = lambda a: (a - a0 + math.pi) % (2 * math.pi) - math.pi
            sweep = u(am) * 2
            path([(cx + r * math.cos(a0 + sweep * i / 24), cy + r * math.sin(a0 + sweep * i / 24)) for i in range(25)], BLACK, .5)
        else:
            path([P(d.GetStart()), P(d.GetEnd())], BLACK, .5)
    here = [r for r in parts if parts[r]["side"] == side]
    for r in here:                                     # pads
        for q in parts[r]["pads"]:
            (x0, y0), (x1, y1) = T(q["box"][:2]), T(q["box"][2:])
            c.set_source_rgb(*((.80, .87, .97) if parts[r]["tht"] else (.88, .88, .88)))
            c.rectangle(min(x0, x1), min(y0, y1), abs(x1 - x0), abs(y1 - y0)); c.fill()
    for r in here:
        if r.startswith("FID"):
            x, y = T(parts[r]["pos"]); c.set_source_rgb(*GREY); c.arc(x, y, .5 * K, 0, 7); c.fill(); text("F", x, y, 3, BLACK, True)
        if r in bom:
            for l in parts[r]["lines"]: path(l, BLUE if parts[r]["tht"] else BLACK, .22)
    for r in here:
        if r not in bom: continue
        p = parts[r]
        pts = [T(v) for l in p["lines"] for v in l] or [T(v) for q in p["pads"] for v in (q["box"][:2], q["box"][2:])]
        if r in ("U3", "DISP1"): pts = [T(v) for q in p["pads"] for v in (q["box"][:2], q["box"][2:])]
        xs, ys = [a for a, _ in pts], [b for _, b in pts]
        w_, h_ = max(xs) - min(xs), max(ys) - min(ys)
        tall = h_ > w_ * 1.15
        size = min(5.5, max(w_, h_) / (len(r) * .74), min(w_, h_) * .85)
        cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
        if meaning(r):
            q = first_pad(r)
            (x0, y0), (x1, y1) = T(q["box"][:2]), T(q["box"][2:])
            x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1); mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            c.set_source_rgb(*RED)
            if meaning(r).startswith("pin"):
                c.arc(mx, my, max(.55, min(1.3, min(x1 - x0, y1 - y0) / 2)), 0, 7); c.fill()
            elif meaning(r) == "plus":
                s = 2.6; c.set_line_width(1.1); c.move_to(mx - s, my); c.line_to(mx + s, my); c.move_to(mx, my - s); c.line_to(mx, my + s); c.stroke()
            else:
                horizontal = w_ >= h_; t = max(.9, (max(w_, h_)) * .05)
                mx, my = min(max(mx, min(xs)), max(xs)), min(max(my, min(ys)), max(ys))      # on the edge of the body
                if horizontal: c.rectangle(mx - t / 2, min(ys), t, h_)
                else: c.rectangle(min(xs), my - t / 2, w_, t)
                c.fill()
        c.save(); c.set_source_rgba(1, 1, 1, .75); c.translate(cx, cy); c.rotate(-math.pi / 2 if tall else 0)
        c.rectangle(-len(r) * size * .36, -size * .42, len(r) * size * .72, size * .84); c.fill(); c.restore()
        text(r, cx, cy, size, BLUE if p["tht"] else BLACK, True, -math.pi / 2 if tall else 0)
    c.restore(); c.show_page()
pdf.finish()

fid = {s: [f"{r} ({parts[r]['pos'][0]:.3f}, {parts[r]['pos'][1]:.3f})" for r in sorted(parts, key=natural) if r.startswith("FID") and parts[r]["side"] == s]
       for s in ("top", "bottom")}
shutil.rmtree(tmp)
with zipfile.ZipFile(HERE / f"{NAME}-romer-rev{REV}.zip", "w", zipfile.ZIP_DEFLATED) as z:      # the one file to send
    for f in [HERE / "README.md", *sorted(OUT.iterdir()), REL / f"{NAME}-gerbers.zip"]:
        z.write(f, f.name)
print(json.dumps(dict(board=sha[:16], fitted=len(fitted), smd=len(smd), smd_top=sum(parts[r]["side"] == "top" for r in smd),
      smd_bottom=sum(parts[r]["side"] == "bottom" for r in smd), hand=[r for r in fitted if parts[r]["tht"]], bom_lines=len(groups), fiducials=fid), indent=1))
