"""Gera a definicao do VIA a partir do keyboard.json do QMK."""
import json
from design import ROOT
k=json.load(open(ROOT/"firmware/qmk/lunet/keyboard.json",encoding="utf8"))
rows=[]; cy=0
for q in k["layouts"]["LAYOUT_split_3x5_3"]["layout"]:      # KLE: y acumula por linha, x volta a 0
    r,c=q["matrix"]; o={}
    if q["x"]: o["x"]=q["x"]
    dy=round(q["y"]-cy,3)
    if dy: o["y"]=dy
    rows.append([o,f"{r},{c}"] if o else [f"{r},{c}"]); cy=q["y"]+1
d={"name":"Lunet","vendorId":k["usb"]["vid"],"productId":k["usb"]["pid"],"matrix":k["matrix_size"],"menus":["qmk_rgblight"],"layouts":{"keymap":rows}}
(ROOT/"firmware/lunet-via.json").write_text(json.dumps(d,indent=1),encoding="utf8",newline="\n")
# confere: 36 teclas unicas e posicoes reconstruidas
y=0; seen={}
for row in rows:
    o=row[0] if len(row)>1 else {}; y+=o.get("y",0); seen[row[-1]]=(o.get("x",0),round(y,3)); y+=1
assert len(seen)==36 and all(seen["%d,%d"%tuple(q["matrix"])]==(q["x"],round(q["y"],3)) for q in k["layouts"]["LAYOUT_split_3x5_3"]["layout"])
print("ok 36 teclas")
