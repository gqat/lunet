"""Gera a definicao do VIA a partir do keyboard.json do QMK."""
import json
from design import ROOT
k=json.load(open(ROOT/"firmware/qmk/lunet/keyboard.json",encoding="utf8"))
# ajustes do display: canal 0, valores tratados em lunet.c
DISPLAY={"label":"Display","content":[{"label":"Display","content":[
 {"label":"Animation","type":"dropdown","options":["Cat","Moon","Off"],"content":["id_display_screen",0,1]},
 {"label":"Brightness","type":"range","options":[0,255],"content":["id_display_brightness",0,2]}]}]}
ENCODER={"label":"Encoder","content":[{"label":"Encoder","content":[
 {"label":"Clicks per turn","type":"dropdown","options":["20 (20 pulses)","30 (15 pulses)"],"content":["id_encoder_30",0,3]}]}]}
rows=[]; cy=0
for q in k["layouts"]["LAYOUT"]["layout"]:      # KLE: y acumula por linha, x volta a 0
    r,c=q["matrix"]; o={}
    if q["x"]: o["x"]=q["x"]
    dy=round(q["y"]-cy,3)
    if dy: o["y"]=dy
    n=f"{r},{c}"+("\n"*9+"e0" if (r,c)==(5,7) else "")          # e0: encoder; a posicao e o botao
    rows.append([o,n] if o else [n]); cy=q["y"]+1
d={"name":"Lunet","vendorId":k["usb"]["vid"],"productId":k["usb"]["pid"],"matrix":k["matrix_size"],"menus":[DISPLAY,ENCODER],"customKeycodes":[{"name":"Display\nnext","title":"Next display animation","shortName":"Disp"},{"name":"Self\ntest","title":"Press every key and see what to check","shortName":"Test"},{"name":"Knob\ntype","title":"Encoder with 20 or 30 clicks per turn","shortName":"Knob"}],"layouts":{"keymap":rows}}
(ROOT/"firmware/lunet-via.json").write_text(json.dumps(d,indent=1),encoding="utf8",newline="\n")
# Vial: a definicao vai dentro do firmware; sem os menus do VIA, e o encoder sao duas teclas proprias (anti-horario e horario)
vial=[r for r in rows if not r[-1].startswith("5,7")]; i=next(i for i,r in enumerate(rows) if r[-1].startswith("5,7"))
o=dict(rows[i][0]); e="\n"*9+"e"
vial=json.loads(json.dumps(rows)); vial[i:i+1]=[[o,"5,7"],[{"x":o["x"]-.5,"y":-2.1},"0,0"+e,"0,1"+e]]
q=k["layouts"]["LAYOUT"]["layout"]; vial[i+2][0]["y"]=round(vial[i+2][0].get("y",0)+1.1+0,3)
v={"name":"Lunet","vendorId":d["vendorId"],"productId":d["productId"],"lighting":"none","matrix":d["matrix"],"customKeycodes":d["customKeycodes"],"layouts":{"keymap":vial}}
(ROOT/"firmware/qmk/lunet/keymaps/vial/vial.json").write_text(json.dumps(v,indent=1),encoding="utf8",newline="\n")
y=0; pv={}
for row in vial:
    o=row[0] if isinstance(row[0],dict) else {}; y+=o.get("y",0); pv[row[-1]]=round(y,3); y+=1
assert all(pv["%d,%d"%tuple(q["matrix"])]==round(q["y"],3) for q in k["layouts"]["LAYOUT"]["layout"]),"vial.json: posicoes"
# confere: 45 posicoes unicas e posicoes reconstruidas
y=0; seen={}
for row in rows:
    o=row[0] if len(row)>1 else {}; y+=o.get("y",0); seen[row[-1].split("\n")[0]]=(o.get("x",0),round(y,3)); y+=1
assert len(seen)==45 and all(seen["%d,%d"%tuple(q["matrix"])]==(q["x"],round(q["y"],3)) for q in k["layouts"]["LAYOUT"]["layout"])
print("ok 45 posicoes")
