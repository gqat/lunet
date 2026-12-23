"""Grava o empilhamento no .kicad_pcb: 2 camadas, 1.6 mm, mascara preta fosca, serigrafia branca, ENIG."""
import re
from design import *
p=HW/f"{NAME}.kicad_pcb"; s=p.read_text(encoding="utf8")
if "(stackup" not in s:
    L='''(stackup
			(layer "F.SilkS" (type "Top Silk Screen") (color "White"))
			(layer "F.Mask" (type "Top Solder Mask") (color "Black") (thickness 0.01))
			(layer "F.Cu" (type "copper") (thickness 0.035))
			(layer "dielectric 1" (type "core") (thickness 1.51) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
			(layer "B.Cu" (type "copper") (thickness 0.035))
			(layer "B.Mask" (type "Bottom Solder Mask") (color "Black") (thickness 0.01))
			(layer "B.SilkS" (type "Bottom Silk Screen") (color "White"))
			(copper_finish "ENIG")
			(dielectric_constraints no)
		)'''
    s,n=re.subn(r"\(setup\n",lambda m:"(setup\n\t\t"+L+"\n",s,count=1); assert n==1
    p.write_text(s,encoding="utf8",newline="\n")
