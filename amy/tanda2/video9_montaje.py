#!/usr/bin/env python3
"""Amy · Tanda 2 · video 9 v04: «Siempre que pierdes peso lo terminas recuperando» (Mari, 4 meses y el plan en tres pasos).

Uso: python3 -I video9_montaje.py <carpeta_trabajo> <kit> <version> [--hoja a,b,paso | --t a,b,c] [--tramo a b salida] [--par n] [--control]
     antes de renderizar, una sola vez: ... --mates --rvm <rvm_mobilenetv3_fp32.onnx>      (recortes de cine, amy_mate.py)
  <carpeta_trabajo>/v9/raw   crudos de la carpeta «9.» del Drive + clips suyos de stock (la lista está en SUYOS) y las dos fotos de Mari
  <carpeta_trabajo>/film     burn1..4.mov, los quemados de película de NXT; film/ov: burn35mm, leakspack y particulas02 (film overlays de NXT) · v9/voz/voz.wav (medir/voz_crudos.py)
  video9_datos/ (junto a este script): piezas de voz, palabras con tiempos, caras, paredes y el seguimiento de la libreta
Salida: <carpeta_trabajo>/out/AMY_T2_video9_<version>_master.mp4

Línea nueva (Agus, 29/12): Amy siempre en el centro, zooms suaves hacia adentro y hacia afuera, mucha toma suya por encima de la voz
(ella, su comida, su libreta), film entre temas, y la clienta GRANDE y por detrás de ella. Sin la pelota de la v02. El arranque es ella
subiéndose a la báscula. Lo que está escrito va sobre cosas reales: la pared de su casa y la hoja de su libreta."""
import sys, os, json, math, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_camara as C, amy_dinamico as D, amy_escena as E, amy_objetos as O, amy_papel as PA, amy_seguir as CARD, amy_reel as M
from amy_reel import fr, FPS, W, H

ARG = sys.argv[4:]; AQUI = os.path.dirname(os.path.abspath(__file__)); DAT = f"{AQUI}/video9_datos"; WB = f"{S}/v9/w"; OUT = f"{S}/out"; os.makedirs(OUT, exist_ok=True)
SUYOS = {2461: "báscula", 8524: "avena horneada y libreta", 4027: "entra al súper", 3959: "posa", 3960: "posa y sonríe", 4046: "carro lleno", 7082: "frutillas", 4061: "los dos carros", 5126: "arándanos", 4173: "plato", 1718: "curl", 5758: "polea", 5775: "en el piso", 3144: "selfie seria"}
C.ESPEJO |= {f"IMG_{n}" for n in (4990, 4993, 4998, 5001, 5002, 5003, 5004, 5006, 5008)}      # grabados espejados: se dan vuelta (los carteles se leen)
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf", "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
V = M.Voz(f"{DAT}/palabras.json"); CA = M.Caras(f"{DAT}/caras.json"); T = V.t; FIN = V.fin
R = M.Reel(V, CA, f"{S}/v9/raw", FU, mano=1.6); R.dir_mate, R.dir_film = f"{S}/v9/mates", f"{S}/film"; R.broll = M.Caras(f"{DAT}/caras_broll.json")
[R.pared(f"IMG_{n}", f"{DAT}/pared_{n}.npz") for n in (5001, 5002, 5006, 5008)]      # sombra del tubo, cable enrollado y restos de cartel (medir/pared.py, órdenes en video9_datos/paredes.sh)
CO = {f"E{i}": V.corte(f"E{i}") for i in range(2, 11)}; CO["E1"] = 0.0; CO["FIN"] = V.dur
res, lim, suave, frena, acel, sk = E.resorte, E.lim, E.suave, E.frena, E.acelera, E.skia
sal = lambda t, t1, d=0.20: acel((t - t1) / d)                                # avance de la salida de una pieza
PNG = lambda n: cv2.imread(f"{S}/v9/raw/{n}")
corte = lambda e, n: V.pieza(e, n)["t0"] + M.XF / 2                           # empalme dentro de una escena
VERDE_PARED = (51, 71, 42)
c2, c3, c4, c5, c6, c7, c8, c9, c10, fin = [CO[f"E{i}"] for i in range(2, 11)] + [V.dur]


def habla(clip, t0, t1, reloj, nombre, *k, mezcla=0.92, s=12, **kw):
    """Toma hablada con ella siempre en el medio: k = (t, zoom, alto de los ojos en pantalla[, curva]); la cámara acompaña la cara."""
    o = R.ojos(clip, reloj, t0, t1, mezcla, s); return R.toma(clip, t0, t1, [(q[0], q[1], o, (540, q[2]), q[3] if len(q) > 3 else "suave") for q in k], reloj, nombre, **kw)


def suya(clip, t0, t1, src, vel, nombre, *k, **kw):
    """Clip suyo por encima de la voz: k = (t, zoom, punto del crudo que queda en el centro (o dónde), [en, curva])."""
    return R.toma(clip, t0, t1, [(q[0], q[1], q[2], q[3] if len(q) > 3 else (540, 960), q[4] if len(q) > 4 else "lineal") for q in k], src if callable(src) else C.reloj_fijo(t0, src, vel), nombre, mano=0, **kw)


def curva(negro, blanco=255, g=1.0, bgr=(1, 1, 1)):
    """Color de un clip: saca la bruma del lente (negro, blanco), aclara (g < 1) y corrige la dominante (potencia por canal, B G R)."""
    x = np.clip((np.arange(256) - negro) / (blanco - negro), 0, 1); return np.uint8(np.round(np.stack([x ** (g * q) * 255 for q in bgr], 1)))


def pasa(j, i=None, n=8):
    """Paso suave (fundido con un zoom mínimo) entre la toma j y la siguiente."""
    f = R.T[j + 1].f0; R.transicion(f - n // 2, n, j, j + 1, C.funde); [setattr(R.T[q], "rango", (R.T[q].rango[0] - (n if q > j else 0), R.T[q].rango[1] + (n if q == j else 0))) for q in (j, j + 1)]


# ================================================================ E1 · la báscula
CASA = curva(4, 250, 0.90, (0.81, 0.96, 1.0)); r90 = V.reloj("E1"); tPero, tPeso, tRec, tPor = T("pero", "E1") - 0.05, T("peso", "E1"), T("recuperando", "E1"), T("porque", "E1") - 0.05
habla("IMG_4990", 0, tPero, r90, "E1a", (0.0, 2.55, 700), (tPero, 1.95, 700, "lineal"))
rb = C.tiempo_rampa(tPero, 1.00, [(tPero, 1.25), (tPero + 0.55, 1.3), (tPero + 0.95, 5.6), (tPero + 1.30, 1.3), (tPor + 0.3, 0.95)], tPor + 0.5)      # se sube; rápido mientras mira el número; y se lamenta en «recuperando»
jB = suya("IMG_2461", tPero, tPor, rb, 1, "bascula", (tPero, 2.62, (478, 2850), (540, 700)), (tPero + 0.34, 2.56, (478, 2840), (540, 700)), (tPeso + 0.22, 2.30, (500, 1130), (540, 850), "suave"), (tPor, 2.42, (490, 1110), (540, 850)), lut=CASA)
habla("IMG_4990", tPor, c2, r90, "E1c", (tPor, 1.72, 700), (c2, 2.35, 690, "lineal"))
R.recorte(jB, tPero + 0.5, tPor, cabeza=(500, 1080, 330))


def g_kg(c, t):                                                             # lo que bajó y lo que volvió, pintado en la pared de su casa
    k = suave((t - tRec + 0.04) / 0.32); X = -118
    with E.puesta(c, 540, 418, 1.24):
        E.texto(c, "kg", X + 262, 0, 150, "bold", VERDE_PARED, 0.94, "izq"); c.save(); c.clipRect(sk.Rect.MakeLTRB(-560, -262, X + 250, 40)); u = 300
        E.texto(c, "−5", X + 226, -u * k, 330, "bold", VERDE_PARED, 0.94, "der"); E.texto(c, "+5", X + 226, u * (1 - k), 330, "bold", VERDE_PARED, 0.94, "der"); c.restore()


R.graf(tPero + 0.7, tPor, g_kg, atras=True, par=1.0, ref=tPeso + 0.3, mov=[(tRec - 0.05, tRec + 0.30)], nm=15); R.ev(tPero + 0.24, "plato"); R.ev(tRec + 0.10, "interruptor")

# ================================================================ E2 · la dieta que no vas a aguantar
r93 = V.reloj("E2"); tEsa, tAg, tPe2, tP3 = T("esa", "E2") - 0.05, T("aguantar", "E2"), T("pero", "E2") - 0.03, corte("E2", 1)
habla("IMG_4993", c2, tEsa, r93, "E2a", (c2, 2.20, 700), (tEsa, 1.80, 700, "lineal"), mezcla=1.0, s=16)
rL1 = C.reloj_fijo(tEsa, 0.22, 0.98); LIB = PA.Libreta(f"{DAT}/libreta.json")
jL1 = suya("IMG_8524", tEsa, tPe2, rL1, 1, "libreta1", (tEsa, 1.42, (720, 1290)), (tPe2, 1.58, (690, 1230)))
r27 = C.reloj_fijo(tPe2, 4.25, 1.36); P27 = C.Pista.de_claves([(2.4, 690, 1960), (3.6, 640, 1960), (4.6, 700, 1960), (5.6, 960, 1960), (6.6, 1230, 1980), (7.4, 1330, 1980)]).suave(12)
j27 = suya("IMG_4027", tPe2, tP3, r27, 1, "super", (tPe2, 2.0, lambda t: P27(r27(t)), (540, 900)), (tP3, 1.78, lambda t: P27(r27(t)), (540, 900)))
habla("IMG_4993", tP3, c3, r93, "E2d", (tP3, 1.42, 730), (c3, 1.95, 690, "lineal"))
NO = [("pan", (142, 332), 172, tEsa + 0.26), ("pasta", (84, 460), 244, tEsa + 0.52), ("postre", (36, 584), 228, tAg - 0.02)]


def g_no(x, t): LIB.dibujar(x, rL1, [(s, p, a, 1.0) for s, p, a, _ in NO], [((p[0] - 14, p[1] - 30), a + 30, frena((t - t0) / 0.16, 2)) for s, p, a, t0 in NO])      # lo prohibido, tachado al lado de lo rico


R.graf(tEsa - 0.1, tPe2, g_no, ctx=True); [R.ev(q[3] + 0.02, "rotulador", dur=0.3) for q in NO[::2]]

# ================================================================ E3 · yo soy Amy
r98 = V.reloj("E3"); tEsp = T("especialista", "E3") - 0.05
habla("IMG_4998", c3, tEsp, r98, "E3a", (c3, 1.30, 730), (tEsp, 1.72, 700, "lineal"))
suya("IMG_3959", tEsp, c4, 8.35, 0.80, "posa", (tEsp, 1.66, (815, 1430), (540, 410)), (c4, 1.40, (820, 1430), (540, 520)), lut=curva(38, 250, 1.06))      # la frase blanca cae en el abdomen, no en el top blanco

# ================================================================ E4 · Mari, grande y detrás de ella
r01 = V.reloj("E4", 0, 1); r01b = V.reloj("E4", 1, 4); qa = corte("E4", 1); tMa, tMil, tDie, tRb, tIg = T("Mari", "E4"), T("mil", "E4"), T("dietas", "E4"), T("rebote", "E4"), T("igual", "E4")
tCu, tCn, tEs, tEs2, tSin, tCom, tEnt, tDos = T("cuatro", "E4"), T("conseguimos", "E4"), T("esto", "E4"), T("esto", "E4", 2), T("sin", "E4"), T("comiendo", "E4"), T("entrenando", "E4"), T("dos", "E4")
tA2, tA3, tA4 = tSin - 0.04, tCom - 0.05, T("y", "E4", -1) - 0.03
jM = habla("IMG_5001", c4, qa, r01, "E4a", (c4, 1.95, 700), (tMa - 0.42, 1.90, 700, "lineal"), (tMa + 0.46, 1.0, 708), (tIg - 0.28, 1.05, 712, "lineal"), (tIg + 0.50, 1.52, 700), (qa, 1.56, 700, "lineal"), mezcla=0.96, mano=1.0)
jN = habla("IMG_5001", qa, tA2, r01b, "E4b", (qa, 1.24, 730), (tCn + 0.10, 1.0, 705), (tA2, 1.06, 712, "lineal"), mano=1.0)
suya("IMG_4046", tA2, tA3, 0.50, 1.15, "carro", (tA2, 1.10, (1080, 2050)), (tA3, 1.24, (1080, 2050)))
suya("IMG_7082", tA3, tA4, 0.60, 1.25, "frutillas", (tA3, 1.24, (1000, 1950)), (tA4, 1.04, (1080, 1920)))
jO = habla("IMG_5001", tA4, c5, r01b, "E4c", (tA4, 1.0, 708), (c5, 1.22, 700, "lineal"), mano=1.0)
R.recorte(jM, c4, qa); R.recorte(jN, qa, tA2); R.recorte(jO, tA4, c5)


def recorte(n, x0, y0, w, h, W2, H2): im = PNG(n)[y0:y0 + h, x0:x0 + w]; return E.imagen(cv2.resize(im, (W2, H2), interpolation=cv2.INTER_AREA if w > W2 else cv2.INTER_CUBIC))


FW, FH = 506, 1012; ANTES, DESP = recorte("foto_79426bca.jpg", 45, 0, 700, 1400, 2 * FW, 2 * FH), recorte("IMG_4357.JPG", 0, 0, 805, 1610, 2 * FW, 2 * FH)      # misma escala en las dos: el cuerpo mide lo mismo


def g_foto(im, x, t0, lado, pie=None):
    """Una foto de cuerpo entero que llena media pared; entra desde su lado y queda colgada atrás. El pie va corrido hacia afuera: hacia adentro lo tapan los hombros de ella."""
    def f(c, t):
        q = res(t - t0, 1.9, 0.78) if t0 is not None else 1.0
        with E.puesta(c, x + lado * 620 * (1 - q), 562, 1.0, lado * (0.7 + 5 * (1 - q))):
            E.foto_impresa(c, im, FW, FH, " ", 1.0, 11, 74, 42)
            if pie: E.texto(c, pie, lado * 112, (FH + 11 + 74) / 2 - 24, 46, "semibold", E.TEXTO, 1.0, "centro")
    return f


NUM = [(1, T("probar", "E4") - 0.10), (2, T("probar", "E4") + 0.10), (3, tMil - 0.10), (27, tMil + 0.10), (1000, tDie - 0.03)]; tCaen = tRb + 0.02; POS = [(-26, 16, -8), (22, -8, 6), (-10, 12, -3), (18, -10, 7), (0, 4, -2)]


def g_pila(c, t):                                                           # mil dietas, una encima de otra, tan grandes como la foto; en «rebote» se le vienen abajo
    v = max(t - tCaen, 0)
    for i, ((n, t0), (dx, dy, g)) in enumerate(zip(NUM, POS)):
        if t < t0: continue
        q = frena((t - t0) / 0.24, 3); m = (4 - i) * 0.05; u = max(v - m, 0)
        with E.puesta(c, 806 + dx + 90 * (i - 2) * u, 366 + dy - 760 * (1 - q) - 260 * u + 3300 * u * u, 1.0, g + 14 * (1 - q) * (1 if i % 2 else -1) + (i - 2) * 46 * u): O.hoja_numero(c, 446, 566, n, 1.0)


R.graf(c4, qa, g_foto(ANTES, 268, None, -1), atras=True, par=1.0, ref=tDie, mov=[]); R.graf(NUM[0][1], tCaen + 0.95, g_pila, atras=True, par=1.0, ref=tDie, mov=[(q[1], q[1] + 0.24) for q in NUM] + [(tCaen, tCaen + 0.95)], nm=11)
[R.ev(q[1] + 0.14, "papel", dur=0.3) for q in NUM[::2]]; R.ev(tCaen + 0.05, "aire")
tK = tCu - 0.10; tF1, tF2 = tEs - 0.16, tEs2 - 0.16


def g_meses(c, t):                                                          # 4 meses: grande en la pared y después arriba, entre las dos fotos
    e = res(t - tK, 2.0, 0.74); m = suave((t - tF1 + 0.10) / 0.42)
    with E.puesta(c, 540, 400 - 176 * m, (0.75 + 0.25 * e) * (1 - 0.64 * m)):
        a = lim(e * 3)
        if m > 0: E.tarjeta(c, -470, -160, 940, 236, 118, 0.98 * m, E.TARJETA, 0.34 * m, 40, 18)
        E.texto(c, "4 meses", 0, 30, 208, "bold", VERDE_PARED if m < 0.5 else E.SALVIA_OSC, a, "centro")


def g_flecha(c, t):                                                         # de esto a esto
    k = frena((t - tF2 + 0.02) / 0.46, 2)
    if k <= 0: return
    Y = 388; q = sk.Path(); q.moveTo(424, Y); q.quadTo(540, Y - 84, 648, Y - 8); h = lim((k - 0.84) / 0.16); r = sk.Path(); r.moveTo(648 - 44 * h, Y - 10 * h - 8 * (1 - h)); r.lineTo(651, Y - 6); r.lineTo(648 - 16 * h, Y - 8 - 42 * h)
    for col, an, a in ((VERDE_PARED, 22, 0.55), (E.BLANCO, 13, 1.0)): p = E.pintura(col, a, an); E.trazo_parcial(c, q, k, p); (c.drawPath(r, p) if h > 0 else None)


R.graf(tF1 - 0.02, tA2, g_foto(ANTES, 268, tF1, -1, "antes"), atras=True, par=1.0, ref=tEs2, mov=[(tF1, tF1 + 0.4)], z=1, nm=11); R.graf(tF2 - 0.02, tA2, g_foto(DESP, 812, tF2, 1, "después"), atras=True, par=1.0, ref=tEs2, mov=[(tF2, tF2 + 0.4)], z=1, nm=11)
R.graf(tK, tA2, g_meses, atras=True, par=1.0, ref=tEs2, mov=[(tK, tK + 0.2), (tF1 - 0.1, tF1 + 0.34)], z=2); R.graf(tF2, tA2, g_flecha, atras=True, par=1.0, ref=tEs2, mov=[], z=3)
R.graf(tA4, c5, g_foto(ANTES, 268, None, -1, "antes"), atras=True, par=0.3, ref=tA4, mov=[]); R.graf(tA4, c5, g_foto(DESP, 812, None, 1, "después"), atras=True, par=0.3, ref=tA4, mov=[])      # crecen menos que ella: los carteles no se salen
R.ev(tK + 0.04, "pop"); R.ev(tF1 + 0.10, "camara"); R.ev(tF2 + 0.10, "camara")

# ================================================================ E5 · ¿y qué hicimos diferente?
r02 = V.reloj("E5"); tCon = T("contigo", "E5"); habla("IMG_5002", c5, c6, r02, "E5", (c5, 1.24, 760), (tCon - 0.45, 1.56, 730, "lineal"), (tCon + 0.35, 2.05, 690), (c6, 2.10, 690, "lineal"))

# ================================================================ E6 · nada de PDF: te voy a conocer
r02b = V.reloj("E6"); tUn, tPdf, tEnti, tCono, tPreg, tQue = T("una", "E6"), T("pdf", "E6"), T("entiendes", "E6"), T("conocer", "E6"), T("preguntas", "E6"), T("quiero", "E6"); tAban, tCrear, tPlan, tCien, tAda, tMan = T("abandonar", "E6"), T("crear", "E6"), T("plan", "E6"), T("100", "E6"), T("adaptado", "E6"), T("mantener", "E6")
tB1, tB1b, tB2 = tQue - 0.04, T("gusta", "E6") - 0.22, V.pieza("E6", 2)["t0"] + 0.015; tP0, tP1 = tUn - 0.14, T("te", "E6", 2) - 0.04; tNb, tPt = tCrear + 0.02, T("y", "E6", -1) - 0.03
jP = habla("IMG_5002", c6, tB1, r02b, "E6a", (c6, 1.18, 770), (tP1 - 0.02, 1.26, 770, "lineal"), (tCono + 0.55, 1.62, 730), (tB1, 1.92, 700, "lineal")); R.recorte(jP, c6, tP1 + 0.5)
jC = suya("IMG_4061", tB1, tB1b, 14.35, 1.0, "carros", (tB1, 1.52, (1440, 1560), (540, 900)), (tB1b, 1.66, (1440, 1500), (540, 880)))
jA = suya("IMG_5126", tB1b, tB2, 4.35, 1.2, "arandanos", (tB1b, 1.05, (1080, 1800)), (tB2, 1.18, (1130, 1740)))
habla("IMG_5002", tB2, tNb, r02b, "E6d", (tB2, 2.10, 690), (tNb, 1.42, 740, "lineal"))
rL2 = C.reloj_fijo(tNb, 0.10, 0.94); jL2 = suya("IMG_8524", tNb, tPt, rL2, 1, "libreta2", (tNb, 2.02, (560, 1010), (540, 860)), (tPt, 1.72, (610, 1080), (540, 860)))
suya("IMG_4173", tPt, c7, 0.30, 1.25, "plato", (tPt, 1.0, (1080, 1920)), (c7, 1.12, (1080, 2040)))


def g_pdf(c, t):                                                            # el PDF de siempre, gigante detrás de ella: renglones que no se entienden
    e = res(t - tP0, 1.8, 0.80); k = acel((t - tP1) / 0.42, 2); d = suave((t - tEnti + 0.05) / 0.30); w, h = 780, 920; r = np.random.RandomState(4)
    with E.puesta(c, 540 + 90 * k, 512 - 900 * (1 - e) - 1180 * k, 1.0, 1.2 - 5 * (1 - e) + 7 * k):      # se va por arriba: por abajo pasaría por detrás de la manga
        O.hoja(c, w, h, 1.0, 0.42); x0, y = -w / 2 + 52, -h / 2 + 50; c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x0, y, 152, 78), 16, 16), E.pintura(VERDE_PARED)); E.texto(c, "PDF", x0 + 76, y + 57, 50, "bold", E.BLANCO, 1, "centro", 0.0); E.texto(c, "tu dieta", x0 + 180, y + 58, 60, "semibold", E.TEXTO); y += 124
        for i in range(21):                                                 # la tabla: kcal, gramos, códigos; en «entiendes» se vuelve un borrón
            for j in range(6):
                X = x0 + (w - 104) * (0, 0.27, 0.43, 0.58, 0.73, 0.88)[j]; L = (w - 104) * ((0.22 if j == 0 else 0.10) * r.uniform(0.6, 1)); c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(X, y + 34 * i, L, 12), 6, 6), E.pintura(E.mezcla((176, 184, 168), (216, 220, 210), d)))
            c.drawLine(x0, y + 34 * i + 23, x0 + w - 104, y + 34 * i + 23, E.pintura((222, 226, 216), 1, 2))
        if d > 0:
            for X, Y, s, g in ((-236, -210, 230, -10), (232, -236, 270, 9), (-6, -196, 190, 3)): E.texto(c, "?", X, Y + s * 0.36 + 40 * (1 - d), s, "bold", E.SALVIA_OSC, d, "centro")


R.graf(tP0, tP1 + 0.42, g_pdf, atras=True, par=0.5, ref=tP0 + 0.4, mov=[(tP0, tP0 + 0.4), (tP1, tP1 + 0.42)], nm=11); R.ev(tP0 + 0.10, "papel", dur=0.5); R.ev(tEnti, "pop"); R.ev(tP1 + 0.10, "aire")
SI = [("comida", (92, 352), 246, tPlan - 0.10), ("fuerza", (52, 480), 214, tCien + 0.12), ("cabeza", (10, 604), 226, tAda - 0.02)]


def g_si(x, t): LIB.dibujar(x, rL2, [(s, p, a, lim((t - t0) / 0.34)) for s, p, a, t0 in SI], [])      # el plan, escrito en la misma hoja: comida, fuerza y cabeza


R.graf(tNb - 0.1, tPt, g_si, ctx=True); [R.ev(q[3] + 0.02, "rotulador", dur=0.34) for q in SI]

# ================================================================ E7 · fuerza
r03 = V.reloj("E7"); tC1, tDep, tTuc, tY7, tPq = T("en", "E7") - 0.04, T("dependiendo", "E7"), T("tus", "E7") - 0.04, T("y", "E7"), T("para", "E7") - 0.04
suya("IMG_1718", c7, tC1, 0.55, 1.05, "curl", (c7, 1.50, (1180, 2300), (540, 765)), (tC1, 1.66, (1230, 2330), (540, 690)))
habla("IMG_5003", tC1, tTuc, r03, "E7b", (tC1, 1.95, 700), (tTuc, 1.42, 740, "lineal"), mezcla=0.96, s=16)
j58 = suya("IMG_5758", tTuc, tPq, 2.35, 1.35, "polea", (tTuc, 1.58, (760, 2230), (540, 680)), (tPq, 1.80, (760, 2130), (540, 670)), lut=curva(10, 255, 0.92)); habla("IMG_5003", tPq, c8, r03, "E7d", (tPq, 1.50, 730), (c8, 1.88, 700, "lineal"))

# ================================================================ E8 · tu cabeza
r04 = V.reloj("E8"); tTu8, tCab = T("tu", "E8"), T("cabeza", "E8")
habla("IMG_5004", c8, c9, r04, "E8", (c8, 2.24, 700), (c8 + 0.95, 1.40, 760), (tTu8 - 0.62, 1.46, 760, "lineal"), (tCab + 0.30, 2.42, 690), (c9, 2.46, 690, "lineal"), mezcla=1.0, s=14)

# ================================================================ E9 · cuando no hay ganas
r06 = V.reloj("E9"); tO, tCre, tMi, tComu, tTro, tSien = T("o", "E9") - 0.03, T("créeme", "E9"), T("mí", "E9"), T("comunidad", "E9"), T("tropiezo", "E9"), T("quieres", "E9") - 0.16; qc = corte("E9", 1)
suya("IMG_5775", c9, tO, 3.2, 1.0, "piso", (c9, 2.10, (655, 2960), (540, 985)), (tO, 2.32, (660, 2960), (540, 985)))      # cerca de ella: afuera quedan las pelotas del salón
habla("IMG_5006", tO, qc, r06, "E9b", (tO, 1.50, 730), (qc, 2.20, 690, "lineal"), s=16)
jR = habla("IMG_5006", qc, tSien, r06, "E9c", (qc, 2.05, 700), (qc + 0.16, 2.03, 700, "lineal"), (tComu + 0.28, 1.40, 800), (T("tú", "E9") + 0.25, 1.57, 800, "lineal"), (T("apoyarte", "E9") + 0.40, 1.38, 800), (tSien, 1.52, 800, "lineal"), s=16); R.recorte(jR, qc, tSien)
PS = C.Pista.de_claves([(2.8, 690, 1100), (2.95, 740, 1085), (3.2, 815, 1040), (3.4, 836, 1010), (3.5, 845, 960)]).suave(8); rS = C.reloj_fijo(tSien, 3.43 - 0.5 * (c10 - tSien), 0.5)      # hasta 3,43 s: después el teléfono sube de golpe y le corta la cabeza
suya("IMG_3144", tSien, c10, rS, 1, "selfie", (tSien, 1.52, lambda t: PS(rS(t)), (540, 575)), (c10, 1.36, lambda t: PS(rS(t)), (540, 575)), lut=curva(20, 252, 1.05))
NP = 9; ANG = [math.radians(165 + 210 * i / (NP - 1)) for i in range(NP)]; RX, RY, YC = 408, 432, 808; ORD = [4, 3, 5, 2, 6, 1, 7, 0, 8]; tJ = T("y", "E9") - 0.02; tCae = tTro + 0.02; IC = 5; tPro = T("proceso", "E9") - 0.12; PRO = (0.46, 0.78, 0.60, 0.94, 0.70, 0.88, 0.52, 0.82, 0.64)


def g_red(c, t):                                                            # la comunidad la rodea; cuando una tropieza, las de al lado la levantan
    ap = [res(t - tJ - 0.055 * ORD.index(i), 2.2, 0.72) for i in range(NP)]; u = t - tCae; cae = 0.0 if u < 0 else suave(u / 0.24) * (1 - suave((u - 0.34) / 0.52)); P = []
    for i, a in enumerate(ANG):
        d = {IC: 1.0, IC - 1: 0.34, IC + 1: 0.42, IC + 2: 0.12}.get(i, 0.0) * cae; P.append((540 + RX * math.cos(a) + (10 if i == IC else 0) * cae, YC + RY * math.sin(a) + 150 * d))
    for (p, a), (q, b) in zip(zip(P, ap), list(zip(P, ap))[1:]):            # tomadas de la mano, en ronda alrededor de ella
        k = lim(min(a, b))
        if k > 0.05: L = sk.Path(); L.moveTo(*p); L.lineTo(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k); c.drawPath(L, E.pintura((20, 30, 16), 0.30, 17)); c.drawPath(L, E.pintura(E.TARJETA, 0.96, 11))
    for i, (X, Y) in enumerate(P):
        if ap[i] < 0.02: continue
        with E.puesta(c, X, Y, ap[i], 16 * cae * (i == IC)):
            c.drawCircle(0, 8, 70, E.pintura((10, 14, 8), 0.26)); c.drawCircle(0, 0, 70, E.pintura(E.TARJETA)); z = sk.Path(); z.addCircle(0, 0, 63); c.save(); c.clipPath(z, doAntiAlias=True); O.persona(c, 0, 0, 65, i); c.restore(); v = frena((t - tPro - 0.06 * i) / 0.75, 2)
            if v > 0: c.drawArc(sk.Rect.MakeLTRB(-67, -67, 67, 67), -90, 360 * PRO[i] * v, False, E.pintura(E.SALVIA, 1, 9))      # «el mismo proceso»: el avance de cada una


R.graf(tJ, tSien, g_red, atras=True, par=1.0, ref=tComu + 0.4, mov=[(tCae, tCae + 0.3)], nm=9); R.ev(tJ + 0.10, "pop"); R.ev(tCae + 0.12, "aire")

# ================================================================ E10 · cierre
r08 = V.reloj("E10"); qz = corte("E10", 1); tHac, tO10, tMet, tPon, tConti = T("haciéndolo", "E10") - 0.03, T("o", "E10") - 0.03, T("método", "E10"), T("pongo", "E10"), T("contigo", "E10"); F_SEG = fr(tConti + 0.10) - CARD.TAP
habla("IMG_5008", c10, tHac, r08, "E10a", (c10, 2.42, 690), (tHac, 1.70, 720, "lineal"), mezcla=1.0, s=16)
jV = suya("IMG_2461", tHac, tO10, 4.62, 0.92, "bascula2", (tHac, 2.62, (490, 1100), (540, 760)), (tO10, 2.40, (490, 1110), (540, 760)), lut=CASA)
suya("IMG_3960", tO10, qz, 32.05, 1.15, "sonrie", (tO10, 1.72, (690, 1480), (540, 660)), (qz, 2.10, (670, 1470), (540, 640)), lut=curva(14, 250, 0.96))
R.graf(tHac - 0.02, tO10 + 0.14, lambda x, t: E.blanco_y_negro(x.img, 1.0) if t < tO10 - 0.001 else None, ctx=True, z=-5)      # «como hasta ahora», en blanco y negro
habla("IMG_5008", qz, fin, r08, "E10d", (qz, 1.36, 800), (tPon + 0.2, 1.66, 760, "lineal"), (fin, 1.52, 740)); tCo, tCoX = tMet - 0.18, F_SEG / FPS + 0.55


def g_coment(c, t):                                                         # el comentario que tiene que dejar
    e = res(t - tCo, 2.1, 0.74); k = sal(t, tCoX, 0.24); n = int(np.clip((t - tMet + 0.04) / 0.055, 0, 6))
    with E.puesta(c, 540, 330 - 420 * k, (0.7 + 0.3 * e) * 1.32): O.comentario(c, 660, 164, "método"[:n], frena((t - tPon + 0.05) / 0.3), lim(e * 3))


R.graf(tCo, tCoX + 0.24, g_coment, mov=[(tCoX, tCoX + 0.24)]); R.ev(tCo + 0.05, "pop"); R.ev(tPon, "interruptor"); _av = cv2.imread(f"{S}/v1/avatar.png")
R.graf(F_SEG / FPS, fin + 1, lambda x, t: CARD.dibujar(x.img, x.f - F_SEG, _av, cy=1490), ctx=True, z=99); R.G[-1]["tarjeta"] = True; R.ev(F_SEG / FPS, "seguir"); R.ev((F_SEG + CARD.TAP) / FPS, "toque")

# ================================================================ película: polvo, rayas, grano y color de film en cada toma suya; en cada corte entra una luz distinta
R.textura(tPero, tPor, grano=2.5)      # el clip de la báscula ya trae su propio ruido
for a, b, n in ((tEsa, tPe2, 60), (tPe2, tP3, 100), (tEsp, c4, 160), (tA2, tA3, 30), (tA3, tA4, 55), (tB1, tB1b, 90), (tB1b, tB2, 120), (tNb, tPt, 10), (tPt, c7, 75), (c7, tC1, 115), (tTuc, tPq, 145), (c9, tO, 170), (tSien, c10, 20), (tO10, qz, 135)): R.textura(a, b, desde=n)
R.textura(tHac, tO10, polvo=1.3, raya=0.9, grano=7.0, desde=45, color=0.45)      # «como hasta ahora»: blanco y negro, película más gastada
DER, IZQ, TODO = (0.45, 0, 1, 1), (0, 0, 0.55, 1), (0, 0, 1, 1); B35, LK = "burn35mm.mp4", "leakspack.mp4"


def luz(t, archivo, pico, antes, desp, zona=TODO, k=0.92, **kw):
    """La luz llega a lo más fuerte en el corte: `pico` = ese momento dentro del overlay. antes chico = nace en el corte (no pisa lo que hay antes)."""
    R.luz(t - antes, t + desp, archivo, pico - antes, k, zona, **kw)


luz(tPero, B35, 0.72, 0.30, 0.34, DER, espejo=True); luz(tPor, LK, 71.05, 0.16, 0.34, DER, k=0.80); luz(tEsa, B35, 3.66, 0.28, 0.56, IZQ, cabeza=True); luz(tPe2, LK, 38.22, 0.20, 0.50, k=0.80)
luz(tEsp, B35, 2.62, 0.10, 0.24, DER, espejo=True); luz(tA2, LK, 75.20, 0.02, 0.50, IZQ, k=0.80, entra=0.02); luz(tA4, B35, 1.45, 0.22, 0.03, DER, espejo=True)      # estas dos, solo del lado de la comida: nunca sobre las fotos de Mari
luz(tB1, B35, 5.92, 0.34, 0.34, DER, cabeza=True); luz(tB1b, LK, 69.62, 0.12, 0.14, k=0.62, sale=0.14); luz(tPq, LK, 73.80, 0.16, 0.13, k=0.62, sale=0.13, espejo=True); luz(tB2, LK, 64.28, 0.12, 0.44, IZQ, k=0.66, espejo=True); luz(tNb, B35, 3.02, 0.36, 0.32, DER); luz(tPt, B35, 5.10, 0.12, 0.26, DER, espejo=True)
luz(c7, LK, 32.38, 0.24, 0.20, DER, k=0.80, espejo=True, cabeza=True); luz(tTuc, B35, 5.45, 0.16, 0.30, TODO, giro=-1); luz(tO, LK, 14.70, 0.12, 0.20, DER, k=0.62, cabeza=True); luz(tSien, B35, 1.74, 0.12, 0.30, TODO, giro=1)
luz(tHac, LK, 36.72, 0.16, 0.80, IZQ, sat=0.0, espejo=True); luz(tO10, LK, 71.05, 0.14, 0.28, DER, k=0.85, espejo=True, cabeza=True); luz(qz, B35, 0.78, 0.12, 0.30, TODO, giro=1, k=0.68)      # en tO10 la luz trae el color de vuelta

# ================================================================ film: uno por cambio de tema, siempre distinto
for t, n, g, esp in ((c4, 2, 1, False), (c5, 1, -1, False), (c9, 4, 1, True), (c10, 3, 1, False)): R.film(t, n, g, esp); R.ev(t - 0.10, "aire")

# ================================================================ subtítulos
CL = {"claro": True}
R.frases(["lamento ser yo", "la que lo diga", "pero siempre que", ("~pierdes peso", CL), ("lo terminas | ~recuperando", CL), "porque", "~lo haces mal", "y lo sabes",
          "y es que tú sabes", ("que esa dieta", CL), ("no la vas a | *aguantar", CL), "pero la empezaste", "de todas formas", "pero {eso} acaba | *hoy",
          "yo soy | ~Amy", "especialista en", "pérdida de {grasa} en mujeres", "y ella es | *Mari", "venía de probar", "mil dietas", "y siempre sufrir", "efecto | *rebote", "igual que tú",
          "[en cuatro meses]", "conseguimos pasar", "de esto", "a esto", ("sin pasar hambre", CL), ("comiendo | ~lo que le gusta", CL), "y entrenando", "*dos días en casa",
          "¿y qué hicimos | ~diferente?", "pues lo mismo", "que voy a hacer | ~contigo", "no te voy a dar", "una dieta en un PDF", "que ni siquiera", "entiendes", "*te voy a conocer", "te voy a hacer preguntas", ("quiero saber", CL), ("qué es lo que", CL), ("~te gusta comer", CL), "qué te hizo | *abandonar", "la última vez",
          "y entonces", ("vamos a crear un plan", CL), ("100 % | ~adaptado a ti", CL), ("y que puedas | ~mantener", CL), "entrenamiento de | *fuerza", "en casa", "o en gimnasio", "dependiendo de", "tus circunstancias", "y tu tiempo", "para que esté | ~adaptado a ti",
          "y por último", "pero no menos importante", "*tu cabeza", "¿qué pasa cuando", "no tienes ganas", "o todo se complica?", "si antes abandonabas", "créeme que esta vez", "va a ser | *diferente", "me tienes a mí", "y a una | ~comunidad", "de chicas", "que está pasando", "por el mismo proceso", "que tú",
          "para ayudarte | *y apoyarte", "cada vez que haya", "un tropiezo", "o sientas que", "no quieres seguir", "así que mi reina", "puedes seguir haciéndolo", "como hasta ahora", "o puedes empezar a", "*hacerlo bien", "comenta | *método", "y me pongo en contacto", "contigo"])
R.aclarar_ev(0.34)

# ================================================================ salida
if __name__ == "__main__": R.main(ARG, os.path.abspath(__file__), [S, KIT, VER], f"{OUT}/AMY_T2_video9_{VER}_master.mp4", WB, f"{S}/v9/voz/voz.wav", f"{S}/sfx/wav", KIT, {"clave": -17, "pop": -22, "barrido": -18, "seguir": -15, "toque": -14, "aire": -25})
