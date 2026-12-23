"""Banner e mapa de teclas em SVG, a partir da geometria real."""
from design import *
KM=["Q W E R T A S D F G Z X C V B Esc Tab Spc","P O I U Y ; L K J H / . , M N Alt Bsp Ent"]
NAV=[["Vol-","Vol+","Mute","Play","Next","Gui","Alt","Ctrl","Shft","Caps","Undo","Cut","Copy","Paste","PrtS","","",""],["Del","End","PgUp","PgDn","Home","'","→","↑","↓","←","`","M→","M↑","M↓","M←","","Clk2","Clk1"]]
NUM=[["!","@","#","$","%","{","[","(","-","=","}","]",")","_","\\","","",""],["*","9","8","7","^","+","6","5","4","&amp;","/","3","2","1","|",".","0",""]]
def half(side,ox,oy,s,labels=True):
    o=[]
    for i,(ref,r,c,x,y,a) in enumerate(KEYS):
        X=ox+(x if side==0 else -x)*s; Y=oy+y*s; A=-a if side==0 else a; w=18*s
        th=c==5; fill="#e9c46a" if (th and i==17) else ("#3d4468" if th else "#262b47")
        fg="#1a1d33" if fill=="#e9c46a" else "#eef0ff"
        g=f'<g transform="translate({X:.1f} {Y:.1f}) rotate({A})"><rect x="{-w/2:.1f}" y="{-w/2:.1f}" width="{w:.1f}" height="{w:.1f}" rx="{2.4*s:.1f}" fill="{fill}"/><rect x="{-w*.4:.1f}" y="{-w*.43:.1f}" width="{w*.8:.1f}" height="{w*.8:.1f}" rx="{2*s:.1f}" fill="#fff" fill-opacity=".07"/>'
        if labels:
            t=KM[side].split()[i]; g+=f'<text y="{-.5*s:.1f}" font-size="{4.6*s:.1f}" font-weight="600" fill="{fg}" text-anchor="middle">{t}</text>'
            for tx,cx,col in ((NUM[side][i],-4.6,"#f4a261"),(NAV[side][i],4,"#7dd3fc")):
                if tx and not th or (th and tx): g+=f'<text x="{cx*s:.1f}" y="{5.4*s:.1f}" font-size="{2.5*s:.1f}" fill="{col if fg!="#1a1d33" else fg}" text-anchor="middle">{tx}</text>'
        o.append(g+"</g>")
    return "".join(o)
F='font-family="Segoe UI,Helvetica,Arial,sans-serif"'
s=3.0; W=1200
moon=lambda x,y,r:f'<mask id="m"><rect width="{W}" height="700" fill="#fff"/><circle cx="{x+r*.45}" cy="{y-r*.12}" r="{r*.88}" fill="#000"/></mask><circle cx="{x}" cy="{y}" r="{r}" fill="#e9c46a" mask="url(#m)"/>'
stars="".join(f'<circle cx="{(i*397)%W}" cy="{(i*211)%330}" r="{.8+(i%3)*.5}" fill="#fff" opacity="{.25+(i%4)*.12:.2f}"/>' for i in range(46))
s=2.6
ban=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 500" {F}><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1022"/><stop offset="1" stop-color="#1b2040"/></linearGradient></defs><rect width="{W}" height="520" rx="24" fill="url(#b)"/>{stars}{moon(436,92,38)}<text x="495" y="116" font-size="76" font-weight="700" letter-spacing="3" fill="#f7f7ff">Lunet</text><text x="600" y="172" font-size="23" fill="#aab2dd" text-anchor="middle">duas metades · 36 teclas · um microcontrolador · uma placa</text><path d="M 366 322 C 470 322, 480 430, 600 430 S 730 322, 834 322" stroke="#7dd3fc" stroke-width="5" fill="none" stroke-linecap="round"/>{half(0,95,235,s,False)}{half(1,W-95,235,s,False)}'
for x in (95+MCU[0]*s,W-95-MCU[0]*s):
    ban+=f'<rect x="{x-22}" y="235" width="44" height="58" rx="5" fill="{"#2a9d8f" if x<600 else "#10132a"}"/><rect x="{x-20}" y="300" width="40" height="42" rx="4" fill="#6d76a8"/>'
(ROOT/"docs/img/banner.svg").write_text(ban+"</svg>",encoding="utf8")
s=4.1
k=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 480" {F}><rect width="{W}" height="480" rx="20" fill="#12152b"/>{half(0,75,65,s)}{half(1,W-75,65,s)}<g font-size="17"><text x="40" y="450" fill="#eef0ff">● base</text><text x="120" y="450" fill="#7dd3fc">● navegação (segure Spc)</text><text x="340" y="450" fill="#f4a261">● números (segure Ent)</text></g></svg>'
(ROOT/"docs/img/keymap.svg").write_text(k,encoding="utf8")
