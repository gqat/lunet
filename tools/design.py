"""Single source of the geometry and the connections. LEFT half seen from above, mm, y downwards."""
import math, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "lunet"            # name of the files and the silkscreen
TITLE = "LUNET"
REV = "3.3"
AUTHOR = "GABRIEL PEREIRA"
HW = ROOT / "hardware"
LIB = NAME                  # project's footprint/symbol library
U = 19.05
OX, OY = 60.0, 50.0         # origin on the KiCad sheet

# columns 0 to 5: outer, pinky, ring, middle, index, inner; x = 0 at the pinky
STAGGER = [15.0, 15.0, 6.0, 0.0, 6.0, 9.0]
NC, NG = 6, 18               # columns and keys of the grid; thumb = column 6, inner zone = column 7
def cx(c): return (c-1)*U
KEYS = []                   # (ref, row, column, x, y, KiCad angle)
for r in range(3):
    for c in range(NC):
        KEYS.append((f"SW{r*NC+c+1}", r, c, cx(c), STAGGER[c]+r*U, 0.0))
# thumb: arc on which the inner corners of the keys touch
ARC = 14.0
R_ARC = U/2/math.tan(math.radians(ARC/2)) + U/2
T0 = (3*U-6.3, STAGGER[4]+2*U+21.5)
for i in range(3):
    a = math.radians(ARC*i)
    KEYS.append((f"SW{NG+1+i}", i, 6, T0[0]+R_ARC*math.sin(a), T0[1]+R_ARC*(1-math.cos(a)), -ARC*i))

DIODE_DY = 9.5
# inner zone: left = 2 keys on top and MCU below; right = encoder
ZX = 5*U                    # zone center, one step after the inner column
ZY = STAGGER[5]             # aligned with the inner column
EXTRA = [("SW22", 0, 7, ZX, ZY, 90.0), ("SW23", 1, 7, ZX, ZY+U, -90.0)]
OLED = (ZX, ZY-8.6)         # 4-pin row of the 0.49 in display; right side only, above the encoder
OLED_BOX = (14.85, 16.6)    # 64x32 module; the pins sit 1.5 mm from the top edge
OLED_UP = 11.0              # board to the module: 1x4 socket of 8.5 mm + bar plastic; so the knob does not cover the screen
ENC = (ZX, ZY+16.6)         # only strip without hole collisions near the rest line
MCU = (ZX, ZY+0.9)          # side B, USB on the top edge; GP9 and GP10 sit between SW23 and encoder pin A
RJ = (90.4, ZY+U+22.9)      # pin k=0; opening toward +x
SVC = ZY+U+31.8             # strip of the SMD parts
BADGE = (44.4, 56.25)        # logo: gap between the index column and the thumb
HOLES = [(-9.525, 24.5), (-9.525, 43.5), (30.0, 28.6), (47.625, 9.5), (47.625, 28.6), (61.3, 66.6), (87.0, 58.8)]
LEFT = {"SW22", "SW23", "U1"}                   # parts exclusive to the left half
RIGHT = {"ENC1", "DS1", "U2", "C2", "D24"}       # parts exclusive to the right half
# LCSC codes for factory assembly, checked on 2026-12-25 (package and value); D1 to D21 go in the SMD version
LCSC = {"1N4148": "C81598", "100nF": "C49678", "10uF": "C15850", "10k": "C17414", "1N4148W": "C81598", "200mA": "C883104",
        "SRV05-4": "C558418", "74HC138D": "C5602"}
POST_BASE_R = 2.5           # radius of the case standoff base (M2 screw anchor)
POST_TOP_R = 1.75           # radius of the standoff top, touching the board (clears solder and SMD)
POST_NECK = 2.2             # height of the thin neck below the board (> socket 1.85 and SOT-23-6 1.45)
POST_CLEAR = 0.35           # minimum radial clearance from the standoff top to pads and SMD bodies on the bottom side

def rot(x, y, deg):
    """KiCad rotation: counterclockwise on screen, y downwards"""
    a = math.radians(deg); return x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)

# GPIO <- function. Link = hole k of the reversible RJ45
GPIO = {}
for i, g in enumerate([29, 28, 27, 26, 15, 14]): GPIO[g] = f"COL{i}"
for i, g in enumerate([0, 1, 2]): GPIO[g] = f"ROW{i}"
for g, n in zip([3, 4, 5, 6, 7, 8], ["L2", "L3", "L4", "L6", "L7", "L8"]): GPIO[g] = n
GPIO[9], GPIO[10] = "COL6", "COL7"
# left: A0=L2 A1=L3 A2=L4, remote rows R0=L8 R1=L7 R2=L6
# display (right): SDA=A0 and SCL=A1 of the 74HC138, i.e. L2 and L3 seen from the left
# right (board flipped) cable pin n lands on net L(10-n); that is why R1 to R3 (L8, L7, L6) pull the
# return lines on the left and the select lines (SDA and SCL of the display) on the right
