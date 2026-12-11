#!/usr/bin/env python3
"""Amy · Tanda 2 · video 5 (hip thrust: pies lejos / pies bajo las rodillas). Sin voz: textos nuestros.
Corrección pedida por Amy en la web de revisión (10/12, en el 0:20):
  «Comienza solo con el que está mal que se vea un poco más completo señalando las cosas que están mal como la
   posición de los pies o la cabeza y luego pon el que está bien señalando lo que está bien por último pones los
   dos uno arriba del otro el malo con una x roja y el bueno ✅»
Estructura que sale de eso:
  1. MAL solo y con el cuerpo entero: la toma es horizontal, así que va en un panel 1080x1122 con el mismo cuadro
     desenfocado y oscurecido detrás. Dos repeticiones y congelado arriba: línea en la tibia y el muslo, guía
     punteada y llamadas ✗ «pies muy lejos» y ✗ «cabeza levantada».
  2. Puente en vertical: sentada, se mide y acerca los pies («acerca los pies»). Además evita dos tramos
     seguidos con el mismo encuadre.
  3. BIEN en el mismo panel: una repetición y congelado arriba con «90°», brillo en el glúteo y llamadas ✓.
  4. Los dos, uno arriba del otro (mal arriba, bien abajo), con la X roja y el ✅. Entra la tarjeta Seguir
     sobre el suelo de la mitad de arriba (no tapa el cuerpo ni el ✅).
Uso: python3 -I video5_montaje.py <carpeta_trabajo> <kit> <version> [--muestra]
Espera en <carpeta>/v45/raw/v5_IMG_2631.MOV (horizontal 3840x2160; los metadatos lo giran 180° y ffmpeg lo endereza).

Qué muestra la toma: 0-5 s repeticiones con los pies lejos (arriba en ~1,0 / 2,4 / 4,4 s), la cabeza levantada mirando
al frente; 10,8-12,6 s sentada se mide los pies; 15-30 s repeticiones bien hechas (arriba en ~22,0 / 24,8 / 28,0 s),
tibia vertical y cabeza apoyada hacia atrás."""
import sys, os, subprocess, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A, amy_montaje as M, amy_seguir as CARD, amy_marcas as MK
from amy_texto import Textos

RAW = f"{S}/v45/raw"; W5 = f"{S}/v45/v5"; os.makedirs(W5, exist_ok=True)
TOMA = f"{RAW}/v5_IMG_2631.MOV"; FPS = 30
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}
SEMI = FU["semibold"]
tm = lambda s: int(round(s * FPS))

# ---------- geometría (coordenadas del crudo ya enderezado, 3840x2160) ----------
X0, CW = 820, 2080; SC = 1080 / CW                     # el cuerpo va de x≈850 (pies) a x≈2900 (coleta)
PH = int(round(2160 * SC)); PY = (1920 - PH) // 2      # panel del cuerpo entero: 1080x1122 en y=399
P1 = lambda x, y: ((x - X0) * SC, y * SC + PY)
Y2 = 150; H2 = int(round(960 / SC))                    # mitades de la comparación: recorte 2080x1849 -> 1080x960
P2 = lambda x, y, dy: ((x - X0) * SC, (y - Y2) * SC + dy)
# puntos medidos sobre el cuadro congelado (arriba de la repetición)
MAL = dict(t=4.40, tobillo=(900, 1720), rodilla=(1040, 1225), cadera=(1860, 1260), cabeza=(2590, 930))
BIEN = dict(t=28.00, tobillo=(1010, 1740), rodilla=(1015, 1210), cadera=(1860, 1220), gluteo=(1780, 1330),
            cabeza=(2620, 960))

# ---------- tiempos (cuadros) ----------
VIVO1, CONG1 = 126, 96          # 1. mal: dos repeticiones + congelado con llamadas
N2 = 48                         # 2. puente: se acerca los pies
VIVO3, CONG3 = 84, 96           # 3. bien: una repetición + congelado con llamadas
VIVO4, CONG4 = 36, 124          # 4. comparación: subida en vivo + congelado con X / ✅ y tarjeta
F2 = VIVO1 + CONG1; F3 = F2 + N2; F4 = F3 + VIVO3 + CONG3; NF = F4 + VIVO4 + CONG4
FC1, FC3, FC4 = VIVO1, F3 + VIVO3, F4 + VIVO4             # inicio de cada congelado
F_SEG = FC4 + 50                                          # tarjeta Seguir
T_PUENTE = 11.0                                           # 2. en el crudo


def leer(t0, n, cw, ch, x0, y0, ow, oh):
    """Cuadros BGR (oh x ow) de un recorte cualquiera del crudo, pasados a SDR."""
    vf = f"setpts=PTS-STARTPTS,fps={FPS},crop={cw}:{ch}:{x0}:{y0},scale={ow}:{oh}:flags=lanczos," + M.TM
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", TOMA, "-frames:v", str(n), "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    tam = ow * oh * 3; last = None
    for _ in range(n):
        b = p.stdout.read(tam)
        if len(b) < tam: break
        last = np.frombuffer(b, np.uint8).reshape(oh, ow, 3).copy(); yield last
        n -= 1
    p.stdout.close(); p.wait()
    for _ in range(n): yield last.copy()


def lienzo(panel, y=PY):
    """Panel horizontal sobre el mismo cuadro ampliado, desenfocado y oscurecido (fondo 1080x1920)."""
    h = panel.shape[0]
    sm = cv2.resize(panel, (135, max(h // 8, 1)), interpolation=cv2.INTER_AREA)
    k = 240 / sm.shape[0]; sm = cv2.resize(sm, (int(round(135 * k)), 240), interpolation=cv2.INTER_LINEAR)
    x = (sm.shape[1] - 135) // 2; sm = cv2.GaussianBlur(sm[:, x:x + 135], (0, 0), 5)
    g = cv2.cvtColor(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    sm = cv2.addWeighted(sm, 0.7, g, 0.3, 0)                               # un poco menos de color
    img = (cv2.resize(sm, (1080, 1920), interpolation=cv2.INTER_CUBIC).astype(np.float32) * 0.36).astype(np.uint8)
    img[y:y + h] = panel
    return img


rampa = lambda c, a, d: min(max((c - a) / d, 0.0), 1.0)


def marcas_mal(img, f, c):
    MK.etiqueta_signo(img, 40, PY + 28, False, SEMI, op=rampa(f, tm(1.0), 6))           # «✗ incorrecto»
    if c < 0: return
    tb, rd, cd = P1(*MAL["tobillo"]), P1(*MAL["rodilla"]), P1(*MAL["cadera"])
    MK.linea(img, tb, rd, rampa(c, 0, 9)); MK.linea(img, rd, cd, rampa(c, 9, 9))
    MK.punteada(img, tb, (tb[0], rd[1]), rampa(c, 18, 6))                               # dónde debería ir la rodilla
    MK.llamada(img, tb, (150, PY + 1040), "pies muy lejos", False, SEMI, c - 12, tam=40)
    MK.llamada(img, P1(*MAL["cabeza"]), (870, PY + 291), "cabeza levantada", False, SEMI, c - 36, tam=40, lado="izq")


def marcas_bien(img, f, c):
    MK.etiqueta_signo(img, 40, PY + 28, True, SEMI, op=rampa(f, F3, 6))                 # «✓ correcto»
    if c < 0: return
    tb, rd, cd = P1(*BIEN["tobillo"]), P1(*BIEN["rodilla"]), P1(*BIEN["cadera"])
    MK.brillo(img, P1(*BIEN["gluteo"]), (160 * SC, 110 * SC), 0.6 * rampa(c, 10, 15))   # glúteo
    MK.linea(img, tb, rd, rampa(c, 0, 9)); MK.linea(img, rd, cd, rampa(c, 9, 9))
    MK.texto(img, "90°", SEMI, 54, rd[0] + 34, rd[1] + 86, MK.VERDE, op=rampa(c, 18, 6))
    MK.llamada(img, tb, (170, PY + 1040), "pies bajo las rodillas", True, SEMI, c - 14, tam=40)
    MK.llamada(img, P1(*BIEN["cabeza"]), (870, PY + 301), "cabeza relajada", True, SEMI, c - 36, tam=40, lado="izq")


def marcas_comp(img, c):
    img[957:963] = (img[957:963].astype(np.float32) * 0.3).astype(np.uint8)            # unión de las dos mitades
    if c < 0: return
    for d, dy in ((MAL, 0), (BIEN, 960)):
        tb, rd, cd = P2(*d["tobillo"], dy), P2(*d["rodilla"], dy), P2(*d["cadera"], dy)
        MK.linea(img, tb, rd, rampa(c, 0, 9)); MK.linea(img, rd, cd, rampa(c, 9, 9))
    MK.insignia(img, 95, 200, 110, False, c - 6)                                        # la X roja (debajo del encabezado de IG)
    MK.insignia(img, 95, 960 + 200, 110, True, c - 16)                                  # el ✅, a la misma altura en su mitad


avatar = cv2.imread(f"{S}/v1/avatar.png")


def generar():
    f = 0
    # 1. mal, cuerpo entero
    last = None
    for pan in leer(MAL["t"] - (VIVO1 - 1) / FPS, VIVO1, CW, 2160, X0, 0, 1080, PH):
        img = lienzo(pan); marcas_mal(img, f, -1); yield img; f += 1; last = pan
    fijo = lienzo(last)
    for c in range(CONG1):
        img = fijo.copy(); marcas_mal(img, f, c); yield img; f += 1
    # 2. puente vertical
    for img in M.cuadros(dict(src=TOMA, t0=T_PUENTE, n=N2, crop=(1215, 950, 0), hdr=True)):
        yield img; f += 1
    # 3. bien, cuerpo entero
    for pan in leer(BIEN["t"] - (VIVO3 - 1) / FPS, VIVO3, CW, 2160, X0, 0, 1080, PH):
        img = lienzo(pan); marcas_bien(img, f, -1); yield img; f += 1; last = pan
    fijo = lienzo(last)
    for c in range(CONG3):
        img = fijo.copy(); marcas_bien(img, f, c); yield img; f += 1
    # 4. uno arriba del otro
    arr = leer(MAL["t"] - (VIVO4 - 1) / FPS, VIVO4, CW, H2, X0, Y2, 1080, 960)
    aba = leer(BIEN["t"] - (VIVO4 - 1) / FPS, VIVO4, CW, H2, X0, Y2, 1080, 960)
    for a, b in zip(arr, aba):
        last = np.vstack([a, b]); img = last.copy(); marcas_comp(img, -1); yield img; f += 1
    for c in range(CONG4):
        img = last.copy(); marcas_comp(img, c)
        if f >= F_SEG: CARD.dibujar(img, f - F_SEG, avatar, cy=900)
        yield img; f += 1


# ---------- textos (Amy no habla en esta toma) ----------
X = Textos(tm, FU, base=1480, sombra_fuerte=True)
TB = 235                                        # títulos en la franja de arriba (0-399), lejos de la interfaz de IG
X.titulo(0.10, FC1 / FPS, [("¿no sientes el glúteo", 0, None, None), ("en el hip thrust?", 1, 0.90, None)], base=TB)
X.cap(FC1 / FPS, F2 / FPS, "fíjate en los pies y la cabeza", base=TB + 33)
X.cap(F2 / FPS, F3 / FPS, [("acerca los pies", 1)])                                       # puente, sobre el suelo
X.titulo(F3 / FPS, F4 / FPS, [("así sí", 0, None, None), ("trabaja el glúteo", 1, (FC3 + 18) / FPS, None)], base=TB,
         centrado=True)                                                                    # «así sí» centrado (Agus, 11/12)
X.evento(FC4 + 6, "clave"); X.evento(FC4 + 16, "clave")                                   # la X y el ✅
X.evento(F_SEG, "seguir"); X.evento(F_SEG + CARD.TAP, "toque")

if "--muestra" in sys.argv:                     # cuadros sueltos con las alturas de los textos marcadas
    want = [tm(2.0), FC1 + 70, F2 + 30, F3 + 40, FC3 + 70, FC4 + 30, F_SEG + 60]
    hojas = []
    for f, img in enumerate(generar()):
        if f in want:
            im = img.copy()
            for y in (TB, TB + 83, TB + 33, 1480): cv2.line(im, (0, y), (1080, y), (0, 0, 255), 2)
            cv2.putText(im, "%.2f" % (f / FPS), (20, 1900), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
            hojas.append(cv2.resize(im, (540, 960)))
        if f >= max(want): break
    cv2.imwrite(f"{W5}/muestra_{VER}.jpg", np.hstack(hojas)); print("muestra", len(hojas), "| total %.2f s" % (NF / FPS)); sys.exit(0)

base = f"{W5}/base_{VER}.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", base], stdin=subprocess.PIPE)
nf = 0
for img in generar():
    enc.stdin.write(img.tobytes()); nf += 1
enc.stdin.close(); enc.wait()
assert nf == NF, (nf, NF)
# sonido: sin ambiente (pedido de Amy, 11/12: le pone música ella). Solo quedan los clics que suma amy_sonidos.
# Con AMBIENTE = True vuelve el ambiente real del gimnasio, bajito y continuo.
AMBIENTE = False
n = int(nf / FPS * A.SR); mez = np.zeros(n, np.float32)
if AMBIENTE:
  amb_p = [A.leer(TOMA, MAL["t"] - (VIVO1 - 1) / FPS, (VIVO1 + CONG1) / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25"),
         A.leer(TOMA, T_PUENTE, N2 / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25"),
         A.leer(TOMA, BIEN["t"] - (VIVO3 - 1) / FPS, (VIVO3 + CONG3) / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25"),
         A.leer(TOMA, 12.6, (VIVO4 + CONG4) / FPS + 0.04, ch=1, af="highpass=f=60,alimiter=limit=0.25")]
  amb, _ = A.unir(amb_p, 0.04); amb = A.a_lufs(amb, -30.0); mez[:min(n, len(amb))] = amb[:n]
A.guardar(f"{W5}/amb_{VER}.wav", mez)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{W5}/amb_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{W5}/basea_{VER}.mp4"], check=True)
X.guardar(f"{W5}/basea_{VER}.mp4", f"{S}/out/AMY_T2_video5_{VER}_master.mp4", f"{W5}/proyecto_{VER}.json", f"{W5}/eventos_{VER}.json",
          niveles={"clave": -18.0, "seguir": -16.0, "toque": -15.0})
print("cuadros", nf, "= %.2f s" % (nf / FPS), "| claves:", sum(1 for e in X.ev if e["tipo"] == "clave"), "| sonidos:", len(X.ev))
