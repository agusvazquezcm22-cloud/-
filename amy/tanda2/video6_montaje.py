#!/usr/bin/env python3
"""Amy · Tanda 2 · video 6 (el picoteo: «esto no te está engordando, esto sí»).
Uso: python3 -I video6_montaje.py <carpeta_trabajo> <kit> <version> [--muestra]
Espera en <carpeta>/v67/raw los 8 crudos de la carpeta «6.» del Drive (IMG_3244 … IMG_3256).
Salida: <carpeta>/out/AMY_T2_video6_<version>_master.mp4 (sin efectos) + proyecto/eventos para amy_render y amy_sonidos.

Qué hay en los crudos (todo en la cocina, mismo vestido):
  IMG_3244  plano general: «Mi reina, esto no te está engordando, esto sí» (gancho).
  IMG_3245  primer plano con el bol: dice la frase del arroz dos veces; la 1.ª (8,1-12,7) queda sin terminar
            («…con un plato»), se usa la 2.ª completa. Al final (22,6-28) un comentario suelto y risa: fuera.
  IMG_3247  la galletica con el café · IMG_3250 el pan mientras cocina · IMG_3249 el queso de la nevera.
  IMG_3253  conclusión larga con el plato (se usa esta; IMG_3254 es otra toma del final, peor de imagen).
  IMG_3256  primer plano: «Sígueme y te cuento otra cosa…» (cierre, tarjeta Seguir).
Cortes medidos con la envolvente de voz: cada trozo arranca ~60 ms antes de la voz (fuera las inhalaciones
de 3244 a 6,5-6,9 s y de 3253 a 18,6-18,9 s); pausas largas acortadas a ~0,35 s; la duda de 3253
(«sino todo lo que… comes») se cierra con cambio de encuadre."""
import sys, os, json, subprocess, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_montaje as M, amy_seguir as CARD
from amy_texto import Textos

RAW = f"{S}/v67/raw"; W6 = f"{S}/v67/v6"; os.makedirs(W6, exist_ok=True)
FPS = 30; XF = 0.03
C = lambda n: f"{RAW}/{n}"
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}

# ---------- 1. Voz: trozos en el orden del video (archivo, desde, hasta; tiempos del crudo) ----------
PIEZAS = [
    ("IMG_3244.MOV", 6.97, 10.00),    # 0 gancho (voz desde 7,03; antes hay una inhalación)
    ("IMG_3245.MOV", 13.98, 18.45),   # 1 «tú le echas la culpa al arroz… y te llenas» (2.ª toma)
    ("IMG_3245.MOV", 18.83, 20.25),   # 2 «lo que no ves es esto»
    ("IMG_3247.mov", 1.86, 4.20),     # 3 la galletica
    ("IMG_3250.mov", 0.63, 3.44),     # 4 el pan (antes, el golpe del cajón)
    ("IMG_3249.MOV", 3.35, 7.55),     # 5 el queso, con el mordisco
    ("IMG_3253.MOV", 5.45, 18.25),    # 6 «entonces si tú juntas…» hasta «sin darte cuenta»
    ("IMG_3253.MOV", 18.945, 23.74),  # 7 «así que lo que importa… sino todo lo que»
    ("IMG_3253.MOV", 24.46, 25.42),   # 8 «comes fuera de él»
    ("IMG_3256.MOV", 0.48, 7.55),     # 9 «sígueme y te cuento otra cosa…»
]

# ---------- 2. Encuadres: (desde, recorte) o (desde, (inserto, t0, recorte)); recorte = (ancho, x0, y0) en 2160x3840 ----------
ENTERO = (2160, 0, 0)
TOMAS = {
    0: [(6.97, (1620, 240, 560)),                                  # plano medio con el plato a la izquierda
        (9.25, ("IMG_3247.mov", 0.45, (1215, 720, 700)))],         # «esto sí» -> la galletica
    1: [(13.98, ENTERO)],
    2: [(18.83, (1620, 360, 520))],                                # se acerca: «lo que no ves es esto»
    3: [(1.86, (1620, 540, 680))],
    4: [(0.63, (1215, 860, 650))],
    5: [(3.35, (1400, 0, 570))],                                   # sin la columna blanca de la derecha
    6: [(5.45, ENTERO),
        (6.02, ("IMG_3247.mov", 4.45, (1080, 860, 900))),         # «si tú juntas todo lo que comes en un día»:
        (6.62, ("IMG_3250.mov", 3.38, (1080, 600, 820))),          #   repaso rápido de los tres picoteos
        (7.22, ("IMG_3249.MOV", 7.25, (1080, 0, 700))),
        (7.85, (1620, 420, 590)),                                  # «otra comida entera»
        (10.20, ENTERO),                                           # «entonces, ¿qué pasa con esto?»
        (14.15, (1620, 420, 590))],                                # «y al final no te llenas»
    7: [(18.945, ENTERO)],                                         # levanta el plato
    8: [(24.46, (1215, 450, 760))],                                # «comes fuera de él», cerrado
    9: [(0.48, ENTERO)],
}

voces = {n: A.leer(C(n)) for n in sorted({p[0] for p in PIEZAS})}
piezas = [voces[n][int(round(a * A.SR)):int(round(b * A.SR))] for n, a, b in PIEZAS]


def nivel(x):
    """dB de la voz: percentil 90 de la energía en ventanas de 10 ms (sin contar los silencios)."""
    e = A.energia(x); return float(np.percentile(e, 90))


niv = [nivel(p) for p in piezas]; ref = float(np.median(niv))
piezas = [p * 10 ** (np.clip(ref - l, -8, 8) / 20) for p, l in zip(piezas, niv)]   # mismo nivel de voz en cada toma
voz_ed, starts = A.unir(piezas, XF)
T_TOTAL = len(voz_ed) / A.SR; NF = int(round(T_TOTAL * FPS))
tm = lambda s: int(round(s * FPS))
T = lambda i, t: starts[i] + (t - PIEZAS[i][1])          # tiempo del crudo de la pieza i -> tiempo del video

# ---------- 3. Cuadros: tramos de imagen ----------
bordes = []                                                  # (cuadro inicial, tramo)
for i, (n, a, b) in enumerate(PIEZAS):
    for k, (ts, sh) in enumerate(TOMAS[i]):
        u0 = 0.0 if (i == 0 and k == 0) else (starts[i] + XF / 2 if k == 0 else T(i, ts))
        bordes.append((tm(u0), i, ts, sh))
segs = []
for j, (f0, i, ts, sh) in enumerate(bordes):
    f1 = bordes[j + 1][0] if j + 1 < len(bordes) else NF
    if isinstance(sh[0], str):
        src, t0, crop = C(sh[0]), sh[1], sh[2]
    else:
        src, t0, crop = C(PIEZAS[i][0]), PIEZAS[i][1] + (f0 / FPS - starts[i]), sh
    segs.append(dict(src=src, t0=max(t0, 0.0), n=f1 - f0, crop=crop, hdr=True, f0=f0))

# ---------- 4. Textos ----------
X = Textos(tm, FU, base=1081, sombra_fuerte=True)            # vestido y cocina claros: sombra reforzada
TB = 1000                                                    # línea base de los títulos
X.titulo(0.0, T(0, 9.98), [("esto no te engorda", 0, None, None), ("esto sí", 1, T(0, 9.30), None)], base=TB)
X.cap(T(1, 14.04), T(1, 15.40), "tú le echas la culpa al arroz")
X.cap(T(1, 15.42), T(1, 15.94), "pero es que el arroz"); X.cap(T(1, 15.94), T(1, 16.74), "te lo comes sentada")
X.cap(T(1, 16.74), T(1, 17.46), "en un plato"); X.cap(T(1, 17.46), T(1, 18.40), "y te llenas")
X.cap(T(2, 18.89), T(2, 19.46), [("lo que no ves", 1)]); X.cap(T(2, 19.46), T(2, 20.20), "es esto")
X.cap(T(3, 1.92), T(3, 2.92), "la galletica que te comes"); X.cap(T(3, 2.92), T(3, 4.10), "mientras haces el café")
X.cap(T(4, 0.69), T(4, 1.64), "un pedacito de pan"); X.cap(T(4, 1.64), T(4, 2.08), "que te comes")
X.cap(T(4, 2.08), T(4, 3.30), "mientras vas cocinando")
X.cap(T(5, 3.41), T(5, 4.86), "o el pedacito de queso"); X.cap(T(5, 4.86), T(5, 5.32), "que coges")
X.cap(T(5, 5.32), T(5, 7.00), "cuando abres la nevera")
X.cap(T(6, 5.51), T(6, 6.04), "entonces"); X.cap(T(6, 6.06), T(6, 6.58), "si tú juntas")
X.cap(T(6, 6.58), T(6, 7.90), "todo lo que tú comes en un día")
X.titulo(T(6, 8.06), T(6, 10.12), [("llega a ser", 0, None, None), ("otra comida entera", 1, T(6, 8.98), None)], base=TB)
X.cap(T(6, 10.24), T(6, 11.48), "entonces qué pasa con esto")
X.cap(T(6, 11.52), T(6, 12.50), "que no te das cuenta"); X.cap(T(6, 12.50), T(6, 13.48), "porque te lo vas comiendo")
X.cap(T(6, 13.48), T(6, 14.18), "de a poquito"); X.cap(T(6, 14.18), T(6, 15.70), "y al final no te llenas")
X.cap(T(6, 15.70), T(6, 17.12), "y terminas comiendo más"); X.cap(T(6, 17.12), T(6, 18.20), [("sin darte cuenta", 1)])
X.cap(T(7, 18.98), T(7, 19.84), "así que lo que importa")
X.titulo(T(7, 19.84), T(8, 25.40), [("no es el plato", 0, None, None), ("es lo que comes fuera", 1, T(7, 22.20), None)], base=TB)
X.cap(T(9, 0.54), T(9, 1.82), "sígueme y te cuento otra cosa"); X.cap(T(9, 1.82), T(9, 2.84), "que haces en tu día a día")
X.cap(T(9, 2.84), T(9, 3.94), "y que te frena mucho más"); X.cap(T(9, 3.94), T(9, 5.06), "que el pan las galleticas")
X.cap(T(9, 5.06), T_TOTAL, "o ese picoteo entre horas")
F_SEG = tm(T(9, 3.94))                     # la tarjeta entra mientras termina de hablar
X.evento(F_SEG, "seguir"); X.evento(F_SEG + CARD.TAP, "toque")

avatar = cv2.imread(f"{S}/v1/avatar.png")
def overlay(img, f):
    if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1380)

if "--muestra" in sys.argv:              # un cuadro por tramo (en su mitad), con la altura del subtítulo marcada
    hojas = []
    for s_ in segs:
        mid = dict(s_, t0=s_["t0"] + s_["n"] / FPS / 2, n=1)
        im = next(M.cuadros(mid)).copy(); cv2.line(im, (0, 1081), (1080, 1081), (0, 0, 255), 3)
        cv2.putText(im, "%.2f" % (s_["f0"] / FPS), (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (0, 0, 255), 5)
        hojas.append(cv2.resize(im, (270, 480)))
    while len(hojas) % 8: hojas.append(np.zeros_like(hojas[0]))
    cv2.imwrite(f"{W6}/muestra_{VER}.jpg", np.vstack([np.hstack(hojas[i:i + 8]) for i in range(0, len(hojas), 8)]))
    print("tramos:", len(segs), "| duración %.2f s" % T_TOTAL); sys.exit(0)

# ---------- 5. Imagen ----------
base = f"{W6}/base_{VER}.mp4"
nf = M.render([{k: v for k, v in s_.items() if k != "f0"} for s_ in segs], base, overlay)
# ---------- 6. Sonido: la voz de cada toma con su ambiente real (sin reductor), uniones con fundido ----------
voz_p = f"{W6}/voz_{VER}.wav"; A.guardar(voz_p, voz_ed)
voz_c = A.leer(voz_p, af="highpass=f=75,acompressor=threshold=-24dB:ratio=2:attack=15:release=180:makeup=2")
n = int(nf / FPS * A.SR); mez = np.zeros(n, np.float32); mez[:min(n, len(voz_c))] = voz_c[:n]
mez_p = f"{W6}/mezcla_{VER}.wav"; A.guardar(mez_p, mez)
A.loudnorm(mez_p, f"{W6}/mezcla_norm_{VER}.wav", I=-14, TP=-1.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{W6}/mezcla_norm_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{W6}/basea_{VER}.mp4"], check=True)
json.dump({"piezas": PIEZAS, "inicio_salida": starts, "niveles_db": niv,
           "tramos": [(os.path.basename(s_["src"]), round(s_["t0"], 3), s_["n"], s_["crop"]) for s_ in segs]},
          open(f"{W6}/cortes_{VER}.json", "w"), indent=1)
X.guardar(f"{W6}/basea_{VER}.mp4", f"{S}/out/AMY_T2_video6_{VER}_master.mp4", f"{W6}/proyecto_{VER}.json", f"{W6}/eventos_{VER}.json",
          niveles={"clave": -17.0, "seguir": -15.0, "toque": -14.0})
print("cuadros", nf, "= %.2f s" % (nf / FPS), "| claves verdes:", sum(1 for e in X.ev if e["tipo"] == "clave"), "| sonidos:", len(X.ev))
