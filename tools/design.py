"""Fonte unica da geometria e das ligacoes. Metade ESQUERDA vista de cima, mm, y para baixo."""
import math, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "lunet"            # nome dos arquivos e da serigrafia
TITLE = "LUNET"
REV = "1.0"
HW = ROOT / "hardware"
LIB = NAME                  # biblioteca de footprints/simbolos do projeto
U = 19.05
OX, OY = 60.0, 50.0         # origem na folha do KiCad

# colunas: x, y da linha de cima (mindinho, anelar, medio, indicador, interna)
STAGGER = [12.0, 4.75, 0.0, 4.75, 7.0]
KEYS = []                   # (ref, linha, coluna, x, y, angulo KiCad)
for r in range(3):
    for c in range(5):
        KEYS.append((f"SW{r*5+c+1}", r, c, c*U, STAGGER[c]+r*U, 0.0))
# polegar: arco em que os cantos internos das teclas se tocam
R_ARC = U/2/math.tan(math.radians(6)) + U/2
T0 = (62.5, 64.9)
for i in range(3):
    a = math.radians(12*i)
    KEYS.append((f"SW{16+i}", i, 5, T0[0]+R_ARC*math.sin(a), T0[1]+R_ARC*(1-math.cos(a)), -12.0*i))

DIODE_DY = 9.5
MCU = (95.4, 9.2)
RJ = (90.6, 39.4)           # pino k=0; abertura para +x
HOLES = [(9.525, 21.5), (9.525, 40.5), (47.625, 9.5), (47.625, 28.6), (73.0, 66.6), (102.2, 47.2)]

def rot(x, y, deg):
    """rotacao KiCad: anti-horaria na tela, y para baixo"""
    a = math.radians(deg); return x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)

# GPIO <- funcao. Link = furo k do RJ45 reversivel
GPIO = {}
for i, g in enumerate([29, 28, 27, 26, 15, 14]): GPIO[g] = f"COL{i}"
for i, g in enumerate([0, 1, 2]): GPIO[g] = f"ROW{i}"
for g, n in zip([3, 4, 5, 6, 7, 8], ["L2", "L3", "L4", "L6", "L7", "L8"]): GPIO[g] = n
# esquerda: A0=L2 A1=L3 A2=L4, linhas remotas R0=L8 R1=L7 R2=L6
# direita (placa virada) o pino n do cabo cai na rede L(10-n)
