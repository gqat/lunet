"""Fonte unica da geometria e das ligacoes. Metade ESQUERDA vista de cima, mm, y para baixo."""
import math, os, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "lunet"            # nome dos arquivos e da serigrafia
TITLE = "LUNET"
REV = "3.3"
AUTHOR = "GABRIEL PEREIRA"
HW = ROOT / "hardware"
LIB = NAME                  # biblioteca de footprints/simbolos do projeto
U = 19.05
OX, OY = 60.0, 50.0         # origem na folha do KiCad

# colunas 0 a 5: externa, mindinho, anelar, medio, indicador, interna; x = 0 no mindinho
STAGGER = [15.0, 15.0, 6.0, 0.0, 6.0, 9.0]
NC, NG = 6, 18               # colunas e teclas da grade; polegar = coluna 6, zona interna = coluna 7
def cx(c): return (c-1)*U
KEYS = []                   # (ref, linha, coluna, x, y, angulo KiCad)
for r in range(3):
    for c in range(NC):
        KEYS.append((f"SW{r*NC+c+1}", r, c, cx(c), STAGGER[c]+r*U, 0.0))
# polegar: arco em que os cantos internos das teclas se tocam
ARC = 14.0
R_ARC = U/2/math.tan(math.radians(ARC/2)) + U/2
T0 = (3*U-6.3, STAGGER[4]+2*U+21.5)
for i in range(3):
    a = math.radians(ARC*i)
    KEYS.append((f"SW{NG+1+i}", i, 6, T0[0]+R_ARC*math.sin(a), T0[1]+R_ARC*(1-math.cos(a)), -ARC*i))

DIODE_DY = 9.5
# zona interna: esquerda = 2 teclas em cima e MCU embaixo; direita = encoder
ZX = 5*U                    # centro da zona, um passo depois da coluna interna
ZY = STAGGER[5]             # alinhada com a coluna interna
EXTRA = [("SW22", 0, 7, ZX, ZY, 90.0), ("SW23", 1, 7, ZX, ZY+U, -90.0)]
OLED = (ZX, ZY-8.6)         # fileira de 4 pinos do display de 0,49 pol; so na direita, acima do encoder
OLED_BOX = (14.85, 16.6)    # modulo de 64x32; os pinos ficam a 1.5 mm da borda de cima
OLED_UP = 11.0              # placa ate o modulo: soquete 1x4 de 8.5 mm + plastico da barra; assim o knob nao tapa a tela
ENC = (ZX, ZY+16.6)         # unica faixa sem colisao de furos perto da linha de repouso
MCU = (ZX, ZY+0.9)          # face B, USB na borda de cima; GP9 e GP10 ficam entre SW23 e o pino A do encoder
RJ = (90.4, ZY+U+22.9)      # pino k=0; abertura para +x
SVC = ZY+U+31.8             # faixa dos componentes SMD
BADGE = (44.4, 56.25)        # marca: vao entre a coluna do indicador e o polegar
HOLES = [(-9.525, 24.5), (-9.525, 43.5), (30.0, 28.6), (47.625, 9.5), (47.625, 28.6), (61.3, 66.6), (87.0, 58.8)]
LEFT = {"SW22", "SW23", "U1"}                   # pecas exclusivas da metade esquerda
RIGHT = {"ENC1", "DS1", "U2", "C2", "D24"}       # pecas exclusivas da metade direita
# codigos da LCSC para a montagem de fabrica, conferidos em 2026-12-25 (encapsulamento e valor); D1 a D21 vao na versao SMD
LCSC = {"1N4148": "C81598", "100nF": "C49678", "10uF": "C15850", "10k": "C17414", "1N4148W": "C81598", "200mA": "C883104",
        "SRV05-4": "C558418", "74HC138D": "C5602"}
POST_BASE_R = 2.5           # raio da base do poste do case (ancoragem da rosca M2)
POST_TOP_R = 1.75           # raio do topo do poste, encostado na placa (livra solda e SMD)
POST_NECK = 2.2             # altura do trecho fino abaixo da placa (> soquete 1.85 e SOT-23-6 1.45)
POST_CLEAR = 0.35           # folga radial minima do topo do poste ate pads e corpos SMD da face de baixo

def rot(x, y, deg):
    """rotacao KiCad: anti-horaria na tela, y para baixo"""
    a = math.radians(deg); return x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)

# GPIO <- funcao. Link = furo k do RJ45 reversivel
GPIO = {}
for i, g in enumerate([29, 28, 27, 26, 15, 14]): GPIO[g] = f"COL{i}"
for i, g in enumerate([0, 1, 2]): GPIO[g] = f"ROW{i}"
for g, n in zip([3, 4, 5, 6, 7, 8], ["L2", "L3", "L4", "L6", "L7", "L8"]): GPIO[g] = n
GPIO[9], GPIO[10] = "COL6", "COL7"
# esquerda: A0=L2 A1=L3 A2=L4, linhas remotas R0=L8 R1=L7 R2=L6
# display (direita): SDA=A0 e SCL=A1 do 74HC138, ou seja L2 e L3 vistos da esquerda
# direita (placa virada) o pino n do cabo cai na rede L(10-n); por isso R1 a R3 (L8, L7, L6) puxam as linhas
# de retorno na esquerda e as de selecao (SDA e SCL do display) na direita
