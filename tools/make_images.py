"""Mapa de teclas em SVG (tema escuro), a partir da geometria real."""
from design import *
KM=["Tab Q W E R T Ctrl A S D F G Shift Z X C V B Del Space Win".split(),"[ P O I U Y ' ; L K J H Shift / . , M N Back Enter Alt".split()]
NAV=[["","Vol−","Vol+","Mute","Prev","Next","","Gui","Alt","Ctrl","Shift","Caps","","Undo","Cut","Copy","Paste","PrtSc","","",""],["","Del","End","PgUp","PgDn","Home","","]","→","↑","↓","←","","`","M→","M↑","M↓","M←","","Clk1","Clk2"]]
NUM=[["","!","@","#","$","%","","{","[","(","−","=","","}","]",")","_","\\",",","0","."],["","*","9","8","7","^","","+","6","5","4","&amp;","","/","3","2","1","|","","",""]]
INK,DIM,BLUE,AMB,BG="#efe6cf","#9aa1b3","#8fb4ff","#e8b36a","#0e0f13"
W,H,s=1370,560,4.45
def key(x,y,a,t,nav="",num="",fill="#262a34",fg=INK):
    w=18*s; g=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})"><rect x="{-w/2:.1f}" y="{-w/2:.1f}" width="{w:.1f}" height="{w:.1f}" rx="9" fill="{fill}"/>'
    g+=f'<text y="{-6 if nav or num else 7}" font-size="21" font-weight="600" fill="{fg}" text-anchor="middle">{t}</text>'
    if num: g+=f'<text x="-19" y="24" font-size="14.5" fill="{AMB if fg==INK else '#9a5a10'}" text-anchor="middle">{num}</text>'
    if nav: g+=f'<text x="16" y="24" font-size="14.5" fill="{BLUE if fg==INK else '#2f4fa0'}" text-anchor="middle">{nav}</text>'
    return g+"</g>"
def screen(n=8):
    """gatinho dormindo: n quadros alternados"""
    g=[]
    for i in range(n):
        v=(ROOT/f"build/oled/cat-{i*32//n:02d}.pbm").read_text().split()[3:]; d=""
        for y in range(32):
            x=0
            while x<64:
                k=x
                while k<64 and v[y*64+k]=="1": k+=1
                if k>x: d+=f"M{x} {y}h{k-x}v1h{x-k}z"
                x=k+1
        t=";".join("1" if j==i else "0" for j in range(n))
        g.append(f'<path d="{d}" opacity="{int(i==0)}"><animate attributeName="opacity" values="{t}" dur="2.4s" calcMode="discrete" repeatCount="indefinite"/></path>')
    return "".join(g)
def half(side,ox,oy):
    sg=1 if side==0 else -1; X=lambda x:ox+sg*x*s; o=[]
    for i,(ref,r,c,x,y,a) in enumerate(KEYS):
        inn=i==19; o.append(key(X(x),oy+y*s,-a*sg,KM[side][i],NAV[side][i],NUM[side][i],INK if inn else "#39425f" if c==6 else "#262a34","#14161b" if inn else INK))
    if side==0:
        for (ref,r,c,x,y,a),t in zip(EXTRA,("Play","Esc")): o.append(key(X(x),oy+y*s,0,t,fill="#39425f"))
    else:
        # display: modulo em escala, com as animacoes geradas por firmware/test/test_display.c
        x,y,w,h=X(OLED[0]),oy+(OLED[1]-1.5+OLED_BOX[1]/2)*s,OLED_BOX[0]*s,OLED_BOX[1]*s-8
        o.append(f'<g transform="translate({x:.1f} {y-4:.1f})"><rect x="{-w/2-3:.1f}" y="{-h/2:.1f}" width="{w+6:.1f}" height="{h:.1f}" rx="7" fill="#000" stroke="#39425f" stroke-width="2"/><g transform="translate(-32 -16)" fill="#dbe6ff">{screen()}</g></g>')
        x,y=X(ENC[0]),oy+ENC[1]*s
        o.append(f'<circle cx="{x}" cy="{y}" r="37" fill="{INK}"/><circle cx="{x}" cy="{y}" r="29" fill="#ddd3ba"/><path d="M{x} {y-25}v12" stroke="#14161b" stroke-width="3.5" stroke-linecap="round"/><path d="M {x-36} {y-27} a 45 45 0 0 1 72 0" fill="none" stroke="{DIM}" stroke-width="2.5"/><path d="M {x+38} {y-37} v 11 h -11" fill="none" stroke="{DIM}" stroke-width="2.5"/><text x="{x}" y="{y+59}" font-size="15" fill="{INK}" text-anchor="middle">Vol − / +</text>')
    return "".join(o)
leg="".join(f'<circle cx="{x}" cy="530" r="6" fill="{c}"/><text x="{x+14}" y="535" font-size="16" fill="{c}">{t}</text>' for x,c,t in ((62,INK,"BASE"),(150,BLUE,"NAV  (Space)"),(290,AMB,"NUM  (Enter)")))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Helvetica,Arial,sans-serif"><rect width="{W}" height="{H}" rx="14" fill="{BG}"/>{half(0,166,78)}{half(1,W-166,78)}{leg}</svg>'
(ROOT/"docs/img/keymap.svg").write_text(svg,encoding="utf8")
