#!/usr/bin/env python3
"""Amy · Tanda 2 · video 3 (Mari, entrenar en casa). Montaje + proyecto de texto + eventos de sonido.
Uso: python3 -I video3_montaje.py <carpeta_trabajo> <kit> <version> [--solo-json]
Espera en <carpeta>/v3/raw las 5 tomas IMG_20xx.MOV y las 3 fotos; modelo de ruido en <carpeta>/nr/bd.rnnn."""
import sys, os, json, subprocess, wave, numpy as np, cv2
S, KIT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT); import amytext as T, amy_seguir as CARD
V = f"{S}/v3"; RAW = f"{V}/raw"; FPS = 30; W, H = 1080, 1920; SR = 48000
FU = {"light": f"{KIT}/fuentes/Montserrat-Light.ttf", "semibold": f"{KIT}/fuentes/Montserrat-SemiBold.ttf"}
VERDE = [188, 205, 157]; TR = -0.07; TS = 52.5
TM = "zscale=t=linear:npl=140,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=2,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.9"
# encuadres por toma (recorte w:h:x:y sobre 2160x3840), cara en el tercio superior
ENC = {"2021": {"med": "1440:2560:522:690", "close": "1080:1920:702:882"},
       "2024": {"med": "1440:2560:468:744", "close": "1080:1920:648:936"},
       "2027": {"med": "1440:2560:475:512", "close": "1080:1920:640:740", "lejos": "1080:1920:780:800"},   # Amy camina hacia la cámara
       "2028": {"med": "1440:2560:144:501", "close": "1080:1920:324:693"},
       "2030": {"med": "1080:1920:469:1125", "close": "864:1536:594:1159", "fin": "1080:1920:488:974"}}
g = lambda t: round(t * FPS) / FPS
# (toma, t0, t1, encuadre | "foto:<archivo>" | "broll:<clip>:<inicio s>")  — cortes solo en pausas medidas.
# Cada toma arranca ~60 ms antes del primer sonido de voz: si arranca antes se oye la inhalación.
# Overlays: stock de Amy (biblioteca de la Tanda 1) que no se usó en los videos 1 y 2.
# Alimentación -> clips de comida o cocina; entrenamiento -> clips de entreno.
SEG = [("2021", 7.17, 10.12, "med"), ("2021", 10.12, 12.05, "foto:foto_E42.png"),
       ("2024", 10.60, 13.62, "close"), ("2024", 13.62, 15.80, "broll:br3_cinta.mp4:0.0"), ("2024", 15.80, 17.80, "med"), ("2024", 17.80, 20.74, "close"),
       ("2027", 8.96, 12.86, "lejos"), ("2027", 12.86, 17.70, "med"), ("2027", 17.70, 20.34, "close"),
       ("2028", 35.93, 39.44, "med"), ("2028", 39.44, 41.86, "foto:foto_8ED.png"),
       ("2028", 45.78, 47.60, "close"), ("2028", 47.60, 50.42, "broll:br3_suelo.mp4:0.0"),
       ("2028", 50.42, 51.72, "med"), ("2028", 51.72, 53.38, "broll:br3_come.mp4:0.6"), ("2028", 53.38, 54.36, "med"),
       ("2028", 54.36, 55.84, "broll:br3_sarten.mp4:0.0"), ("2028", 55.84, 58.66, "close"),
       ("2028", 63.16, 64.18, "med"), ("2028", 64.18, 67.02, "broll:br3_dominadas.mp4:0.0"), ("2028", 67.02, 69.62, "close"),      # fuera: 2 intentos fallidos de «y número 3»
       ("2030", 6.24, 7.66, "med"), ("2030", 7.66, 9.50, "broll:br3_mancuernas.mp4:0.0"), ("2030", 9.50, 11.64, "med"), ("2030", 11.64, 15.62, "close"), ("2030", 15.62, 19.40, "foto:foto_A28.png"), ("2030", 19.40, 21.60, "fin")]
SEG = [(k, g(a), g(b), e) for k, a, b, e in SEG]
FIN = 14; T_SEGUIR = ("2030", 20.20)
out0 = []; n = 0
for k, a, b, e in SEG:
    c = int(round((b - a) * FPS)); out0.append((n, n + c)); n += c
NV = n; NF = NV + FIN
def tm(k, t):
    for (kk, a, b, _), (o0, o1) in zip(SEG, out0):
        if kk == k and a - 0.02 <= t <= b + 0.02: return max(o0, min(o0 + int(round((t - a) * FPS)), o1))
    raise ValueError((k, t))

def foto_frames(path, nfr):
    ph = cv2.imread(path, cv2.IMREAD_UNCHANGED)[..., :3]
    bg = cv2.resize(ph, (1920, 1920), interpolation=cv2.INTER_CUBIC)[:, 420:1500]
    bg = (cv2.GaussianBlur(bg, (0, 0), 40).astype(np.float32) * 0.42)
    CW = 1000; lab = np.zeros((CW, CW), np.float32)
    for txt, cx in (("antes", CW * 0.25), ("después", CW * 0.75)): T.draw_line(lab, txt, FU["light"], 56, TR, cx, CW - 40, "center")
    shd = np.clip(cv2.GaussianBlur(lab, (0, 0), 6) * 1.8, 0, 1) * 0.6
    for i in range(nfr):
        z = 1.0 + 0.035 * i / max(nfr - 1, 1); c = int(round(1080 / z)); o = (1080 - c) // 2
        p = cv2.resize(ph[o:o + c, o:o + c], (CW, CW), interpolation=cv2.INTER_AREA).astype(np.float32)
        p = p * (1 - shd[..., None]); p += (255 - p) * lab[..., None]
        m = np.zeros((CW, CW), np.float32); cv2.rectangle(m, (44, 0), (CW - 44, CW), 1, -1); cv2.rectangle(m, (0, 44), (CW, CW - 44), 1, -1)
        for cx, cy in ((44, 44), (CW - 44, 44), (44, CW - 44), (CW - 44, CW - 44)): cv2.circle(m, (cx, cy), 44, 1, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None] * min((i + 1) / 4.0, 1.0)
        img = bg.copy(); y, x = 330, 40; img[y:y + CW, x:x + CW] = img[y:y + CW, x:x + CW] * (1 - m) + p * m
        yield img.astype(np.uint8)

mux = f"{V}/basea_{VER}.mp4"
if "--solo-json" not in sys.argv:
    base = f"{V}/base_{VER}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", base], stdin=subprocess.PIPE)
    avatar = cv2.imread(f"{S}/v1/avatar.png"); f_seg = tm(*T_SEGUIR); f = 0; last = None
    for (k, a, b, e), (o0, o1) in zip(SEG, out0):
        nfr = o1 - o0
        if e.startswith("foto:"): src = foto_frames(f"{RAW}/{e[5:]}", nfr)
        elif e.startswith("broll:"):
            _, clip, t_in = e.split(":"); cb = cv2.VideoCapture(f"{S}/v1/{clip}"); cb.set(cv2.CAP_PROP_POS_FRAMES, int(float(t_in) * FPS))
            src = (cb.read()[1] for _ in range(nfr))
        else:
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.4f}", "-i", f"{RAW}/IMG_{k}.MOV", "-frames:v", str(nfr), "-vf", f"fps={FPS},crop={ENC[k][e]},scale={W}:{H}:flags=lanczos,{TM}",
                                  "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
            def rd(p=p, nfr=nfr):
                for _ in range(nfr):
                    buf = p.stdout.read(W * H * 3)
                    if len(buf) < W * H * 3: break
                    yield np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
            src = rd()
        c = 0
        for img in src:
            if f >= f_seg: CARD.dibujar(img, f - f_seg, avatar, cy=1380)
            enc.stdin.write(img.tobytes()); last = img; f += 1; c += 1
        while c < nfr: enc.stdin.write(last.tobytes()); f += 1; c += 1
        print(k, e, nfr, flush=True)
    for i in range(FIN): enc.stdin.write(last.tobytes())
    enc.stdin.close(); enc.wait()
    # ---- audio: ruido reducido por toma, niveles igualados, uniones con 8 ms de fundido ----
    aud = {}
    for k in ENC:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{RAW}/IMG_{k}.MOV", "-vn", "-ac", "1", "-ar", str(SR), "-af", f"highpass=f=80,arnndn=m={S}/nr/bd.rnnn:mix=0.8", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        aud[k] = np.frombuffer(raw, np.float32).copy()
    pieces = []; j = 0
    while j < len(SEG):
        k, a, b = SEG[j][0], SEG[j][1], SEG[j][2]
        while j + 1 < len(SEG) and SEG[j + 1][0] == k and abs(SEG[j + 1][1] - b) < 1e-6: j += 1; b = SEG[j][2]
        pieces.append((k, a, b)); j += 1
    def rms_voz(x):
        fr_ = x[:len(x) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr_ ** 2).mean(axis=1)); return np.sqrt((e[e > np.percentile(e, 60)] ** 2).mean())
    ref = {k: rms_voz(np.concatenate([aud[k][int(a * SR):int(b * SR)] for kk, a, b in pieces if kk == k])) for k in ENC}
    obj = np.median(list(ref.values())); fd = int(0.008 * SR); outa = []
    for k, a, b in pieces:
        nn = int(round((b - a) * SR)); x = aud[k][int(round(a * SR)):int(round(a * SR)) + nn].copy()
        if len(x) < nn: x = np.pad(x, (0, nn - len(x)))
        x *= obj / ref[k]; x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd); outa.append(x)
    outa.append(np.zeros(int(FIN / FPS * SR), np.float32))
    wv = f"{V}/voz_{VER}.wav"; w = wave.open(wv, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(np.concatenate(outa), -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", wv, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", "-c:a", "aac", "-b:a", "256k", mux], check=True)
    json.dump({"piezas_audio": pieces, "ganancia_dB": {k: round(float(20 * np.log10(obj / ref[k])), 1) for k in ENC}}, open(f"{V}/cortes_{VER}.json", "w"))

# ---------------- texto ----------------
adv = lambda t, fu, tam: T.line_alpha(t, FU[fu], tam, TR)[1]
subs, notas, titulos, ev = [], [], [], []
def cap(k, t0, t1, partes, base=1081):
    f0, f1 = tm(k, t0), tm(k, t1)
    if f1 <= f0: return
    if isinstance(partes, str): subs.append({"f0": f0, "f1": f1, "texto": partes, "base": base}); return
    ws = [adv(t, "semibold" if c else "light", TS) for t, c in partes]; x = 540 - (sum(ws) + TR * TS * (len(partes) - 1)) / 2
    for (t, c), w_ in zip(partes, ws):
        notas.append({"f0": f0, "f1": f1, "estilo": "clave" if c else "sub_parte", "lineas": [dict(texto=t, fuente="semibold" if c else "light", tam=TS, tracking=TR, x=round(x, 1), base=base)]}); x += w_ + TR * TS
    ev.append({"f": f0, "tipo": "clave"})
def titulo(k, t0, t1, lineas, tam=92, base=1090):
    """lineas: [(texto, clave?, t_ver|None, tam|None)]"""
    w_ = max(adv(t, "semibold" if c else "light", tz or tam) for t, c, _, tz in lineas); x = round(540 - w_ / 2, 1); out = []; y = base
    for i, (t, c, tv, tz) in enumerate(lineas):
        z = tz or tam
        if i: y += round(0.9 * z) if z == tam else 76
        d = dict(texto=t, fuente="semibold" if c else "light", tam=z, tracking=TR, x=x, base=y, estilo="titulo_clave" if c else "titulo_fino")
        if tv is not None: d["f_ver"] = tm(k, tv)
        if c: ev.append({"f": tm(k, tv if tv is not None else t0), "tipo": "clave"})
        out.append(d)
    titulos.append({"f0": tm(k, t0), "f1": tm(k, t1), "lineas": out})
def lista(k, t0, t1, items, x=150, base=1030):
    titulos.append({"f0": tm(k, t0), "f1": tm(k, t1), "lineas": [dict(texto=t, fuente="light", tam=60, tracking=TR, x=x, base=base + 74 * i, estilo="titulo_fino", f_ver=tm(k, tv)) for i, (t, tv) in enumerate(items)]})
    ev.extend({"f": tm(k, tv), "tipo": "lista"} for _, tv in items)
B2 = 1300; BF = 1500
def numero(k, t0, t1, txt):
    """Número grande en verde cuando Amy enumera (primero / segundo / número 3)."""
    titulos.append({"f0": tm(k, t0), "f1": tm(k, t1), "lineas": [dict(texto=txt, fuente="semibold", tam=250, tracking=0, x=round(540 - adv(txt, "semibold", 250) / 2, 1), base=985, estilo="titulo_clave")]})
numero("2028", 45.86, 47.60, "1"); numero("2028", 50.46, 51.72, "2"); numero("2028", 63.22, 64.18, "3")
# gancho visual pedido por Amy + lo que dice, más abajo
titulo("2021", 7.17, 10.12, [("Deja de pagar", 0, None, None), ("un gimnasio", 1, 7.50, None), ("al que no vas", 0, 7.90, None)], base=930)
cap("2021", 7.20, 7.86, "tú también llevas", B2); cap("2021", 7.86, 8.62, "un año pagando", B2); cap("2021", 8.62, 9.28, "gimnasio", B2); cap("2021", 9.28, 10.12, "al que no vas", B2)
cap("2021", 10.26, 11.04, "esto fue lo que hizo", BF); cap("2021", 11.04, 12.05, [("Mari", 1), (" en su casa", 0)], BF)
c = lambda *a: cap("2024", *a)
c(10.62, 10.94, "María"); c(10.94, 11.46, "al igual que tú"); c(11.46, 11.96, "pensaba que"); c(11.96, 12.62, [("para ", 0), ("perder grasa", 1)]); c(12.62, 13.62, "y cambiar su físico")
c(13.62, 14.10, "tenía que"); c(14.10, 14.88, [("matarse a cardio", 1)]); c(14.88, 15.80, "en el gimnasio"); c(16.00, 16.52, "pero tenía un"); c(16.52, 17.80, [("itinerario ", 0), ("muy ocupado", 1)])
lista("2024", 18.24, 19.60, [("niños", 18.28), ("trabajo", 18.68), ("la casa", 19.24)]); c(19.60, 20.74, "y no se lo permitía")
c = lambda *a: cap("2027", *a)
c(9.04, 9.76, "hasta que un día"); c(9.76, 10.48, "decidió que ya era"); c(10.48, 11.52, [("momento de ", 0), ("priorizarse", 1)]); c(11.52, 12.86, [("y no hizo ", 0), ("nada extremo", 1)])
c(12.90, 13.38, "simplemente"); titulo("2027", 13.38, 15.42, [("hicimos un plan", 0, None, None), ("que se adaptara a su vida", 1, 14.28, 64)])
c(15.42, 16.12, "para que pudiera"); c(16.12, 17.70, [("conseguir ese ", 0), ("cambio físico", 1)]); c(18.00, 18.88, "dentro del tiempo"); c(18.88, 19.42, "que ella tenía"); c(19.42, 20.34, [("en su ", 0), ("día a día", 1)])
c = lambda *a: cap("2028", *a)
c(35.96, 36.86, "y estas fueron"); c(36.86, 37.56, [("las ", 0), ("3 cosas", 1), (" que hizo", 0)]); c(37.56, 38.42, "para poder conseguir"); c(38.42, 39.44, "ese cambio físico")
c(39.44, 40.58, [("en solo ", 0), ("3 meses", 1)], BF); c(40.58, 41.86, [("perder ", 0), ("15 kilos", 1)], BF)
c(45.90, 46.42, [("primero", 1)]); c(46.42, 47.60, [("entrenó de ", 0), ("2 a 3 días", 1)]); c(47.60, 48.20, "en su casa"); c(48.20, 48.98, "en su espacio"); c(48.98, 49.66, "y con los recursos"); c(49.66, 50.42, "que tenía")
c(50.48, 50.96, [("segundo", 1)]); c(50.96, 51.72, "no dejó de comer"); c(51.72, 52.84, [("los alimentos ", 0), ("que le gustan", 1)]); c(52.84, 53.38, "no le prohibí"); c(53.38, 54.36, "ningún tipo de alimento")
c(54.36, 55.04, "sino que tenía una"); c(55.04, 55.84, [("dieta variada", 1)]); c(55.92, 56.56, "adaptada"); c(56.56, 57.40, "a sus gustos"); c(57.40, 57.88, "a su tiempo"); c(57.88, 58.66, "y a sus recursos")
c(63.24, 64.18, [("y ", 0), ("número 3", 1)]); c(64.18, 64.98, "dejó de empezar"); c(64.98, 65.66, "cada lunes"); c(65.66, 67.02, [("sino que ", 0), ("fue constante", 1)])
c(67.16, 67.80, "y así es que"); c(67.80, 68.34, "pudo ver"); c(68.34, 69.62, [("los cambios", 1), (" en el tiempo", 0)])
c = lambda *a: cap("2030", *a)
c(6.30, 7.18, "así que ya no tienes"); c(7.18, 7.66, [("excusas", 1)]); c(7.66, 8.64, "no te falta un gimnasio"); c(8.64, 9.50, [("te falta ", 0), ("un plan", 1)]); c(9.50, 10.48, "adaptado a tu vida"); c(10.48, 11.64, "y que puedas mantener")
c(11.78, 12.62, "por eso te he preparado"); c(12.62, 13.42, [("una ", 0), ("guía gratuita", 1)]); c(13.42, 14.04, "para que puedas"); c(14.04, 14.94, "comenzar desde ya"); c(14.94, 15.62, "a implementar")
c(15.62, 16.34, "lo que hizo Mari", BF); c(16.34, 17.76, [("para perder ", 0), ("esos 15 kilos", 1)], BF); c(17.76, 19.40, [("en tan solo ", 0), ("3 meses", 1)], BF)
titulo("2030", 19.66, 21.60, [("comenta", 0, None, None), ("GUÍA", 1, 20.06, None), ("y te la regalo", 0, 20.36, 60)], base=1040)
titulos[-1]["f1"] = NF
for (k, a, b, e), (o0, o1) in zip(SEG, out0):
    if e.startswith("foto:") or e.startswith("broll:"): ev.append({"f": o0, "tipo": "foto"})
ev += [{"f": tm(*T_SEGUIR), "tipo": "seguir"}, {"f": tm(*T_SEGUIR) + CARD.TAP, "tipo": "toque"}]
# Amy lleva musculosa blanca: sombra más fuerte para que el texto blanco se lea encima
SH = {"sombra_op": 0.8, "sombra_sigma": 7, "sombra_gan": 3.0, "sombra_dy": 2}; SH2 = {"sombra_op": 0.78, "sombra_sigma": 11, "sombra_gan": 3.0, "sombra_dy": 2}
P = {"video": mux, "salida": f"{S}/out/AMY_T2_video3_{VER}_master.mp4", "limpiar_original": False, "fuentes": FU,
     "estilo": {"subtitulo": {"fuente": "light", "tam": TS, "tracking": TR, "x_centro": 540, "base": 1081, **SH}, "sub_parte": SH, "clave": {"color": VERDE, **SH}, "titulo_fino": SH2, "titulo_clave": {"color": VERDE, **SH2}},
     "subtitulos": subs, "titulos": titulos, "notas": notas}
json.dump(P, open(f"{V}/proyecto_{VER}.json", "w"), ensure_ascii=False, indent=1)
json.dump({"fps": FPS, "eventos": sorted(ev, key=lambda e: e["f"])}, open(f"{V}/eventos_{VER}.json", "w"))
print("cuadros", NF, "= %.2f s" % (NF / FPS), "| sonidos", len(ev))
