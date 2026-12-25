"""Generates the VIA definition from the QMK keyboard.json."""
import json
from design import ROOT
k=json.load(open(ROOT/"firmware/qmk/lunet/keyboard.json",encoding="utf8"))
# display settings: channel 0, values handled in lunet.c
DISPLAY={"label":"Display","content":[{"label":"Display","content":[
 {"label":"Animation","type":"dropdown","options":["Cat","Moon","Off"],"content":["id_display_screen",0,1]},
 {"label":"Brightness","type":"range","options":[0,255],"content":["id_display_brightness",0,2]}]}]}
ENCODER={"label":"Encoder","content":[{"label":"Encoder","content":[
 {"label":"Clicks per turn","type":"dropdown","options":["20 (20 pulses)","30 (15 pulses)"],"content":["id_encoder_30",0,3]}]}]}
TURN={"1,6":14,"2,6":28,"4,6":-14,"5,6":-28}     # thumb keys: angle on the board, clockwise
LAYOUT=[("%d,%d"%tuple(q["matrix"]),q["x"],q["y"]) for q in k["layouts"]["LAYOUT"]["layout"]]
NONE="\n"*9
def kle(keys):
    """Rows for Keyboard Layout Editor: y accumulates per row, x goes back to 0; turned keys go last, each around its center"""
    rows=[]; cy=0
    for n,x,y in [q for q in keys if q[0] not in TURN]:
        o={}
        if x: o["x"]=round(x,3)
        if round(y-cy,3): o["y"]=round(y-cy,3)
        rows.append([o,n] if o else [n]); cy=y+1
    for n,x,y in [q for q in keys if q[0] in TURN]: rows.append([{"r":TURN[n],"rx":round(x+.5,3),"ry":round(y+.5,3),"x":-.5,"y":-.5},n])
    return rows
def read(rows):
    """What the app shows: label -> (x, y, angle)"""
    out={}; y=r=rx=ry=0
    for row in rows:
        x=rx
        for c in row:
            if isinstance(c,dict):
                r=c.get("r",r)
                if "rx" in c: rx=x=c["rx"]; y=ry
                if "ry" in c: ry=y=c["ry"]; x=rx
                x+=c.get("x",0); y+=c.get("y",0)
            else: assert c not in out; out[c]=(round(x,3),round(y,3),r); x+=1
        y+=1
    return out
def save(path,data,keys):
    data["layouts"]={"keymap":kle(keys)}; seen=read(data["layouts"]["keymap"])
    assert seen=={n:(round(x,3),round(y,3),TURN.get(n,0)) for n,x,y in keys},path
    (ROOT/path).write_text(json.dumps(data,indent=1),encoding="utf8",newline="\n"); print("ok",len(seen),"positions",path)
d={"name":"Lunet","vendorId":k["usb"]["vid"],"productId":k["usb"]["pid"],"matrix":k["matrix_size"],"menus":[DISPLAY,ENCODER],"customKeycodes":[{"name":"Display\nnext","title":"Next display animation","shortName":"Disp"},{"name":"Self\ntest","title":"Press every key and see what to check","shortName":"Test"},{"name":"Knob\ntype","title":"Encoder with 20 or 30 clicks per turn","shortName":"Knob"}]}
# VIA: e0 marks the encoder; the position is its button
save("firmware/lunet-via.json",d,[(n+NONE+"e0" if n=="5,7" else n,x,y) for n,x,y in LAYOUT])
# Vial: the definition goes inside the firmware. It has no menus, and each direction of the encoder is a key of its own, above the button
v={"lighting":"none",**{n:d[n] for n in ("name","vendorId","productId","matrix","customKeycodes")}}
save("firmware/qmk/lunet/keymaps/vial/vial.json",v,LAYOUT+[("0,0"+NONE+"e",11.4,.2),("0,1"+NONE+"e",12.4,.2)])
assert len(LAYOUT)==45
