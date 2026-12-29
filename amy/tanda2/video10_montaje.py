#!/usr/bin/env python3
"""Amy · Tanda 2 · video 10 v01: «Cada vez que haces dieta le pasa algo a tu metabolismo» (por qué se recupera el peso; Yandy, 4 meses).

Uso: python3 -I video10_montaje.py <carpeta_trabajo> <kit> <version> [--prox] [--hoja a,b,paso | --t a,b,c] [--tramo a b salida] [--par n] [--control]
  <carpeta_trabajo>/v10/raw   crudos de la carpeta «10.» del Drive + clips suyos de stock (IMG_4055, 2856) y las dos fotos de la clienta
  <carpeta_trabajo>/v10/prox  copias livianas 1080x1920 (solo con --prox) · v10/voz/voz.wav (medir/voz_crudos.py)
  video10_datos/ (junto a este script): piezas de voz, palabras con tiempos y caras
Salida: <carpeta_trabajo>/out/AMY_T2_video10_<version>_master.mp4

Idea: una balanza hecha con una barra que cuelga del techo del gimnasio: de un lado lo que comes, del otro lo que gastas. Cada frase le
saca o le pone un plato y el ángulo sale de una simulación con peso de verdad. Al final sostiene las dos fotos y queda quieta.
Ningún gráfico toca a Amy: no hay recortes de persona en este video."""
import sys, os, json, math, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_camara as C, amy_dinamico as D, amy_escena as E, amy_objetos as O, amy_seguir as CARD, amy_reel as M
from amy_reel import fr, FPS, W, H

ARG = sys.argv[4:]; AQUI = os.path.dirname(os.path.abspath(__file__)); DAT = f"{AQUI}/video10_datos"; WB = f"{S}/v10/w"; OUT = f"{S}/out"; os.makedirs(OUT, exist_ok=True)
C.ESPEJO |= {f"IMG_{n}" for n in (5010, 5013, 5015, 5018, 5019)}             # grabados espejados: se dan vuelta. IMG_5020 no: así «de esto» señala a la izquierda y «a esto» a la derecha
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf", "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
V = M.Voz(f"{DAT}/palabras.json"); CA = M.Caras(f"{DAT}/caras.json"); T = V.t; FIN = V.fin
for q in CA.d["IMG_5020"]["cara"]: q[0], q[2], q[4] = 2160 - q[0], 2160 - q[2], 2160 - q[4]      # las caras se midieron con el video dado vuelta
R = M.Reel(V, CA, f"{S}/v10/prox" if "--prox" in ARG else f"{S}/v10/raw", FU)
CO = {f"E{i}": V.corte(f"E{i}") for i in range(2, 7)}; CO["E1"] = 0.0; CO["FIN"] = fin = V.dur
res, lim, suave, frena, acel, sk = E.resorte, E.lim, E.suave, E.frena, E.acelera, E.skia
PNG = lambda n: cv2.imread(f"{S}/v10/raw/{n}")
LADOS = ("comes", "gastas"); FUERA = -1000


def escala(b, k, x=540):                                                    # la misma pieza vista más grande o más chica (cuelga del mismo cable)
    def f(c, t):
        with E.puesta(c, x, 0, k): c.translate(-x, 0); b(c, t)
    return f


# ================================================================ E1 · le pasa algo a tu metabolismo
c2 = CO["E2"]; r10 = V.reloj("E1"); o10 = R.ojos("IMG_5010", r10, 0, c2, 0.25); o10b = R.ojos("IMG_5010", r10, 2.4, c2, 0.8); tDie, tAlgo, tMet, tNad = T("dieta", "E1"), T("algo", "E1"), T("metabolismo", "E1"), T("nadie", "E1")
R.toma("IMG_5010", 0, c2, [(0.0, 1.05, o10, (540, 905), "suave"), (tMet - 0.12, 1.12, o10, (540, 905), "lineal"), (tMet + 0.26, 1.34, o10b, (540, 850), "golpe"), (tNad - 0.06, 1.38, o10b, (540, 850), "lineal"), (tNad + 0.24, 2.10, o10b, (540, 690), "golpe"), (c2, 2.22, o10b, (540, 690), "lineal")], r10, "E1")
B1 = O.Balanza(LADOS, [(-1, "", 1, -1, None, "liso"), (-1, "", 1, -1, tDie + 0.16, "liso"), (-1, "", 1, -1, tDie - 0.02, "liso"), (1, "", 1, -1, None, "liso"), (1, "", 1, -1, None, "liso"), (1, "", 1, -1, tAlgo + 0.16, "liso")], [(0, 262), (tNad - 0.20, FUERA)], c2 + 1)
R.limpiar("IMG_5010", (1785, 684), 38, (96, 4))                              # detector de humo del techo: quedaba pegado a la punta de la barra
R.graf(0, tNad + 0.35, escala(B1, 0.92), par=0.30, ref=0, mov=[(tDie - 0.02, tNad + 0.35)], nm=31); R.ev(tDie, "plato"); R.ev(tAlgo + 0.18, "plato"); R.ev(tNad - 0.10, "aire")

# ================================================================ E2 · gastas por estar viva
c3 = CO["E3"]; r13 = V.reloj("E2"); o13 = R.ojos("IMG_5013", r13, c2, c3, 1.0); tGas, tSim, tViva, tCor, tLat, tRes, tEtc = T("gasta", "E2"), T("simplemente", "E2"), T("viva", "E2"), T("corazón", "E2"), T("lata", "E2"), T("respirar", "E2"), T("etc", "E2")
j2 = R.toma("IMG_5013", c2, c3, [(c2, 1.34, o13, (500, 740), "suave"), (tGas + 0.15, 1.42, o13, (340, 730), "suave"), (tViva - 0.05, 1.50, o13, (330, 730), "lineal"), (tCor - 0.02, 1.54, o13, (330, 725), "lineal"), (tCor + 0.26, 1.76, o13, (320, 700), "golpe"), (tRes - 0.05, 1.82, o13, (320, 700), "lineal"), (c3, 1.92, o13, (330, 700), "lineal")], r13, "E2")
late = [tLat + 0.04, tLat + 0.74, tLat + 1.44]; sopla = lambda t: 1 + 0.055 * math.sin(math.pi * lim((t - tRes - 0.10) / 0.62)) ** 2
SO = O.Soporte("gastas", 838, [("corazón", 1, tCor - 0.10, None, "claro", 58, {"ico": O.corazon(late)}), ("respirar", 1, tRes - 0.10, None, "claro", 58, {"esc": sopla}), ("", 0.5, tEtc - 0.10, None, "liso", 26), ("", 0.5, tEtc + 0.02, None, "liso", 26), ("", 0.5, tEtc + 0.14, None, "liso", 26)], [(0, FUERA), (tGas - 0.18, 120), (c3 + 2, FUERA)], c3 + 1); SO.LARGO = 400
R.graf(tGas - 0.20, c3, escala(SO, 1.18, 838), mov=[(tGas - 0.2, tGas + 0.5)] + [(q - 0.12, q + 0.08) for q in (tCor, tRes, tEtc, tEtc + 0.12)], nm=31); R.ev(tGas, "aire"); R.ev(tCor + 0.02, "plato"); R.ev(tRes + 0.02, "plato"); R.ev(tEtc + 0.04, "plato")

# ================================================================ E3 · comes poquito: se va el peso y se va el músculo
c4 = CO["E4"]; r15 = V.reloj("E3"); o15 = R.ojos("IMG_5015", r15, c3, c4, 0.15); o15b = R.ojos("IMG_5015", r15, T("funcionar", "E3"), c4, 0.8); tPoq, tPeso, tSi, tPero, tMus, tEmp, tFun, tMen = T("poquito", "E3"), T("peso", "E3"), T("sí", "E3"), T("pero", "E3"), T("músculo", "E3"), T("empieza", "E3"), T("funcionar", "E3"), T("con", "E3")
j3 = R.toma("IMG_5015", c3, c4, [(c3, 1.06, o15, (560, 900), "suave"), (tPoq - 0.05, 1.12, o15, (560, 900), "lineal"), (tPoq + 0.28, 1.30, o15, (560, 905), "golpe"), (tSi - 0.05, 1.34, o15, (560, 905), "lineal"), (tPero + 0.20, 1.12, o15, (550, 900), "suave"), (tMus - 0.05, 1.15, o15, (550, 900), "lineal"), (tMus + 0.28, 1.30, o15, (550, 905), "golpe"), (tMen - 0.08, 1.36, o15, (550, 905), "lineal"), (tMen + 0.20, 1.98, o15b, (540, 700), "golpe"), (c4, 2.06, o15b, (540, 700), "lineal")], r15, "E3", margen=(6, 0))
B3 = O.Balanza(LADOS, [(-1, "desayuno", 1, -1, None), (-1, "comida", 1, -1, tPoq + 0.16), (-1, "cena", 1, -1, tPoq - 0.04), (1, "respirar", 0.5, -1, None), (1, "corazón", 0.5, -1, None, "claro", 54, {"ico": O.corazon()}), (1, "músculo", 2, -1, tMus + 0.08, "musculo", 84)], [(0, FUERA), (c3 - 0.10, 236), (tMen - 0.14, FUERA)], c4 + 1)
R.graf(c3, tMen + 0.40, B3, par=0.12, ref=tPoq, mov=[(c3, c3 + 0.6), (tPoq - 0.06, tPoq + 0.7), (tMus, tMus + 0.7), (tMen - 0.14, tMen + 0.4)], nm=31); R.ev(tPoq, "plato"); R.ev(tMus + 0.12, "plato"); R.ev(tMen - 0.04, "aire")
R.transicion(fr(c3) - 4, 8, j2, j3, lambda a, b, p: C.barrido(a, b, p, -1, 8)); R.ev(c3, "barrido")      # se va hacia la derecha y la cámara la encuentra entrando

# ================================================================ E4 · vuelves a comer: con más hambre y gastando menos
c5 = CO["E5"]; r18 = V.reloj("E4"); o18 = R.ojos("IMG_5018", r18, c4, c5, 0.75); o18b = R.ojos("IMG_5018", r18, T("un", "E4"), c5, 0.25); tDej, tPor, tAgu, tVue, tAnt, tPer4, tHam, tY4, tGa4, tMe4 = T("dejas", "E4"), T("porque", "E4"), T("aguanta", "E4"), T("vuelves", "E4"), T("antes", "E4"), T("pero", "E4"), T("hambre", "E4"), T("y", "E4", 1), T("gasta", "E4"), T("menos", "E4")
tQP, tVas, tPerd, tInc, tMas = V.pieza("E4", 1)["t0"] + 0.015, T("vas", "E4"), T("perdiste", "E4"), T("incluso", "E4"), T("más", "E4", 2); SAL = (1486, 870); tV1, tV2, tV3 = tVue - 0.05, tPer4 - 0.02, tY4 - 0.03; tQ2 = V.pieza("E4", 2)["t0"] + 0.015
R.toma("IMG_5018", c4, tV1, [(c4, 1.26, o18, (470, 780), "suave"), (tDej, 1.30, o18, (462, 780), "lineal"), (tPor + 0.02, 1.36, o18, (452, 780), "lineal"), (tPor + 0.32, 1.94, o18, (555, 700), "golpe"), (tAgu - 0.05, 2.00, o18, (555, 700), "lineal"), (tAgu + 0.24, 2.30, o18, (540, 690), "golpe"), (tV1, 2.37, o18, (540, 690), "lineal")], r18, "E4a")
R.toma("IMG_4055", tV1, tV2, [(tV1, 1.22, (930, 2420), (540, 940), "suave"), (tV2, 1.36, (800, 2650), (540, 980), "lineal")], C.reloj_fijo(tV1, 0.52, 1.10), "chocolate", mano=0)
R.toma("IMG_2856", tV2, tV3, [(tV2, 1.60, (1130, 2350), (540, 900), "suave"), (tV3, 1.84, (1130, 2350), (540, 880), "lineal")], C.reloj_fijo(tV2, 0.45, 1.15), "bizcocho", mano=0)
R.toma("IMG_5018", tV3, tQP, [(tV3, 1.22, SAL, (900, 448), "suave"), (tGa4 - 0.06, 1.27, SAL, (900, 448), "lineal"), (tGa4 + 0.24, 1.43, SAL, (900, 448), "golpe"), (tQP, 1.48, SAL, (900, 448), "lineal")], r18, "E4b")
R.toma("IMG_5018", tQP, c5, [(tQP, 1.92, o18, (600, 700), "suave"), (tQ2 - 0.04, 2.04, o18, (606, 700), "lineal"), (tQ2 + 0.34, 1.20, o18b, (490, 930), "suave"), (tPerd, 1.26, o18b, (482, 935), "lineal"), (tInc - 0.04, 1.28, o18b, (480, 935), "lineal"), (tInc + 0.24, 1.42, o18b, (468, 940), "golpe"), (c5, 1.47, o18b, (462, 940), "lineal")], r18, "E4c")
B4 = O.Balanza(LADOS, [(-1, "desayuno", 1, -1, None), (-1, "comida", 1, -1, None), (-1, "cena", 1, -1, None), (-1, "hambre", 1.6, tV3 + 0.10, None, "hambre", 66), (1, "respirar", 0.5, -1, None), (1, "corazón", 0.5, -1, None, "claro", 54, {"ico": O.corazon()})], [(0, 228), (tQP - 0.30, FUERA)], c5 + 1)
R.graf(tV3, tQP, B4, par=0.12, ref=tV3, mov=[(tV3, tV3 + 0.7), (tQP - 0.3, tQP)], nm=31); R.ev(tV3 + 0.24, "plato"); R.ev(tQP - 0.22, "aire")
PT = [(96, 338), (190, 352), (300, 430), (420, 486), (540, 452), (660, 356), (800, 246), (962, 196)]; Y0 = 338; _q = E._curva(PT); _pm = sk.PathMeasure(_q, False); _L = _pm.getLength(); _xs = np.array([_pm.getPosTan(_L * i / 400)[0].x() for i in range(401)]); frac = lambda x: float(np.interp(x, _xs, np.arange(401) / 400))
tl0, tl1 = tQ2 + 0.22, tMas + 0.16; KL = ([tl0, tVas + 0.42, tPerd + 0.22, tInc + 0.10, tl1], [0.0, frac(430), frac(676), frac(720), 1.0])


def g_linea(c, t):                                                          # tu peso: baja, vuelve y se pasa
    O.linea_peso(c, PT, suave_tramos(t), Y0, 60, 1010, [("tu peso", 96, 292, "izq", 0.0)], lim((t - tl0) / 0.12), lim((t - tInc + 0.05) / 0.3))


def suave_tramos(t): return float(np.interp(t, *KL))


R.graf(tl0, c5, g_linea, par=0.35, ref=tQ2 + 0.5, mov=[]); R.ev(tl0 + 0.05, "rotulador", dur=tl1 - tl0, desde=0.0)

# ================================================================ E5 · otra dieta
c6 = CO["E6"]; r19 = V.reloj("E5"); o19 = R.ojos("IMG_5019", r19, c5, c6, 0.45); o19b = R.ojos("IMG_5019", r19, T("la", "E5"), c6, 0.8); tOt, tAun, tRest, tQue5 = T("otra", "E5"), T("aún", "E5"), T("restrictiva", "E5"), T("que", "E5", 2)
R.toma("IMG_5019", c5, c6, [(c5, 1.05, o19, (600, 830), "suave"), (tOt - 0.06, 1.09, o19, (590, 840), "lineal"), (tOt + 0.24, 1.18, o19, (580, 850), "golpe"), (tAun - 0.04, 1.20, o19, (570, 850), "lineal"), (tRest + 0.10, 1.26, o19, (560, 860), "lineal"), (tQue5 - 0.04, 1.28, o19, (550, 860), "lineal"), (tQue5 + 0.26, 1.72, o19b, (540, 720), "golpe"), (c6, 1.80, o19b, (540, 720), "lineal")], r19, "E5")
B5 = O.Balanza(LADOS, [(-1, "desayuno", 1, -1, tRest - 0.02), (-1, "comida", 1, -1, tOt + 0.22), (-1, "cena", 1, -1, tOt + 0.04), (1, "respirar", 0.5, -1, None), (1, "corazón", 0.5, -1, None, "claro", 54, {"ico": O.corazon()})], [(0, FUERA), (c5 - 0.06, 196), (tQue5 - 0.16, FUERA)], c6 + 1)
R.graf(c5, tQue5 + 0.40, B5, par=0.12, ref=tOt, mov=[(c5, c5 + 0.6), (tOt, tOt + 0.7), (tRest - 0.05, tRest + 0.6), (tQue5 - 0.16, tQue5 + 0.4)], nm=31); R.ev(tOt + 0.08, "plato"); R.ev(tRest + 0.02, "plato"); R.ev(tQue5 - 0.04, "aire")

# ================================================================ E6 · de esto a esto, sin rebote
r20 = V.reloj("E6"); o20 = R.ojos("IMG_5020", r20, c6, fin, 0.6); tPas, tExa, tMis, tCons, tE1, tE2, t4, tMes, tSin, tReb, tSig, tCue, tCom, tTu, tTam = T("pasaba", "E6"), T("exactamente", "E6"), T("mismo", "E6"), T("conseguimos", "E6"), T("esto", "E6"), T("esto", "E6", 2), T("4", "E6"), T("meses", "E6"), T("sin", "E6"), T("rebote", "E6"), T("sígueme", "E6"), T("cuento", "E6"), T("cómo", "E6"), T("tú", "E6"), T("también", "E6")
F_SEG = fr(tTam + 0.10) - CARD.TAP
R.toma("IMG_5020", c6, fin, [(c6, 1.05, o20, (540, 800), "suave"), (tExa - 0.06, 1.10, o20, (540, 800), "lineal"), (tExa + 0.26, 1.26, o20, (540, 860), "golpe"), (tMis + 0.2, 1.30, o20, (540, 860), "lineal"), (tCons + 0.42, 1.05, o20, (540, 800), "suave"), (tE2 - 0.05, 1.08, o20, (540, 800), "lineal"), (tE2 + 0.26, 1.20, o20, (540, 840), "golpe"), (tSin - 0.05, 1.24, o20, (540, 845), "lineal"), (tReb + 0.1, 1.36, o20, (540, 880), "lineal"),
                             (tSig - 0.06, 1.40, o20, (540, 880), "lineal"), (tSig + 0.24, 2.02, o20, (540, 700), "golpe"), (tCom - 0.05, 2.08, o20, (540, 700), "lineal"), (tCom + 0.45, 1.56, o20, (540, 720), "suave"), (fin, 1.68, o20, (540, 710), "lineal")], r20, "E6")


def recorte(n, x0, y0, w, h, W2, H2): im = PNG(n)[y0:y0 + h, x0:x0 + w]; return E.imagen(cv2.resize(im, (W2, H2), interpolation=cv2.INTER_AREA))


AF, HF = 270, 354; ANTES, DESP = recorte("foto_b19be2e5.jpg", 628, 133, 686, 899, 2 * AF, 2 * HF), recorte("IMG_4657.JPG", 486, 92, 1098, 1439, 2 * AF, 2 * HF)      # misma escala: del pecho a la cadera miden lo mismo


def cartel(c, t):                                                           # «4 meses»: un platito que cuelga del centro de la barra
    e = res(t - t4 + 0.10, 2.4, 0.62)
    with E.puesta(c, 540, B6.eje(t), 1, 9 * math.exp(-3.2 * max(t - t4, 0)) * math.cos(2 * math.pi * 1.5 * (t - t4))): O.cable(c, 0, 20, 20 + 74 * lim(e)); O.disco_plano(c, 0, 20 + 74 * lim(e) + 46, 226, 92, "4 meses", E.SALVIA_OSC, E.BLANCO, 48, lim(e * 3), 20, 0.26)


B6 = O.Perchero([(-1, c6 + 0.10, O.colgada(ANTES, AF, HF, "antes")), (1, tE2 - 0.16, O.colgada(DESP, AF, HF, "después"))], [(0, FUERA), (c6 - 0.16, 128), (tSig - 0.22, FUERA)], fin + 1, peso=1.15, brazo=336)
R.graf(t4 - 0.12, tSig + 0.30, cartel, par=0.12, ref=c6 + 0.4, mov=[(t4 - 0.12, t4 + 0.2), (tSig - 0.22, tSig + 0.3)], nm=31); R.graf(c6, tSig + 0.30, B6, par=0.12, ref=c6 + 0.4, mov=[(c6, c6 + 0.6), (tE2 - 0.18, tE2 + 0.3), (tSig - 0.22, tSig + 0.3)], nm=31)
R.ev(c6 + 0.16, "camara"); R.ev(tE2 - 0.06, "camara"); R.ev(t4 + 0.04, "plato"); R.ev(tSig - 0.12, "aire"); _av = cv2.imread(f"{S}/v1/avatar.png")
R.graf(F_SEG / FPS, fin + 1, lambda x, t: CARD.dibujar(x.img, x.f - F_SEG, _av, cy=1490), ctx=True); R.G[-1]["tarjeta"] = True; R.ev(F_SEG / FPS, "seguir"); R.ev((F_SEG + CARD.TAP) / FPS, "toque")

# ================================================================ subtítulos
R.frases(["cada vez que", "haces dieta", "le pasa algo a | ~tu metabolismo", "que nadie", "te está contando",
          "tu cuerpo | *gasta energía", "simplemente", "por estar viva", "que tu corazón lata", "respirar", "etc.",
          "cuando comes | ~poquito", "pierdes peso, sí", "pero también pierdes | ~músculo", "y tu cuerpo empieza", "a funcionar | ~con menos",
          "entonces dejas la dieta", "porque eso no lo | ~aguanta nadie", ("vuelves a comer | *como antes", {"claro": True}), ("pero ahora con | ~más hambre", {"claro": True}), "y con un cuerpo", "que | *gasta menos", "¿y qué pasa?", "que vas a recuperar", "todo lo que perdiste", "e | *incluso más",
          "¿y qué haces tú?", "~otra dieta", "aún más | ~restrictiva", "que la anterior",
          "[a yandy]", "le pasaba exactamente", "lo mismo", "conseguimos pasar", "de esto", "a esto", "[en 4 meses]", "sin un | *efecto rebote", "~sígueme", "y te cuento", "cómo lograrlo", "tú también"])
R.aclarar_ev(0.34)

# ================================================================ salida
R.main(ARG, os.path.abspath(__file__), [S, KIT, VER], f"{OUT}/AMY_T2_video10_{VER}_master.mp4", WB, f"{S}/v10/voz/voz.wav", f"{S}/sfx/wav", KIT, {"clave": -17, "pop": -21, "barrido": -18, "seguir": -15, "toque": -14, "rotulador": -20, "plato": -17})
