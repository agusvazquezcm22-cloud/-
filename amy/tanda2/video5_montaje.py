#!/usr/bin/env python3
"""Amy · Tanda 2 · video 5 (hip thrust: pies lejos / tibia vertical). Sin voz: textos nuestros, a aprobar por Amy.
Uso: python3 -I video5_montaje.py <carpeta_trabajo> <kit> <version> [--muestra]
Espera en <carpeta>/v45/raw/v5_IMG_2631.MOV (grabado en horizontal, 3840x2160).

Qué muestra la toma (comparando el contorno arriba de cada repetición):
  0-5 s    dos repeticiones con los pies lejos: arriba la tibia queda inclinada ~13° hacia adelante.
  6-7,5 s  mira a cámara y niega con el dedo. 10,5-12,7 s se acomoda y acerca los pies.
  15-30 s  repeticiones con la tibia casi vertical arriba (rodilla ≈ 90°) y la cadera más alta.
Marcas como las del editor anterior en T2 V4 (línea en la tibia y el muslo, «90°», brillo en el glúteo),
con los colores de Amy: verde salvia = correcto, crema = incorrecto."""
import sys, os, subprocess, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_montaje as M, amy_seguir as CARD, amy_marcas as MK
from amy_texto import Textos

RAW = f"{S}/v45/raw"; W5 = f"{S}/v45/v5"; os.makedirs(W5, exist_ok=True)
TOMA = f"{RAW}/v5_IMG_2631.MOV"; FPS = 30
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}
SEMI = FU["semibold"]

# ---------- tramos ----------
# vertical: dict de amy_montaje; "partida": pantalla partida (arriba mal, abajo bien) con congelado y marcas
VIVO, CONG = 48, 72                                    # pantalla partida: 1,6 s en vivo + 2,4 s congelado
PLAN = [
    ("v", 3.00, dict(t0=0.30, crop=(1215, 1400, 0))),     # gancho: repeticiones con los pies lejos
    ("p", (VIVO + CONG) / FPS, None),                     # comparación arriba/abajo
    ("v", 1.60, dict(t0=5.90, crop=(1215, 1250, 0))),     # niega con el dedo
    ("v", 2.00, dict(t0=10.70, crop=(1215, 950, 0))),     # acerca los pies
    ("v", 4.80, dict(t0=15.20, crop=(1215, 760, 0))),     # repeticiones bien hechas, piernas y cadera
    ("v", 2.60, dict(t0=25.70, crop=(1080, 1150, 240))),  # más cerca de la cadera
    ("v", 2.80, dict(t0=29.95, crop=(1215, 1150, 0))),    # se sienta y mira a cámara: cierre
]
ini = []; t = 0.0
for kind, dur, _ in PLAN: ini.append(t); t += dur
T_TOTAL = t; NF = int(round(T_TOTAL * FPS))
tm = lambda s: int(round(s * FPS))
F_PART = tm(ini[1]); F_CONG = F_PART + VIVO

# pantalla partida: recorte 1800x1600 (x 720, y 500) -> 1080x960 (escala 0,6): se ve el cuerpo casi entero
PC = (1800, 720, 500); SC = 1080 / PC[0]
P = lambda x, y, dy=0: ((x - PC[1]) * SC, (y - PC[2]) * SC + dy)
MAL = dict(t=4.40, tobillo=(945, 1730), rodilla=(1050, 1272), cadera=(1860, 1280))     # medido sobre el cuadro
BIEN = dict(t=21.60, tobillo=(997, 1730), rodilla=(1012, 1287), cadera=(1890, 1205), gluteo=(1800, 1360))
BANDA = (918, 1002)


def mitad(t_cong):
    t0 = t_cong - (VIVO - 1) / FPS
    seg = dict(src=TOMA, t0=t0, n=VIVO, crop=(PC[0], PC[1], PC[2]), hdr=True)
    vf = f"setpts=PTS-STARTPTS,fps={FPS},crop={PC[0]}:{int(PC[0] * 8 / 9)}:{PC[1]}:{PC[2]},scale=1080:960:flags=lanczos," + M.TM
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", TOMA, "-frames:v", str(VIVO), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         stdout=subprocess.PIPE)
    fr = []
    for _ in range(VIVO):
        b = p.stdout.read(1080 * 960 * 3)
        if len(b) < 1080 * 960 * 3: break
        fr.append(np.frombuffer(b, np.uint8).reshape(960, 1080, 3).copy())
    p.wait()
    while len(fr) < VIVO: fr.append(fr[-1].copy())
    return fr


def partida():
    arriba, abajo = mitad(MAL["t"]), mitad(BIEN["t"])
    for k in range(VIVO + CONG):
        img = np.vstack([arriba[min(k, VIVO - 1)], abajo[min(k, VIVO - 1)]])
        MK.banda(img, *BANDA)
        MK.etiqueta(img, 40, 40, False, SEMI); MK.etiqueta(img, 40, 1002 + 40, True, SEMI)
        c = k - VIVO
        if c >= 0:   # congelado: las líneas crecen como en T2 V4
            g1 = min(c / 9, 1); g2 = min(max(c - 9, 0) / 9, 1); g3 = min(max(c - 18, 0) / 6, 1)
            for d, dy in ((MAL, 0), (BIEN, 960)):
                MK.linea(img, P(*d["tobillo"], dy), P(*d["rodilla"], dy), g1)
                MK.linea(img, P(*d["rodilla"], dy), P(*d["cadera"], dy), g2)
            tb = P(*MAL["tobillo"]); MK.punteada(img, tb, (tb[0], P(*MAL["rodilla"])[1]), g3)       # cómo debería ir la tibia
            MK.brillo(img, P(*BIEN["gluteo"], 960), (82, 58), 0.6 * min(max(c - 10, 0) / 15, 1))    # glúteo
            kx, ky = P(*BIEN["rodilla"], 960)
            MK.texto(img, "90°", SEMI, 62, kx + 40, ky + 100, MK.VERDE, op=g3)
        yield img


def generar(overlay):
    for (kind, dur, cfg), t0 in zip(PLAN, ini):
        n = tm(t0 + dur) - tm(t0)
        src = M.cuadros(dict(src=TOMA, n=n, hdr=True, **cfg)) if kind == "v" else partida()
        for img in src: yield img


# ---------- textos (propuesta: Amy no habla en esta toma) ----------
BASE = 1480                                   # abajo, sobre el suelo oscuro: arriba está el ventanal blanco
X = Textos(tm, FU, base=BASE, sombra_fuerte=True)
X.titulo(0.10, 2.95, [("¿no sientes el glúteo", 0, None, None), ("en el hip thrust?", 1, 0.90, None)], base=BASE - 90)
mid = (BANDA[0] + BANDA[1]) // 2 + 18
X.cap(ini[1], ini[1] + VIVO / FPS, "fíjate en los pies", base=mid)
X.cap(ini[1] + VIVO / FPS, ini[2], "arriba, la tibia vertical", base=mid)
X.evento(F_CONG + 18, "clave")                # aparece el «90°»
X.titulo_linea(ini[2] + 0.05, ini[3], [("así no", 0, None)], tam=120, base=BASE - 20, clic=False)
X.cap(ini[3], ini[4], "acerca los pies")
X.titulo_linea(ini[4], ini[4] + 1.4, [("así ", 0, None), ("sí", 1, ini[4] + 0.3)], tam=120, base=BASE - 20)
X.cap(ini[4] + 1.4, ini[4] + 3.0, "tibias verticales arriba")
X.cap(ini[4] + 3.0, ini[5], [("aprieta arriba", 1), (" 1 segundo", 0)])
X.cap(ini[5], ini[5] + 1.3, "sube con el glúteo"); X.cap(ini[5] + 1.3, ini[6], "y baja controlado")
X.cap(ini[6], T_TOTAL, "guárdalo para tu próximo entreno")
F_SEG = tm(ini[6] + 0.15)
X.evento(F_SEG, "seguir"); X.evento(F_SEG + CARD.TAP, "toque")

avatar = cv2.imread(f"{S}/v1/avatar.png")
def overlay(img, f):
    if f < tm(ini[1]) and f >= tm(1.0): MK.etiqueta(img, 56, 250, False, SEMI)          # gancho: ✗
    if tm(ini[4]) <= f < tm(ini[6]): MK.etiqueta(img, 56, 250, True, SEMI)              # repeticiones bien hechas: ✓
    if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=1250)

if "--muestra" in sys.argv:
    want = {tm(1.5), F_PART + 20, F_CONG + 40, tm(ini[2] + 0.8), tm(ini[3] + 1.0), tm(ini[4] + 2.0), tm(ini[5] + 1.0), tm(ini[6] + 1.6)}
    hojas = []
    for f, img in enumerate(generar(None)):
        if f in want:
            overlay(img, f); hojas.append(cv2.resize(img, (270, 480)))
    cv2.imwrite(f"{W5}/muestra_{VER}.jpg", np.hstack(hojas)); sys.exit(0)

base = f"{W5}/base_{VER}.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", base], stdin=subprocess.PIPE)
nf = 0
for img in generar(None):
    overlay(img, nf); enc.stdin.write(img.tobytes()); nf += 1
enc.stdin.close(); enc.wait()
# sonido: ambiente real del gimnasio, bajito (sin silencio digital); la música la pone Instagram
amb_p = []
for (kind, dur, cfg), t0 in zip(PLAN, ini):
    src_t = cfg["t0"] if kind == "v" else BIEN["t"] - VIVO / FPS
    amb_p.append(A.leer(TOMA, src_t, dur + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25"))
amb, _ = A.unir(amb_p, 0.04); amb = A.a_lufs(amb, -30.0)
n = int(nf / FPS * A.SR); mez = np.zeros(n, np.float32); mez[:min(n, len(amb))] = amb[:n]
A.guardar(f"{W5}/amb_{VER}.wav", mez)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{W5}/amb_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{W5}/basea_{VER}.mp4"], check=True)
X.guardar(f"{W5}/basea_{VER}.mp4", f"{S}/out/AMY_T2_video5_{VER}_master.mp4", f"{W5}/proyecto_{VER}.json", f"{W5}/eventos_{VER}.json",
          niveles={"clave": -18.0, "seguir": -16.0, "toque": -15.0})
print("cuadros", nf, "de", NF, "= %.2f s" % (nf / FPS), "| claves:", sum(1 for e in X.ev if e["tipo"] == "clave"), "| sonidos:", len(X.ev))
