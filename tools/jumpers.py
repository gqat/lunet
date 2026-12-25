"""Positions of the solder jumpers, for the self-test drawing: build/jumpers.json (run with KiCad's Python)."""
import json, os, sys
import pcbnew as pn
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design import HW, NAME, OX, OY, ROOT
b = pn.LoadBoard(str(HW/f"{NAME}.kicad_pcb"))
(ROOT/"build").mkdir(exist_ok=True)
pos = {f.GetReference(): [f.GetPosition().x/1e6-OX, f.GetPosition().y/1e6-OY] for f in b.GetFootprints() if f.GetReference().startswith("JP")}
(ROOT/"build/jumpers.json").write_text(json.dumps(pos))
