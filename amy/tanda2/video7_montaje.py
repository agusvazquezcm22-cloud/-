#!/usr/bin/env python3
"""Amy · Tanda 2 · video 7 v01: «Capítulo 2 de las cosas que no te dejan perder grasa» (comer mirando el móvil).
Mismo formato que el video 6 v03: cámara virtual sobre el 4K, claves con degradé estilo Antonio en el verde de
Amy, etiquetas que siguen al objeto y fotos redondas justo arriba de los subtítulos.

Uso: python3 -I video7_montaje.py <carpeta_trabajo> <kit> <version> [--muestra [--t a,b]] [--cuadros a,b] [--tramo a b]
  <carpeta_trabajo>/v7/raw   crudos de la carpeta «7.» del Drive (IMG_3258 … IMG_3276)
  video7_datos/ (junto a este script): palabras con tiempos, caras y objetos seguidos
Salida: <carpeta_trabajo>/out/AMY_T2_video7_<version>_master.mp4

Cómo está armado:
  - Siete tomas habladas en orden (cocina, selfie con el plato, cocina con el móvil, selfie con anteojos, cocina,
    comedor sentada, cocina para el cierre). Ninguna toma se corta por dentro: el ritmo lo da la cámara.
  - «Pasa que comes rapidito mirando el móvil» va sobre la toma muda IMG_3259 (come parada mirando el móvil) a 1,6x;
    vuelve a IMG_3264 justo en «respondiendo mensajes», cuando está de perfil escribiendo.
  - «diez minutos para ti»: la cámara se abre y aparece el reloj de pared del comedor, con su etiqueta.
  - «lo que comes» / «cómo lo comes»: foto del plato (✓) y foto comiendo con el móvil (✗) arriba de los subtítulos.
  - Barrido de la cocina al comedor en «Así que siéntate». Tarjeta Seguir con «Siguiendo» en el último «crees»."""
import sys, os, json, subprocess, unicodedata, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_seguir as CARD, amy_camara as C, amy_dinamico as D
from amy_montaje import TM

RAW = f"{S}/v7/raw"; WB = f"{S}/v7/w"; os.makedirs(WB, exist_ok=True); os.makedirs(f"{S}/out", exist_ok=True)
DAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "video7_datos")
FPS = 30; XF = 0.03; W, H = 1080, 1920
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf",
      "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
fr = lambda t: int(round(t * FPS))

# ---------------------------------------------------------------- 1. voz
PIEZAS = [                          # (crudo, desde, hasta): ~60 ms antes de la voz, corte en el silencio después
    ("IMG_3258.MOV", 4.03, 7.64),     # 0 «Capítulo 2 de las cosas que no te dejan perder grasa y no es lo que tú crees»
    ("IMG_3260.MOV", 0.92, 4.08),     # 1 «Puedes estar comiendo perfecto y aún así no perder grasa» (selfie con el plato)
    ("IMG_3264.MOV", 4.84, 12.05),    # 2 «Pasa que comes rapidito mirando el móvil, respondiendo … abriendo la nevera»
    ("IMG_3271.MOV", 0.80, 3.48),     # 3 «Y eso pasa porque tu cabeza ni se enteró de lo que comiste» (1.ª toma, completa)
    ("IMG_3272.MOV", 4.64, 11.95),    # 4 «Así que mi reina, comiste pero no lo viviste … cómo lo comes»
    ("IMG_3275.MOV", 4.94, 13.35),    # 5 «Así que siéntate mi reina … no es un trámite entre una cosa y otra»
    ("IMG_3276.MOV", 4.52, 10.80),    # 6 «Este fue el capítulo 2 … y no es lo que tú crees» (cola para la tarjeta)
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


def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn")
    return "".join(c for c in w if c.isalnum())


pal = PAL["palabras"]
# whisper pegó la «y» de «y a la hora y media» al final de «trabajo» (8,20 s del crudo); en la energía arranca en 8,54
_iy = next(k for k, w in enumerate(pal) if w["p"] == 2 and norm(w["w"]) == "y")
pal[_iy]["s"] = round(starts[2] + 8.54 - PIEZAS[2][1], 3)


def t_pal(palabra, n=1, pieza=None):
    """Inicio (salida) de la n-ésima aparición de `palabra` (en la pieza dada, si se pide)."""
    ws = [w for w in pal if norm(w["w"]) == norm(palabra) and (pieza is None or w["p"] == pieza)]
    return ws[n - 1]["s"] if n > 0 else ws[n]["s"]


# ---------------------------------------------------------------- 2. pistas: caras y objetos (crudo)
CJ = json.load(open(f"{DAT}/caras.json")); PJ = json.load(open(f"{DAT}/seguimiento.json"))
cara = {k[4:]: C.Pista.de_json(v).suave(9) for k, v in CJ.items()}                       # 0,3 s: la cámara acompaña, no tiembla
prod = {k: C.Pista.de_json(v).suave(2) for k, v in PJ.items()}
# medidas de la cara respecto del punto seguido (nariz o puente de los anteojos), px del crudo: izq, der, arriba, abajo
CARA_TAM = {"3258": (130, 160, 210, 150), "3260": (330, 370, 440, 400), "3264": (130, 150, 170, 145), "3271": (500, 450, 480, 600),
            "3272": (120, 140, 140, 190), "3275": (215, 200, 210, 265), "3276": (130, 145, 200, 150)}
CARA_FIJA = {"3259": (930, 1230, 1330, 1720)}            # toma muda: zona de la cabeza en el crudo (come parada, casi quieta)
RELOJ_3275, PLATO_3275 = (500, 405), (1575, 2960)        # reloj de pared y comida del plato en el comedor (cámara fija)
BR0, BRV = 2.6, 1.6                                      # toma muda 3259: desde 2,6 s del crudo, a 1,6x («comes rapidito»)


def fa(clip, i, mezcla, fijo):
    return C.en_salida(cara[clip], rel(i), mezcla, fijo)


# ---------------------------------------------------------------- 3. tomas (imagen) y cámaras
# cuadro clave: (t, zoom, ancla, posición del ancla en la salida, curva de llegada)
T_RESP = t_pal("respondiendo") - 0.06                    # vuelve a 3264 justo antes de «respondiendo»
F = [0, fr(CORTE[1]), fr(CORTE[2]), fr(T_RESP), fr(CORTE[3]), fr(CORTE[4]), fr(CORTE[5]), fr(CORTE[6]), NF]
WH0, WHN = F[6] - 4, 7                                   # barrido cocina -> comedor: 7 cuadros centrados en el corte

c0 = fa("3258", 0, 0.85, (1360, 1430))
cam0 = C.Camara([(0.00, 1.40, c0, (540, 560), "suave"), (0.36, 1.62, c0, (540, 560), "golpe"),     # «Capítulo 2»: entra con golpe
                 (1.76, 1.68, c0, (540, 560), "lineal"), (2.04, 1.95, c0, (540, 560), "golpe"),    # «perder grasa»
                 (2.62, 1.76, c0, (540, 570), "suave"), (3.62, 1.82, c0, (540, 570), "lineal")])
c1 = fa("3260", 1, 0.9, (1040, 1660))
cam1 = C.Camara([(F[1] / FPS, 1.0, c1, (540, 780), "suave"), (4.16, 1.02, c1, (540, 780), "lineal"),
                 (4.44, 1.13, c1, (540, 760), "golpe"),                          # «comiendo perfecto»: se ve el plato abajo
                 (5.94, 1.16, c1, (540, 760), "lineal"), (6.20, 1.26, c1, (540, 740), "golpe"), (6.80, 1.28, c1, (540, 740), "lineal")])
cam2a = C.Camara([(F[2] / FPS, 1.30, (1020, 1700), (560, 760), "suave"), (7.38, 1.32, (1020, 1700), (560, 760), "lineal"),
                  (7.62, 1.46, (1020, 1700), (560, 760), "golpe"),               # «rapidito»
                  (8.70, 1.52, (1020, 1700), (560, 760), "lineal")])
c2 = fa("3264", 2, 0.85, (1360, 1440))
cam2b = C.Camara([(F[3] / FPS, 1.85, c2, (600, 560), "suave"), (10.30, 1.92, c2, (600, 560), "lineal"),   # de perfil escribiendo
                  (10.90, 1.50, c2, (540, 600), "suave"),                         # se da vuelta: «y a la hora y media»
                  (11.50, 1.53, c2, (540, 600), "lineal"), (11.80, 1.80, c2, (540, 590), "golpe"),       # «ya tienes hambre»
                  (12.40, 1.82, c2, (540, 590), "lineal"), (13.00, 1.55, c2, (550, 600), "suave"),
                  (13.95, 1.58, c2, (550, 600), "lineal")])
c3 = fa("3271", 3, 0.9, (720, 1540))
cam3 = C.Camara([(F[4] / FPS, 1.05, c3, (560, 700), "suave"), (15.12, 1.08, c3, (560, 700), "lineal"),
                 (15.42, 1.24, c3, (560, 690), "golpe"), (16.60, 1.27, c3, (560, 690), "lineal")])   # «ni se enteró»
c4 = fa("3272", 4, 0.85, (1620, 1400))
cam4 = C.Camara([(F[5] / FPS, 1.45, c4, (690, 560), "suave"), (18.02, 1.47, c4, (690, 560), "lineal"),
                 (18.30, 1.68, c4, (690, 560), "golpe"), (18.80, 1.70, c4, (690, 560), "lineal"),       # «no lo viviste»
                 (19.45, 1.38, c4, (600, 600), "suave"), (20.40, 1.36, c4, (600, 600), "lineal"),       # se agacha a la mesada
                 (21.05, 1.48, c4, (680, 560), "suave"), (22.92, 1.52, c4, (680, 560), "lineal"),
                 (23.18, 1.72, c4, (680, 540), "golpe"), (24.00, 1.75, c4, (680, 540), "lineal")])      # «cómo lo comes»
c5 = fa("3275", 5, 0.85, (1170, 1750))
cam5 = C.Camara([(WH0 / FPS, 1.35, c5, (540, 600), "suave"), (25.28, 1.36, c5, (540, 600), "lineal"),
                 (25.58, 1.0, c5, (600, 870), "golpe"),                          # «diez minutos»: se abre y aparece el reloj
                 (26.30, 1.0, c5, (600, 870), "lineal"),
                 (26.78, 1.25, PLATO_3275, (760, 1500), "suave"),                # «mira tu plato»
                 (27.95, 1.28, PLATO_3275, (760, 1500), "lineal"),
                 (28.42, 1.62, c5, (540, 620), "golpe"), (29.10, 1.64, c5, (540, 620), "lineal"),       # «disfrútalo»
                 (29.75, 1.40, c5, (540, 600), "suave"), (30.50, 1.42, c5, (540, 600), "lineal"),
                 (30.76, 1.60, c5, (560, 600), "golpe"), (31.30, 1.46, c5, (550, 600), "suave"),        # «trámite»
                 (32.30, 1.49, c5, (550, 600), "lineal")])
c6 = fa("3276", 6, 0.8, (1460, 1450))
cam6 = C.Camara([(F[7] / FPS, 1.30, c6, (560, 640), "suave"), (34.00, 1.31, c6, (560, 640), "lineal"),
                 (34.46, 1.55, c6, (540, 600), "golpe"), (36.20, 1.60, c6, (540, 600), "lineal"),       # «sígueme»
                 (36.48, 1.85, c6, (540, 580), "golpe"), (36.95, 1.86, c6, (540, 580), "lineal"),       # «abrir los ojos»
                 (37.45, 1.50, c6, (540, 560), "suave"), (38.60, 1.55, c6, (540, 560), "lineal")])

rel_br = C.reloj_fijo(starts[2], BR0, BRV)
TOMAS = [C.Toma(f"{RAW}/IMG_3258.MOV", F[0], F[1], rel(0), cam0, nombre="3258"),
         C.Toma(f"{RAW}/IMG_3260.MOV", F[1], F[2], rel(1), cam1, nombre="3260"),
         C.Toma(f"{RAW}/IMG_3259.mov", F[2], F[3], rel_br, cam2a, nombre="3259", fps_dec=60),
         C.Toma(f"{RAW}/IMG_3264.MOV", F[3], F[4], rel(2), cam2b, nombre="3264"),
         C.Toma(f"{RAW}/IMG_3271.MOV", F[4], F[5], rel(3), cam3, nombre="3271"),
         C.Toma(f"{RAW}/IMG_3272.MOV", F[5], F[6], rel(4), cam4, nombre="3272", margen=(0, 3)),
         C.Toma(f"{RAW}/IMG_3275.MOV", F[6], F[7], rel(5), cam5, nombre="3275", margen=(4, 0)),
         C.Toma(f"{RAW}/IMG_3276.MOV", F[7], F[8], rel(6), cam6, nombre="3276")]


def toma_de(f):
    for j, tm in enumerate(TOMAS):
        if tm.f0 <= f < tm.f1: return j
    return len(TOMAS) - 1


def vista(j, f):
    """Ventana y tiempo del crudo de la toma j en el cuadro f (sin decodificar)."""
    tm = TOMAS[j]; t = f / FPS
    return C.ventana(*tm.cam(t)), tm.reloj(t)


# ---------------------------------------------------------------- 4. subtítulos
FRASES = [   # una frase por línea; «a | *b» = frase blanca y clave debajo; * = clave con clic, ~ = sin clic;
             # {palabra} = palabra verde dentro de la frase
    "*capítulo 2", "de las cosas", "que no te dejan", "{perder} {grasa}", "y no es lo que tú crees",
    "puedes estar | *comiendo perfecto", "y aún así", "no perder grasa",
    "pasa que comes", "rapidito", "mirando el móvil", "respondiendo mensajes", "del trabajo",
    "y a la hora y media", "*ya tienes hambre", "¿no?", "estás abriendo", "la nevera",
    "y eso pasa", "porque tu cabeza | *ni se enteró", "de lo que comiste",
    "así que mi reina", "comiste", "pero {no} {lo} {viviste}", "entonces", "tu cabeza", "ni se enteró",
    "así que no solo importa", "lo que comes", "sino también | *cómo lo comes",
    "así que siéntate", "mi reina", "{diez} {minutos} para ti", "mira tu plato", "mastica", "~disfrútalo",
    "esto es un rato", "para ti", "no es un trámite", "entre una cosa y otra",
    "este fue el capítulo 2", "de la serie", "así que {sígueme}", "porque lo que viene", "te va a | *abrir los ojos",
    "y no es lo que tú crees",
]
SUB = D.Subtitulos(FU)
cur = 0; bloques = []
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

# ---------------------------------------------------------------- 5. etiquetas y fotos redondas
ETIQ = [   # toma, entra, sale, punto (fijo o pista del crudo), texto, insignia, q - p (salida), lado
    dict(j=1, t0=t_pal("perfecto") + 0.10, t1=5.92, p=prod["plato3260"], txt="tu plato", ins=True, dq=(150, -70), lado="der"),
    dict(j=2, t0=7.82, t1=8.58, p=prod["movil3259"], txt="el móvil", ins=False, dq=(-50, 165), lado="izq"),
    dict(j=6, t0=t_pal("diez") + 0.08, t1=26.32, p=RELOJ_3275, txt="10 minutos", ins=None, dq=(95, 115), lado="der"),
    dict(j=6, t0=t_pal("mira") + 0.10, t1=27.55, p=PLATO_3275, txt="tu plato", ins=True, dq=(-120, 20), lado="izq"),
]
for e in ETIQ: EV.append((e["t0"], "pop"))


def punto_salida(e, f):
    """Posición de salida del objeto de la etiqueta e en el cuadro f."""
    v, ts = vista(e["j"], f); p = e["p"](ts) if callable(e["p"]) else e["p"]
    return C.a_salida(p, v)


def parche(clip, ts, centro, radio, lado=320):
    """Foto cuadrada del crudo (para las miniaturas): región 2r x 2r alrededor de centro, en SDR."""
    r = int(radio); x0 = int(min(max(centro[0] - r, 0), 2160 - 2 * r)) // 2 * 2; y0 = int(min(max(centro[1] - r, 0), 3840 - 2 * r)) // 2 * 2
    vf = f"crop={2 * r}:{2 * r}:{x0}:{y0},scale={lado}:{lado}:flags=area,{TM}"
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ts:.3f}", "-i", f"{RAW}/{clip}", "-frames:v", "1", "-vf", vf, "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(lado, lado, 3).copy()


MINI = {"plato": D.Miniatura(parche("IMG_3260.MOV", 2.0, (1000, 3300), 470), True),       # lo que comes ✓
        "movil": D.Miniatura(parche("IMG_3259.mov", 4.85, (1010, 1660), 430), False)}     # cómo lo comes: mirando el móvil ✗
Y_FOTOS = 1150; RF = 86; YF = Y_FOTOS - RF               # apoyadas justo arriba de la frase blanca (como en el video 6 v03)
T_LQC = t_pal("lo", pieza=4, n=-2) - 1 / FPS              # «lo que comes»: aparece el plato
T_SINO = t_pal("sino") - 1 / FPS                          # «sino también cómo lo comes»: el plato se corre y aparece el móvil
T_FUERA = WH0 / FPS - 0.20                                # se van antes del barrido al comedor
MOV = {"plato": D.Movil([(T_LQC, dict(x=540, y=YF, r=0, o=1), "corte"), (T_LQC + 0.26, dict(x=540, y=YF, r=RF, o=1), "rebote"),
                         (T_SINO, dict(x=540, y=YF, r=RF, o=1), "corte"), (T_SINO + 0.30, dict(x=400, y=YF, r=RF, o=1), "golpe"),
                         (T_FUERA, dict(x=400, y=YF, r=RF, o=1), "corte"), (T_FUERA + 0.16, dict(x=400, y=YF + 30, r=40, o=0), "suave")]),
       "movil": D.Movil([(T_SINO + 0.08, dict(x=680, y=YF, r=0, o=1), "corte"), (T_SINO + 0.34, dict(x=680, y=YF, r=RF, o=1), "rebote"),
                         (T_FUERA, dict(x=680, y=YF, r=RF, o=1), "corte"), (T_FUERA + 0.16, dict(x=680, y=YF + 30, r=40, o=0), "suave")])}
EV += [(T_LQC, "pop"), (T_SINO + 0.08, "pop")]


def dibujar_graficos(img, f, j):
    t = f / FPS
    for e in ETIQ:                                              # etiquetas (solo con su toma en pantalla)
        if e["j"] != j or not (e["t0"] <= t < e["t1"] + 0.2): continue
        p = punto_salida(e, f); q = (p[0] + e["dq"][0], p[1] + e["dq"][1])
        k = (t - e["t0"]) * FPS; ks = (t - e["t1"]) * FPS if t >= e["t1"] else None
        D.etiqueta(img, p, q, e["txt"], k, FU["semibold"], FU["semibold"], e["ins"], 38, e["lado"], ks)
    for nom in ("plato", "movil"):
        v = MOV[nom](t)
        if v: MINI[nom].dibujar(img, v["x"], v["y"], v["r"], v["o"], FU["semibold"])
    SUB.dibujar(img, t)


# ---------------------------------------------------------------- 6. tarjeta Seguir y sonidos
F_SEG = fr(t_pal("crees", n=-1)) - CARD.TAP               # entra mientras termina; «Siguiendo» en el último «crees»
EV += [(F[6] / FPS - 0.02, "barrido"), (F_SEG / FPS, "seguir"), ((F_SEG + CARD.TAP) / FPS, "toque")]
avatar = cv2.imread(f"{S}/v1/avatar.png")


def componer(f):
    """Cuadro de salida f completo: imagen + gráficos + tarjeta."""
    if WH0 <= f < WH0 + WHN:
        a, _, _ = TOMAS[5].cuadro(f); b, _, _ = TOMAS[6].cuadro(f)
        img = C.barrido(a, b, (f - WH0 + 0.5) / WHN, -1, WHN); j = 6 if f >= F[6] else 5
    else:
        j = toma_de(f); img, _, _ = TOMAS[j].cuadro(f)
    dibujar_graficos(img, f, j)
    if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1490)
    return img


def cara_salida(j, f):
    """Caja de la cara (salida) en el cuadro f, o None si la toma no tiene cara medida."""
    cl = TOMAS[j].nombre; v, ts = vista(j, f)
    if cl in CARA_FIJA:
        x0, y0, x1, y1 = CARA_FIJA[cl]; a = C.a_salida((x0, y0), v); b = C.a_salida((x1, y1), v); return a[0], a[1], b[0], b[1]
    if cl not in CARA_TAM: return None
    p = C.Pista.de_json(CJ["cara" + cl])(ts); a, b, c, d = CARA_TAM[cl]
    x0, y0 = C.a_salida((p[0] - a, p[1] - c), v); x1, y1 = C.a_salida((p[0] + b, p[1] + d), v)
    return x0, y0, x1, y1


def control():
    """Cara contra subtítulos, fotos y etiquetas, cuadro por cuadro. Devuelve los cuadros con choque."""
    malos = []
    for f in range(NF):
        j = toma_de(f); cj = cara_salida(j, f)
        if cj is None: continue
        t = f / FPS
        for (a, b, c, d) in SUB.caja(t):
            if cj[3] > b and cj[1] < d and cj[2] > a and cj[0] < c: malos.append((round(t, 2), "sub", [round(x) for x in cj])); break
        for nom, mv in MOV.items():
            v = mv(t)
            if v and v["o"] > 0.3 and v["r"] > 10:
                if cj[0] - v["r"] < v["x"] < cj[2] + v["r"] and cj[1] - v["r"] < v["y"] < cj[3] + v["r"]:
                    malos.append((round(t, 2), nom, [round(x) for x in cj])); break
        for e in ETIQ:                                          # la píldora de la etiqueta tampoco va sobre la cara
            if e["j"] != j or not (e["t0"] + 0.2 <= t < e["t1"]): continue
            p = punto_salida(e, f); q = (p[0] + e["dq"][0], p[1] + e["dq"][1])
            xa, xb = (q[0], q[0] + 300) if e["lado"] == "der" else (q[0] - 300, q[0])
            if cj[3] > q[1] - 34 and cj[1] < q[1] + 34 and cj[2] > xa and cj[0] < xb:
                malos.append((round(t, 2), "etiqueta " + e["txt"], [round(x) for x in cj])); break
    return malos


# ---------------------------------------------------------------- 7. salida
def suelto(j, f):
    """Un cuadro de la toma j decodificando solo ese instante (para revisar sin render completo)."""
    tm = TOMAS[j]; tmp = C.Toma(tm.src, f, f + 1, tm.reloj, tm.cam, tm.nombre, tm.fps_dec)
    img, _, _ = tmp.cuadro(f); tmp.cerrar(); return img


def componer_suelto(f):
    if WH0 <= f < WH0 + WHN:
        img = C.barrido(suelto(5, f), suelto(6, f), (f - WH0 + 0.5) / WHN, -1, WHN); j = 6 if f >= F[6] else 5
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
    ts_m = [0.1, 0.5, 1.2, 2.2, 3.0, 3.8, 4.6, 5.2, 6.3, 7.0, 7.7, 8.3, 9.2, 10.5, 11.2, 12.0, 13.2, 14.3, 15.6, 16.2,
            17.2, 18.4, 19.6, 20.3, 21.4, 22.0, 23.3, 23.75, 24.4, 25.8, 26.9, 27.4, 28.6, 29.9, 30.8, 31.8, 32.8, 33.6,
            34.6, 35.6, 36.6, 37.3, 37.9, 38.4]
    if "--t" in sys.argv: ts_m = list(map(float, sys.argv[sys.argv.index("--t") + 1].split(",")))
    hojas = []
    for t in ts_m:
        f = min(fr(t), NF - 1); img, j = componer_suelto(f); tm = TOMAS[j]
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
                f"{S}/out/AMY_T2_video7_{VER}_master.mp4"], check=True)
json.dump({"piezas": PIEZAS, "inicio_salida": starts, "niveles_db": niv, "cortes_cuadro": F,
           "tomas": [(tm.nombre, tm.f0, tm.f1, tm.caja, round(tm.esc, 3)) for tm in TOMAS]}, open(f"{WB}/cortes_{VER}.json", "w"), indent=1)
print("listo:", f"{S}/out/AMY_T2_video7_{VER}_master.mp4", "| claves:", sum(1 for it in SUB.items if it["tipo"] == "clave"),
      "| sonidos:", len(eventos["eventos"]))
