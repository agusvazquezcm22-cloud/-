#!/usr/bin/env python3
"""Amy · Tanda 2 · video 10 v03: «Cada vez que haces dieta le pasa algo a tu metabolismo» (por qué se recupera el peso; Yandy, 4 meses).

Uso: python3 -I video10_montaje.py <carpeta_trabajo> <kit> <version> [--hoja a,b,paso | --t a,b,c] [--tramo a b salida] [--par n] [--control]
     antes de renderizar, una sola vez: ... --mates --rvm <rvm_mobilenetv3_fp32.onnx>      (recortes de cine, amy_mate.py)
  <carpeta_trabajo>/v10/raw  crudos de la carpeta «10.» del Drive + clips suyos de stock (la lista está en SUYOS) y las dos fotos de la clienta
  <carpeta_trabajo>/film     burn1..4.mov, los quemados de película de NXT; film/ov: burn35mm, leakspack y particulas02 (film overlays de NXT) · v10/voz/voz.wav (medir/voz_crudos.py)
  video10_datos/ (junto a este script): piezas de voz, palabras con tiempos, caras y paredes
Salida: <carpeta_trabajo>/out/AMY_T2_video10_<version>_master.mp4

Línea nueva (Agus, 29 y 30/12), la misma del video 9: Amy siempre en el centro, zooms suaves hacia adentro y hacia afuera, toma suya por
encima de la voz (su compra, su comida, ella), película de verdad encima (polvo, grano y una luz distinta en cada corte; el quemado, solo
entre temas) y la clienta GRANDE y por detrás de ella. Sin la balanza de la v01.
Dos líneas que llenan la pared de punta a punta y pasan por detrás de ella cuentan la idea: el latido (lo que gasta tu cuerpo: late
fuerte, se debilita con la dieta) y el peso (baja, vuelve y se pasa de donde empezó; con la dieta siguiente, otra vez)."""
import sys, os, json, math, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_camara as C, amy_escena as E, amy_seguir as CARD, amy_reel as M
from amy_reel import fr, FPS, W, H

ARG = sys.argv[4:]; AQUI = os.path.dirname(os.path.abspath(__file__)); DAT = f"{AQUI}/video10_datos"; WB = f"{S}/v10/w"; OUT = f"{S}/out"; os.makedirs(OUT, exist_ok=True)
SUYOS = {4040: "yogur ligero al carro", 5792: "espejo: marca bíceps y sonríe", 4032: "huevos en el carro casi vacío", 4055: "chocolate", 4058: "carro lleno", 2856: "bizcocho de frutos rojos", 8755: "espejo: terminó de entrenar"}
C.ESPEJO |= {f"IMG_{n}" for n in (5010, 5013, 5015, 5018, 5019)}             # grabados espejados: se dan vuelta. IMG_5020 no: así «de esto» señala a la izquierda y «a esto» a la derecha
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf", "bold": f"{KIT}/fuentes/Montserrat-Bold.ttf"}
V = M.Voz(f"{DAT}/palabras.json"); CA = M.Caras(f"{DAT}/caras.json"); T = V.t; FIN = V.fin
for q in CA.d["IMG_5020"]["cara"]: q[0], q[2], q[4] = 2160 - q[0], 2160 - q[2], 2160 - q[4]      # las caras se midieron con el video dado vuelta
R = M.Reel(V, CA, f"{S}/v10/raw", FU, mano=1.6); R.dir_mate, R.dir_film = f"{S}/v10/mates", f"{S}/film"; R.broll = M.Caras(f"{DAT}/caras_broll.json")
[R.pared(f"IMG_{n}", f"{DAT}/pared_{n}.npz") for n in (5015, 5020)]                                  # manchas de óxido del cartel que hubo en esa pared (medir/pared.py, orden en video10_datos/paredes.sh)
c2, c3, c4, c5, c6 = [V.corte(f"E{i}") for i in range(2, 7)]; fin = V.dur
res, lim, suave, frena, acel, sk = E.resorte, E.lim, E.suave, E.frena, E.acelera, E.skia
PNG = lambda n: cv2.imread(f"{S}/v10/raw/{n}")
cu = lambda t: fr(t) / FPS - 0.001                                       # el primer cuadro de la toma que empieza en t (ni uno antes: ahí todavía está la toma anterior)
corte = lambda e, n: V.pieza(e, n)["t0"] + M.XF / 2                           # empalme dentro de una escena
VERDE_PARED = (51, 71, 42)


def habla(clip, t0, t1, reloj, nombre, *k, mezcla=0.92, s=12, **kw):
    """Toma hablada con ella siempre en el medio: k = (t, zoom, alto de los ojos en pantalla[, curva]); la cámara acompaña la cara."""
    o = R.ojos(clip, reloj, t0, t1, mezcla, s); return R.toma(clip, t0, t1, [(q[0], q[1], o, (540, q[2]), q[3] if len(q) > 3 else "suave") for q in k], reloj, nombre, **kw)


def suya(clip, t0, t1, src, vel, nombre, *k, **kw):
    """Clip suyo por encima de la voz: k = (t, zoom, punto del crudo que queda en el centro (o dónde), [en, curva])."""
    return R.toma(clip, t0, t1, [(q[0], q[1], q[2], q[3] if len(q) > 3 else (540, 960), q[4] if len(q) > 4 else "lineal") for q in k], src if callable(src) else C.reloj_fijo(t0, src, vel), nombre, mano=0, **kw)


def curva(negro, blanco=255, g=1.0, bgr=(1, 1, 1)):
    """Color de un clip: saca la bruma del lente (negro, blanco), aclara (g < 1) y corrige la dominante (potencia por canal, B G R)."""
    x = np.clip((np.arange(256) - negro) / (blanco - negro), 0, 1); return np.uint8(np.round(np.stack([x ** (g * q) * 255 for q in bgr], 1)))


# ---------------------------------------------------------------- las dos líneas
CLARO, GRISLINEA = (226, 238, 203), (214, 217, 206)


def trazo(c, q, col, a=1.0, an=13, sombra=0.55):
    """Un trazo claro con borde verde oscuro: se lee igual sobre la pared clara y sobre las máquinas."""
    c.drawPath(q, E.pintura(VERDE_PARED, sombra * a, an + 11)); c.drawPath(q, E.pintura(col, a, an))


ONDA = ((-92, 19, 0.12), (-23, 8, -0.13), (0, 10.5, 1.0), (22, 9, -0.27), (112, 30, 0.23))      # la forma de un latido (posición, ancho, alto)


def latidos(barridos, y=862, alto=238, vel=900, x0=-60):
    """El pulso: un punto cruza la pared de lado a lado y deja la línea; cada latido cae en su palabra. barridos = [(t0, [(t, fuerza)], [(t, alto, ancho)])]:
    latidos y respiraciones (una loma ancha y suave). Lo ya dibujado se va apagando y la pasada siguiente lo borra."""
    B = []
    for t0, la, lo in barridos: B.append((t0, [(x0 + vel * (t - t0), f) for t, f in la], [(x0 + vel * (t - t0), h, w) for t, h, w in lo]))

    def fn(c, t):
        for i, (t0, la, lo) in enumerate(B):
            if t < t0: continue
            cab = x0 + vel * (t - t0); desde = x0 if i + 1 >= len(B) or t < B[i + 1][0] else x0 + vel * (t - B[i + 1][0]) + 70; hasta = min(cab, W + 40)
            if hasta - desde < 8: continue
            xs = np.arange(desde, hasta + 2.5, 2.5); f = np.zeros_like(xs); g = np.ones_like(xs)
            for xb, fu in la:
                d = xs - xb; f += fu * alto * sum(h * np.exp(-((d - p) / s) ** 2 / 2) for p, s, h in ONDA)
            for xc, h, w in lo: f += h * np.exp(-((xs - xc) / w) ** 2 / 2)
            q = sk.Path(); q.moveTo(float(xs[0]), float(y - f[0])); [q.lineTo(float(a), float(y - b)) for a, b in zip(xs[1:], f[1:])]
            fu = float(np.interp(cab, [a for a, _ in la] or [0], [b for _, b in la] or [1])); col = E.mezcla(GRISLINEA, CLARO, (fu - 0.25) / 0.6)
            for cc, a, an in ((VERDE_PARED, 0.55, 23), (col, 1.0, 12)):
                p = E.pintura(cc, 1.0, an); k = lambda v: sk.Color(*[int(round(z)) for z in cc], int(255 * a * v)); p.setShader(sk.GradientShader.MakeLinear([sk.Point(cab - 1250, 0), sk.Point(cab, 0)], [k(0.0), k(0.16), k(0.80), k(1.0)], [0.0, 0.44, 0.76, 1.0])); c.drawPath(q, p)
            if cab < W + 30: yc = float(y - f[-1]); c.drawCircle(cab, yc, 21, E.pintura(VERDE_PARED, 0.55)); c.drawCircle(cab, yc, 14, E.pintura(E.BLANCO))
    return fn


def rotulo(c, s, x, y, e=1.0):
    """Etiqueta clara con letra verde: se lee sobre pared y sobre máquinas."""
    if e <= 0: return
    w = E.ancho(s, 44, "semibold") + 60; k = 0.7 + 0.3 * res(e * 0.35, 2.4, 0.7) if e < 1 else 1.0
    with E.puesta(c, x + w / 2, y, k): E.tarjeta(c, -w / 2, -37, w, 74, 37, 0.98 * e, E.TARJETA, 0.32 * e, 20, 10); E.texto(c, s, 0, 15, 44, "semibold", E.SALVIA_OSC, e, "centro")


def peso(P, y0, claves, rot=None, exceso=None):
    """«Tu peso»: una sola línea gigante contra la altura de donde partió (rayitas), sin números: es un esquema. P = puntos; claves = [(t, x)] por dónde va la punta;
    exceso = [(x0, x1, t)]: lo que quedó por encima de la partida se pinta desde t."""
    q = E._curva(P); pm = sk.PathMeasure(q, False); L = pm.getLength(); X = np.array([pm.getPosTan(L * i / 600)[0].x() for i in range(601)]); kt = [a for a, _ in claves]; kx = [float(np.interp(b, X, np.arange(601) / 600)) for _, b in claves]

    def fn(c, t):
        e = lim((t - kt[0] + 0.12) / 0.3); k = float(np.interp(t, kt, kx))
        for i in range(34):
            x = -20 + 34 * i; a = lim(e * 5 - i * 0.12)
            if a > 0: c.drawLine(x, y0, x + 17, y0, E.pintura(VERDE_PARED, 0.42 * a, 12)); c.drawLine(x, y0, x + 17, y0, E.pintura(E.BLANCO, 0.95 * a, 5))
        s = sk.Path(); pm.getSegment(0, L * k, s, True); pos, _ = pm.getPosTan(L * k)
        for xa, xb, te in exceso or ():
            a = suave((t - te) / 0.35)
            if a <= 0 or pos.x() <= xa: continue
            z = sk.Path(s); z.lineTo(pos.x(), y0); z.lineTo(P[0][0], y0); z.close(); c.save(); c.clipRect(sk.Rect.MakeLTRB(xa, -200, xb, y0 - 3)); c.drawPath(z, E.pintura((231, 178, 120), 0.72 * a)); c.restore()
        trazo(c, s, CLARO, 1.0, 15); c.drawCircle(pos.x(), pos.y(), 25, E.pintura(VERDE_PARED, 0.6)); c.drawCircle(pos.x(), pos.y(), 17, E.pintura(E.BLANCO))
        if rot: rotulo(c, *rot[:3], e if len(rot) < 4 else lim((t - rot[3]) / 0.3))
    return fn


# ================================================================ E1 · le pasa algo a tu metabolismo
r10 = V.reloj("E1"); tDie, tA1, tMet, tNad = T("dieta", "E1") - 0.08, T("a", "E1") + 0.02, T("metabolismo", "E1"), T("nadie", "E1")
habla("IMG_5010", 0, tDie, r10, "E1a", (0.0, 1.62, 700), (tDie, 2.05, 700, "lineal"))
r40 = C.reloj_fijo(tDie, 0.22, 1.0); P40 = C.Pista.de_claves([(0.0, 1110, 1920), (0.3, 1150, 1950), (0.8, 1200, 2090), (1.3, 990, 2330), (1.8, 900, 2230), (2.4, 830, 2010)]).suave(10)
suya("IMG_4040", tDie, tA1, r40, 1, "yogur", (tDie, 1.46, lambda t: P40(r40(t)), (540, 640)), (tA1, 1.62, lambda t: P40(r40(t)), (540, 640)))
j1 = habla("IMG_5010", tA1, c2, r10, "E1c", (tA1, 1.95, 700), (tA1 + 0.95, 1.26, 735), (tNad + 0.10, 1.28, 735, "lineal"), (c2, 1.86, 700))
R.recorte(j1, tA1, c2)
R.graf(cu(tA1), c2, latidos([(tA1 - 0.02, [(tMet + 0.14, 1.0), (tNad + 0.05, 1.0)], []), (tA1 + 1.28, [(tA1 + 1.58, 1.0), (tA1 + 2.30, 0.9)], [])]), atras=True, mov=[]); R.ev(tMet + 0.14, "latido", db=-4); R.ev(tNad + 0.05, "latido", db=-6)

# ================================================================ E2 · gastas por estar viva
r13 = V.reloj("E2"); tSim, tQue, tCor, tLat, tRes, tEtc = T("simplemente", "E2") - 0.04, T("que", "E2") - 0.03, T("corazón", "E2"), T("lata", "E2"), T("respirar", "E2"), T("etc", "E2")
BRUMA = curva(30, 246, 0.90)
habla("IMG_5013", c2, tSim, r13, "E2a", (c2, 1.34, 740), (tSim, 1.62, 710, "lineal"))
suya("IMG_5792", tSim, tQue, 16.15, 1.0, "sonrie", (tSim, 1.62, (1000, 1790), (540, 640)), (tQue, 1.92, (1000, 1790), (540, 600)), lut=BRUMA)
j2 = habla("IMG_5013", tQue, c3, r13, "E2c", (tQue, 2.05, 700), (tQue + 0.90, 1.46, 720), (tRes, 1.47, 720, "lineal"), (c3, 1.72, 705))
R.recorte(j2, tQue, c3); L1, L2 = tQue + 0.29, tQue + 0.95
R.graf(cu(tQue), c3, latidos([(tQue - 0.02, [(L1, 1.0), (L2, 1.0)], []), (tRes - 0.10, [(tRes + 0.80, 0.9)], [(tRes + 0.24, 120, 92)])]), atras=True, mov=[])
R.ev(L1, "latido"); R.ev(L2, "latido", db=-1)

# ================================================================ E3 · comes poquito: se va el peso y se va el músculo
r15 = V.reloj("E3"); tPie, tPer, tEmp, tCo3 = T("pierdes", "E3") - 0.04, T("pero", "E3") - 0.04, T("empieza", "E3"), T("con", "E3"); tY3 = T("tu", "E3") - 0.03
suya("IMG_4032", c3, tPie, 0.86, 1.02, "carro vacio", (c3, 1.42, (1010, 2330)), (tPie, 1.12, (1060, 2200)))
habla("IMG_5015", tPie, tPer, r15, "E3b", (tPie, 2.05, 700), (tPer, 1.55, 715, "lineal"))
r57 = C.tiempo_rampa(tPer, 7.86, [(tPer, 1.5), (tPer + 0.30, 1.1), (tPer + 0.55, 0.62), (tY3, 0.62)], tY3 + 0.5)      # levanta el brazo y se queda marcando justo en «músculo»
suya("IMG_5792", tPer, tY3, r57, 1, "biceps", (tPer, 2.00, (985, 2040), (540, 760)), (tY3, 2.55, (965, 1985), (540, 740)), lut=BRUMA)
j3 = habla("IMG_5015", tY3, c4, r15, "E3d", (tY3, 1.86, 700), (tY3 + 0.90, 1.50, 720), (tCo3 - 0.05, 1.51, 720, "lineal"), (c4, 1.72, 705))
R.recorte(j3, tY3, c4); L3, L4, L5 = tY3 + 0.29, tY3 + 1.00, tCo3 + 0.16
R.graf(cu(tY3), c4, latidos([(tY3 - 0.02, [(L3, 1.0), (L4, 0.62)], []), (tCo3 - 0.17, [(L5, 0.26)], [])]), atras=True, mov=[])
R.ev(L3, "latido", db=-3); R.ev(L4, "latido", db=-7); R.ev(L5, "latido", db=-12)

# ================================================================ E4 · vuelves a comer: con más hambre y gastando menos
r18 = V.reloj("E4"); tPor, tVue, tPe4, tY4, tGa4 = T("porque", "E4") - 0.03, T("vuelves", "E4") - 0.04, T("pero", "E4") - 0.03, T("y", "E4", 1) - 0.03, T("gasta", "E4"); tQP, tQ2 = corte("E4", 1), corte("E4", 2)
tVas, tRec, tPerd, tInc, tMas = T("vas", "E4"), T("recuperar", "E4"), T("perdiste", "E4"), T("incluso", "E4"), T("más", "E4", 2)
r55 = C.reloj_fijo(c4, 1.02, 0.87); P55 = C.Pista.de_claves([(0.9, 815, 3110), (1.1, 815, 3078), (1.3, 805, 3032), (1.5, 795, 2988), (1.75, 785, 2942), (1.95, 783, 2935)]).suave(8)      # el marrón liso de la tableta, entre el dibujo y la marca: ahí va la frase
suya("IMG_4055", c4, tPor, r55, 1, "chocolate", (c4, 1.93, lambda t: P55(r55(t)), (540, 1206)), (tPor, 2.14, lambda t: P55(r55(t)), (540, 1206)))
habla("IMG_5018", tPor, tVue, r18, "E4a", (tPor, 1.52, 715), (tVue, 2.10, 690))
suya("IMG_4058", tVue, tPe4, 0.18, 1.0, "carro lleno", (tVue, 1.34, (1080, 1500)), (tPe4, 1.06, (1080, 1880)))
suya("IMG_2856", tPe4, tY4, 0.45, 1.15, "bizcocho", (tPe4, 1.34, (1130, 2350), (540, 830)), (tY4, 1.66, (1140, 2380), (540, 800)))
j4 = habla("IMG_5018", tY4, tQP, r18, "E4b", (tY4, 1.95, 700), (tY4 + 0.90, 1.32, 735), (tQP, 1.40, 730, "lineal"))
habla("IMG_5018", tQP, tQ2, r18, "E4c", (tQP, 2.20, 690), (tQ2, 2.44, 690, "lineal"))
j5 = habla("IMG_5018", tQ2, c5, r18, "E4d", (tQ2, 1.32, 760), (tPerd, 1.36, 755, "lineal"), (c5, 1.52, 740))
R.recorte(j4, tY4, tQP); R.recorte(j5, tQ2, c5)
R.graf(cu(tY4), tQP, latidos([(tY4 - 0.02, [(tY4 + 0.42, 0.26), (tGa4 + 0.62, 0.20)], []), (tQP - 0.38, [], [])], vel=640), atras=True, mov=[]); R.ev(tY4 + 0.42, "latido", db=-10); R.ev(tGa4 + 0.62, "latido", db=-13)
P1, Y1 = [(-60, 458), (60, 470), (150, 548), (235, 730), (325, 905), (430, 1005), (545, 1035), (660, 995), (758, 880), (835, 690), (905, 470), (985, 305), (1130, 205)], 470
R.graf(tQ2, c5, peso(P1, Y1, [(tQ2 + 0.02, -40), (tVas + 0.22, 300), (tRec + 0.06, 660), (tPerd + 0.24, 893), (tInc + 0.12, 908), (tMas + 0.18, 1060)], ("tu peso", 100, 392), [(890, 1200, tInc + 0.10)]), atras=True, par=1.0, ref=tPerd, mov=[]); R.ev(tInc + 0.16, "aire")

# ================================================================ E5 · otra dieta
r19 = V.reloj("E5"); tOt, tRest, tLa5, tAnt5 = T("otra", "E5") - 0.05, T("restrictiva", "E5") - 0.03, T("la", "E5"), T("anterior", "E5")
habla("IMG_5019", c5, tOt, r19, "E5a", (c5, 1.96, 700), (tOt, 1.62, 715, "lineal"))
r41 = C.reloj_fijo(tOt, 1.42, 1.0); suya("IMG_4040", tOt, tRest, r41, 1, "pina", (tOt, 1.22, (1120, 1980), (540, 830)), (tRest, 1.40, (1090, 1900), (540, 800)))
j6 = habla("IMG_5019", tRest, c6, r19, "E5c", (tRest, 1.42, 730), (tRest + 0.80, 1.12, 770), (c6, 1.16, 770, "lineal")); R.recorte(j6, tRest, c6)
P2, Y2 = [(-60, 452), (20, 470), (95, 560), (170, 610), (250, 545), (320, 400), (395, 318), (470, 372), (545, 560), (640, 800), (725, 850), (810, 700), (890, 430), (975, 215), (1130, 120)], 470
R.graf(tRest, c6, peso(P2, Y2, [(tRest - 0.40, 200), (tRest + 0.06, 396), (tRest + 0.46, 640), (tLa5 + 0.02, 760), (tAnt5 + 0.36, 1066)], ("tu peso", 74, 392, tRest + 0.44), [(283, 508, tRest - 0.4), (878, 1200, tAnt5 + 0.12)]), atras=True, par=1.0, ref=c6 - 0.1, mov=[])

# ================================================================ E6 · de esto a esto, sin rebote
qa, qb = corte("E6", 1), corte("E6", 2); r20, r20b, r20c = V.reloj("E6", 0, 1), V.reloj("E6", 1, 2), V.reloj("E6", 2); tYa, tPas, tExa, tE1, tE2, t4, tMes, tSin, tReb = T("a", "E6"), T("pasaba", "E6"), T("exactamente", "E6"), T("esto", "E6"), T("esto", "E6", 2), T("4", "E6"), T("meses", "E6"), T("sin", "E6"), T("rebote", "E6")
tSig, tCue, tCom, tTu, tTam = T("sígueme", "E6"), T("cuento", "E6"), T("cómo", "E6"), T("tú", "E6"), T("también", "E6"); F_SEG = fr(tTam + 0.10) - CARD.TAP
j7 = habla("IMG_5020", c6, qa, r20, "E6a", (c6, 1.72, 715), (c6 + 1.0, 1.15, 735), (qa, 1.24, 728, "lineal"))
j8 = habla("IMG_5020", qa, qb, r20b, "E6b", (qa, 1.55, 715), (tE1 - 0.05, 1.15, 735), (tMes + 0.2, 1.17, 735, "lineal"), (qb, 1.32, 720))
R.recorte(j7, c6, qa, rescate=False); R.recorte(j8, qa, qb, rescate=False)      # pelo contra el vidrio claro y el marco: la red sola lo hace mejor


def recorte(n, x0, y0, w, h, W2, H2): im = PNG(n)[y0:y0 + h, x0:x0 + w]; return E.imagen(cv2.resize(im, (W2, H2), interpolation=cv2.INTER_AREA if w > W2 else cv2.INTER_CUBIC))


FW, FH = 520, 860; ANTES, DESP = recorte("foto_b19be2e5.jpg", 690, 133, 543, 899, 2 * FW, 2 * FH), recorte("IMG_4657.JPG", 545, 92, 870, 1439, 2 * FW, 2 * FH)      # misma escala en las dos: el cuerpo mide lo mismo


def g_foto(im, x, t0, lado, pie=None, k=1.0, y=512):
    """Una foto que llena media pared; entra desde su lado y queda colgada atrás. El pie va corrido hacia afuera: hacia adentro lo tapan los hombros de ella."""
    def f(c, t):
        q = res(t - t0, 1.9, 0.78) if t0 is not None else 1.0
        with E.puesta(c, x + lado * 640 * (1 - q), y, k, lado * (0.7 + 5 * (1 - q))):
            E.foto_impresa(c, im, FW, FH, " " if pie else None, 1.0, 11, 74, 42)
            if pie: E.texto(c, pie, lado * 112, (FH + 11 + 74) / 2 - 24, 46, "semibold", E.TEXTO, 1.0, "centro")
    return f


def g_meses(c, t):                                                          # 4 meses: arriba, entre las dos fotos
    e = res(t - t4 + 0.10, 2.2, 0.66)
    with E.puesta(c, 540, 176, 0.55 + 0.45 * e): a = lim(e * 3); E.tarjeta(c, -196, -62, 392, 124, 62, 0.98 * a, E.TARJETA, 0.34 * a, 30, 14); E.texto(c, "4 meses", 0, 27, 76, "bold", E.SALVIA_OSC, a, "centro")


tF1, tF2 = tE1 - 0.16, tE2 - 0.16


def g_flecha(c, t):                                                         # de esto a esto
    k = frena((t - tF2 + 0.02) / 0.46, 2)
    if k <= 0: return
    Y = 398; q = sk.Path(); q.moveTo(424, Y); q.quadTo(540, Y - 84, 648, Y - 8); h = lim((k - 0.84) / 0.16); r = sk.Path(); r.moveTo(648 - 44 * h, Y - 10 * h - 8 * (1 - h)); r.lineTo(651, Y - 6); r.lineTo(648 - 16 * h, Y - 8 - 42 * h)
    for col, an, a in ((VERDE_PARED, 22, 0.55), (E.BLANCO, 13, 1.0)): p = E.pintura(col, a, an); E.trazo_parcial(c, q, k, p); (c.drawPath(r, p) if h > 0 else None)


tY6 = tYa + 0.04
R.graf(c6, qa, peso(P2, Y2, [(c6 - 2, 1000), (c6 - 1, 1066)], None, [(283, 508, 0), (878, 1200, 0)]), atras=True, par=1.0, ref=c6 + 1.2, mov=[])      # «exactamente lo mismo»: la misma línea sigue atrás
R.graf(tY6, qa, g_foto(ANTES, 296, tY6, -1, None, 1.16, 560), atras=True, par=1.0, ref=c6 + 1.2, mov=[(tY6, tY6 + 0.4)], z=1, nm=11); R.ev(tY6 + 0.12, "camara")
R.graf(tF1 - 0.02, qb, g_foto(ANTES, 268, tF1, -1, "antes"), atras=True, par=0.5, ref=tE2, mov=[(tF1, tF1 + 0.4)], z=1, nm=11); R.graf(tF2 - 0.02, qb, g_foto(DESP, 812, tF2, 1, "después"), atras=True, par=0.5, ref=tE2, mov=[(tF2, tF2 + 0.4)], z=1, nm=11)
R.graf(t4 - 0.10, qb, g_meses, atras=True, par=0.5, ref=tE2, mov=[(t4 - 0.1, t4 + 0.2)], z=3); R.graf(tF2, qb, g_flecha, atras=True, par=0.5, ref=tE2, mov=[], z=2)
R.ev(tF1 + 0.10, "camara"); R.ev(tF2 + 0.10, "camara"); R.ev(t4 + 0.02, "pop")

# ================================================================ E6c · sígueme
tG0, tG1 = T("te", "E6") - 0.05, tTu - 0.04
habla("IMG_5020", qb, tG0, r20c, "E6c", (qb, 1.72, 710), (tG0, 2.02, 695, "lineal"))
r87 = C.reloj_fijo(tG0, 5.92, 1.0); P87 = C.Pista.de_claves([(5.8, 1235, 1540), (6.0, 1275, 1560), (6.2, 1312, 1588), (6.5, 1265, 1598), (6.8, 1176, 1598), (7.0, 1114, 1598), (7.5, 1059, 1577)]).suave(10)
suya("IMG_8755", tG0, tG1, r87, 1, "espejo", (tG0, 1.72, lambda t: P87(r87(t)), (540, 590)), (tG1, 2.08, lambda t: P87(r87(t)), (540, 560)), lut=curva(16, 246, 0.98))
habla("IMG_5020", tG1, fin, r20c, "E6d", (tG1, 1.82, 700), (fin, 1.46, 730)); _av = cv2.imread(f"{S}/v1/avatar.png")
R.graf(F_SEG / FPS, fin + 1, lambda x, t: CARD.dibujar(x.img, x.f - F_SEG, _av, cy=1490), ctx=True, z=99); R.G[-1]["tarjeta"] = True; R.ev(F_SEG / FPS, "seguir"); R.ev((F_SEG + CARD.TAP) / FPS, "toque")

# ================================================================ película: los film overlays de NXT
# Sobre sus tomas van polvo, rayas y grano; de toma a toma, una luz que se filtra por un borde y tiene su punto más fuerte justo en el corte. Ella hablando queda limpia.
for a, b, n in ((tDie, tA1, 0), (tSim, tQue, 40), (c3, tPie, 85), (tPer, tY3, 130), (c4, tPor, 165), (tVue, tPe4, 20), (tPe4, tY4, 60), (tOt, tRest, 105), (tG0, tG1, 150)): R.textura(a, b, desde=n)
DER, IZQ, TODO = (0.45, 0, 1, 1), (0, 0, 0.55, 1), (0, 0, 1, 1)      # del original apaisado: la mitad derecha, la izquierda o entero (con giro entra desde arriba o desde abajo)


def destello(t, pico, antes, desp, zona=DER, k=0.92, **kw):
    """Un pedazo de «35mm film burn» que llega a su pico en el corte t. Ninguno se repite."""
    R.luz(t - antes, t + desp, "burn35mm.mp4", pico - antes, k, zona, **kw)


destello(tDie, 0.74, 0.34, 0.36); destello(tSim, 5.96, 0.34, 0.32, espejo=True); destello(c3, 1.44, 0.20, 0.56, cabeza=True); destello(tPer, 2.41, 0.24, 0.22, espejo=True)
destello(tVue, 3.02, 0.34, 0.36, espejo=True, cabeza=True); destello(tPe4, 5.45, 0.16, 0.30, TODO, giro=1); destello(tOt, 3.63, 0.18, 0.62, IZQ); destello(tG0, 0.74, 0.30, 0.34, espejo=True, cabeza=True)
destello(tA1, 5.11, 0.13, 0.24); destello(tPie, 2.66, 0.10, 0.20, espejo=True); destello(tY4, 1.72, 0.12, 0.32, TODO, giro=-1); destello(c5, 6.07, 0.14, 0.24, cabeza=True); destello(qa, 0.70, 0.02, 0.44, TODO, giro=-1, k=0.85, entra=0.02)      # nace en el corte: nunca encima de la foto de la clienta

# ================================================================ film entre temas (los cuatro son distintos)
for t, n, g, esp in ((c2, 4, -1, False), (c4, 3, -1, True), (c6, 1, 1, True), (qb, 2, -1, True)): R.film(t, n, g, esp); R.ev(t - 0.10, "aire")

# ================================================================ subtítulos
CL = {"claro": True}
R.frases(["cada vez que", ("haces dieta", CL), ("le pasa algo a | ~tu metabolismo", CL), "que nadie", "te está contando",
          "tu cuerpo | *gasta energía", "simplemente", "por estar viva", "que tu corazón lata", "respirar", "etc.",
          ("cuando comes | ~poquito", CL), "pierdes peso, sí", ("pero también pierdes | *músculo", {"hasta": tY3}), "[y]", "tu cuerpo empieza", "a funcionar | ~con menos",
          ("entonces dejas la dieta", CL), "porque eso no lo | ~aguanta nadie", ("vuelves a comer | *como antes", CL), ("pero ahora con | ~más hambre", CL), "y con un cuerpo", "que | *gasta menos", "¿y qué pasa?", "que vas a recuperar", "todo lo que perdiste", "e | *incluso más",
          "¿y qué haces tú?", ("~otra dieta", CL), ("aún más | ~restrictiva", CL), "que la anterior",
          "[a yandy]", "le pasaba exactamente", "lo mismo", "conseguimos pasar", "de esto", "a esto", "[en 4 meses]", "sin un | *efecto rebote", "~sígueme", "y te cuento", "cómo lograrlo", "tú también"])
R.aclarar_ev(0.34)

# ================================================================ salida
if __name__ == "__main__": R.main(ARG, os.path.abspath(__file__), [S, KIT, VER], f"{OUT}/AMY_T2_video10_{VER}_master.mp4", WB, f"{S}/v10/voz/voz.wav", f"{S}/sfx/wav", KIT, {"clave": -17, "pop": -22, "barrido": -18, "seguir": -15, "toque": -14, "aire": -25, "latido": -13})
