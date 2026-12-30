"""Primera y última letra de cada pieza medidas en la voz separada (voz > -25 dB o eses > -11 dB del nivel de la frase, 20 ms seguidos).
Con la música del gimnasio de fondo los bordes se pasan de largo hasta 0,3 s: medirlos siempre acá.  uso: bordes_voz.py piezas.json sola   (sola = salida de voz_sola.py)"""
import sys, json, subprocess, numpy as np
PZ, SOLA = sys.argv[1:3]; SR = 48000; P = json.load(open(PZ)); X = {}
lee = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
f = np.fft.rfftfreq(960, 1 / SR); h = np.hanning(960)
for i, p in enumerate(P):
    n = p["clip"].split(".")[0]; x = X.setdefault(n, lee(f"{SOLA}/{n}.wav")); ts = np.arange(max(p["a"] - 0.25, 0.02), p["b"] + 0.35, 0.01); Z = np.array([np.abs(np.fft.rfft(np.pad(x[int((k - 0.01) * SR):int((k - 0.01) * SR) + 960], (0, 960))[:960] * h)) ** 2 for k in ts]); a = 10 * np.log10(Z[:, (f >= 90) & (f < 4000)].sum(1) + 1e-9); b = 10 * np.log10(Z[:, (f >= 4000) & (f < 11000)].sum(1) + 1e-9)
    d = (ts > p["a"]) & (ts < p["b"]); on = (a > np.percentile(a[d], 92) - 25) | (b > np.percentile(b[d], 92) - 11); on2 = on & np.roll(on, 1); I = np.nonzero(on2)[0]; ini = ts[I[0]] - 0.01 if I[0] > 1 else None; fin = ts[I[-1]]
    dentro = ts[np.nonzero(on2 & (ts >= p["a"] - 0.02))[0][0]] - 0.01; fuera = ts[np.nonzero(on2 & (ts <= p["b"] + 0.06))[0][-1]]
    print("%2d %s %-3s a %.3f → %.2f (antes suena desde %s) | b %.3f → %.2f (después suena hasta %.2f)  «%s … %s»%s" % (i, n[4:], p["e"], p["a"], dentro, "%.2f" % ini if ini else "-", p["b"], fuera, fin, p["txt"].split()[0], p["txt"].split()[-1], "   <--" if abs(dentro - p["a"]) > 0.05 or abs(fuera - p["b"]) > 0.05 else ""))
