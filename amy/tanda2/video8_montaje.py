#!/usr/bin/env python3
"""Amy · Tanda 2 · video 8 v01: «¿Se puede estar marcada todo el año?» (la nutricionista, el comentario y dos estudios).

Uso: python3 -I video8_montaje.py <carpeta_trabajo> <kit> <version> [--prox] [--hoja a,b,paso | --t a,b,c] [--tramo a b salida] [--par n] [--control]
  <carpeta_trabajo>/v8/raw     crudos de la carpeta «8.» del Drive (IMG_4740 … IMG_4776, 3005DE41, IMG_4647/4777.PNG)
  <carpeta_trabajo>/v8/prox    copias SDR 1080x1920 a 30 fps (solo para previsualizar, con --prox)
  <carpeta_trabajo>/v8/fondos  fondos vacíos de cada toma (amy_persona.fondo_limpio); v8/voz/voz.wav (medir/voz_crudos.py)
  video8_datos/ (junto a este script): piezas de voz, palabras con tiempos, caras y pizarra seguidas
Salida: <carpeta_trabajo>/out/AMY_T2_video8_<version>_master.mp4

Idea: un solo hilo visual. Lo que dice cada una vive en una tarjeta que vuelve cuando se le da la razón; el cuerpo es un
tablero de auto (reservas + interruptores); el «abdomen marcado» es siempre el mismo dibujo (foto, calendario, comparación)."""
import sys, os, json, math, subprocess, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_camara as C, amy_dinamico as D, amy_escena as E, amy_seguir as CARD, amy_reel as M
from amy_reel import fr, FPS, W, H

ARG = sys.argv[4:]; AQUI = os.path.dirname(os.path.abspath(__file__)); DAT = f"{AQUI}/video8_datos"; WB = f"{S}/v8/w"; OUT = f"{S}/out"; os.makedirs(OUT, exist_ok=True)
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf", "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
V = M.Voz(f"{DAT}/palabras.json"); CA = M.Caras(f"{DAT}/caras.json"); T = V.t
R = M.Reel(V, CA, f"{S}/v8/prox" if "--prox" in ARG else f"{S}/v8/raw", FU, f"{S}/v8/fondos", f"{S}/modelos/mp/selfie_segmentation.tflite")
CO = {e: V.corte(e) for e in ("E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9", "E10", "E11", "E12")}; CO["E1"] = 0.0; CO["FIN"] = V.dur
res, lim, suave, frena, acel = E.resorte, E.lim, E.suave, E.frena, E.acelera
sal = lambda t, t1, d=0.20: acel((t - t1) / d)                                # avance de la salida de una pieza
PNG = lambda n: cv2.imread(f"{S}/v8/raw/{n}")


def puntitos(c, x, y, t, a=1.0):
    """Tres puntos que saltan: «está escribiendo»."""
    for i in range(3): c.drawCircle(x + 34 * i, y - 9 * max(0.0, math.sin(2 * math.pi * (1.5 * t - 0.16 * i))), 9, E.pintura(E.APAGADO, a))


def palabras(txt, e, n0=1, abre="«", cierra="»"):
    """[(palabra, instante)] de un trozo de lo que dice, para escribirlo dentro de una tarjeta. n0 = a partir de qué aparición de la 1.ª palabra."""
    ws = txt.split(); i = next(k for k, q in enumerate(V.pal) if q["esc"] == e and M.norm(q["w"]) == M.norm(ws[0]) and sum(1 for z in V.pal[:k] if z["esc"] == e and M.norm(z["w"]) == M.norm(ws[0])) == n0 - 1)
    out = []
    for k, w in enumerate(ws): assert M.norm(w) == M.norm(V.pal[i + k]["w"]), (w, V.pal[i + k]["w"]); out.append([w, V.pal[i + k]["s"] - 0.03])
    out[0][0] = abre + out[0][0][0].upper() + out[0][0][1:]; out[-1][0] += cierra; return [tuple(q) for q in out]


# ================================================================ E1 · el reel de la nutricionista y el comentario
t_y = T("y", "E1") - 0.04                                                    # «y que si ven a alguien así»: pasa a hablarle a cámara
r40 = C.reloj_fijo(0, 5.1); o40 = R.ojos("IMG_4740", r40, 0, t_y, 0.7)
R.toma("IMG_4740", 0, t_y, [(0.0, 2.7, (800, 2090), (520, 900), "suave"), (0.14, 2.62, (800, 2090), (520, 900), "lineal"), (0.66, 1.72, o40, (560, 800), "golpe"), (t_y, 1.82, o40, (560, 800), "lineal")], r40)
r44 = V.reloj("E1"); o44 = R.ojos("IMG_4744", r44, t_y, CO["E2"], 0.75)
tF, tL, tP, tCh, tI, tPe, tC = T("tomó", "E1"), T("luego", "E1"), T("pero", "E1"), T("chica", "E1"), T("es", "E1", 2), T("pero", "E1", 2), T("cuál", "E1")
R.toma("IMG_4744", t_y, CO["E2"], [
    (t_y, 1.66, o44, (540, 700), "suave"), (tF - 0.42, 1.70, o44, (540, 700), "lineal"), (tF + 0.02, 1.64, o44, (330, 720), "golpe"), (tP - 0.10, 1.70, o44, (330, 720), "lineal"),
    (tP + 0.26, 2.10, o44, (540, 640), "golpe"), (tCh - 0.25, 2.14, o44, (540, 640), "lineal"), (tCh + 0.25, 1.62, o44, (540, 810), "suave"), (tI - 0.05, 1.67, o44, (540, 810), "lineal"),
    (tI + 0.33, 1.92, o44, (300, 715), "golpe"), (tPe - 0.16, 1.99, o44, (300, 715), "lineal"), (tPe + 0.26, 1.50, o44, (540, 810), "golpe"), (tC - 0.02, 1.57, o44, (540, 810), "lineal"),
    (tC + 0.30, 1.80, o44, (540, 850), "golpe"), (CO["E2"], 1.86, o44, (540, 850), "lineal")], r44)

P_NUTRI = palabras("no se puede estar marcada todo el año", "E1"); P_COM = palabras("Jousfit está marcada todo el año", "E1")
tN, tNx = 0.50, T("es", "E1") - 0.12                                        # la frase cruza el corte y queda mientras dice «y que si ven a alguien así»


def g_nutri(c, t):                                                          # sale del teléfono y se escribe con su voz
    e = res(t - tN, 2.0, 0.72); k = sal(t, tNx, 0.2)
    with E.puesta(c, 430 + 110 * e, 1165 - 780 * e - 640 * k, 0.10 + 0.90 * e, -9 * (1 - e)):
        E.tarjeta_frase(c, 890, E.icono_reel, "La nutricionista", P_NUTRI, t, 50); a = lim((P_NUTRI[0][1] - t) / 0.12) * lim((t - tN - 0.25) / 0.15)
        if a > 0: puntitos(c, -390, 22, t, a)


R.graf(tN, tNx + 0.2, g_nutri, atras=True, mov=[(tN, tN + 0.4), (tNx, tNx + 0.2)])
FOTOS = [("enero", tF + 0.04, 0, 0, 5), ("marzo", T("siguió", "E1") - 0.04, 16, 12, -6), ("junio", T("subiendo", "E1") - 0.04, -10, 26, 3.5), ("octubre", T("subiendo", "E1") + 0.30, 8, 40, -3)]
tFx = tP - 0.14


def g_fotos(c, t):                                                          # la misma foto, publicada una y otra vez
    im = E.foto_torso(320, 360); k = sal(t, tFx, 0.24)
    for i, (mes, t0, dx, dy, g) in enumerate(FOTOS):
        if t < t0: continue
        e = res(t - t0, 2.8, 0.60) if i else res(t - t0, 3.0, 0.55); q = lim((t - t0) / 0.08); s = (0.55 + 0.45 * e) if i == 0 else 1.32 - 0.32 * e
        with E.puesta(c, 775 + dx, 715 + dy - (0 if i == 0 else 90 * (1 - min(e, 1))) + 1300 * k, s, g + (9 if i % 2 else -9) * (1 - e) + 14 * k * (1 if i % 2 else -1)): E.foto_impresa(c, im, 320, 360, mes, q)


R.graf(tF, tFx + 0.24, g_fotos, atras=True, mov=[(t0, t0 + 0.2) for _, t0, *_ in FOTOS] + [(tFx, tFx + 0.24)])
tCo = tCh - 0.06; tCox = tI + 0.10


def g_com(c, t):
    e = res(t - tCo, 2.3, 0.66); k = sal(t, tCox, 0.2)
    with E.puesta(c, 540, 385 + 260 * (1 - e) - 600 * k, 0.5 + 0.5 * e, 5 * (1 - e)):
        E.tarjeta_frase(c, 890, E.icono_globo, "Un comentario", P_COM, t, 50); a = lim((P_COM[0][1] - t) / 0.12) * lim((t - tCo - 0.2) / 0.15)
        if a > 0: puntitos(c, -390, 22, t, a)


R.graf(tCo, tCox + 0.2, g_com)
_p = PNG("IMG_4777.PNG"); POST = E.imagen(cv2.resize(_p[373:2070], (924, 1188), interpolation=cv2.INTER_AREA)); tPo, tPox = T("influencer", "E1") - 0.12, tPe - 0.22


def g_post(c, t):                                                           # la publicación que dejó Amy: solo encabezado y foto
    e = res(t - tPo, 2.1, 0.70); k = sal(t, tPox, 0.22); w, h = 440, 566
    with E.puesta(c, 775 + 560 * (1 - e) + 620 * k, 700, 1, 2.5 + 9 * (1 - e) + 8 * k): E.tarjeta(c, -w / 2 - 8, -h / 2 - 8, w + 16, h + 16, 30, 1, (252, 253, 249), 0.36); E.foto(c, POST, -w / 2, -h / 2, w, h, 24)


R.graf(tPo, tPox + 0.22, g_post, atras=True)
tD0, tDm, tDx = tPe - 0.02, T("las", "E2") - 0.03, T("pero", "E2") - 0.06    # las dos frases frente a frente, siguen en la toma de la mesa


def g_duo(c, t):
    k = sal(t, tDx, 0.2); b = res(t - tC, 3.0, 0.45) - 1 if t > tC else 0
    for i, (ic, tit, ps) in enumerate(((E.icono_reel, "La nutricionista", P_NUTRI), (E.icono_globo, "El comentario", P_COM))):
        m = -1 if i == 0 else 1; e = res(t - tD0 - 0.10 * i, 2.3, 0.68)
        with E.puesta(c, 540 + m * (252 + 620 * (1 - e)) + m * 640 * k, 395, 1 + 0.05 * b, m * (-1.5 + 10 * (1 - e))):
            hh = E.tarjeta_frase(c, 484, ic, tit, ps, 1e9, 38)
            if t > tDm: q = res(t - tDm - 0.09 * i, 3.2, 0.5); E.medio(c, m * -200 if False else 214, -hh / 2 + 8, 40 * q)


R.graf(tD0, tDx + 0.2, g_duo, mov=[(tD0, tD0 + 0.36), (tDx, tDx + 0.2)])
R.ev(tN, "aire"); R.ev(tF, "camara"); R.ev(FOTOS[2][1] + 0.05, "papel", dur=0.5); R.ev(tCo + 0.03, "pop"); R.ev(tPo + 0.05, "aire"); 

# ================================================================ E2 · «en parte las dos»
r46 = V.reloj("E2"); c2, c3 = CO["E2"], CO["E3"]; o46 = R.ojos("IMG_4746", r46, c2, c3, 0.8); tEs = T("estos", "E2"); LAPTOP = (1000, 2480)
R.toma("IMG_4746", c2, c3, [(c2, 1.50, o46, (540, 830), "suave"), (tDx, 1.54, o46, (540, 830), "lineal"), (tDx + 0.32, 1.86, o46, (540, 690), "golpe"), (tEs - 0.45, 1.92, o46, (540, 690), "lineal"),
                             (tEs + 0.05, 1.52, o46, (540, 700), "suave"), (c3 - 0.30, 1.56, o46, (540, 700), "lineal"), (c3, 4.2, LAPTOP, (540, 900), "entra")], r46)


def g_hojas(c, t):                                                          # los dos estudios salen de la notebook
    k = sal(t, c3 - 0.30, 0.3)
    for i, (x, g, t0) in enumerate(((212, -6, tEs - 0.06), (868, 5, T("estudios", "E2") - 0.06))):
        e = res(t - t0, 2.2, 0.64)
        if t > t0:
            with E.puesta(c, 540 + (x - 540) * e, 1380 - 500 * e, (0.2 + 0.8 * e) * (1 + 1.6 * k), g * e): E.hoja_estudio(c, 0, 0, 300, 268, f"Estudio {i + 1}")


R.graf(tEs - 0.06, c3, g_hojas, atras=True, par=0.0, mov=[(tEs - 0.06, c3)]); R.ev(tEs + 0.06, "papel", dur=0.5); R.ev(c3, "barrido")

# ================================================================ E3 y E4 · el tablero: reservas llenas, todo encendido / escasez, se apaga
r05 = V.reloj("E3"); c4, c5 = CO["E4"], CO["E5"]; o05 = R.ojos("3005DE41", r05, c3, c4, 0.75); tG, tEn, tEnc, tCb, tHy = T("gasolina", "E3"), T("entonces", "E3"), T("encendido", "E3"), T("cerebro", "E3"), T("hay", "E3")   # en «tu cerebro» se señala la cabeza
tFe = T("algo", "E3"); PAS = np.stack([255 * (np.arange(256) / 255) ** g for g in (0.86, 0.95, 1.13)], 1).round().astype(np.uint8)      # luz del pasillo: menos naranja
R.toma("3005DE41", c3, c4, [(c3, 1.40, o05, (540, 735), "suave"), (c3 + 0.38, 1.06, o05, (540, 735), "golpe"), (tFe - 0.05, 1.08, o05, (540, 735), "lineal"), (tFe + 0.25, 1.24, o05, (540, 760), "golpe"), (tG - 0.12, 1.27, o05, (540, 760), "lineal"),
                            (tG + 0.38, 1.00, o05, (540, 900), "golpe"), (tEn, 1.02, o05, (540, 900), "lineal"), (tCb - 0.17, 1.04, o05, (540, 900), "lineal"), (tCb + 0.10, 1.27, o05, (540, 745), "golpe"), (tHy - 0.10, 1.32, o05, (540, 745), "lineal"), (tHy + 0.20, 1.01, o05, (540, 900), "golpe"), (tEnc - 0.35, 1.05, o05, (540, 900), "lineal"), (tEnc - 0.03, 1.01, o05, (540, 900), "suave"), (tEnc + 0.28, 1.08, o05, (540, 900), "golpe"), (c4, 1.10, o05, (540, 900), "lineal")], r05, mano=1.0, lut=PAS)
b51 = V.reloj("E4"); tW = V.fin("peligroso", "E4") - 0.02; sW = b51(tW)                                              # al final camina hasta tapar el lente
r51 = lambda t: b51(t) if t <= tW else float(np.interp(t, [tW, tW + 0.10, c5 + 0.04], [sW, 18.45, 20.44]))
o51 = R.ojos("IMG_4751", b51, c4, tW, 0.8); tS, tEm, tEsc, tAp, tRe, tPq, tPl = T("súper", "E4"), T("entrenas", "E4"), T("escasez", "E4"), T("apaga", "E4"), T("regla", "E4"), T("porque", "E4"), T("peligroso", "E4")
R.toma("IMG_4751", c4, c5, [(c4, 1.55, o51, (540, 820), "suave"), (tS - 0.05, 1.58, o51, (540, 820), "lineal"), (tS + 0.30, 1.74, o51, (540, 820), "golpe"), (tEsc - 0.05, 1.80, o51, (540, 820), "lineal"), (tEsc + 0.28, 2.05, o51, (540, 830), "golpe"),
                            (tAp - 0.05, 2.08, o51, (540, 830), "lineal"), (tAp + 0.55, 1.62, o51, (540, 820), "suave"), (tRe - 0.05, 1.72, o51, (540, 820), "lineal"), (tRe + 0.28, 1.98, o51, (540, 830), "golpe"), (tPq, 2.0, o51, (540, 830), "lineal"),
                            (tPq + 0.5, 1.80, o51, (540, 640), "suave"), (tPl - 0.05, 1.92, o51, (540, 640), "lineal"), (tPl + 0.28, 2.30, o51, (540, 610), "golpe"), (tW, 2.32, o51, (540, 610), "lineal"), (c5, 2.7, (912, 2790), (540, 960), "suave")], r51, obturador=0.7)
ON = {"energía": T("energía", "E3"), "regla": T("regla", "E3"), "hormonas": T("hormonas", "E3")}; OFF = {"regla": tRe, "hormonas": tRe + 0.40}; tTx = tPq + 0.02


def g_tablero(c, t):
    niv = 0.97 * res(t - tG - 0.12, 0.95, 0.72); niv += (0.52 - 0.97) * suave((t - tS) / 0.5) + (0.09 - 0.52) * suave((t - tEm) / 0.55)
    est, ap = {}, {}
    for n, t0 in ON.items(): est[n] = res(t - t0 + 0.02, 3.4, 0.68) - (res(t - OFF[n], 3.4, 0.68) if n in OFF else 0); ap[n] = res(t - t0 + 0.16, 2.8, 0.70)
    av = (0.5 + 0.5 * math.cos(2 * math.pi * 1.6 * (t - tEsc))) ** 0.6 if t > tEsc else 0; e = res(t - tG + 0.06, 2.4, 0.66); k = sal(t, tTx, 0.2)
    if t > tEsc: e += 0.02 * math.sin(2 * math.pi * 9 * (t - tEsc)) * math.exp(-6 * (t - tEsc))
    g = 470 * suave((t - tCb + 0.22) / 0.22) * (1 - res(t - tHy + 0.04, 2.3, 0.70))                                       # se guarda durante el primer plano
    with E.puesta(c, 540, 312 - 260 * (1 - min(e, 1)) - 560 * k - g, 0.7 + 0.3 * e): E.tablero(c, 0, 0, lim(niv), est, ap, t, aviso=av)


R.graf(tG - 0.06, tTx + 0.2, g_tablero, atras=True, mov=[(tG - 0.06, tG + 0.30), (tCb - 0.22, tCb + 0.02), (tHy - 0.04, tHy + 0.28), (tTx, tTx + 0.2)])


def g_byn(x, t):                                                            # «apaga»: se va el color hasta que nombra la regla (Amy, v02: oscurecer la cocina se veía raro)
    d = lim((t - tAp + 0.02) / 0.13) * (1 - suave((t - tPq + 0.05) / 0.30))
    if d > 0.01: E.blanco_y_negro(x.img, d)


R.graf(tAp - 0.02, tPq + 0.28, g_byn, ctx=True, z=-1)
[R.ev(q, "interruptor") for q in list(ON.values()) + [tAp, OFF["regla"]]]; R.ev(c5, "barrido")

# ================================================================ E5 · el estudio de Finlandia (columna que sale de la notebook)
r57 = V.reloj("E5"); c6 = CO["E6"]; o57 = R.ojos("IMG_4757", r57, c5 + 0.3, c6, 0.6); IZ = (270, 770); PX, PY, PW = 792, 640, 500
tCom, tPar, tMen, tPas, tLe, tAnt, tYd, tEse = T("comían", "E5"), T("para", "E5", 2), T("en", "E5", 4), T("qué", "E5"), T("le", "E5"), T("antes", "E5"), T("y", "E5", 3), T("ese", "E5")
AB, MANZ = (400, 822), (1530, 2328); tSig, tEntr, tBaj, tCer, tTir, tFi, tRcu = T("siguieron", "E5"), T("entrenaban", "E5"), T("bajaron", "E5"), T("cerebro", "E5"), T("y", "E5", 2), T("al", "E5", 3) - 0.04, T("recuperaron", "E5")
# planos: abierto (la mesa entera, con el dato grande arriba) · medio con la tarjeta al costado · cerrado sin tarjeta · detalle de la manzana
j5 = R.toma("IMG_4757", c5, c6, [(c5, 3.9, (640, 2360), (540, 900), "suave"), (c5 + 0.55, 1.03, o57, AB, "golpe"), (tSig - 0.08, 1.08, o57, AB, "lineal"), (tSig + 0.26, 1.46, o57, IZ, "golpe"), (tCom - 0.08, 1.50, o57, IZ, "lineal"),
                            (tCom + 0.20, 2.90, MANZ, (395, 775), "golpe"), (tEntr - 0.22, 3.02, MANZ, (395, 775), "lineal"), (tEntr + 0.10, 1.60, o57, (262, 745), "golpe"), (tPar, 1.64, o57, (262, 745), "lineal"),
                            (tPar + 0.7, 1.44, o57, IZ, "suave"), (tMen, 1.47, o57, IZ, "lineal"), (tMen + 0.35, 1.60, o57, (262, 750), "golpe"), (tBaj - 0.08, 1.63, o57, (262, 750), "lineal"),
                            (tBaj + 0.28, 1.02, o57, AB, "golpe"), (tPas - 0.05, 1.08, o57, AB, "lineal"), (tPas + 0.22, 2.15, o57, (540, 760), "golpe"), (tLe - 0.12, 2.18, o57, (540, 760), "lineal"),
                            (tLe + 0.25, 1.46, o57, IZ, "golpe"), (tCer - 0.10, 1.52, o57, IZ, "lineal"), (tCer + 0.22, 1.80, o57, (258, 745), "golpe"), (tTir - 0.05, 1.85, o57, (258, 745), "lineal"), (tTir + 0.50, 1.46, o57, IZ, "suave"), (tAnt - 0.10, 1.50, o57, IZ, "lineal"),
                            (tAnt + 0.26, 1.02, o57, AB, "golpe"), (tFi - 0.02, 1.05, o57, AB, "lineal"), (tFi + 0.30, 1.15, o57, (405, 838), "golpe"), (tYd - 0.08, 1.18, o57, (405, 838), "lineal"),
                            (tYd + 0.35, 1.44, o57, IZ, "golpe"), (tRcu - 0.08, 1.50, o57, IZ, "lineal"), (tRcu + 0.24, 1.62, o57, (262, 750), "golpe"), (tEse - 0.10, 1.66, o57, (262, 750), "lineal"),
                            (tEse + 0.28, 2.05, o57, (500, 760), "golpe"), (c6, 2.12, o57, (500, 760), "lineal")], r57, obturador=0.7, margen=(0, 3))


def p_estudio(c, t, a):
    x0 = -PW / 2 + 38; E.texto(c, "ESTUDIO CIENTÍFICO · 2017", x0, 58, 25, "bold", E.SALVIA, a, track=0.02)
    for i, l in enumerate(E.partir("Pérdida de peso intensiva en competidoras de fitness", 39, PW - 72, "bold")): E.texto(c, l, x0, 112 + 47 * i, 39, "bold", E.TEXTO, a)
    E.texto(c, "Hulmi y su equipo · Finlandia", x0, 312, 27, "light", E.GRIS, a, track=-0.01)


t27 = T("27", "E5")


def p_27(c, t, a):
    dx = (PW - 60) / 7
    for i in range(27):
        q = res(t - t27 + 0.10 - 0.021 * i, 3.4, 0.55); f, k = divmod(i, 7); E.figura(c, -PW / 2 + 30 + dx * (k + 0.5 + (0.5 if f == 3 else 0)), 74 + 70 * f, 56 * q, E.SALVIA, a)


tPoc, tMuc = T("súper", "E5"), T("entrenaban", "E5")


def p_barras(c, t, a):
    x0, w = -PW / 2 + 38, PW - 76; k1 = 0.82 - 0.66 * suave((t - tPoc) / 0.55); k2 = 0.34 + 0.62 * suave((t - tMuc) / 0.65)
    E.texto(c, "comida", x0, 66, 32, "semibold", E.TEXTO, a); E.barra(c, x0, 84, w, 34, k1, E.mezcla(E.SALVIA, E.ROJO, (0.5 - k1) / 0.3), a)
    E.texto(c, "entreno", x0, 180, 32, "semibold", E.TEXTO, a); E.barra(c, x0, 198, w, 34, k2, E.SALVIA_OSC, a)


tMar, tDia = T("marcadas", "E5"), T("día", "E5")


def p_marcada(c, t, a):
    m = round(suave((t - tMar) / 0.75) * 24) / 24; E.foto(c, E.foto_torso(400, 440, m), -195, 34, 390, 400, 22, a); q = lim((t - tDia) / 0.2)
    E.texto(c, "día de la competencia", 0, 484 + 10 * (1 - frena(q)), 34, "semibold", E.TEXTO, a * frena(q), "centro")


t5, t23, t13 = T("5", "E5"), T("23", "E5"), T("13", "E5")


def aro(c, t, a, v, cy=215, r=142, txt="de grasa corporal"):
    E.anillo(c, 0, cy, r, 32, v, E.SALVIA, a=a); n = f"{v:.0f}"; an = E.ancho(n, 104, "bold") + 8 + E.ancho("%", 52, "bold"); E.texto(c, n, -an / 2, cy + 38, 104, "bold", E.TEXTO, a); E.texto(c, "%", an / 2, cy + 38, 52, "bold", E.SALVIA, a, "der")
    E.texto(c, txt, 0, cy + r + 68, 30, "semibold", E.GRIS, a, "centro")


def p_meses(c, t, a):
    for i in range(5):                                                        # cinco meses que se van llenando
        q = res(t - tMen - 0.16 - 0.05 * i, 3.2, 0.55); k = suave((t - t5 + 0.10 - 0.11 * i) / 0.14); x = -160 + 80 * i
        c.drawCircle(x, 82, 31 * q, E.pintura(E.mezcla(E.LINEA, E.SALVIA, k), a)); E.texto(c, str(i + 1), x, 93, 30 * max(q, 0.1), "bold", E.mezcla(E.GRIS, E.BLANCO, k), a, "centro")
    E.texto(c, "meses de dieta", 0, 166, 32, "semibold", E.TEXTO, a, "centro")


def p_aro(c, t, a):
    v = 23 * suave((t - t23 + 0.55) / 0.55) - 10 * suave((t - t13 + 0.12) / 0.85); aro(c, t, a, v)


R1 = E.Panel(PX, PY, PW, tPas - 0.10, [(T("vio", "E5"), p_estudio, [(0, 350)]), (t27 - 0.14, p_27, [(t27 - 0.14, 360)]), (tCom - 0.06, p_barras, [(tCom - 0.06, 276)]), (tPar + 0.02, p_marcada, [(tPar + 0.02, 462), (tDia - 0.05, 516)]), (tMen - 0.04, p_meses, [(tMen - 0.04, 206)]), (t23 - 0.62, p_aro, [(t23 - 0.62, 462)])], pasos=[(tBaj - 0.06, 712, 474, 1.25)])                    # se abre el plano y el anillo crece
R.graf(R1.t0, R1.t1 + 0.22, R1, atras=True, mov=R1.mov)
HOR = [("estrógenos", T("estrógenos", "E5") - 0.05), ("leptina", T("hormona", "E5") - 0.05), ("T3 (tiroides)", T("hormona", "E5", 2) - 0.05)]; BAJA = [T("bajaron", "E5", 2), T("bajó", "E5"), T("bajó", "E5", 2)]


def p_hormonas(c, t, a):
    x0 = -PW / 2 + 40
    for i, (n, t0) in enumerate(HOR):
        q = lim((t - t0) / 0.16); y = 74 + 92 * i; k = res(t - t0 - 0.10, 3.0, 0.5)
        if q <= 0: continue
        if i: c.drawLine(x0, y - 46, PW / 2 - 40, y - 46, E.pintura(E.LINEA, a * q, 2))
        E.texto(c, n, x0 + 18 * (1 - frena(q)), y + 14, 40, "semibold", E.TEXTO, a * frena(q))
        if k > 0: E.flecha(c, PW / 2 - 66, y - 44 * (1 - k), 54, True, E.ROJO, a * lim(k * 3))


REG = [T("4", "E5"), T("6", "E5")]; BW = 960


def p_regla(c, t, a):                                                       # dos filas de diez, una debajo de la otra: el 4 contra el 6 se ve de un vistazo
    x0 = -BW / 2 + 44; E.texto(c, "regla irregular", x0, 66, 36, "bold", E.TEXTO, a); q = lim((t - tFi - 0.05) / 0.18)
    E.texto(c, "antes", x0, 150, 32, "semibold", E.GRIS, a); E.diez(c, x0 + 146, 94, BW - 226, 4, t, REG[0] - 0.04, a, cols=10, s=66, alto=88)
    if q > 0: E.texto(c, "al final", x0, 252 + 14 * (1 - q), 32, "semibold", E.GRIS, a * q); E.diez(c, x0 + 146, 196 + 14 * (1 - q), BW - 226, 6, t, REG[1] - 0.04, a * q, cols=10, s=66, alto=88)


R2 = E.Panel(PX, PY, PW, tAnt - 0.14, [(HOR[0][1] - 0.22, p_hormonas, [(0, 122), (HOR[1][1], 214), (HOR[2][1], 306)])]); R.graf(R2.t0, R2.t1 + 0.22, R2, mov=R2.mov)
RB = E.Panel(540, 372, BW, tYd - 0.06, [(tAnt - 0.02, p_regla, [(tAnt - 0.02, 206), (tFi, 310)])]); R.graf(RB.t0, RB.t1 + 0.22, RB, atras=True, mov=RB.mov)
tCu, tRec = T("cuando", "E5"), T("comer", "E5")
R3 = E.Panel(PX, PY, PW, tEse - 0.12, [(tCu - 0.05, lambda c, t, a: aro(c, t, a, 13 + 10 * suave((t - tRec + 0.05) / 1.25)), [(0, 462)])]); R.graf(R3.t0, R3.t1 + 0.22, R3, mov=R3.mov)
[R.ev(q[1] + 0.12, "interruptor") for q in HOR]; R.ev(REG[0], "pop")

# ================================================================ E6 · la nutricionista tiene razón: un mes de doce
r59 = V.reloj("E6"); c7 = CO["E7"]; o59 = R.ojos("IMG_4759", r59, c6, c7, 0.85); tRa, tNo, tTo, tYs, tFo, tYl = T("razón", "E6"), T("no", "E6"), T("todo", "E6"), T("y", "E6"), T("fotos", "E6"), T("y", "E6", 2)
j6 = R.toma("IMG_4759", c6, c7, [(c6, 1.95, o59, (540, 800), "suave"), (c6 + 0.40, 1.55, o59, (540, 850), "golpe"), (tRa - 0.08, 1.58, o59, (540, 850), "lineal"), (tRa + 0.22, 1.74, o59, (540, 850), "golpe"), (tNo - 0.05, 1.76, o59, (540, 850), "lineal"),
                            (tNo + 0.45, 1.36, o59, (540, 890), "suave"), (tTo - 0.05, 1.42, o59, (540, 890), "lineal"), (tTo + 0.28, 1.62, o59, (540, 890), "golpe"), (tYs + 0.15, 1.65, o59, (540, 890), "lineal"), (tYs + 0.65, 1.44, o59, (540, 890), "suave"), (c7, 1.54, o59, (540, 890), "lineal")], r59, margen=(4, 0))
R.transicion(fr(c6) - 4, 7, j5, j6, lambda a, b, p: C.barrido(a, b, p, -1, 7))
tNu, tNuX = c6 + 0.06, tNo - 0.04


def g_razon(c, t):
    e = res(t - tNu, 2.2, 0.68); k = sal(t, tNuX, 0.2)
    with E.puesta(c, 540, 385 - 560 * (1 - e) - 600 * k, 1, -4 * (1 - e)): E.tarjeta_frase(c, 890, E.icono_reel, "La nutricionista", [(w, -9) for w, _ in P_NUTRI], t, 50, True, tRa - 0.04)


R.graf(tNu, tNuX + 0.2, g_razon, mov=[(tNu, tNu + 0.34), (tNuX, tNuX + 0.2)])
tCa, tMe, tSu, tCaX = tNo + 0.08, T("competición", "E6") - 0.02, T("siguen", "E6") - 0.02, c7 - 0.02


def g_mes(c, t):                                                            # solo un mes tiene la foto… hasta que la copian en los demás
    e = res(t - tCa, 2.0, 0.70); k = sal(t, tCaX, 0.16); fo = {5: res(t - tMe, 3.0, 0.52) * (1 + 0.10 * math.sin(math.pi * lim((t - tFo) / 0.22)))}; pr = {5: res(t - tMe, 2.4, 0.8)}
    for i in range(6): fo[6 + i] = res(t - tSu - 0.115 * i, 3.4, 0.55)
    for i in [q for q in range(12) if q != 5]: pr[i] = 0.55 * math.sin(math.pi * lim((t - tTo - 0.045 * i) / 0.30))
    with E.puesta(c, 540, 415 - 640 * (1 - e) - 640 * k): E.calendario(c, 0, 0, 920, fo, pr)


R.graf(tCa, tCaX + 0.16, g_mes, atras=True)
R.ev(tFo, "camara")

# ================================================================ E7 · el otro estudio: no hay un número
c8 = CO["E8"]; IZ7 = (262, 800); x71, x72 = V.pieza("E7", 2)["t0"] - 0.05, V.pieza("E7", 4)["t0"] + 0.005      # ahí el crudo salta 16 y 8 s: corte de verdad, con otro plano (acelerarlo se ve roto)
r60, r60b, r60c = V.reloj("E7", 0, 2), V.reloj("E7", 2, 4), V.reloj("E7", 4); o60, o60b, o60c = R.ojos("IMG_4760", r60, c7, x71, 0.55), R.ojos("IMG_4760", r60b, x71, x72, 0.55), R.ojos("IMG_4760", r60c, x72, c8, 0.55)
tBu, tNi, tNum, tLo, tImp, tCu1, tMe1, tEn1, tRi, tPo1, tDos, tMis = T("partir", "E7"), T("ningún", "E7"), T("número", "E7"), T("lo", "E7"), T("importa", "E7"), T("cuánta", "E7"), T("menos", "E7"), T("entrenas", "E7"), T("riesgo", "E7"), T("por", "E7"), T("dos", "E7"), T("mismo", "E7")
tUna, tBi1, tCo1, tOt, tDes, tPorq, tHa = T("una", "E7"), T("bien", "E7"), T("come", "E7"), T("y", "E7", 2), T("desaparecida", "E7"), T("porque", "E7", 2), T("hambre", "E7")
R.toma("IMG_4760", c7, x71, [(c7, 1.18, o60, IZ7, "suave"), (tBu, 1.26, o60, IZ7, "lineal"), (tNum - 0.12, 1.36, o60, IZ7, "suave"), (tNum + 0.18, 1.52, o60, (262, 790), "golpe"), (x71, 1.54, o60, (262, 790), "lineal")], r60)
R.toma("IMG_4760", x71, x72, [(x71, 2.10, o60b, (530, 760), "suave"), (x71 + 0.34, 1.74, o60b, (520, 780), "golpe"), (tImp - 0.10, 1.77, o60b, (520, 780), "lineal"), (tImp + 0.30, 1.24, o60b, IZ7, "golpe"), (tMe1 - 0.10, 1.29, o60b, IZ7, "lineal"),
                              (tRi - 0.05, 1.42, o60b, IZ7, "suave"), (tRi + 0.25, 1.54, o60b, (262, 790), "golpe"), (x72, 1.56, o60b, (262, 790), "lineal")], r60b)
R.toma("IMG_4760", x72, c8, [(x72, 1.36, o60c, IZ7, "suave"), (x72 + 0.34, 1.20, o60c, IZ7, "golpe"), (tMis - 0.06, 1.25, o60c, IZ7, "lineal"), (tMis + 0.24, 1.44, o60c, (262, 790), "golpe"), (tUna - 0.05, 1.48, o60c, (262, 790), "lineal"), (tUna + 0.40, 1.22, o60c, IZ7, "suave"),
                             (tDes - 0.05, 1.32, o60c, IZ7, "lineal"), (tDes + 0.28, 1.48, o60c, (262, 790), "golpe"), (tHa - 0.63, 1.50, o60c, (262, 790), "lineal"), (tHa - 0.35, 1.68, o60c, (262, 775), "golpe"), (c8, 1.74, o60c, (262, 775), "lineal")], r60c)
RULETA = [22, 17, 25, 14, 19, 12, 21, 16, 24, 13, 18, 11, 20, 15]


def p_ruleta(c, t, a):                                                      # el porcentaje no se queda quieto en ninguno
    cy, r = 214, 142; k = max(t - tBu, 0) / 0.21; i = int(k); f = k - i; fin = t >= tNum - 0.03; v0, v1 = RULETA[i % 14], RULETA[(i + 1) % 14]; g = suave((f - 0.45) / 0.55); v = v0 + (v1 - v0) * g
    E.anillo(c, 0, cy, r, 32, v * (1 - suave((t - tNum + 0.05) / 0.2)), E.SALVIA, a=a); E.texto(c, "grasa para perder la regla", 0, cy + r + 68, 30, "semibold", E.GRIS, a, "centro")
    if not fin:
        c.save(); c.clipRect(E.skia.Rect.MakeXYWH(-130, cy - 62, 260, 124))
        for n, dy in ((v0, -118 * g), (v1, 118 * (1 - g))): E.texto(c, f"{n}", 34, cy + 38 + dy, 104, "bold", E.TEXTO, a, "der")
        c.restore(); E.texto(c, "%", 46, cy + 38, 52, "bold", E.SALVIA, a)
    else:
        with E.puesta(c, 0, cy, 0.4 + 0.6 * res(t - tNum + 0.03, 3.0, 0.42)): E.texto(c, "?", 0, 58, 164, "bold", E.ROJO, a, "centro")


def p_queda(c, t, a):
    x0, w = -PW / 2 + 38, PW - 76; cre = lambda t0, v: v * res(t - t0, 1.9, 0.75); c1 = cre(tImp + 0.05, 0.86) - 0.44 * suave((t - tMe1) / 0.55); c2 = cre(tImp + 0.30, 0.36) + 0.02 * suave((t - tEn1) / 0.3); c3 = max(c1 - c2, 0.05) if t > tCu1 + 0.05 else 0
    c3 *= res(t - tCu1 - 0.05, 2.2, 0.8) if t < tCu1 + 0.9 else 1; col = E.mezcla(E.SALVIA, E.ROJO, (0.34 - c3) / 0.2) if t > tMe1 else E.SALVIA
    E.texto(c, "lo que comes", x0, 62, 31, "semibold", E.TEXTO, a); E.barra(c, x0, 78, w, 32, c1, E.VERDE, a)
    E.texto(c, "lo que entrenas", x0, 162, 31, "semibold", E.TEXTO, a); E.barra(c, x0, 178, w, 32, c2, E.APAGADO, a); q = a * lim((t - tCu1) / 0.2); c.drawLine(x0, 240, x0 + w, 240, E.pintura(E.LINEA, q, 3))
    E.texto(c, "lo que le queda a tu cuerpo", x0, 290, 31 * (1 + 0.035 * math.sin(math.pi * lim((t - tRi) / 0.3))), "bold", E.mezcla(E.TEXTO, E.ROJO, (t - tRi) / 0.15), q); E.barra(c, x0, 306, w, 40, c3, col, q)


R4 = E.Panel(PX, PY, PW, x71 - 0.21, [(T("estudio", "E7"), p_ruleta, [(0, 462)])]); R.graf(R4.t0, R4.t1 + 0.22, R4, mov=R4.mov)


def p_dos(c, t, a):                                                         # el mismo abdomen, por dentro distinto
    lad = res(t - tBi1 + 0.42, 2.0, 0.75); ig = res(t - tMis, 3.0, 0.5) * (1 - suave((t - tBi1 + 0.45) / 0.2))      # primero al centro con un «=», después hacen lugar
    for i in range(2):
        y = 24 + 256 * i; e = res(t - (tDos + 0.02 + 0.16 * i), 2.8, 0.56); im = E.foto_torso(300, 330)
        with E.puesta(c, (-PW / 2 + 24 + 104) * lad, y + 116, 0.5 + 0.5 * e): E.foto(c, im, -104, -116, 208, 232, 20, a * lim(e * 3))
        ta = tBi1 - 0.25 if i == 0 else T("regla", "E7", 2) - 0.30; q = lim((t - ta) / 0.16) * a
        if q <= 0: continue
        n = (0.94 * res(t - tCo1 + 0.05, 1.3, 0.75) + 0.06) if i == 0 else 0.62 - 0.54 * suave((t - T("pasando", "E7")) / 0.8); k = 1.0 if i == 0 else 1 - res(t - tDes - 0.02, 3.2, 0.7)
        E.medidor(c, 118, y + 104, 66, n, q, E.mezcla(E.SALVIA, E.ROJO, (0.42 - n) / 0.25) if i else E.SALVIA); E.texto(c, "energía", 118, y + 142, 26, "semibold", E.GRIS, q, "centro"); E.interruptor_nombre(c, 34, y + 192, "regla", k, 46, 32, q)
        if i == 0: c.drawLine(20, 268, PW / 2 - 24, 268, E.pintura(E.LINEA, q, 3))
    if ig > 0.02: c.drawCircle(0, 268, 40 * ig, E.pintura(E.BLANCO, a)); c.drawCircle(0, 268, 33 * ig, E.pintura(E.SALVIA, a)); [c.drawLine(-13 * ig, 268 + dy * ig, 13 * ig, 268 + dy * ig, E.pintura(E.BLANCO, a, 6 * ig)) for dy in (-7, 7)]


R5 = E.Panel(PX, PY, PW, c8 - 0.24, [(tImp - 0.02, p_queda, [(0, 238), (tCu1 - 0.02, 376)]), (tPo1 + 0.10, p_dos, [(tPo1 + 0.10, 536)])]); R.graf(R5.t0, R5.t1 + 0.22, R5, mov=R5.mov)
R.ev(R5.t0 + 0.06, "aire"); R.ev(tBi1 - 0.2, "interruptor"); R.ev(tDes, "interruptor")

# ================================================================ E8 · el comentario también tiene razón: los doce meses
r61 = V.reloj("E8"); c9 = CO["E9"] - 0.30; o61 = R.ojos("IMG_4761", r61, c8, c9, 0.8); tRa8, tHay, tMa8, tPor = T("razón", "E8"), T("hay", "E8"), T("marcadas", "E8"), T("por", "E8")
R.toma("IMG_4761", c8, c9, [(c8, 3.2, (1225, 1920), (540, 980), "suave"), (c8 + 0.42, 1.50, o61, (540, 850), "golpe"), (tRa8 - 0.08, 1.54, o61, (540, 850), "lineal"), (tRa8 + 0.22, 1.72, o61, (540, 850), "golpe"), (tHay - 0.05, 1.74, o61, (540, 850), "lineal"),
                            (tHay + 0.45, 1.36, o61, (540, 890), "suave"), (tPor - 0.05, 1.48, o61, (540, 890), "lineal"), (tPor + 0.26, 2.20, o61, (540, 700), "golpe"), (c9, 2.28, o61, (540, 700), "lineal")], r61)
tC8, tC8x = c8 + 0.14, tHay - 0.04


def g_razon2(c, t):
    e = res(t - tC8, 2.0, 0.70); k = sal(t, tC8x, 0.2)
    with E.puesta(c, 440 + 100 * e, 1215 - 830 * e - 640 * k, 0.10 + 0.90 * e, 8 * (1 - e)): E.tarjeta_frase(c, 890, E.icono_globo, "El comentario", [(w, -9) for w, _ in P_COM], t, 50, True, tRa8 - 0.04)


R.graf(tC8, tC8x + 0.2, g_razon2, atras=True, mov=[(tC8, tC8 + 0.36), (tC8x, tC8x + 0.2)]); tK8, tK8x = tHay + 0.08, tPor - 0.02


def g_doce(c, t):
    e = res(t - tK8, 2.0, 0.70); k = sal(t, tK8x, 0.16); q = {i: res(t - tMa8 + 0.04 - 0.085 * i, 3.2, 0.55) for i in range(12)}
    with E.puesta(c, 540, 415 - 640 * (1 - e) - 640 * k): E.calendario(c, 0, 0, 920, q, {i: lim(v) for i, v in q.items()})


R.graf(tK8, tK8x + 0.16, g_doce, atras=True)
R.ev(tC8 + 0.04, "aire"); R.ev(tMa8, "papel", dur=0.5)

# ================================================================ E9 · la pizarra (los trazos quedan pegados al dibujo)
b63 = V.reloj("E9"); c10 = CO["E10"]; t91 = V.pieza("E9", 0)["t0"]; s91 = b63(t91 + 0.02)
r63 = lambda t: b63(t) if t >= t91 + 0.02 else float(np.interp(t, [c9 - 0.05, t91 + 0.02], [3.55, s91]))      # sube la pizarra en cámara rápida
o63 = R.ojos("IMG_4763", b63, t91, c10, 0.35); PZ = json.load(open(f"{DAT}/pizarra.json"))
tGe, tPi, _, tPe9, tDi, tHace, tYp, tNoA, tAb9, tLu, tHi, tEnt, tAb2, tYs9, tPoq = T("genética", "E9"), T("piernas", "E9"), T("caderas", "E9"), T("perdón", "E9"), T("dibujo", "E9"), T("hacer", "E9"), T("y", "E9", 3), T("no", "E9"), T("abdomen", "E9"), T("luego", "E9"), T("hipertrofia", "E9"), T("entrena", "E9"), T("abdomen", "E9", 2), T("y", "E9", 4), T("poquito", "E9")


def placa(t):
    """Afín del crudo (cuadro de referencia de la pizarra) al crudo en el instante t de salida."""
    x = (r63(t) - PZ["t0"]) * PZ["fps"]; i = int(np.clip(math.floor(x), 0, len(PZ["M"]) - 2)); f = min(max(x - i, 0.0), 1.0); return ((1 - f) * np.float64(PZ["M"][i]) + f * np.float64(PZ["M"][i + 1])).reshape(2, 3)


def en_pizarra(x, y):                                                       # ancla de cámara pegada a un punto de la pizarra
    return lambda t: tuple(placa(t) @ np.float64([x, y, 1]))


AMB, DIB, tFav = (1200, 1390), en_pizarra(1000, 2420), T("favorito", "E9")
R.toma("IMG_4763", c9, c10, [(c9, 1.20, (1250, 1800), (540, 900), "suave"), (c9 + 0.42, 1.44, AMB, (452, 600), "golpe"), (tFav - 0.08, 1.48, AMB, (452, 600), "lineal"), (tFav + 0.24, 1.60, AMB, (470, 580), "golpe"), (tGe - 0.10, 1.63, AMB, (470, 580), "lineal"), (tGe + 0.35, 1.76, AMB, (520, 560), "golpe"), (tPe9 - 0.05, 1.80, AMB, (520, 560), "lineal"),
                             (tDi + 0.20, 2.30, o63, (630, 365), "golpe"), (tHace - 0.20, 2.38, o63, (630, 365), "lineal"), (tHace + 0.18, 2.05, o63, (540, 600), "golpe"), (tYp - 0.10, 2.10, o63, (540, 600), "lineal"),
                             (tYp + 0.45, 1.58, AMB, (500, 575), "suave"), (tLu - 0.05, 1.66, AMB, (500, 575), "lineal"), (tLu + 0.50, 1.78, AMB, (345, 550), "suave"), (tHi - 0.05, 1.82, AMB, (345, 550), "lineal"), (tHi + 0.30, 2.00, AMB, (330, 500), "golpe"),
                             (tYs9 - 0.10, 2.04, AMB, (330, 500), "lineal"), (tYs9 + 0.45, 1.60, AMB, (452, 580), "suave"), (tPoq, 1.66, AMB, (452, 580), "lineal"), (tPoq + 0.35, 1.80, AMB, (420, 560), "suave"), (c10, 1.88, AMB, (420, 560), "lineal")], r63, mano=1.6)
VERDE_ROT = (92, 132, 60)
TRAZOS = [("genética", E.ovalo(1022, 2243, 148, 62, 1.10, -3), tGe - 0.06, 0.55, 7.0), ("piernas", E.ovalo(998, 2488, 58, 60, 1.12, 4), tPi, 0.60, 6.0), ("abdomen", E.flecha_mano(1118, 2366, 1034, 2398), tAb9, 0.40, 6.0),
          ("entreno", E.ovalo(1512, 2286, 172, 66, 1.10, 3), tHi - 0.04, 0.55, 7.0), ("marcado", E.ovalo(1518, 2418, 42, 40, 1.12, 5), tAb2 - 0.02, 0.40, 6.0)]
BAD = [("1", (880, 2222), T("1", "E9") - 0.05), ("2", (1318, 2262), tLu + 0.02)]


def g_tinta(x, t):
    M = placa(t); esc = W / x.v[2]; tapa = E.piel_encima(x.img)            # el brazo pasa por encima de la tinta
    for _, P, t0, d, g in TRAZOS:
        k = suave((t - t0) / d)
        if k <= 0: continue
        Q = P @ M[:, :2].T + M[:, 2]; E.tinta(x.img, [C.a_salida(q, x.v, x.g) for q in Q], k, VERDE_ROT, max(g * esc * 0.95, 2.0), tapa)
    with E.Capa(x.img, tapa) as c:
        for n, p, t0 in BAD:
            e = res(t - t0, 3.0, 0.5)
            if e > 0.01: q = C.a_salida(tuple(M @ np.float64([*p, 1])), x.v, x.g); s = esc / 0.8 * e; E.tarjeta(c, q[0] - 29 * s, q[1] - 29 * s, 58 * s, 58 * s, 29 * s, 1, E.SALVIA, 0.25, 8, 4); E.texto(c, n, q[0], q[1] + 13 * s, 38 * s, "bold", E.BLANCO, 1, "centro")


R.graf(T("1", "E9") - 0.10, c10, g_tinta, ctx=True)
for (n, P, t0, d, g), q in zip(TRAZOS, (5.24, 2.74, 1.42, 4.06, 2.96)): R.ev(t0, "rotulador", desde=q, dur=d + 0.03)      # q = pedazo del sonido con trazo de verdad

# ================================================================ E10 · sí, pero no como en la foto
r66 = V.reloj("E10"); c11 = CO["E11"]; o66 = R.ojos("IMG_4766", r66, c10, c11, 0.85); tSi, tSi2, tCo10, tDe10, tFz, tCm, tNo10, tEso, tSal = T("sí", "E10"), T("si", "E10"), T("comiendo", "E10"), T("despacio", "E10"), T("entrenando", "E10"), T("como", "E10"), T("no", "E10"), T("eso", "E10"), T("salida", "E10")
R.toma("IMG_4766", c10, c11, [(c10, 1.95, o66, (540, 740), "suave"), (c10 + 0.36, 1.50, o66, (540, 790), "golpe"), (tSi - 0.06, 1.64, o66, (540, 790), "lineal"), (tSi + 0.18, 2.35, o66, (540, 760), "golpe"), (tSi2 - 0.02, 2.38, o66, (540, 760), "lineal"),
                              (tSi2 + 0.36, 1.42, o66, (540, 910), "golpe"), (tCm - 0.06, 1.54, o66, (540, 910), "lineal"), (tCm + 0.30, 1.58, o66, (300, 770), "golpe"), (tNo10 - 0.05, 1.64, o66, (300, 770), "lineal"), (tNo10 + 0.20, 1.84, o66, (300, 770), "golpe"),
                              (tEso - 0.02, 1.86, o66, (300, 770), "lineal"), (tSal - 0.05, 1.92, o66, (300, 770), "lineal"), (tSal + 0.24, 2.10, o66, (540, 760), "golpe"), (c11, 2.14, o66, (540, 760), "lineal")], r66)


def g_si(c, t):
    e = res(t - tSi + 0.03, 3.0, 0.48); k = sal(t, tSi2 + 0.02, 0.14)
    with E.puesta(c, 850, 470, (1.9 - 0.9 * lim(e) if e < 1 else 1 + (e - 1) * 0.6) * (1 - k)): E.signo(c, 0, 0, 92, True)


R.graf(tSi - 0.03, tSi2 + 0.16, g_si, mov=[]); PIL = [("comiendo lo suficiente", tCo10), ("despacio", tDe10), ("entrenando fuerza", tFz)]; tPx = tCm - 0.12


def g_pildoras(c, t):
    k = sal(t, tPx, 0.2)
    for i, (n, t0) in enumerate(PIL):
        e = res(t - t0 + 0.05, 2.7, 0.58)
        if e > 0.01:
            with E.puesta(c, 540 - 760 * acel((t - tPx - 0.04 * i) / 0.2), 300 + 112 * i + 60 * (1 - e), 0.6 + 0.4 * e): E.pildora(c, 0, 0, n, 46, True, lim(e * 3), frena((t - t0 - 0.05) / 0.25, 2))


R.graf(tCo10 - 0.05, tPx + 0.28, g_pildoras, atras=True, mov=[(tPx, tPx + 0.28)]); tFo10, tCae = T("foto", "E10") - 0.10, tSal - 0.02
NOCHE = E.foto_torso(330, 380, 1.0, (46, 54, 42), E.ROJO)


def g_competi(c, t):                                                        # la foto de competición: ✗ y se cae
    e = res(t - tFo10, 2.8, 0.56); q = max(t - tCae, 0); g = 4 + 3.5 * math.sin(2 * math.pi * 1.1 * (t - tFo10)) * math.exp(-1.5 * (t - tFo10)) + 34 * q * q * 6
    with E.puesta(c, 780 + 40 * q, 640 + 5600 * q * q, 0.5 + 0.5 * e, g):
        E.foto_impresa(c, NOCHE, 330, 380, "competición", lim(e * 3)); s = res(t - tNo10 + 0.04, 3.2, 0.5)
        if s > 0:
            with E.puesta(c, 160, -210, 2.0 - lim(s) if s < 1 else 1 + (s - 1) * 0.6): E.signo(c, 0, 0, 62, False)


R.graf(tFo10, min(tCae + 0.62, c11 - 0.02), g_competi, atras=True, mov=[(tFo10, tFo10 + 0.2), (tCae, tCae + 0.7)])
[R.ev(q[1], "pop") for q in PIL]; R.ev(tFo10 + 0.02, "camara")

# ================================================================ E11 · la cuenta
r67 = V.reloj("E11"); c12 = CO["E12"]; o67 = R.ojos("IMG_4767", r67, c11, c12, 0.8); tVa, tPd, tPt, tCr, tCar = T("vas", "E11"), T("pero", "E11"), T("perdiste", "E11"), T("créeme", "E11"), T("carísimo", "E11"); IZ11 = (285, 770)
FIL = [("regla al día", T("bien", "E11")), ("duermes bien", T("bien", "E11", 2)), ("comes sin obsesión", T("comida", "E11")), ("no pasas frío", T("frío", "E11") - 0.05)]; tLi, tLiX = T("tienes", "E11") - 0.05, c12 - 0.02
ESC = [q for i, (_, t0) in enumerate(FIL) for q in ((t0 - 0.04, 1.35 + 0.11 * i, o67, IZ11, "lineal"), (t0 + 0.13, 1.44 + 0.11 * i, o67, IZ11, "golpe"))]      # un escalón de cámara por cada tilde
R.toma("IMG_4767", c11, c12, [(c11, 1.32, o67, IZ11, "suave")] + ESC + [(tVa - 0.06, 1.79, o67, IZ11, "lineal"), (tVa + 0.26, 1.42, o67, IZ11, "golpe"), (tPt - 0.02, 1.46, o67, IZ11, "lineal"), (tPt + 0.30, 1.66, o67, (285, 760), "golpe"), (tCr - 0.05, 1.70, o67, (285, 760), "lineal"),
                              (tCr + 0.42, 1.46, o67, IZ11, "suave"), (tCar - 0.08, 1.54, o67, IZ11, "lineal"), (tCar + 0.20, 1.98, o67, (270, 750), "golpe"), (c12, 2.04, o67, (270, 750), "lineal")], r67)


def g_lista(c, t):
    e = res(t - tLi, 2.1, 0.68); k = sal(t, tLiX, 0.18); fl = []
    for i, (n, t0) in enumerate(FIL):
        tx = tPt + 0.10 + 0.17 * i; g = suave((t - tx) / 0.22); mal = g > 0.5; fl.append((n, res(t - tLi - 0.12 - 0.06 * i, 2.6, 0.7), None if t < t0 - 0.02 else (not mal), frena((t - t0 + 0.02) / 0.22, 2) if not mal else 1.0, g if g < 0.5 else 1 - g))
    rec = suave((t - tCr + 0.05) / 0.4); tot = ("total", "€€€€", lim((t - tCar + 0.03) / 0.14)); tem = 7 * math.sin(2 * math.pi * 8 * (t - tCar)) * math.exp(-7 * (t - tCar)) if t > tCar else 0
    with E.puesta(c, 785 + 640 * (1 - e) + 700 * k + tem, 640, 1, 5 * (1 - e)): E.lista(c, 0, 0, 510, fl, "tu cuerpo", 84, 36, 1.0, tot, rec)


R.graf(tLi, tLiX + 0.02, g_lista, atras=True, mov=[(tLi, tLi + 0.36), (tLiX, tLiX + 0.18)])
[R.ev(q[1], "interruptor") for q in FIL]; R.ev(tPt + 0.69, "interruptor"); R.ev(tCr + 0.10, "papel", dur=0.5)

# ================================================================ E12 · cierre: la foto de Amy, el comentario y Seguir
r76 = V.reloj("E12"); fin = V.dur; o76 = R.ojos("IMG_4776", r76, c12, fin, 0.8); tHi12, tCo12, tAb12, tTe, tGu = T("como", "E12"), T("comenta", "E12"), T("abdomen", "E12", 2), T("te", "E12"), T("guía", "E12"); F_SEG = fr(T("ya", "E12")) - CARD.TAP
R.toma("IMG_4776", c12, fin, [(c12, 1.80, o76, (540, 760), "suave"), (c12 + 0.36, 1.46, o76, (540, 790), "golpe"), (tHi12 - 0.25, 1.54, o76, (540, 790), "lineal"), (tHi12 + 0.15, 1.58, o76, (300, 780), "golpe"), (tCo12 - 0.08, 1.62, o76, (300, 780), "lineal"),
                              (tCo12 + 0.32, 1.66, o76, (540, 680), "golpe"), (tAb12 - 0.05, 1.70, o76, (540, 680), "lineal"), (tAb12 + 0.26, 1.92, o76, (540, 670), "golpe"), (tTe, 1.94, o76, (540, 670), "lineal"), (tTe + 0.55, 1.52, o76, (540, 720), "suave"), (fin, 1.72, o76, (540, 700), "lineal")], r76)
_s = PNG("IMG_4647.PNG"); AMY = E.imagen(cv2.resize(_s[880:1905, 215:1115], (675, 769), interpolation=cv2.INTER_AREA)); tAm, tAmX = tHi12 - 0.10, tCo12 - 0.10


def g_amy(c, t):
    e = res(t - tAm, 2.6, 0.58); k = sal(t, tAmX, 0.2)
    with E.puesta(c, 785 + 620 * k, 650, 0.45 + 0.55 * e, 4 + 7 * (1 - e) + 8 * k): E.foto_impresa(c, AMY, 380, 433, None, lim(e * 3), 18)


R.graf(tAm, tAmX + 0.2, g_amy, atras=True); AV = E.imagen(cv2.imread(f"{S}/v1/avatar.png")[..., :3]); tBa, tBaX = tCo12 - 0.02, tTe + 0.02


def g_caja(c, t):                                                           # escribe «abdomen» y lo publica
    e = res(t - tBa, 2.4, 0.66); n = int(np.clip((t - tAb12 + 0.30) / 0.075, 0, 7)); k = sal(t, tBaX, 0.2); ap = 0.05 * math.sin(math.pi * lim((t - tBaX + 0.16) / 0.16))
    with E.puesta(c, 540, 1070 + 130 * (1 - e) - 210 * k, (0.7 + 0.3 * e) * (1 - ap) * (1 - 0.25 * k)): E.barra_comentario(c, 0, 0, 900, AV, "abdomen"[:n], (t * 1.8) % 1 < 0.55 or n < 7, lim(e * 3) * (1 - k), lim(n / 3))


R.graf(tBa, tBaX + 0.2, g_caja); tDm, tDmX = tGu - 0.12, F_SEG / FPS - 0.06


def g_guia(c, t):                                                           # la respuesta: le llega la guía
    e = res(t - tDm, 2.5, 0.62); k = sal(t, tDmX, 0.18); w, h = 470, 132
    with E.puesta(c, 540, 1062 + 90 * (1 - e) - 40 * k, 0.6 + 0.4 * e):
        a = lim(e * 3) * (1 - k); E.tarjeta(c, -w / 2, -h / 2, w, h, 40, 0.98 * a, sombra=0.3 * a); c.save(); q = E.skia.Path(); q.addCircle(-w / 2 + 66, 0, 40); c.clipPath(q, doAntiAlias=True); E.foto(c, AV, -w / 2 + 26, -40, 80, 80, 0, a); c.restore()
        x0 = -w / 2 + 132; c.drawRRect(E.skia.RRect.MakeRectXY(E.skia.Rect.MakeXYWH(x0, -36, 58, 72), 10, 10), E.pintura(E.SALVIA, a)); [c.drawLine(x0 + 14, -14 + 15 * i, x0 + (44 if i < 2 else 32), -14 + 15 * i, E.pintura(E.BLANCO, a, 5)) for i in range(3)]
        E.texto(c, "Aquí tienes", x0 + 78, -5, 34, "semibold", E.TEXTO, a); E.texto(c, "tu guía", x0 + 78, 33, 34, "bold", E.SALVIA_OSC, a)


R.graf(tDm, tDmX + 0.18, g_guia); _av = cv2.imread(f"{S}/v1/avatar.png")
R.graf(F_SEG / FPS, fin + 1, lambda x, t: CARD.dibujar(x.img, x.f - F_SEG, _av, cy=1490), ctx=True)
R.ev(tAm + 0.02, "camara"); R.ev(tBaX - 0.08, "toque"); R.ev(tDm + 0.06, "pop"); R.ev(F_SEG / FPS, "seguir"); R.ev((F_SEG + CARD.TAP) / FPS, "toque"); R.ev(c6, "barrido"); R.ev(c12, "aire")

# ================================================================ subtítulos
B3 = {"base": D.Y_LINEA + 86}; B9 = {"base": 975}                                # pasillo: la cara es más grande; pizarra: sobre la remera, sin tapar ni la cara ni el dibujo
R.frases(["en este reel", "la nutricionista dice que", "[no se puede estar marcada todo el año]", "y que si ven", "a alguien así", "es porque se tomó fotos", "en un momento determinado", "y luego | ~la siguió subiendo", "pero entré", "a los comentarios",
          "y una chica le puso", "[Jousfit está marcada todo el año]", "es una influencer fitness", "que casi todos conocemos", "pero entonces", "¿cuál de las dos | *tiene razón?",
          "en parte | *las dos", "pero veamos mejor", "qué es lo que dice", "la ciencia", "con {estos} {estudios}"]
         + [(q, B3) for q in ("tu cuerpo no ve la grasa", "como algo feo", "la ve como | *gasolina guardada", "entonces cuando comes", "suficiente", "y tienes reservas", "tu cerebro está | ~tranquilo", "hay energía", "todo bien", "y mantienes | ~encendido todo", "también tu regla", "y tus hormonas")]
         + ["pero si comes súper poco", "y entrenas mucho", "tu cuerpo lo interpreta | *como escasez", "y apaga todo", "lo que no es necesario", "para sobrevivir", "y lo primero", "que se va a apagar | *es la regla", "porque en ese momento", "para tu cuerpo", ("un embarazo | ~es peligroso", {"hasta": tW + 0.20}),
            "esto es lo que se vio", "en un estudio | ~en Finlandia", "siguieron a | *27 mujeres", "que se preparaban", "para competir en fitness", "comían súper poco", "y entrenaban muchísimo", "para estar lo más", "marcadas posible", "el día de la competencia", "en menos de | *5 meses", "bajaron del {23} {%} de grasa", "al {13} {%} de grasa", "*¿qué pasó?",
            "le bajaron los estrógenos", "le bajó la hormona", "que le dice al cerebro", "cuánta grasa", "tienes guardada", "y le bajó una hormona", "de la tiroides", "antes {4} de cada {10}", "tenían la regla irregular", "al final | *6 de cada 10", "y después de la competencia", "cuando volvieron a comer", "recuperaron | ~la grasa perdida", "ese nivel", "*no lo pudieron mantener",
            "en esto la nutricionista | *tiene razón", "no se puede tener", "ese abdomen", "de competición marcado", "{todo} {el} {año}", "y sí, muchas", "hacen fotos", "en ese momento", "y luego las siguen | ~subiendo después",
            "pero otro estudio buscó", "a partir de qué porcentaje", "de grasa se pierde la regla", "y no encontró | *ningún número", "lo que encontró es que", "lo que importa es", "~cuánta energía", "le dejas a tu cuerpo", "cuanto menos comes", "para lo que entrenas", "*más riesgo tienes",
            "por eso dos mujeres", "pueden tener | *el mismo abdomen", "una estar bien", "porque come suficiente", "y la otra tiene la regla", "desaparecida", "porque llegó ahí | *pasando hambre",
            "y aquí la del comentario | *tiene razón", "hay mujeres que pueden", "estar marcadas todo el año", "y estar bien", "por | *dos razones"]
         + [(q.split("|corta")[0], dict(B9, hasta=V.fin("hacer", "E9") + 0.04) if "|corta" in q else B9) for q in ("*razón número 1", "cada cuerpo tiene", "un sitio favorito", "donde almacenar la grasa", "y aquí es donde entra | ~la genética", "hay cuerpos que quieren", "almacenar más grasa", "en piernas y caderas", "perdón el dibujo", "esto fue lo mejor", "que pude hacer|corta", "y pues se les | ~marca antes", "porque no acumulan", "tanta grasa en el abdomen",
                              "luego está la que", "~lo hipertrofia", "porque entrena con peso", "el abdomen", "y se le | *marca antes", "aunque tenga un poquito", "de grasa por encima")]
         + ["entonces ¿se puede estar | ~marcada todo el año?", "*sí", "si llegas ahí", "[comiendo lo suficiente]", "[despacio]", "[y entrenando fuerza]", "¿como en la foto", "de competición?", "*no", "eso sí que tiene", "una | *fecha de salida",
            "entonces si tienes", "tu regla bien", "duermes bien", "no piensas en comida", "todo el día", "y no te estás muriendo", "de frío", "*vas bien", "pero si perdiste | ~todo eso", "créeme que ese abdomen", "te está saliendo | *carísimo",
            "así que si quieres", "marcar el abdomen", "de forma saludable", "como {lo} {hice} {yo}", "comenta la palabra | *abdomen", "y te paso una", "{guía} {gratuita}", "para que puedas comenzar", "desde ya"])
R.aclarar_ev(0.34)                                                              # pocos sonidos: si dos caen juntos queda el más importante

# ================================================================ salida
R.main(ARG, os.path.abspath(__file__), [S, KIT, VER], f"{OUT}/AMY_T2_video8_{VER}_master.mp4", WB, f"{S}/v8/voz/voz.wav", f"{S}/sfx/wav", KIT, {"clave": -17, "pop": -21, "barrido": -18, "seguir": -15, "toque": -14})
