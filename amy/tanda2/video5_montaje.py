#!/usr/bin/env python3
"""Amy · Tanda 2 · video 5 (hip thrust: así no / así sí). Sin voz: textos escritos por nosotros (a aprobar por Amy).
Uso: python3 -I video5_montaje.py <carpeta_trabajo> <kit> <version> [--solo-texto] [--muestra]
Espera en <carpeta>/v45/raw/v5_IMG_2631.MOV (grabado en horizontal, 3840x2160).
La toma: dos repeticiones con la cabeza tirada atrás (0-5 s), niega con el dedo a cámara (6-7,5 s),
se acomoda (8-14,5 s) y hace las repeticiones bien, mentón al pecho y mirada al frente (15-30 s)."""
import sys, os, json, subprocess, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_montaje as M, amy_seguir as CARD
from amy_texto import Textos

RAW = f"{S}/v45/raw"; W5 = f"{S}/v45/v5"; os.makedirs(W5, exist_ok=True)
TOMA = f"{RAW}/v5_IMG_2631.MOV"; FPS = 30
# Toma horizontal: cada recorte vertical es de 1215x2160 como máximo (no entra el cuerpo entero).
# Se reencuadra según lo que importa en cada momento: cabeza y cadera en el gancho, la cabeza en las repeticiones de detalle.
TRAMOS = [  # (duración en el video, segundo de la toma, recorte (ancho, x, y), velocidad)
    (4.80,  0.30, (1215, 1400, 0), 1.0),     # gancho: repeticiones con la cabeza atrás
    (2.20,  5.50, (1215, 1250, 0), 1.0),     # niega con el dedo: «así no»
    (3.00,  2.55, (810, 2185, 680), 0.75),   # repetición del error en cámara lenta, cerrado en la cabeza
    (4.50, 15.20, (1215, 1550, 0), 1.0),     # «así sí»: mismo encuadre que el gancho para comparar
    (2.00, 23.60, (810, 2220, 680), 1.0),    # cerrado en la cabeza: mentón al pecho
    (4.20, 25.70, (1080, 1150, 240), 1.0),   # cadera: aprieta arriba, baja controlado
    (2.80, 29.95, (1215, 1150, 0), 1.0),     # se sienta y mira a cámara: cierre
]
segs = []; t_out = 0.0; inicios = []
for dur, t0, crop, sp in TRAMOS:
    a = int(round(t_out * FPS)); t_out += dur; b = int(round(t_out * FPS)); inicios.append(a)
    segs.append(dict(src=TOMA, t0=t0, n=b - a, crop=crop, speed=sp, hdr=True))
NF = int(round(t_out * FPS))
tm = lambda t: int(round(t * FPS))

# ---------- textos (propuesta: Amy no habla en esta toma) ----------
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}
BASE = int(os.environ.get("BASE5", 1480))      # abajo, sobre el suelo oscuro: arriba está el ventanal blanco
X = Textos(tm, FU, base=BASE, sombra_fuerte=True)   # la caja tiene números blancos impresos detrás del texto
X.titulo(0.10, 2.90, [("¿no sientes el glúteo", 0, None, None), ("en el hip thrust?", 1, 0.90, None)], base=BASE - 90)
X.cap(2.90, 4.80, "mira dónde va tu cabeza")
X.titulo_linea(4.85, 7.00, [("así no", 0, None)], tam=120, base=BASE - 20, clic=False)
X.cap(7.00, 8.10, "si echas la cabeza atrás"); X.cap(8.10, 9.10, "arqueas la zona lumbar"); X.cap(9.10, 10.00, "y el glúteo trabaja menos")
X.titulo_linea(10.05, 11.60, [("así ", 0, None), ("sí", 1, 10.35)], tam=120, base=BASE - 20)
X.cap(11.60, 13.00, [("mentón al pecho", 1)]); X.cap(13.00, 14.50, "mirada al frente")
X.cap(14.50, 16.50, "costillas abajo")
X.cap(16.50, 17.90, "sube con el glúteo"); X.cap(17.90, 19.30, [("aprieta arriba", 1), (" 1 segundo", 0)]); X.cap(19.30, 20.70, "y baja controlado")
X.cap(20.70, t_out, "guárdalo para tu próximo entreno")
F_SEG = tm(20.85)
X.evento(F_SEG, "seguir"); X.evento(F_SEG + CARD.TAP, "toque")

if "--solo-texto" not in sys.argv:
    avatar = cv2.imread(f"{S}/v1/avatar.png")
    def overlay(img, f):
        if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=int(os.environ.get("CARD5", 1250)))
    if "--muestra" in sys.argv:
        hojas = []
        for s_ in segs:
            for frac in (0.15, 0.85):
                mid = dict(s_, t0=s_["t0"] + s_["n"] / FPS * s_.get("speed", 1) * frac, n=1)
                hojas.append(cv2.resize(next(M.cuadros(mid)), (270, 480)))
        cv2.imwrite(f"{W5}/muestra_{VER}.jpg", np.vstack([np.hstack(hojas[:7]), np.hstack(hojas[7:14])]))
        sys.exit(0)
    base = f"{W5}/base_{VER}.mp4"
    nf = M.render(segs, base, overlay)
    # sonido: ambiente real del gimnasio, bajito (sin silencio digital); la música la pone Instagram
    amb_p = [A.leer(TOMA, s_["t0"], s_["n"] / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25") for s_ in segs]
    amb, _ = A.unir(amb_p, 0.04)
    amb = A.a_lufs(amb, -30.0)
    n = int(nf / FPS * A.SR); mez = np.zeros(n, np.float32); mez[:min(n, len(amb))] = amb[:n]
    A.guardar(f"{W5}/amb_{VER}.wav", mez)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{W5}/amb_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{W5}/basea_{VER}.mp4"], check=True)

X.guardar(f"{W5}/basea_{VER}.mp4", f"{S}/out/AMY_T2_video5_{VER}_master.mp4", f"{W5}/proyecto_{VER}.json", f"{W5}/eventos_{VER}.json",
          niveles={"clave": -18.0, "seguir": -16.0, "toque": -15.0})
print("cuadros", NF, "= %.2f s" % (NF / FPS), "| claves verdes:", sum(1 for e in X.ev if e["tipo"] == "clave"), "| sonidos:", len(X.ev))
