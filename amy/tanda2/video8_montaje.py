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
R.toma("IMG_4740", 0, t_y, [(0.0, 3.0, (790, 2110), (540, 940), "suave"), (0.55, 1.72, o40, (560, 800), "golpe"), (t_y, 1.82, o40, (560, 800), "lineal")], r40)
r44 = V.reloj("E1"); o44 = R.ojos("IMG_4744", r44, t_y, CO["E2"], 0.75)
tF, tL, tP, tCh, tI, tPe, tC = T("tomó", "E1"), T("luego", "E1"), T("pero", "E1"), T("chica", "E1"), T("es", "E1", 2), T("pero", "E1", 2), T("cuál", "E1")
R.toma("IMG_4744", t_y, CO["E2"], [
    (t_y, 1.66, o44, (540, 700), "suave"), (tF - 0.42, 1.70, o44, (540, 700), "lineal"), (tF + 0.02, 1.64, o44, (330, 720), "golpe"), (tP - 0.10, 1.70, o44, (330, 720), "lineal"),
    (tP + 0.26, 2.10, o44, (540, 640), "golpe"), (tCh - 0.25, 2.14, o44, (540, 640), "lineal"), (tCh + 0.25, 1.62, o44, (540, 810), "suave"), (tI - 0.05, 1.67, o44, (540, 810), "lineal"),
    (tI + 0.33, 1.66, o44, (315, 740), "golpe"), (tPe - 0.16, 1.72, o44, (315, 740), "lineal"), (tPe + 0.26, 1.55, o44, (540, 810), "golpe"), (tC - 0.02, 1.57, o44, (540, 810), "lineal"),
    (tC + 0.30, 1.80, o44, (540, 850), "golpe"), (CO["E2"], 1.86, o44, (540, 850), "lineal")], r44)

P_NUTRI = palabras("no se puede estar marcada todo el año", "E1"); P_COM = palabras("Jousfit está marcada todo el año", "E1")
tN, tNx = 0.50, t_y - 0.10


def g_nutri(c, t):                                                          # sale del teléfono y se escribe con su voz
    e = res(t - tN, 2.0, 0.72); k = sal(t, tNx, 0.2)
    with E.puesta(c, 430 + 110 * e, 1165 - 780 * e - 640 * k, 0.10 + 0.90 * e, -9 * (1 - e)):
        E.tarjeta_frase(c, 890, E.icono_reel, "La nutricionista", P_NUTRI, t, 50); a = lim((P_NUTRI[0][1] - t) / 0.12) * lim((t - tN - 0.25) / 0.15)
        if a > 0: puntitos(c, -390, 22, t, a)


R.graf(tN, tNx + 0.2, g_nutri, mov=[(tN, tN + 0.4), (tNx, tNx + 0.2)])
FOTOS = [("enero", tF + 0.04, 0, 0, 5), ("marzo", T("siguió", "E1") - 0.04, 16, 12, -6), ("junio", T("subiendo", "E1") - 0.04, -10, 26, 3.5), ("octubre", T("subiendo", "E1") + 0.30, 8, 40, -3)]
tFx = tP - 0.14


def g_fotos(c, t):                                                          # la misma foto, publicada una y otra vez
    im = E.foto_torso(320, 360); k = sal(t, tFx, 0.24)
    for i, (mes, t0, dx, dy, g) in enumerate(FOTOS):
        if t < t0: continue
        e = res(t - t0, 2.8, 0.60) if i else res(t - t0, 3.0, 0.55); q = lim((t - t0) / 0.08); s = (0.55 + 0.45 * e) if i == 0 else 1.32 - 0.32 * e
        with E.puesta(c, 775 + dx, 715 + dy - (0 if i == 0 else 90 * (1 - min(e, 1))) + 1300 * k, s, g + (9 if i % 2 else -9) * (1 - e) + 14 * k * (1 if i % 2 else -1)): E.foto_impresa(c, im, 320, 360, mes, q)


R.graf(tF, tFx + 0.24, g_fotos, atras=True, mov=[(t0, t0 + 0.2) for _, t0, *_ in FOTOS] + [(tFx, tFx + 0.24)])
tCo = tCh - 0.06; tCox = tI - 0.03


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
R.ev(tN, "aire"); R.ev(tF, "camara"); [R.ev(q[1] + 0.05, "papel") for q in FOTOS[1:]]; R.ev(tCo + 0.03, "pop"); R.ev(tPo + 0.05, "aire"); R.ev(tD0 + 0.05, "pop"); R.ev(tD0 + 0.17, "pop"); R.ev(tDm, "pop")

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


R.graf(tEs - 0.06, c3, g_hojas, atras=True, par=0.0, mov=[(tEs - 0.06, c3)]); R.ev(tEs - 0.02, "papel"); R.ev(T("estudios", "E2") - 0.02, "papel"); R.ev(c3, "barrido")

# ================================================================ E3 y E4 · el tablero: reservas llenas, todo encendido / escasez, se apaga
r05 = V.reloj("E3"); c4, c5 = CO["E4"], CO["E5"]; o05 = R.ojos("3005DE41", r05, c3, c4, 0.75); tG, tEn, tEnc = T("gasolina", "E3"), T("entonces", "E3"), T("encendido", "E3")
R.toma("3005DE41", c3, c4, [(c3, 1.40, o05, (540, 735), "suave"), (c3 + 0.38, 1.02, o05, (540, 735), "golpe"), (tG - 0.05, 1.05, o05, (540, 735), "lineal"), (tG + 0.27, 1.14, o05, (540, 705), "golpe"), (tEn, 1.16, o05, (540, 705), "lineal"),
                            (tEn + 0.5, 1.02, o05, (540, 740), "suave"), (tEnc - 0.05, 1.06, o05, (540, 740), "lineal"), (tEnc + 0.28, 1.15, o05, (540, 705), "golpe"), (c4, 1.17, o05, (540, 705), "lineal")], r05, mano=3.0)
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
    with E.puesta(c, 540, 372 - 260 * (1 - min(e, 1)) - 560 * k, 0.7 + 0.3 * e): E.tablero(c, 0, 0, lim(niv), est, ap, t, aviso=av)


R.graf(tG - 0.06, tTx + 0.2, g_tablero, atras=True)


def g_oscuro(x, t):                                                         # «apaga»: se baja la luz de la cocina, ella queda iluminada
    d = 0.62 * suave((t - tAp + 0.02) / 0.14) * (1 - suave((t - tPq + 0.05) / 0.35))
    if d > 0.01: x.img[:] = (x.img.astype(np.float32) * (1 - d * (1 - x.m[..., None]))).astype(np.uint8)


R.graf(tAp - 0.02, tPq + 0.32, g_oscuro, atras=True, ctx=True, z=-1)
R.ev(tG - 0.04, "pop"); [R.ev(q, "interruptor") for q in list(ON.values()) + [tAp] + list(OFF.values())]; R.ev(c5, "barrido")
