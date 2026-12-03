#!/usr/bin/env python3
"""Amy · Tanda 2 · video 4 (abdomen en polea con cuerda). Voz en off grabada aparte + toma del ejercicio.
Uso: python3 -I video4_montaje.py <carpeta_trabajo> <kit> <version> [--solo-texto] [--muestra]
Espera en <carpeta>/v45/raw: v4_IMG_2533.MOV (ejercicio) y v4_88EE681D.mov (voz; su imagen no se usa).
Salida: <carpeta>/out/AMY_T2_video4_<version>_master.mp4 (sin efectos) + proyecto/eventos para amy_sonidos."""
import sys, os, json, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_montaje as M, amy_seguir as CARD
from amy_texto import Textos

RAW = f"{S}/v45/raw"; W4 = f"{S}/v45/v4"; os.makedirs(W4, exist_ok=True)
TOMA = f"{RAW}/v4_IMG_2533.MOV"; VOZ = f"{RAW}/v4_88EE681D.mov"
FPS = 30

# ---------- 1. Voz: trozos que quedan (tiempos de la grabación de voz) ----------
# Fuera: dos intentos fallidos de «sube controlado» (32,2-35,3). Pausas de más de 0,55 s quedan en ~0,4 s;
# las demás se respetan tal cual para que la voz respire como en la grabación.
TROZOS = [(0.30, 4.42), (4.61, 19.50), (19.78, 32.00), (35.62, 38.12), (38.30, 44.05)]
voz = A.leer(VOZ)
tz = []
for i, (a, b) in enumerate(TROZOS):
    a2 = a if i == 0 else A.punto_quieto(voz, a); b2 = b if i == len(TROZOS) - 1 else A.punto_quieto(voz, b)
    tz.append((a2, b2))
piezas = [voz[int(a * A.SR):int(b * A.SR)] for a, b in tz]
XF = 0.03
voz_ed, starts = A.unir(piezas, XF)


def vo2out(t):
    """Tiempo de la grabación de voz -> tiempo del video."""
    for (a, b), s in zip(tz, starts):
        if a - 1e-6 <= t <= b + 1e-6: return s + (t - a)
    for i in range(len(tz) - 1):
        if tz[i][1] < t < tz[i + 1][0]: return starts[i + 1]
    return 0.0 if t < tz[0][0] else starts[-1] + (tz[-1][1] - tz[-1][0])


tm = lambda t: int(round(vo2out(t) * FPS))
COLA = 0.45
NF = int(round((len(voz_ed) / A.SR + COLA) * FPS))

# ---------- 2. Imagen: cortes anclados a la voz ----------
# (corte de voz, segundo de la toma, recorte (ancho, x, y) sobre 2160x3840, velocidad)
# Gancho con una repetición buena; la repetición mal hecha (15,0-17,5 s de la toma) se ve dos veces:
# entera y en cámara lenta. Ojo: a los 18,45 s pasa una persona delante de la cámara.
CORTES = [
    (0.30,  40.00, (1620, 150, 960), 1.0),    # «este es el único ejercicio de abdomen…»
    (4.52,  14.45, (1800, 120, 640), 1.0),    # «se echan para atrás…» (repetición mal hecha)
    (8.45,  15.00, (1440, 300, 1280), 0.75),  # «la cadera se mueve…» (la misma, en cámara lenta)
    (11.80,  9.60, (1440, 100, 400), 1.0),    # «eso es tirar de una cuerda» (agarra la cuerda)
    (14.55, 12.40, (1080, 150, 700), 1.0),    # «¿cómo hacerlo bien?»
    (15.66, 19.95, (1800, 120, 500), 1.0),    # «primero, te estabilizas»
    (17.30, None,  (1080, 1000, 1800), 1.0),  # «rodillas firmes, cadera quieta» (sigue la misma toma)
    (19.64, 23.60, (1620, 150, 960), 1.0),    # «desde ahí la cadera no se mueve más»
    (22.10, 25.80, (1080, 450, 1700), 1.0),   # «ahora, flexión de columna»
    (24.28, 28.10, (1920, 120, 427), 1.0),    # «enróllate… como si tu cuerpo hiciera un gancho»
    (28.84, 32.80, (1080, 80, 1750), 1.0),    # «los brazos solo sujetan la cuerda…»
    (35.62, 37.06, (1620, 150, 960), 1.0),    # «sube controlado y mantén la tensión»
    (38.30, 47.50, (2160, 0, 0), 1.0),        # «sígueme…»: termina, se para y camina a cámara
]
segs = []; f_ini = [tm(c[0]) for c in CORTES] + [NF]; prev_end = None
for (cv, t0, crop, sp), fa, fb in zip(CORTES, f_ini[:-1], f_ini[1:]):
    n = fb - fa
    if t0 is None: t0 = prev_end
    segs.append(dict(src=TOMA, t0=t0, n=n, crop=crop, speed=sp, hdr=True))
    prev_end = t0 + n / FPS * sp
assert segs[1]["t0"] + segs[1]["n"] / FPS <= 18.42, "la repetición mal hecha llega a la persona que pasa"
for s_, (cv, *_r) in zip(segs, CORTES): print("corte voz %.2f -> salida %.2f s | toma %.2f-%.2f" % (cv, tm(cv) / FPS, s_["t0"], s_["t0"] + s_["n"] / FPS * s_.get("speed", 1)))

# ---------- 3. Textos ----------
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}
X = Textos(tm, FU, base=1081)         # misma altura que en el resto de sus videos
X.titulo(0.30, 2.48, [("el único ejercicio", 0, None, None), ("de abdomen", 1, 1.55, None), ("que yo hago", 0, 2.00, 60)], base=990)
X.cap(2.48, 3.60, "y casi todo el mundo"); X.cap(3.60, 4.52, "lo hace mal")
X.cap(4.66, 5.64, "se echan para atrás"); X.cap(5.64, 6.76, "se sientan sobre los talones"); X.cap(6.76, 8.40, "y bajan con el peso del cuerpo")
X.cap(8.56, 9.62, "la cadera se mueve"); X.cap(9.62, 10.40, "los brazos tiran"); X.cap(10.40, 11.82, "y la columna ni se dobla")
X.titulo(11.84, 13.12, [("eso no es", 0, None, None), ("abdomen", 1, 12.45, None)], base=990)
X.cap(13.12, 14.55, "eso es tirar de una cuerda")
X.cap(14.62, 15.66, "¿cómo hacerlo bien?")
X.numero(15.74, 19.40, "1", base=985); X.cap(15.74, 16.34, "primero", clic=False)
X.cap(16.34, 17.30, "te estabilizas"); X.cap(17.30, 18.34, "rodillas firmes"); X.cap(18.34, 19.64, "cadera quieta")
X.cap(19.90, 21.10, "desde ahí la cadera"); X.cap(21.10, 22.10, "no se mueve más")
X.numero(22.12, 24.25, "2", base=985); X.cap(22.12, 22.64, "ahora", clic=False)
X.cap(22.64, 24.25, [("flexión de columna", 1)], clic=False)
X.cap(24.32, 25.06, "enróllate"); X.cap(25.06, 25.84, "y lleva la cabeza"); X.cap(25.84, 26.84, "hacia las rodillas")
X.cap(26.84, 27.66, "como si tu cuerpo"); X.cap(27.66, 28.84, [("hiciera un ", 0), ("gancho", 1)])
X.cap(28.86, 29.62, "los brazos solo"); X.cap(29.62, 30.62, "sujetan la cuerda"); X.cap(30.62, 32.00, "el que tira es el abdomen")
X.cap(35.70, 36.78, "sube controlado"); X.cap(36.78, 38.12, "y mantén la tensión")
X.cap(38.36, 39.58, "sígueme y te enseño"); X.cap(39.58, 40.34, "a entrenar el abdomen"); X.cap(40.34, 40.98, [("con cabeza", 1)])
X.cap(40.98, 42.30, "sin pasarte media hora"); X.cap(42.30, 43.02, "en el suelo"); X.cap(43.02, 44.05, "haciendo crunches")
F_SEG = tm(40.34)                       # la tarjeta entra mientras termina de hablar
X.evento(F_SEG, "seguir"); X.evento(F_SEG + CARD.TAP, "toque")

if "--solo-texto" not in sys.argv:
    # ---------- 4. Imagen ----------
    avatar = cv2.imread(f"{S}/v1/avatar.png")
    def overlay(img, f):
        if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1380)
    base = f"{W4}/base_{VER}.mp4"
    if "--muestra" in sys.argv:          # un cuadro por tramo, para revisar encuadres
        hojas = []
        for s_, fa in zip(segs, f_ini):
            mid = dict(s_, t0=s_["t0"] + s_["n"] / FPS * s_.get("speed", 1) / 2, n=1)
            hojas.append(cv2.resize(next(M.cuadros(mid)), (270, 480)))
        while len(hojas) % 7: hojas.append(np.zeros_like(hojas[0]))
        cv2.imwrite(f"{W4}/muestra_{VER}.jpg", np.vstack([np.hstack(hojas[i:i + 7]) for i in range(0, len(hojas), 7)]))
        sys.exit(0)
    nf = M.render(segs, base, overlay)
    # ---------- 5. Sonido: voz natural + ambiente real de la toma por debajo ----------
    voz_p = f"{W4}/voz_{VER}.wav"
    A.guardar(voz_p, voz_ed)
    voz_c = A.leer(voz_p, af="highpass=f=75,acompressor=threshold=-24dB:ratio=2:attack=15:release=180:makeup=2")
    voz_c = A.a_lufs(voz_c, -16.0)
    amb_p = []
    for s_ in segs:                       # ambiente de cada tramo, a velocidad normal
        amb_p.append(A.leer(TOMA, s_["t0"], s_["n"] / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25"))
    amb, _ = A.unir(amb_p, 0.04)
    amb = A.a_lufs(amb, -36.0)
    n = int(nf / FPS * A.SR)
    mezcla = np.zeros(n, np.float32)
    mezcla[:min(n, len(voz_c))] += voz_c[:n]
    mezcla[:min(n, len(amb))] += amb[:n]
    mez_p = f"{W4}/mezcla_{VER}.wav"; A.guardar(mez_p, mezcla)
    A.loudnorm(mez_p, f"{W4}/mezcla_norm_{VER}.wav", I=-14, TP=-1.5)
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{W4}/mezcla_norm_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{W4}/basea_{VER}.mp4"], check=True)
    json.dump({"trozos_voz": tz, "inicio_salida": starts, "tramos": [(s_["t0"], s_["n"], s_["crop"], s_.get("speed", 1)) for s_ in segs]},
              open(f"{W4}/cortes_{VER}.json", "w"))

X.guardar(f"{W4}/basea_{VER}.mp4", f"{S}/out/AMY_T2_video4_{VER}_master.mp4", f"{W4}/proyecto_{VER}.json", f"{W4}/eventos_{VER}.json",
          niveles={"clave": -17.0, "seguir": -15.0, "toque": -14.0})
print("cuadros", NF, "= %.2f s" % (NF / FPS), "| claves verdes:", sum(1 for e in X.ev if e["tipo"] == "clave"), "| sonidos:", len(X.ev))
