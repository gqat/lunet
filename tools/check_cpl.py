"""Checks the factory placement files against the board: face, position and direction of every part (run with KiCad's Python).
JLCPCB's drawing at 0 degrees, seen from the face the part is on: diode with the cathode on the left; SOT-23-6 and SOIC lying down with pin 1
at the bottom left. Angles turn counterclockwise."""
import csv, math, os, sys
import pcbnew as pn
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design import HW, NAME, LEFT, RIGHT
b = pn.LoadBoard(str(HW/f"{NAME}.kicad_pcb")); bad = 0
for half, skip in (("left", RIGHT), ("right", LEFT)):
    rows = {r["Designator"]: r for r in csv.DictReader(open(HW/"fabrication"/f"{NAME}-cpl-{half}.csv", encoding="utf8"))}
    bom = [x for r in csv.DictReader(open(HW/"fabrication"/f"{NAME}-bom-{half}.csv", encoding="utf8")) for x in r["Designator"].split(",")]
    want = set()
    for f in b.GetFootprints():
        ref = f.GetReference()
        pads = [p for p in f.Pads() if p.GetAttribute() == pn.PAD_ATTRIB_SMD and (p.IsOnLayer(pn.F_Paste) or p.IsOnLayer(pn.B_Paste))]
        if ref in skip or not pads or ref.startswith("SW"): continue
        want.add(ref); r = rows.get(ref)
        if not r: continue
        back = pads[0].IsOnLayer(pn.B_Cu); m = -1 if back else 1       # m: the back is seen mirrored
        P = {p.GetNumber(): p.GetPosition() for p in pads}
        cx, cy = (sum(getattr(p, k) for p in P.values())/len(P) for k in "xy")
        a = math.degrees(math.atan2(-(P["1"].y-cy), m*(P["1"].x-cx)))  # where pin 1 points
        if len(P) == 2: zero = 180
        else:                                                          # row of pin 1 at the bottom, pin 1 on its left
            half_row = math.hypot(P["1"].x-P[str(len(P)//2)].x, P["1"].y-P[str(len(P)//2)].y)/2; reach = math.hypot(P["1"].x-cx, P["1"].y-cy)
            zero = 180+math.degrees(math.asin(min(1, math.sqrt(max(0, reach**2-half_row**2))/reach)))
        turn = abs((a-zero-float(r["Rotation"])+180) % 360-180)
        if len(P) == 2 and ref[0] != "D": turn = min(turn, 180-turn)   # resistors, capacitors and the fuse have no direction
        off = math.hypot(float(r["Mid X"][:-2])-cx/1e6, -float(r["Mid Y"][:-2])-cy/1e6)
        if (r["Layer"] == "Bottom") != back or turn > 1 or off > .05: bad += 1; print("WRONG", half, ref, r, f"turn {turn:.0f} offset {off:.2f} back {back}")
    if set(rows) != want or sorted(bom) != sorted(want): bad += 1; print("WRONG", half, "parts differ:", set(rows) ^ want, set(bom) ^ want)
    print("ok  " if not bad else "ERROR", half, f"{len(rows)} parts: face, position and direction match the board")
sys.exit(bad > 0)
