#!/usr/bin/env python3
"""Amy · Tanda 2 · video 6 v02 (el picoteo: «esto no te está engordando, esto sí»), rehecho con más ritmo
tras la nota de Agus sobre la v01: «muy cortado», «los subtítulos tapan la cara», «más dinámico, marcar
los productos, subtítulos más dinámicos, como un reel fitness».

Uso: python3 -I video6b_montaje.py <carpeta_trabajo> <kit> <version> [--muestra] [--tramo a b]
  <carpeta_trabajo>/v67/raw   crudos de la carpeta «6.» del Drive (IMG_3244 … IMG_3256)
  video6b_datos/ (junto a este script): palabras con tiempos (whisper + guion), caras y productos seguidos
Salida: <carpeta_trabajo>/out/AMY_T2_video6_<version>_master.mp4
  --muestra   hoja de cuadros sueltos (sin render completo) para revisar encuadres y textos
  --tramo a b solo la imagen entre a y b segundos (sin sonido), para revisar movimiento

Qué cambia respecto de la v01:
  - Nada de saltos de recorte dentro de un plano fijo: una cámara virtual sobre el 4K sigue la cara
    (suavizada) con empujes lentos, golpes de zoom en las claves y un barrido hacia la galletica motivado
    por su gesto de señalar. Los cortes de una toma a la misma toma cambian de tamaño de plano.
  - El queso va con rampa de velocidad (1x -> 1,8x -> 1x) mientras busca de espaldas en la nevera, y la
    imagen sigue unos instantes sobre la voz siguiente para llegar a cuando se da vuelta con el queso.
  - Subtítulos palabra por palabra en la franja 1185-1365, siempre debajo de la barbilla; claves verdes
    grandes que entran con golpe (5 con clic). Cada palabra dicha está en pantalla.
  - Etiquetas que siguen a cada producto (galletica 1, pan 2, queso 3; tu plato ✓ / el picoteo ✗) y una
    foto redonda de cada picoteo que va a una bandeja; en «si tú juntas…» se suman y se vuelven
    «otra comida entera». En el cierre vuelven al nombrarlos."""
import sys, os, json, subprocess, unicodedata, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_seguir as CARD, amy_camara as C, amy_dinamico as D
from amy_montaje import TM

RAW = f"{S}/v67/raw"; WB = f"{S}/v67/v6b"; os.makedirs(WB, exist_ok=True); os.makedirs(f"{S}/out", exist_ok=True)
DAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "video6b_datos")
FPS = 30; XF = 0.03; W, H = 1080, 1920
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf",
      "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}                          # claves con degradé (estilo Antonio, 11/12)
fr = lambda t: int(round(t * FPS))

# ---------------------------------------------------------------- 1. voz
PIEZAS = [                          # (crudo, desde, hasta): cada trozo arranca ~60 ms antes de la voz y corta ~0,15 s después
    ("IMG_3244.MOV", 6.97, 9.90),     # 0 «Mi reina, esto no te está engordando, esto sí»
    ("IMG_3245.MOV", 13.98, 18.45),   # 1 «Tú le echas la culpa al arroz … y te llenas» (2.ª toma, la completa)
    ("IMG_3245.MOV", 18.83, 20.10),   # 2 «Lo que no ves es esto»
    ("IMG_3247.mov", 1.86, 4.08),     # 3 la galletica
    ("IMG_3250.mov", 0.63, 3.26),     # 4 el pan
    ("IMG_3249.MOV", 3.35, 6.55),     # 5 el queso (la voz termina en 6,42; fuera el silencio que tenía la v01)
    ("IMG_3253.MOV", 5.45, 18.05),    # 6 «Entonces, si tú juntas … sin darte cuenta»
    ("IMG_3253.MOV", 18.945, 23.74),  # 7 «Así que lo que importa … sino todo lo que»
    ("IMG_3253.MOV", 24.46, 25.42),   # 8 «comes fuera de él» (sin la duda del medio)
    ("IMG_3256.MOV", 0.48, 7.40),     # 9 «Sígueme y te cuento otra cosa…»
]
voces = {n: A.leer(f"{RAW}/{n}") for n in sorted({p[0] for p in PIEZAS})}
piezas = [voces[n][int(round(a * A.SR)):int(round(b * A.SR))] for n, a, b in PIEZAS]
niv = [float(np.percentile(A.energia(p), 90)) for p in piezas]; ref = float(np.median(niv))
piezas = [p * 10 ** (np.clip(ref - l, -8, 8) / 20) for p, l in zip(piezas, niv)]          # mismo nivel de voz en cada toma
voz_ed, starts = A.unir(piezas, XF)
T_TOTAL = len(voz_ed) / A.SR; NF = fr(T_TOTAL)
PAL = json.load(open(f"{DAT}/palabras.json"))
assert np.allclose(starts, PAL["starts"], atol=2e-3), (starts, PAL["starts"])
rel = lambda i: C.reloj_fijo(starts[i], PIEZAS[i][1])                                    # t salida -> t crudo (pieza i)
CORTE = [starts[i] + XF / 2 for i in range(len(PIEZAS))]                                  # corte de imagen = mitad del fundido

# ---------------------------------------------------------------- 2. pistas: cara y productos (crudo)
CJ = json.load(open(f"{DAT}/caras.json")); PJ = json.load(open(f"{DAT}/seguimiento.json"))
cara = {k[4:]: C.Pista.de_json(v).suave(9) for k, v in CJ.items()}                       # 0,3 s: la cámara acompaña, no tiembla
prod = {k: C.Pista.de_json(v).suave(2) for k, v in PJ.items()}
# medidas de la cara respecto del punto seguido (anteojos / nariz), en px del crudo: izq, der, arriba, abajo (barbilla)
CARA_TAM = {"3244": (150, 150, 130, 185), "3245": (300, 300, 270, 380), "3247": (150, 150, 140, 185), "3250": (140, 140, 130, 170),
            "3253": (130, 130, 125, 170), "3256": (330, 330, 300, 450)}
PLATO_3244, PAN_3244 = (480, 2290), (700, 2240)                                            # sobre la mesada, quietos


def fa(clip, i, mezcla, fijo):
    return C.en_salida(cara[clip], rel(i), mezcla, fijo)


# ---------------------------------------------------------------- 3. tomas (imagen) y cámaras
# cuadro clave: (t, zoom, ancla, posición del ancla en la salida, curva de llegada)
F = [0, fr(CORTE[1]), fr(CORTE[2]), fr(CORTE[3]), fr(CORTE[4]), fr(CORTE[5]), fr(17.06), fr(CORTE[7]), fr(CORTE[8]), fr(CORTE[9]), NF]
WH0, WHN = F[3] - 4, 7                                     # barrido 3245 -> 3247: 7 cuadros centrados en el corte

c0 = fa("3244", 0, 0.8, (1320, 1270))
cam0 = C.Camara([(0.00, 1.62, c0, (560, 560), "suave"), (0.40, 1.45, c0, (560, 560), "golpe"), (0.74, 1.45, c0, (560, 560), "suave"),
                 (1.12, 1.22, c0, (680, 470), "suave"),                          # «esto no te está engordando»: se abre y aparece el plato
                 (2.24, 1.26, c0, (680, 470), "lineal"),
                 (2.34, 1.50, PAN_3244, (360, 1060), "golpe"),                   # «esto sí»: golpe al picoteo
                 (2.95, 1.56, PAN_3244, (360, 1060), "lineal")])
c1 = fa("3245", 1, 0.85, (1110, 1720))
cam1 = C.Camara([(F[1] / FPS, 1.34, c1, (540, 640), "suave"), (3.25, 1.18, c1, (540, 650), "golpe"),
                 (6.38, 1.27, c1, (540, 650), "lineal"), (6.52, 1.44, c1, (540, 620), "golpe"),        # «y te llenas»
                 (7.40, 1.48, c1, (540, 620), "lineal")])
c2 = fa("3245", 2, 0.85, (1100, 1690))
cam2 = C.Camara([(F[2] / FPS, 1.78, c2, (500, 600), "suave"), (7.98, 1.84, c2, (500, 600), "lineal"),
                 (8.10, 1.98, c2, (500, 590), "golpe"), (8.75, 2.02, c2, (500, 590), "lineal")])        # «es esto»
c3 = fa("3247", 3, 0.8, (1520, 1450))
cam3 = C.Camara([(WH0 / FPS, 2.0, c3, (700, 520), "suave"), (8.85, 1.75, c3, (690, 540), "golpe"),
                 (10.80, 1.86, c3, (690, 540), "lineal")])
c4 = fa("3250", 4, 0.75, (1140, 1420))
cam4 = C.Camara([(F[4] / FPS, 1.86, c4, (560, 560), "suave"), (11.12, 1.60, c4, (560, 560), "golpe"),
                 (12.20, 1.62, c4, (560, 560), "lineal"), (12.75, 1.45, c4, (600, 520), "suave"),       # el pan baja a la mesada
                 (13.40, 1.48, c4, (600, 520), "lineal")])
rel5 = C.tiempo_rampa(starts[5], PIEZAS[5][1], [(13.95, 1.0), (14.45, 1.83), (15.50, 1.83), (16.00, 1.0)], t_fin=17.6)
cam5 = C.Camara([(F[5] / FPS, 1.72, (650, 1750), (540, 880), "suave"), (13.70, 1.58, (650, 1750), (540, 880), "golpe"),
                 (15.75, 1.66, (650, 1750), (540, 880), "lineal"),
                 (16.30, 1.30, (767, 1313), (311, 470), "suave"),               # se da vuelta con el queso: se abre y la acompaña
                 (17.10, 1.34, (767, 1313), (311, 470), "lineal")])
c6 = fa("3253", 6, 0.85, (1180, 1460))
cam6 = C.Camara([(F[6] / FPS, 1.50, c6, (540, 470), "suave"), (17.40, 1.34, c6, (540, 470), "golpe"),
                 (19.50, 1.40, c6, (540, 470), "lineal"), (20.10, 1.40, c6, (540, 470), "lineal"),
                 (20.24, 1.62, c6, (540, 480), "golpe"), (21.30, 1.66, c6, (540, 480), "lineal"),       # «otra comida entera»
                 (21.62, 2.05, c6, (520, 520), "golpe"), (22.60, 2.10, c6, (520, 520), "lineal"),       # «¿qué pasa con esto?»
                 (23.10, 1.72, c6, (600, 500), "suave"), (24.50, 1.78, c6, (600, 500), "lineal"),
                 (24.64, 2.20, c6, (560, 540), "golpe"), (25.30, 2.22, c6, (560, 540), "lineal"),       # «de a poquito»
                 (25.80, 1.80, c6, (500, 500), "suave"), (28.15, 1.95, c6, (500, 500), "lineal"),
                 (28.28, 2.40, c6, (540, 560), "golpe"), (29.20, 2.45, c6, (540, 560), "lineal")])      # «sin darte cuenta»
c7 = fa("3253", 7, 0.8, (1150, 1480)); p7 = C.en_salida(prod["plato"].suave(4), rel(7))
cam7 = C.Camara([(F[7] / FPS, 1.30, c7, (560, 460), "suave"), (30.90, 1.36, c7, (560, 460), "lineal"),
                 (31.40, 1.62, p7, (470, 1000), "suave"), (32.30, 1.66, p7, (470, 1000), "lineal"),     # «en este plato»
                 (32.75, 1.48, c7, (560, 480), "suave"), (33.95, 1.52, c7, (560, 480), "lineal")])
c8 = fa("3253", 8, 0.85, (1100, 1480))
cam8 = C.Camara([(F[8] / FPS, 1.95, c8, (540, 560), "suave"), (34.85, 2.02, c8, (540, 560), "lineal")])   # «comes fuera de él»
c9 = fa("3256", 9, 0.8, (1100, 1640))
cam9 = C.Camara([(F[9] / FPS, 1.45, c9, (540, 700), "suave"), (35.15, 1.28, c9, (540, 700), "golpe"),
                 (37.70, 1.36, c9, (540, 700), "lineal"), (37.84, 1.52, c9, (540, 690), "golpe"),       # «mucho más»
                 (38.30, 1.52, c9, (540, 690), "lineal"), (38.75, 1.30, c9, (540, 720), "suave"),
                 (41.80, 1.36, c9, (540, 720), "lineal")])

CLIP = ["3244", "3245", "3245", "3247", "3250", "3249", "3253", "3253", "3253", "3256"]
TOMAS = []
for j, (n, cam) in enumerate(zip([p[0] for p in PIEZAS], [cam0, cam1, cam2, cam3, cam4, cam5, cam6, cam7, cam8, cam9])):
    reloj = rel5 if j == 5 else rel(j)
    margen = (0, 3) if j == 2 else (4, 0) if j == 3 else (0, 0)
    TOMAS.append(C.Toma(f"{RAW}/{n}", F[j], F[j + 1], reloj, cam, nombre=CLIP[j], fps_dec=60 if j == 5 else 30, margen=margen))


def toma_de(f):
    for j, tm in enumerate(TOMAS):
        if tm.f0 <= f < tm.f1: return j
    return len(TOMAS) - 1


def vista(j, f):
    """Ventana y tiempo del crudo de la toma j en el cuadro f (sin decodificar)."""
    tm = TOMAS[j]; t = f / FPS
    return C.ventana(*tm.cam(t)), tm.reloj(t)


# ---------------------------------------------------------------- 4. subtítulos
FRASES = [   # una frase por línea; «a | *b» = frase blanca y clave verde debajo; * = clave con clic, ~ = sin clic;
             # {palabra} = palabra verde dentro de la frase
    "mi reina", "esto no te está engordando | *esto sí",
    "tú le echas la culpa", "al {arroz}", "pero es que el arroz", "te lo comes sentada", "en un plato", "y te llenas",
    "lo que no ves | *es esto",
    "la galletica", "que te comes", "mientras haces el café",
    "un pedacito de pan", "que te comes", "mientras vas cocinando",
    "o el pedacito de queso", "que coges", "cuando abres la nevera",
    "entonces", "si tú juntas", "todo lo que tú comes", "en un día", "muchas veces", "llega a ser | *otra comida entera",
    "entonces", "¿qué pasa con esto?", "que no te das cuenta", "porque te lo vas comiendo", "~de a poquito",
    "y al final", "no te llenas", "y terminas comiendo más", "*sin darte cuenta",
    "así que lo que importa", "no es lo que hay", "en este plato", "sino todo lo que | *comes fuera de él",
    "{sígueme} y te cuento otra cosa", "que haces en tu día a día", "y que te frena | ~mucho más",
    "que el pan", "las galleticas", "o ese picoteo", "entre horas",
]


def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn")
    return "".join(c for c in w if c.isalnum())


SUB = D.Subtitulos(FU)
pal = PAL["palabras"]; cur = 0; bloques = []
for fr_ in FRASES:
    blanco, clave = (fr_.split("|") + [None])[:2] if "|" in fr_ else ((None, fr_) if fr_[0] in "*~" else (fr_, None))
    b = []
    for tok in (blanco or "").split():
        v = tok.startswith("{"); txt = tok.strip("{}"); w = pal[cur]; cur += 1
        assert norm(txt) == norm(w["w"]), (txt, w["w"]); b.append((txt, w["s"], v))
    k = None
    if clave:
        clave = clave.strip(); clic = clave[0] == "*"; txt = clave[1:]; ws = []
        for tok in txt.split():
            w = pal[cur]; cur += 1; assert norm(tok) == norm(w["w"]), (tok, w["w"]); ws.append(w)
        k = (txt, ws[0]["s"], ws[-1]["e"], clic)
    ini = (b[0][1] if b else k[1]) - 1 / FPS; fin = k[2] if k else pal[cur - 1]["e"]
    bloques.append((ini, fin, b, k))
assert cur == len(pal), (cur, len(pal))
for i, (ini, fin, b, k) in enumerate(bloques):
    t1 = min(bloques[i + 1][0] if i + 1 < len(bloques) else T_TOTAL, fin + 0.55) if i + 1 < len(bloques) else T_TOTAL
    if b:
        ancho = SUB.linea(ini, t1, b)
        if ancho > 960: print("¡frase ancha!", [p for p, _, _ in b], round(ancho))
    if k: SUB.clave(k[1] - 1 / FPS, t1, k[0], clic=k[3], sola=not b)
EV = [(t, tipo) for t, tipo in SUB.eventos]

# ---------------------------------------------------------------- 5. etiquetas de producto y miniaturas
ETIQ = [   # toma, entra, sale, punto (fijo o pista del crudo), texto, insignia, q - p (salida), lado
    dict(j=0, t0=1.02, t1=2.24, p=PLATO_3244, txt="tu plato", ins=True, dq=(105, -150), lado="der", pop=True),
    dict(j=0, t0=2.30, t1=2.98, p=PAN_3244, txt="el picoteo", ins=False, dq=(-40, -165), lado="izq", pop=False),
    dict(j=3, t0=8.86, t1=10.40, p=prod["galleta"], txt="galletica", ins=1, dq=(-80, -140), lado="izq", pop=True),
    dict(j=4, t0=11.62, t1=12.62, p=prod["pan"], txt="pan", ins=2, dq=(70, 110), lado="der", pop=True),   # sale en «vas»: la foto llega a la bandeja antes del corte a la nevera (ahí la cabeza queda arriba a la izquierda)
    dict(j=5, t0=16.10, t1=16.86, p=prod["queso"], txt="queso", ins=3, dq=(-70, -150), lado="izq", pop=True),
    dict(j=7, t0=31.48, t1=32.72, p=prod["plato"], txt="tu plato", ins=True, dq=(-40, -165), lado="izq", pop=True),
]
for e in ETIQ:
    if e["pop"]: EV.append((e["t0"], "pop"))


def punto_salida(e, f):
    """Posición de salida del producto de la etiqueta e en el cuadro f."""
    v, ts = vista(e["j"], f); p = e["p"](ts) if callable(e["p"]) else e["p"]
    return C.a_salida(p, v)


def parche(clip, ts, centro, radio, lado=320):
    """Foto cuadrada del crudo (para las miniaturas): región 2r x 2r alrededor de centro, en SDR."""
    r = int(radio); x0 = int(min(max(centro[0] - r, 0), 2160 - 2 * r)) // 2 * 2; y0 = int(min(max(centro[1] - r, 0), 3840 - 2 * r)) // 2 * 2
    vf = f"crop={2 * r}:{2 * r}:{x0}:{y0},scale={lado}:{lado}:flags=area,{TM}"
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ts:.3f}", "-i", f"{RAW}/{clip}", "-frames:v", "1", "-vf", vf, "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(lado, lado, 3).copy()


MINI = {"galleta": D.Miniatura(parche("IMG_3247.mov", 3.0, prod["galleta"](3.0), 125), 1),
        "pan": D.Miniatura(parche("IMG_3250.mov", 2.6, prod["pan"](2.6), 130), 2),
        "queso": D.Miniatura(parche("IMG_3249.MOV", 7.8, prod["queso"](7.8), 250), 3),
        "plato": D.Miniatura(parche("IMG_3253.MOV", 22.0, prod["plato"](22.0), 215))}
# fotos redondas justo arriba de los subtítulos (Agus, 11/12: «que los círculos estén más cerca de los subtítulos»):
# todas apoyan el borde de abajo en Y_FOTOS, a ~40 px de la frase blanca (sus letras empiezan en ~1190). Así quedan
# debajo de la cara en todas las tomas y los vuelos ya no tienen que dar la vuelta por arriba.
Y_FOTOS = 1150
RB, RF, RP, RV = 40, 74, 122, 48         # radio en la bandeja, en la fila de la suma, del plato y de las que vuelven al cierre
BANDEJA = {"galleta": (790, Y_FOTOS - RB), "pan": (890, Y_FOTOS - RB), "queso": (990, Y_FOTOS - RB)}
FILA = {"galleta": (330, Y_FOTOS - RF), "pan": (540, Y_FOTOS - RF), "queso": (750, Y_FOTOS - RF)}
YF, YP = Y_FOTOS - RF, Y_FOTOS - RP
T_SUMA, T_COMIDA, T_FIN_COMIDA = 17.06, PAL["palabras"][[norm(w["w"]) for w in pal].index("otra")]["s"] - 1 / FPS, 21.22
MOV = {}
for nom, e, dt, (d1, d3) in (("galleta", ETIQ[2], 0.0, (0.17, 0.62)), ("pan", ETIQ[3], 0.06, (0.15, 0.62))):
    # la foto sale del producto y baja derecho a la bandeja (abajo a la derecha): el camino queda siempre debajo de
    # la cara. El pan llega antes del corte a la nevera; la galleta termina de bajar ya en 3250, sobre el vestido.
    x, y = punto_salida(e, fr(e["t1"])); bx, by = BANDEJA[nom]; fx, fy = FILA[nom]
    MOV[nom] = D.Movil([(e["t1"], dict(x=x, y=y, r=0, o=1), "corte"),
                        (e["t1"] + d1, dict(x=x, y=y - 12, r=78, o=1), "rebote"),
                        (e["t1"] + d3, dict(x=bx, y=by, r=RB, o=1), "golpe"),
                        (T_SUMA + dt, dict(x=bx, y=by, r=RB, o=1), "corte"),
                        (T_SUMA + dt + 0.45, dict(x=fx, y=fy, r=RF, o=1), "golpe"),         # «si tú juntas»: pasan a la fila
                        (T_COMIDA, dict(x=fx, y=fy, r=RF, o=1), "corte"),
                        (T_COMIDA + 0.20, dict(x=540, y=YF, r=26, o=0), "golpe")])          # se funden en el plato
x, y = punto_salida(ETIQ[4], fr(ETIQ[4]["t1"])); fx, fy = FILA["queso"]                    # el queso va directo a la fila
MOV["queso"] = D.Movil([(ETIQ[4]["t1"], dict(x=x, y=y, r=0, o=1), "corte"), (ETIQ[4]["t1"] + 0.17, dict(x=x, y=y - 12, r=78, o=1), "rebote"),
                        (ETIQ[4]["t1"] + 0.68, dict(x=fx, y=fy, r=RF, o=1), "suave"),
                        (T_COMIDA, dict(x=fx, y=fy, r=RF, o=1), "corte"), (T_COMIDA + 0.20, dict(x=540, y=YF, r=26, o=0), "golpe")])
MOV["plato"] = D.Movil([(T_COMIDA + 0.06, dict(x=540, y=YP, r=0, o=1), "corte"), (T_COMIDA + 0.36, dict(x=540, y=YP, r=RP, o=1), "rebote"),
                        (T_FIN_COMIDA, dict(x=540, y=YP, r=RP, o=1), "corte"), (T_FIN_COMIDA + 0.2, dict(x=540, y=Y_FOTOS - 90, r=90, o=0), "suave")])
MAS = D.Movil([(T_SUMA + 0.35, dict(x=0, y=0, r=0, o=0), "corte"), (T_SUMA + 0.6, dict(x=0, y=0, r=0, o=1), "suave"),
               (T_COMIDA, dict(x=0, y=0, r=0, o=1), "corte"), (T_COMIDA + 0.12, dict(x=0, y=0, r=0, o=0), "suave")])
# cierre: «que el pan, las galleticas o ese picoteo» -> vuelven las tres fotos, arriba de esas palabras
ts_ = {norm(w["w"]): w["s"] for w in pal if w["s"] > 37.5}
VUELTA = {}
for nom, palabra, x in (("pan", "pan", 430), ("galleta", "galleticas", 540), ("queso", "picoteo", 650)):
    t = ts_[palabra] - 1 / FPS; yv = Y_FOTOS - RV
    VUELTA[nom] = D.Movil([(t, dict(x=x, y=yv, r=0, o=1), "corte"), (t + 0.25, dict(x=x, y=yv, r=RV, o=1), "rebote"),
                           (40.78, dict(x=x, y=yv, r=RV, o=1), "corte"), (41.0, dict(x=x, y=Y_FOTOS - 40, r=40, o=0), "suave")])


def dibujar_graficos(img, f, j):
    t = f / FPS
    for e in ETIQ:                                              # etiquetas (solo con su toma en pantalla)
        if e["j"] != j or not (e["t0"] <= t < e["t1"] + 0.2): continue
        p = punto_salida(e, f); q = (p[0] + e["dq"][0], p[1] + e["dq"][1])
        k = (t - e["t0"]) * FPS; ks = (t - e["t1"]) * FPS if t >= e["t1"] else None
        D.etiqueta(img, p, q, e["txt"], k, FU["semibold"], FU["semibold"], e["ins"], 38, e["lado"], ks)
    m = MAS(t)
    if m and m["o"] > 0:
        for x in (435, 645): D.signo_mas(img, x, YF, m["o"], FU["light"])
    for nom in ("galleta", "pan", "queso", "plato"):
        v = MOV[nom](t)
        if v: MINI[nom].dibujar(img, v["x"], v["y"], v["r"], v["o"], FU["semibold"], con_numero=nom != "plato")
        v = VUELTA.get(nom, lambda _: None)(t)
        if v: MINI[nom].dibujar(img, v["x"], v["y"], v["r"], v["o"], FU["semibold"], con_numero=False)
    SUB.dibujar(img, t)


# ---------------------------------------------------------------- 6. tarjeta Seguir y sonidos
F_SEG = fr(ts_["horas"]) - CARD.TAP                       # entra mientras termina; «Siguiendo» en «horas»
EV += [(F[3] / FPS - 0.02, "barrido"), (F_SEG / FPS, "seguir"), ((F_SEG + CARD.TAP) / FPS, "toque")]
avatar = cv2.imread(f"{S}/v1/avatar.png")


def componer(f):
    """Cuadro de salida f completo: imagen + gráficos + tarjeta."""
    if WH0 <= f < WH0 + WHN:
        a, _, _ = TOMAS[2].cuadro(f); b, _, _ = TOMAS[3].cuadro(f)
        img = C.barrido(a, b, (f - WH0 + 0.5) / WHN, -1, WHN); j = 3 if f >= F[3] else 2
    else:
        j = toma_de(f); img, _, _ = TOMAS[j].cuadro(f)
    dibujar_graficos(img, f, j)
    if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1490)
    return img


def cara_salida(j, f):
    """Caja de la cara (salida) en el cuadro f, o None si la toma no tiene cara seguida."""
    cl = TOMAS[j].nombre
    if cl not in CARA_TAM: return None
    v, ts = vista(j, f); p = C.Pista.de_json(CJ["cara" + cl])(ts); a, b, c, d = CARA_TAM[cl]
    x0, y0 = C.a_salida((p[0] - a, p[1] - c), v); x1, y1 = C.a_salida((p[0] + b, p[1] + d), v)
    return x0, y0, x1, y1


# tomas sin cara seguida (de espaldas en la nevera): zona de la cabeza en la salida, medida en las hojas de cuadros
ZONA_CABEZA = {"3249": (0, 0, 620, 760)}


def control():
    """Cara contra subtítulos y miniaturas, cuadro por cuadro. Devuelve los cuadros con choque."""
    malos = []
    for f in range(NF):
        j = toma_de(f); cj = cara_salida(j, f)
        if cj is None: cj = ZONA_CABEZA.get(TOMAS[j].nombre)
        if cj is None: continue
        t = f / FPS
        for (a, b, c, d) in SUB.caja(t):
            if cj[3] > b and cj[1] < d and cj[2] > a and cj[0] < c: malos.append((round(t, 2), "sub", [round(x) for x in cj])); break
        for nom, mv in list(MOV.items()) + list(VUELTA.items()):
            v = mv(t)
            if v and v["o"] > 0.3 and v["r"] > 10:
                if cj[0] - v["r"] < v["x"] < cj[2] + v["r"] and cj[1] - v["r"] < v["y"] < cj[3] + v["r"]:
                    malos.append((round(t, 2), nom, [round(x) for x in cj])); break
    return malos


# ---------------------------------------------------------------- 7. salida
def suelto(j, f):
    """Un cuadro de la toma j decodificando solo ese instante (para revisar sin render completo)."""
    tm = TOMAS[j]; tmp = C.Toma(tm.src, f, f + 1, tm.reloj, tm.cam, tm.nombre, tm.fps_dec)
    img, _, _ = tmp.cuadro(f); tmp.cerrar(); return img


def componer_suelto(f):
    if WH0 <= f < WH0 + WHN:
        img = C.barrido(suelto(2, f), suelto(3, f), (f - WH0 + 0.5) / WHN, -1, WHN); j = 3 if f >= F[3] else 2
    else:
        j = toma_de(f); img = suelto(j, f)
    dibujar_graficos(img, f, j)
    if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1490)
    return img, j


if "--cuadros" in sys.argv:                                     # cuadros sueltos a tamaño real
    for t in map(float, sys.argv[sys.argv.index("--cuadros") + 1].split(",")):
        img, _ = componer_suelto(fr(t)); p = f"{WB}/cuadro_{VER}_{t:05.2f}.jpg"; cv2.imwrite(p, img, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(p)
    sys.exit(0)

if "--muestra" in sys.argv:
    ts_m = [0.3, 1.5, 2.6, 3.6, 6.6, 7.9, 8.55, 9.4, 10.6, 11.7, 12.9, 14.0, 15.2, 16.4, 16.95, 17.6, 18.9, 20.5, 21.0, 22.0,
            23.5, 24.9, 26.5, 28.6, 29.6, 31.8, 33.0, 33.7, 34.4, 35.5, 37.9, 39.0, 40.3, 41.3]
    if "--t" in sys.argv: ts_m = list(map(float, sys.argv[sys.argv.index("--t") + 1].split(",")))
    hojas = []
    for t in ts_m:
        f = fr(t); img, j = componer_suelto(f); tm = TOMAS[j]
        cj = cara_salida(j, f)
        if cj: cv2.rectangle(img, (int(cj[0]), int(cj[1])), (int(cj[2]), int(cj[3])), (0, 0, 255), 3)
        for y in (1185, 1365): cv2.line(img, (0, y), (1080, y), (255, 0, 255), 2)
        cv2.putText(img, "%.2f %s" % (t, tm.nombre), (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (0, 0, 255), 5)
        hojas.append(cv2.resize(img, (360, 640), interpolation=cv2.INTER_AREA))
    while len(hojas) % 6: hojas.append(np.zeros_like(hojas[0]))
    filas = [np.hstack(hojas[i:i + 6]) for i in range(0, len(hojas), 6)]
    for k in range(0, len(filas), 3): cv2.imwrite(f"{WB}/muestra_{VER}_{k // 3}.jpg", np.vstack(filas[k:k + 3]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    ch = control(); print("choques cara/textos:", len(ch), ch[:12])
    print("duración %.2f s, %d cuadros; tomas:" % (T_TOTAL, NF), [(tm.nombre, tm.f0, tm.f1, tm.caja, round(tm.esc, 2)) for tm in TOMAS])
    sys.exit(0)

a_, b_ = (0, NF)
if "--tramo" in sys.argv:
    i = sys.argv.index("--tramo"); a_, b_ = fr(float(sys.argv[i + 1])), fr(float(sys.argv[i + 2]))
base = f"{WB}/base_{VER}.mp4" if a_ == 0 and b_ == NF else f"{WB}/tramo_{VER}_{a_}_{b_}.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                        "-color_trc", "bt709", "-colorspace", "bt709", base], stdin=subprocess.PIPE)
if a_ > 0:                                                      # tramo: las tomas arrancan en su primer cuadro del tramo
    for tm in TOMAS:
        if tm.f0 < a_ < tm.f1: tm.rango = (a_ - 4, tm.rango[1])
for f in range(a_, b_):
    enc.stdin.write(componer(f).tobytes())
    for j, tm in enumerate(TOMAS):                              # libera cada crudo al terminar su toma
        if tm.lector and f >= tm.rango[1] - 1: tm.cerrar()
    if f % 150 == 0: print(f"{f}/{NF}", flush=True)
enc.stdin.close(); enc.wait()
for tm in TOMAS: tm.cerrar()
if a_ > 0 or b_ < NF: print("tramo", base); sys.exit(0)

voz_p = f"{WB}/voz_{VER}.wav"; A.guardar(voz_p, voz_ed)
voz_c = A.leer(voz_p, af="highpass=f=75,acompressor=threshold=-24dB:ratio=2:attack=15:release=180:makeup=2")
n = int(NF / FPS * A.SR); mez = np.zeros(n, np.float32); mez[:min(n, len(voz_c))] = voz_c[:n]
mez_p = f"{WB}/mezcla_{VER}.wav"; A.guardar(mez_p, mez)
A.loudnorm(mez_p, f"{WB}/mezcla_norm_{VER}.wav", I=-14, TP=-1.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{WB}/mezcla_norm_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{WB}/basea_{VER}.mp4"], check=True)
eventos = {"fps": FPS, "eventos": sorted([{"f": fr(t), "tipo": tp} for t, tp in EV], key=lambda e: e["f"]),
           "niveles": {"clave": -17.0, "pop": -21.0, "barrido": -18.0, "seguir": -15.0, "toque": -14.0}}
json.dump(eventos, open(f"{WB}/eventos_{VER}.json", "w"))
SFX = f"{S}/sfx/wav"
subprocess.run([sys.executable, "-I", f"{KIT}/amy_sonidos.py", f"{WB}/basea_{VER}.mp4", f"{WB}/eventos_{VER}.json", SFX,
                f"{S}/out/AMY_T2_video6_{VER}_master.mp4"], check=True)
json.dump({"piezas": PIEZAS, "inicio_salida": starts, "niveles_db": niv, "cortes_cuadro": F,
           "tomas": [(tm.nombre, tm.f0, tm.f1, tm.caja, round(tm.esc, 3)) for tm in TOMAS]}, open(f"{WB}/cortes_{VER}.json", "w"), indent=1)
print("listo:", f"{S}/out/AMY_T2_video6_{VER}_master.mp4", "| claves:", sum(1 for it in SUB.items if it["tipo"] == "clave"),
      "| sonidos:", len(eventos["eventos"]))
