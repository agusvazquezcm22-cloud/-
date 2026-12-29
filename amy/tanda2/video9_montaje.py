#!/usr/bin/env python3
"""Amy · Tanda 2 · video 9 v02: «Siempre que pierdes peso lo terminas recuperando» (Mari, 4 meses y el plan en tres pasos).

Uso: python3 -I video9_montaje.py <carpeta_trabajo> <kit> <version> [--prox] [--hoja a,b,paso | --t a,b,c] [--tramo a b salida] [--par n] [--control]
  <carpeta_trabajo>/v9/raw   crudos de la carpeta «9.» del Drive + clips suyos de stock (IMG_4173, 7082, 5126, 1718, 5775) y las dos fotos de Mari
  <carpeta_trabajo>/v9/prox  copias livianas 1080x1920 (solo con --prox) · v9/voz/voz.wav (medir/voz_crudos.py)
  video9_datos/ (junto a este script): piezas de voz, palabras con tiempos, caras y la mano que sostiene la pelota
Salida: <carpeta_trabajo>/out/AMY_T2_video9_<version>_master.mp4

Idea: un solo hilo. «Tu peso» es una pelota de gimnasio: ella la suelta, cae cuando «pierdes peso» y rebota más alto cuando lo
recuperas; vuelve con el efecto rebote de Mari, la comunidad la ataja como una red y al final se queda quieta.
Ningún gráfico toca a Amy (salvo la pelota sobre su mano): no hay recortes de persona en este video.
v02: paredes limpias (la sombra suelta del tubo, un cable enrollado y los restos de cartel del cierre) y pies de foto más grandes."""
import sys, os, json, math, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_camara as C, amy_dinamico as D, amy_escena as E, amy_objetos as O, amy_seguir as CARD, amy_reel as M
from amy_reel import fr, FPS, W, H

ARG = sys.argv[4:]; AQUI = os.path.dirname(os.path.abspath(__file__)); DAT = f"{AQUI}/video9_datos"; WB = f"{S}/v9/w"; OUT = f"{S}/out"; os.makedirs(OUT, exist_ok=True)
C.ESPEJO |= {f"IMG_{n}" for n in (4990, 4993, 4998, 5001, 5002, 5003, 5004, 5006, 5008)}      # grabados espejados: se dan vuelta (los carteles se leen)
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf", "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
V = M.Voz(f"{DAT}/palabras.json"); CA = M.Caras(f"{DAT}/caras.json"); T = V.t; FIN = V.fin
R = M.Reel(V, CA, f"{S}/v9/prox" if "--prox" in ARG else f"{S}/v9/raw", FU)
[R.pared(f"IMG_{n}", f"{DAT}/pared_{n}.npz") for n in (5001, 5002, 5006, 5008)]      # sombra del tubo, cable enrollado y restos de cartel (medir/pared.py, órdenes en video9_datos/paredes.sh)
CO = {f"E{i}": V.corte(f"E{i}") for i in range(2, 11)}; CO["E1"] = 0.0; CO["FIN"] = V.dur
res, lim, suave, frena, acel, sk = E.resorte, E.lim, E.suave, E.frena, E.acelera, E.skia
sal = lambda t, t1, d=0.20: acel((t - t1) / d)                                # avance de la salida de una pieza
PNG = lambda n: cv2.imread(f"{S}/v9/raw/{n}")
corte = lambda e, n: V.pieza(e, n)["t0"] + M.XF / 2                           # empalme dentro de una escena

# ================================================================ E1 · la pelota («tu peso»)
c2 = CO["E2"]; r90 = V.reloj("E1", 0, 1, 0.05); r90b = C.reloj_fijo(V.pieza("E1", 1)["t0"], V.pieza("E1", 1)["src0"]); q1 = corte("E1", 1)
o90 = R.ojos("IMG_4990", r90, 0, q1, 0.85); o90b = R.ojos("IMG_4990", r90b, q1, c2, 0.8)
tPeso, tMal, tRec = T("peso", "E1") + 0.06, T("mal", "E1") - 0.02, T("recuperando", "E1")
R.toma("IMG_4990", 0, q1, [(0.0, 2.06, o90, (268, 690), "suave"), (tPeso - 0.10, 1.94, o90, (268, 700), "lineal"), (tPeso + 0.24, 1.72, o90, (285, 720), "golpe"), (tMal - 0.06, 1.80, o90, (290, 720), "lineal"), (tMal + 0.22, 2.02, o90, (300, 700), "golpe"), (q1, 2.06, o90, (300, 700), "lineal")], r90, "E1a", mano=1.2)
R.toma("IMG_4990", q1, c2, [(q1, 2.20, o90b, (540, 650), "suave"), (c2, 2.36, o90b, (540, 650), "lineal")], r90b, "E1b")
_m = json.load(open(f"{DAT}/mano.json")); MANO = C.Pista(_m["t0"], _m["fps"], np.float64(_m["xy"])[:, :2]).suave(1.5); DP = 216; tSu = 0.93


def mano(t):                                                                # centro de la pelota apoyada en la palma (salida)
    v, g, ts = R.vista(0, t); p = C.a_salida(MANO(ts), v, g); return p[0] + 44, p[1] - 0.44 * DP


REB = O.Rebote(tSu, mano, [tPeso, tMal], [1238 - DP / 2, 1238 - DP / 2], [0, 762, 770, 3300], 1560, DP)      # cae sobre «peso» y vuelve a caer sobre «mal»


def g_pelota(c, t):
    x, y, ap = REB(t); g = 7 * math.sin(1.9 * t + 0.4) if t < tSu else 7 * math.sin(1.9 * tSu + 0.4) + 16 * (t - tSu) * (1 if t < tPeso else 0.2); O.bola(c, x, y, DP, "tu peso", g, ap)


R.graf(0, q1, g_pelota, mov=[(tSu, q1)], nm=21); R.SUB.golpes += [(tPeso, 15), (tMal, 13)]; R.ev(tPeso, "pelota"); R.ev(tMal, "pelota")

# ================================================================ E2 · la dieta que no vas a aguantar
c3 = CO["E3"]; r93 = V.reloj("E2"); o93 = R.ojos("IMG_4993", r93, c2, c3, 0.9); tDi, tAg, tEm, tNo, tAca = T("dieta", "E2"), T("aguantar", "E2"), T("empezaste", "E2"), T("pero", "E2", 2), T("acaba", "E2")
R.toma("IMG_4993", c2, c3, [(c2, 1.62, o93, (770, 700), "suave"), (tDi - 0.30, 1.70, o93, (770, 700), "lineal"), (tDi + 0.10, 1.86, o93, (775, 690), "golpe"), (tEm - 0.10, 1.90, o93, (770, 690), "lineal"), (tEm + 0.35, 1.62, o93, (760, 690), "suave"), (tNo - 0.05, 1.66, o93, (760, 690), "lineal"), (tAca + 0.10, 1.86, o93, (740, 690), "golpe"), (c3, 1.94, o93, (720, 690), "lineal")], r93, "E2")

FIL = [("pan", tDi + 0.02), ("pasta", tDi + 0.24), ("postre", tDi + 0.46), ("cenar", tDi + 0.70)]; tHo, tRa = T("esa", "E2") - 0.10, tAca - 0.02; dRa = 0.20


def g_dieta(c, t):                                                          # la dieta de siempre: se rompe cuando dice «eso acaba hoy»
    e = res(t - tHo, 2.2, 0.68); k = suave((t - tRa) / dRa)
    with E.puesta(c, 216 - 420 * (1 - e), 610, 1, -4 - 14 * (1 - e)): O.partir_hoja(c, lambda q: O.hoja_dieta(q, 350, 486, FIL, t), 350, 486, k, max(t - tRa - dRa, 0), hacia=(-780, -640))


R.graf(tHo, c3, g_dieta, par=0.10, ref=tHo + 0.3, mov=[(tHo, tHo + 0.3), (tRa, c3)]); R.ev(tHo + 0.06, "papel", dur=0.5); R.ev(tRa, "rasga")

# ================================================================ E3 · yo soy Amy
c4 = CO["E4"]; r98 = V.reloj("E3"); o98 = R.ojos("IMG_4998", r98, c3, c4, 0.85); tAmy, tEsp, tPer = T("Amy", "E3"), T("especialista", "E3"), T("pérdida", "E3")
j3 = R.toma("IMG_4998", c3, c4, [(c3, 1.16, o98, (540, 740), "suave"), (tAmy - 0.12, 1.24, o98, (540, 740), "lineal"), (tAmy + 0.16, 2.20, o98, (540, 690), "golpe"), (tEsp - 0.10, 2.28, o98, (540, 690), "lineal"), (tEsp + 0.34, 1.40, o98, (540, 760), "golpe"), (tPer - 0.05, 1.46, o98, (540, 760), "lineal"), (tPer + 0.28, 1.84, o98, (540, 700), "golpe"), (c4, 1.92, o98, (540, 700), "lineal")], r98, "E3", margen=(0, 6))

# ================================================================ E4 · Mari
c5 = CO["E5"]; r01 = V.reloj("E4", 0, 1); r01b = V.reloj("E4", 1, 4); qa = corte("E4", 1); o01 = R.ojos("IMG_5001", r01, c4, qa, 0.8); o01b = R.ojos("IMG_5001", r01b, qa, c5, 0.7)
tMa, tMil, tRb, tIg = T("Mari", "E4"), T("mil", "E4"), T("rebote", "E4"), T("igual", "E4"); tCu, tMe, tEs, tEs2, tSin, tCom, tEnt, tDos, tCasa = T("cuatro", "E4"), T("meses", "E4"), T("esto", "E4"), T("esto", "E4", 2), T("sin", "E4"), T("comiendo", "E4"), T("entrenando", "E4"), T("dos", "E4"), T("casa", "E4")
tCn = T("conseguimos", "E4"); tA2, tA3 = tCom - 0.04, tEnt - 0.12
j4 = R.toma("IMG_5001", c4, qa, [(c4, 1.44, o01, (610, 700), "suave"), (tMa - 0.12, 1.20, o01, (640, 740), "golpe"), (T("venía", "E4"), 1.22, o01, (640, 740), "lineal"), (T("venía", "E4") + 0.40, 1.02, o01, (540, 745), "suave"), (tRb - 0.10, 1.05, o01, (540, 745), "lineal"), (tIg - 0.02, 1.08, o01, (540, 745), "lineal"), (tIg + 0.26, 1.48, o01, (540, 690), "golpe"), (qa, 1.52, o01, (540, 690), "lineal")], r01, "E4a", margen=(6, 0))
R.toma("IMG_5001", qa, tA2, [(qa, 1.20, o01b, (540, 770), "suave"), (tCn - 0.02, 1.24, o01b, (540, 770), "lineal"), (tCn + 0.40, 1.0, o01b, (540, 745), "suave"), (tEs2 - 0.05, 1.02, o01b, (540, 745), "lineal"), (tEs2 + 0.25, 1.06, o01b, (540, 760), "golpe"), (tA2, 1.09, o01b, (540, 760), "lineal")], r01b, "E4b")
R.toma("IMG_7082", tA2, tA3, [(tA2, 1.14, (980, 1950), (540, 960), "suave"), (tA3, 1.0, (1080, 1920), (540, 960), "lineal")], C.reloj_fijo(tA2, 0.60, 1.30), "frutillas", mano=0)
R.toma("IMG_5001", tA3, c5, [(tA3, 1.36, o01b, (540, 700), "suave"), (tDos - 0.08, 1.40, o01b, (540, 700), "lineal"), (tDos + 0.20, 1.14, o01b, (540, 740), "golpe"), (c5, 1.20, o01b, (540, 740), "lineal")], r01b, "E4c")
R.transicion(fr(c4) - 4, 8, j3, j4, lambda a, b, p: C.barrido(a, b, p, 1, 8)); R.ev(c4, "barrido")      # la cámara gira hacia donde ella señala


def recorte(n, x0, y0, w, h, W2, H2): im = PNG(n)[y0:y0 + h, x0:x0 + w]; return E.imagen(cv2.resize(im, (W2, H2), interpolation=cv2.INTER_AREA if w > W2 else cv2.INTER_CUBIC))


ANTES, DESP = recorte("foto_79426bca.jpg", 62, 0, 682, 910, 580, 774), recorte("IMG_4357.JPG", 0, 0, 805, 1074, 580, 774)      # misma escala en las dos: el cuerpo mide lo mismo
tFo, tFoX, tHit = tMa - 0.10, tIg - 0.10, tRb + 0.05; NUM = [(1, T("probar", "E4") - 0.06), (2, T("probar", "E4") + 0.12), (3, tMil - 0.06), (27, tMil + 0.12), (1000, T("dietas", "E4") - 0.02)]
XP, YP = 906, 772; POS = [(-16, 10, -9), (14, -4, 7), (-6, 6, -4), (12, -8, 10), (0, 0, -2)]


def g_mari(c, t):                                                           # la foto de Mari aparece donde señala
    e = res(t - tFo, 2.8, 0.58); k = sal(t, tFoX, 0.2)
    with E.puesta(c, 296 - 520 * k, 322, 0.5 + 0.5 * e, -4 - 8 * (1 - e) - 10 * k): E.foto_impresa(c, ANTES, 262, 262, None, lim(e * 3), 16)


def g_pila(c, t):                                                           # mil dietas, una encima de otra; la pelota las hace volar
    u = max(t - tHit, 0)
    for i, ((n, t0), (dx, dy, g)) in enumerate(zip(NUM, POS)):
        if t < t0: continue
        q = frena((t - t0) / 0.16, 3); hun = 10 * math.sin(math.pi * lim((t - tHit) / 0.10)) if u < 0.1 else 0; v = max(u - 0.03, 0); m = 1.0 + 0.5 * i
        with E.puesta(c, XP + dx + m * 300 * v, YP + dy - 420 * (1 - q) + hun - 420 * v + 4300 * v * v, 1.14 - 0.14 * q, g + 26 * (1 - q) * (1 if i % 2 else -1) + m * 90 * v): O.hoja_numero(c, 236, 300, n, lim(q * 2.5))


REB4 = O.Rebote(tRb - 0.34, (XP + 10, -110), [tHit, tHit + 1.06], YP - 150 - 80, [0, XP + 6, 1420, 1420], 2500, 172)


def g_rebote(c, t): x, y, ap = REB4(t); O.bola(c, x, y, 172, "tu peso", 14 * (t - tHit) - 4, ap)


R.graf(tFo, tFoX + 0.2, g_mari); R.graf(NUM[0][1], tHit + 0.72, g_pila, mov=[(q[1], q[1] + 0.14) for q in NUM] + [(tHit, tHit + 0.75)]); R.graf(tRb - 0.34, tHit + 0.72, g_rebote, mov=[(tRb - 0.34, tHit + 0.75)], z=1, nm=21)
R.ev(tFo + 0.03, "camara"); [R.ev(q[1] + 0.12, "papel", dur=0.3) for q in NUM[::2]]; R.ev(tHit, "pelota")
tK, tKx = tCu - 0.06, tA2 - 0.03; tF1, tF2 = tEs - 0.14, tEs2 - 0.10


def g_cambio(c, t):                                                         # 4 meses, de esto a esto: las dos fotos y la flecha que hace su brazo
    e = res(t - tK, 2.4, 0.62); m = res(t - tCn + 0.02, 2.1, 0.78); s = (1.0 - 0.40 * m); y = 372 + 62 * m
    with E.puesta(c, 540, y, (0.5 + 0.5 * e) * s): a = lim(e * 3); E.texto(c, "4", 0, 60, 300, "bold", E.SALVIA_OSC, a, "centro"); E.texto(c, "meses", 0, 136, 74, "semibold", E.SALVIA_OSC, a, "centro")
    for im, t0, x, g, pie in ((ANTES, tF1, 206, -3, "antes"), (DESP, tF2, 874, 3, "después")):
        if t < t0: continue
        q = res(t - t0, 2.6, 0.60)
        with E.puesta(c, x + (-260 if x < 540 else 260) * (1 - min(q, 1)), 408, 0.6 + 0.4 * q, g + (-10 if x < 540 else 10) * (1 - q)): E.foto_impresa(c, im, 284, 379, pie, lim(q * 3), 16, 64, 38)
    k = frena((t - tF2 + 0.10) / 0.42, 2)
    if k > 0: q = sk.Path(); q.moveTo(398, 276); q.quadTo(540, 176, 676, 268); p = E.pintura(E.SALVIA_OSC, 1, 9); E.trazo_parcial(c, q, k, p); h = lim((k - 0.86) / 0.14); r = sk.Path(); r.moveTo(676 - 40 * h, 268 - 6 * h); r.lineTo(678, 270); r.lineTo(676 - 12 * h, 268 - 38 * h); (c.drawPath(r, p) if h > 0 else None)


R.graf(tK, tA2, g_cambio, mov=[(tF1, tF1 + 0.25), (tF2, tF2 + 0.25)]); R.ev(tK + 0.02, "pop"); R.ev(tF1 + 0.03, "camara"); R.ev(tF2 + 0.03, "camara")

# ================================================================ E5 · ¿y qué hicimos diferente?
c6 = CO["E6"]; r02 = V.reloj("E5"); o02 = R.ojos("IMG_5002", r02, c5, c6, 0.8); tDif, tPues, tHac, tCon = T("diferente", "E5"), T("pues", "E5"), T("hacer", "E5"), T("contigo", "E5")
R.toma("IMG_5002", c5, c6, [(c5, 1.06, (1000, 1700), (540, 850), "suave"), (tDif + 0.10, 1.16, (980, 1680), (540, 850), "lineal"), (tPues + 0.02, 1.18, (980, 1680), (540, 850), "lineal"), (tPues + 0.40, 1.58, o02, (520, 700), "golpe"), (tCon - 0.08, 1.64, o02, (520, 700), "lineal"), (tCon + 0.22, 1.98, o02, (530, 680), "golpe"), (c6, 2.02, o02, (530, 680), "lineal")], r02, "E5")

# ================================================================ E6 · nada de PDF: te voy a conocer
c7 = CO["E7"]; r02b = V.reloj("E6"); o02b = R.ojos("IMG_5002", r02b, c6, c7, 0.7); tUn, tPdf, tEnti = T("dieta", "E6"), T("pdf", "E6"), T("entiendes", "E6")
tCono, tPreg, tQue, tCome, tAban, tEnton, tCrear, tPlan, tCien, tAda, tMan = T("conocer", "E6"), T("preguntas", "E6"), T("quiero", "E6"), T("comer", "E6"), T("abandonar", "E6"), T("entonces", "E6"), T("crear", "E6"), T("plan", "E6"), T("100", "E6"), T("adaptado", "E6"), T("mantener", "E6")
tB1, tB2 = T("qué", "E6", 1) + 0.30, V.pieza("E6", 2)["t0"] + 0.015
R.toma("IMG_5002", c6, tB1, [(c6, 1.40, o02b, (400, 720), "suave"), (tPdf - 0.05, 1.46, o02b, (400, 720), "lineal"), (tPdf + 0.25, 1.62, o02b, (370, 700), "golpe"), (tEnti + 0.3, 1.66, o02b, (370, 700), "lineal"), (T("te", "E6", 2) + 0.05, 1.30, o02b, (540, 760), "suave"), (tPreg - 0.15, 1.34, o02b, (540, 760), "lineal"), (tPreg + 0.20, 1.54, o02b, (640, 740), "golpe"), (tB1, 1.60, o02b, (660, 740), "lineal")], r02b, "E6a")
R.toma("IMG_5126", tB1, tB2, [(tB1, 1.05, (1080, 1800), (540, 960), "suave"), (tB2, 1.22, (1150, 1700), (540, 960), "lineal")], C.reloj_fijo(tB1, 4.35, 1.25), "cuchara", mano=0)
tM1, tM2 = T("y", "E6", 2) - 0.02, c7
R.toma("IMG_5002", tB2, tM1, [(tB2, 1.54, o02b, (650, 740), "suave"), (tAban - 0.05, 1.58, o02b, (650, 740), "lineal"), (tAban + 0.25, 1.84, o02b, (660, 700), "golpe"), (tEnton - 0.05, 1.88, o02b, (660, 700), "lineal"), (tCrear + 0.05, 1.12, o02b, (500, 860), "suave"), (tCien - 0.05, 1.16, o02b, (500, 860), "lineal"), (tCien + 0.25, 1.40, o02b, (520, 790), "golpe"), (tM1, 1.48, o02b, (520, 780), "lineal")], r02b, "E6b")
R.toma("IMG_4173", tM1, tM2, [(tM1, 1.0, (1080, 1920), (540, 960), "suave"), (tM2, 1.12, (1080, 2040), (540, 960), "lineal")], C.reloj_fijo(tM1, 0.30, 1.25), "plato", mano=0)
tP0, tP1 = T("una", "E6") - 0.10, T("te", "E6", 2) - 0.10


def g_pdf(c, t):                                                            # el PDF de siempre: no se entiende y ella lo saca de un manotazo
    e = res(t - tP0, 2.4, 0.66); k = acel((t - tP1) / 0.26, 2); d = res(t - tEnti + 0.02, 3.0, 0.55)
    with E.puesta(c, 866 + 420 * (1 - e) + 520 * k, 530 - 620 * k, 1, 4 + 12 * (1 - e) + 46 * k): O.hoja_pdf(c, 316, 428, 1.0, d)


R.graf(tP0, tP1 + 0.26, g_pdf, par=0.25, ref=tP0 + 0.3, mov=[(tP0, tP0 + 0.3), (tP1, tP1 + 0.26)]); R.ev(tP0 + 0.06, "papel", dur=0.5); R.ev(tEnti, "pop"); R.ev(tP1 + 0.12, "aire")
tQ1, tQ2, tQx = tQue - 0.06, T("qué", "E6", 2) - 0.08, tCrear - 0.12; MINI = cv2.imread(f"{DAT}/bizcocho.jpg"); MINI = E.imagen(MINI) if MINI is not None else None


def g_preg(c, t):                                                           # sus preguntas; la primera vuelve con la respuesta puesta y las dos se juntan en el plan
    k = suave((t - tQx) / 0.24)
    for t0, y, l1, l2, im in ((tQ1, 402, "¿qué te gusta", "comer?", MINI), (tQ2, 632, "¿qué te hizo", "abandonar?", None)):
        if t < t0: continue
        e = res(t - t0, 2.7, 0.60) if not (im is not None and t >= tB2) else 1.0; x = 236
        with E.puesta(c, x + (540 - x) * k, y + (300 - y) * k, (0.4 + 0.6 * e) * (1 - 0.72 * k), -6 * (1 - e)):
            a = lim(e * 3) * (1 - lim((k - 0.6) / 0.4)); O.globo(c, 404, 176, E.VERDE, a); E.texto(c, l1, -168, -14, 45, "semibold", O.OSCURO, a); E.texto(c, l2, -168, 42, 45, "bold", O.OSCURO, a)
            if im is not None and t >= tB2: q = res(t - tB2 - 0.02, 3.0, 0.55); c.save(); c.translate(146, 38); c.scale(max(q, 0.01), max(q, 0.01)); c.drawCircle(0, 0, 41, E.pintura(E.TARJETA, a)); z = sk.Path(); z.addCircle(0, 0, 36); c.clipPath(z, doAntiAlias=True); E.foto(c, im, -36, -36, 72, 72, 0, a); c.restore()


R.graf(tQ1, tB1, g_preg, mov=[(tQ1, tQ1 + 0.2)]); R.graf(tB2, tQx + 0.24, g_preg, mov=[(tQ2, tQ2 + 0.2), (tQx, tQx + 0.24)]); R.ev(tQ1 + 0.04, "pop"); R.ev(tQ2 + 0.04, "pop")

# ================================================================ E7 · fuerza
c8 = CO["E8"]; r03 = V.reloj("E7"); o03 = R.ojos("IMG_5003", r03, c7, c8, 0.8); tFu, tCa7, tGi, tDep, tCi, tTi, tAd7 = T("fuerza", "E7"), T("casa", "E7"), T("gimnasio", "E7"), T("dependiendo", "E7"), T("circunstancias", "E7"), T("tiempo", "E7"), T("adaptado", "E7")
tC1, tC2 = T("o", "E7") - 0.02, T("y", "E7") - 0.06
R.toma("IMG_5003", c7, tC1, [(c7, 1.30, o03, (660, 760), "suave"), (tFu - 0.05, 1.34, o03, (660, 760), "lineal"), (tFu + 0.24, 1.60, o03, (690, 720), "golpe"), (tC1, 1.66, o03, (690, 720), "lineal")], r03, "E7a")
R.toma("IMG_1718", tC1, tC2, [(tC1, 1.18, (1150, 2150), (540, 960), "suave"), (tC2, 1.42, (1230, 2150), (540, 900), "lineal")], C.reloj_fijo(tC1, 0.55, 1.05), "curl", mano=0)
R.toma("IMG_5003", tC2, c8, [(tC2, 1.52, o03, (540, 730), "suave"), (tTi + 0.05, 1.56, o03, (540, 730), "lineal"), (tAd7 - 0.05, 1.60, o03, (540, 730), "lineal"), (tAd7 + 0.28, 1.92, o03, (540, 690), "golpe"), (c8, 1.98, o03, (540, 690), "lineal")], r03, "E7b")

# ================================================================ E8 · tu cabeza
c9 = CO["E9"]; r04 = V.reloj("E8"); o04 = R.ojos("IMG_5004", r04, c8, c9, 0.8); tImp, tTu8, tCab = T("importante", "E8"), T("tu", "E8"), T("cabeza", "E8")
R.toma("IMG_5004", c8, c9, [(c8, 1.24, o04, (600, 770), "suave"), (T("pero", "E8") + 0.05, 1.32, o04, (560, 770), "lineal"), (tImp - 0.05, 1.42, o04, (540, 760), "lineal"), (tTu8 - 0.10, 1.50, o04, (540, 750), "lineal"), (tTu8 + 0.24, 2.20, o04, (500, 680), "golpe"), (c9, 2.30, o04, (500, 680), "lineal")], r04, "E8")

PL = ("comida", "fuerza", "cabeza"); tL0, tL1 = tQx + 0.14, tC2 - 0.02; tL2, tL3 = c8 + 0.06, c9 - 0.04; tS0, tS1 = tCa7 - 0.34, tGi - 0.12; tUl = T("último", "E8") - 0.04; YPL, HPL = 236, 132


def g_plan(c, t):                                                           # el plan en tres pasos: siempre en el mismo lugar, cambia lo que muestra
    a0, a1 = (tL0, tL1) if t < tL1 + 0.3 else (tL2, tL3); e = res(t - a0, 2.4, 0.66) if a0 != tL2 else res(t - a0, 2.2, 0.72); k = sal(t, a1, 0.2); q = lim((t - tS0) / 0.26) if a0 == tL0 else 0.0
    with E.puesta(c, 540, YPL + HPL / 2 - (0 if a0 == tL0 else 330 * (1 - e)) - 420 * k, (0.35 + 0.65 * e) if a0 == tL0 else 1.0):
        E.tarjeta(c, -470, -HPL / 2, 940, HPL, 42, 0.98 * lim(e * 3)); c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(-470, -HPL / 2, 940, HPL), 42, 42), doAntiAlias=True); c.translate(0, -HPL / 2)
        if a0 == tL0:
            if q < 0.45: u = q / 0.45; c.save(); c.translate(0, -30 * acel(u)); O.pasos(c, 940, HPL, PL, res(t - c7 - 0.02, 2.4, 0.74), {0: lim((t - c7 + 0.10) / 0.25)}, t, 1 - u); c.restore()
            if q > 0.45: u = (q - 0.45) / 0.55; c.save(); c.translate(0, 30 * (1 - frena(u))); O.selector(c, 940, HPL, ("en casa", "en gimnasio"), res(t - tS1, 2.6, 0.74), u); c.restore()
        else: O.pasos(c, 940, HPL, PL, 1 + res(t - tUl, 2.4, 0.74), {0: 1.0, 1: lim((t - tUl + 0.06) / 0.25)}, t)
        c.restore()


R.graf(tL0, tL1 + 0.2, g_plan, mov=[(tL1, tL1 + 0.2)]); R.graf(tL2, c9, g_plan, mov=[(tL2, tL2 + 0.3)]); R.ev(tL0 + 0.05, "pop"); R.ev(c7 + 0.05, "interruptor"); R.ev(tS1 + 0.06, "interruptor"); R.ev(tUl + 0.05, "interruptor")

# ================================================================ E9 · cuando no hay ganas
c10 = CO["E10"]; r06 = V.reloj("E9"); o06 = R.ojos("IMG_5006", r06, c9, c10, 0.8); tCuan, tGan, tTodo, tCompl, tSi, tCre, tDif9 = T("cuando", "E9"), T("ganas", "E9"), T("todo", "E9"), T("complica", "E9"), T("si", "E9"), T("créeme", "E9"), T("diferente", "E9")
tMi, tComu, tChi, tMis, tPara, tApo, tTro, tSien = T("mí", "E9"), T("comunidad", "E9"), T("chicas", "E9"), T("mismo", "E9"), T("para", "E9"), T("apoyarte", "E9"), T("tropiezo", "E9"), T("sientas", "E9")
tD1, tD2 = tCuan - 0.03, tSi - 0.10
R.toma("IMG_5006", c9, tD1, [(c9, 2.0, o06, (560, 720), "suave"), (tD1, 2.1, o06, (560, 720), "lineal")], r06, "E9a")
R.toma("IMG_5775", tD1, tD2, [(tD1, 1.0, (1080, 1920), (540, 960), "suave"), (tD2, 1.16, (1080, 2700), (540, 1400), "lineal")], C.reloj_fijo(tD1, 3.2), "piso", mano=0)
R.toma("IMG_5006", tD2, c10, [(tD2, 2.05, o06, (520, 690), "suave"), (tCre - 0.05, 2.10, o06, (520, 690), "lineal"), (tCre + 0.30, 1.62, o06, (420, 740), "suave"), (tDif9 - 0.05, 1.66, o06, (420, 740), "lineal"), (tDif9 + 0.24, 2.0, o06, (430, 700), "golpe"), (tMi - 0.25, 2.04, o06, (420, 700), "lineal"), (tMi + 0.15, 1.64, o06, (250, 760), "golpe"), (tMis, 1.70, o06, (250, 760), "lineal"),
                              (tPara - 0.10, 1.74, o06, (250, 760), "lineal"), (tPara + 0.30, 1.92, o06, (255, 730), "suave"), (tTro - 0.10, 1.96, o06, (255, 730), "lineal"), (tTro + 0.35, 1.70, o06, (250, 760), "golpe"), (tSien + 0.2, 1.74, o06, (250, 760), "lineal"), (c10 - 0.35, 1.94, o06, (330, 720), "suave"), (c10, 1.96, o06, (330, 720), "lineal")], r06, "E9b")

XS = [540 + 92 * i for i in range(6)]; YR = 640; AV = E.imagen(cv2.imread(f"{S}/v1/avatar.png")[..., :3]); tN0, tNx = tMi - 0.28, c10 - 0.02; tJ = tComu - 0.06; ORD = {1: 0, 3: 1, 0: 2, 4: 3, 5: 4}; tCae = tTro + 0.10; DR = 148; XM = (XS[2] + XS[3]) / 2


def hunde(t):
    if t < tCae: return 0.0
    u = t - tCae; return 74 * (1 - math.exp(-4.2 * u) * (math.cos(2 * math.pi * 1.55 * u) - 0.8 * math.sin(2 * math.pi * 1.55 * u)))


def g_red(c, t):                                                            # ella primero, después la comunidad: juntas son una red
    m = suave((t - tJ + 0.06) / 0.34); e = res(t - tN0, 2.6, 0.58); ap = [0.0] * 6; ap[2] = e * (1.75 - 0.75 * m)
    for i, o in ORD.items(): ap[i] = res(t - tJ - 0.10 - 0.09 * o, 2.8, 0.60)
    x2, y2 = XS[2] + (775 - XS[2]) * (1 - m), YR - 40 * (1 - m); ola = lambda i: -16 * math.exp(-((t - T("apoyarte", "E9") - 0.10 - 0.09 * i) / 0.10) ** 2)
    if m < 1: O.red_apoyo(c, [x2 - 1, x2, x2 + 1], y2, 0, [0, ap[2], 0], 1, AV, 47)
    else: c.save(); O.red_apoyo(c, XS, YR + sum(ola(i) for i in range(6)) / 2.0, hunde(t), ap, 2, AV, 47); c.restore()
    if t >= tCae - 0.44:
        u = tCae - t; y = YR + hunde(t) * 0.97 - 47 - DR / 2 + 12
        if u > 0: y -= 1500 * u + 1300 * u * u
        O.bola(c, XM, y, DR, "tu peso", 10 * math.sin(2.2 * (t - tCae)) * math.exp(-1.2 * max(-u, 0)), 0.10 * math.exp(-((t - tCae - 0.03) / 0.05) ** 2))


R.graf(tN0, tNx, g_red, mov=[(tCae - 0.44, tCae + 0.25)], nm=15); R.ev(tN0 + 0.05, "camara"); R.ev(tJ + 0.12, "pop"); R.ev(tCae, "pelota")

# ================================================================ E10 · cierre
fin = V.dur; r08 = V.reloj("E10"); o08 = R.ojos("IMG_5008", r08, c10, fin, 0.85); qz = corte("E10", 1); tRei, tSeg, tHasta, tAho, tEmp, tBien, tComen, tMet, tPon, tConti = T("reina", "E10"), T("seguir", "E10"), T("hasta", "E10"), T("ahora", "E10"), T("empezar", "E10"), T("bien", "E10"), T("comenta", "E10"), T("método", "E10"), T("pongo", "E10"), T("contigo", "E10")
F_SEG = fr(tConti + 0.10) - CARD.TAP
R.toma("IMG_5008", c10, fin, [(c10, 1.74, o08, (720, 720), "suave"), (T("puedes", "E10") - 0.05, 1.78, o08, (720, 720), "lineal"), (T("puedes", "E10") + 0.35, 1.52, o08, (740, 760), "suave"), (tAho + 0.10, 1.58, o08, (740, 760), "lineal"), (tEmp - 0.05, 1.62, o08, (740, 760), "lineal"), (tBien + 0.05, 1.90, o08, (720, 720), "golpe"), (qz - 0.02, 1.94, o08, (720, 720), "lineal"),
                             (qz + 0.02, 1.44, o08, (540, 800), "corte"), (tMet - 0.05, 1.48, o08, (540, 800), "lineal"), (tMet + 0.26, 1.80, o08, (540, 720), "golpe"), (tPon - 0.05, 1.84, o08, (540, 720), "lineal"), (tPon + 0.45, 1.50, o08, (540, 730), "suave"), (fin, 1.62, o08, (540, 720), "lineal")], r08, "E10")

DZ = 184; PZ = 1174 - DZ / 2; GZ = [tSeg + 0.14, tSeg + 0.96, T("puedes", "E10", 2) + 0.20, T("empezar", "E10") + 0.30, T("hacerlo", "E10") + 0.06, tBien - 0.02]
REB10 = O.Rebote(tSeg - 0.40, (120, -120), GZ, PZ, [0, 196, 214, 246, 280, 306, 318], 2450, DZ, queda=True)


def g_final(c, t):                                                          # rebota «como hasta ahora» y se queda quieta cuando empieza a hacerlo bien
    x, y, ap = REB10(t); k = lim((t - GZ[-1]) / 0.3); O.bola(c, x, y, DZ, "tu peso", -11 * (1 - suave((t - GZ[0]) / (GZ[-1] - GZ[0]))) * (1 - k), ap)


R.graf(tSeg - 0.40, qz + 0.005, g_final, mov=[(tSeg - 0.40, GZ[-1] + 0.05)], nm=21); [R.ev(q, "pelota") for q in GZ[:3]]; tCo, tCoX = tMet - 0.16, F_SEG / FPS + 0.55


def g_coment(c, t):                                                         # el comentario que tiene que dejar
    e = res(t - tCo, 2.5, 0.62); k = sal(t, tCoX, 0.2); n = int(np.clip((t - tMet + 0.04) / 0.055, 0, 6))
    with E.puesta(c, 540, 372 - 420 * k, 0.6 + 0.4 * e): O.comentario(c, 640, 164, "método"[:n], frena((t - tPon + 0.05) / 0.3), lim(e * 3))


R.graf(tCo, tCoX + 0.2, g_coment, mov=[(tCoX, tCoX + 0.2)]); R.ev(tCo + 0.05, "pop"); R.ev(tPon, "interruptor"); _av = cv2.imread(f"{S}/v1/avatar.png")
R.graf(F_SEG / FPS, fin + 1, lambda x, t: CARD.dibujar(x.img, x.f - F_SEG, _av, cy=1490), ctx=True); R.G[-1]["tarjeta"] = True; R.ev(F_SEG / FPS, "seguir"); R.ev((F_SEG + CARD.TAP) / FPS, "toque")

# ================================================================ subtítulos
R.frases(["lamento ser yo", "la que lo diga", "pero siempre que", ("~pierdes peso", {"base_clave": 1311}), "lo terminas | ~recuperando", "porque", ("~lo haces mal", {"base_clave": 1311}), "y lo sabes",
          "y es que tú sabes", "que esa dieta", "no la vas a | *aguantar", "pero la empezaste", "de todas formas", "pero {eso} acaba | *hoy",
          "yo soy | ~Amy", "especialista en", "pérdida de {grasa} en mujeres", "y ella es | *Mari", "venía de probar", "mil dietas", "y siempre sufrir", "efecto | *rebote", "igual que tú",
          "[en cuatro meses]", "conseguimos pasar", "de esto", "a esto", "sin pasar hambre", ("comiendo | ~lo que le gusta", {"claro": True}), "y entrenando", "*dos días en casa",
          "¿y qué hicimos | ~diferente?", "pues lo mismo", "que voy a hacer | ~contigo", "no te voy a dar", "una dieta en un PDF", "que ni siquiera", "entiendes", "*te voy a conocer", "te voy a hacer preguntas", "quiero saber", "qué es lo que", "~te gusta comer", "qué te hizo | *abandonar", "la última vez",
          "y entonces", "vamos a crear un plan", "100 % | ~adaptado a ti", ("y que puedas | ~mantener", {"claro": True}), "entrenamiento de | *fuerza", "en casa", "o en gimnasio", "dependiendo de", "tus circunstancias", "y tu tiempo", "para que esté | ~adaptado a ti",
          "y por último", "pero no menos importante", "*tu cabeza", "¿qué pasa cuando", "no tienes ganas", "o todo se complica?", "si antes abandonabas", "créeme que esta vez", "va a ser | *diferente", "me tienes a mí", "y a una | ~comunidad", "de chicas", "que está pasando", "por el mismo proceso", "que tú",
          "para ayudarte | *y apoyarte", "cada vez que haya", "un tropiezo", "o sientas que", "no quieres seguir", "así que mi reina", "puedes seguir haciéndolo", "como hasta ahora", "o puedes empezar a", ("*hacerlo bien", {"base_clave": 1247}), "comenta | *método", "y me pongo en contacto", "contigo"])
R.aclarar_ev(0.34)

# ================================================================ salida
R.main(ARG, os.path.abspath(__file__), [S, KIT, VER], f"{OUT}/AMY_T2_video9_{VER}_master.mp4", WB, f"{S}/v9/voz/voz.wav", f"{S}/sfx/wav", KIT, {"clave": -17, "pop": -21, "barrido": -18, "seguir": -15, "toque": -14})
