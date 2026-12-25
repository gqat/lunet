"""Removes stitching vias that would only connect loose GND islands (flagged by the DRC) and refills the planes."""
import pcbnew as pn, json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from design import *
d=json.load(open(ROOT/"build/drc.json")); at={(round(i["pos"]["x"],2),round(i["pos"]["y"],2)) for x in d["violations"] if x["type"]=="via_dangling" for i in x["items"] if "[GND]" in i["description"]}
if at:
    p=str(HW/f"{NAME}.kicad_pcb"); b=pn.LoadBoard(p); n=0
    for t in list(b.GetTracks()):
        q=t.GetPosition()
        if t.GetClass()=="PCB_VIA" and (round(q.x/1e6,2),round(q.y/1e6,2)) in at: b.Delete(t); n+=1
    pn.ZONE_FILLER(b).Fill(b.Zones()); pn.SaveBoard(p,b); print("loose vias removed",n)
