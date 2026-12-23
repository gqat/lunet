"""Gera a definicao do VIA a partir do keyboard.json do QMK."""
import json
from design import ROOT
k=json.load(open(ROOT/"firmware/qmk/lunet/keyboard.json",encoding="utf8"))
# ajustes do display: canal 0, valores tratados em lunet.c
DISPLAY={"label":"Display","content":[{"label":"Display","content":[
 {"label":"Screen","type":"dropdown","options":["Layer","Typing speed","Moon","Off"],"content":["id_display_screen",0,1]},
 {"label":"Brightness","type":"range","options":[0,255],"content":["id_display_brightness",0,2]}]}]}
rows=[]; cy=0
for q in k["layouts"]["LAYOUT"]["layout"]:      # KLE: y acumula por linha, x volta a 0
    r,c=q["matrix"]; o={}
    if q["x"]: o["x"]=q["x"]
    dy=round(q["y"]-cy,3)
    if dy: o["y"]=dy
    n=f"{r},{c}"+("\n"*9+"e0" if (r,c)==(5,7) else "")          # e0: encoder; a posicao e o botao
    rows.append([o,n] if o else [n]); cy=q["y"]+1
d={"name":"Lunet","vendorId":k["usb"]["vid"],"productId":k["usb"]["pid"],"matrix":k["matrix_size"],"menus":["qmk_rgblight",DISPLAY],"customKeycodes":[{"name":"Display\nnext","title":"Next display screen","shortName":"Disp"}],"layouts":{"keymap":rows}}
(ROOT/"firmware/lunet-via.json").write_text(json.dumps(d,indent=1),encoding="utf8",newline="\n")
# confere: 45 posicoes unicas e posicoes reconstruidas
y=0; seen={}
for row in rows:
    o=row[0] if len(row)>1 else {}; y+=o.get("y",0); seen[row[-1].split("\n")[0]]=(o.get("x",0),round(y,3)); y+=1
assert len(seen)==45 and all(seen["%d,%d"%tuple(q["matrix"])]==(q["x"],round(q["y"],3)) for q in k["layouts"]["LAYOUT"]["layout"])
print("ok 45 posicoes")
