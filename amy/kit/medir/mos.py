"""DNSMOS P.835 (calidad de voz SIG, fondo BAK, total OVRL; 1 a 5) + nivel en las pausas.  uso: mos.py sig_bak_ovr.onnx original.wav otro.wav …
El modelo viene en el paquete speechmos (dnsmos_models/). Sirve para comparar dos versiones de la misma voz, no como nota absoluta."""
import sys, subprocess, numpy as np, onnxruntime as o
S = sys.argv.pop(1); so = o.SessionOptions(); so.intra_op_num_threads = 4; m = o.InferenceSession(S, so); i = m.get_inputs()[0].name
def lee(p, sr): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def mos(x):
    n = int(9.01 * 16000)
    while len(x) < n: x = np.concatenate([x, x])
    r = [m.run(None, {i: x[k:k + n][None].astype(np.float32)})[0][0] for k in range(0, len(x) - n + 1, 16000)]; s, b, v = np.mean(r, 0)
    return np.polyval([-0.08397278, 1.22083953, 0.0052439], s), np.polyval([-0.13166888, 1.60915514, -0.39604546], b), np.polyval([-0.06766283, 1.11546468, 0.04602535], v)
def e10(x, sr=48000): k = sr // 100; q = len(x) // k; return 10 * np.log10((x[:q * k].reshape(q, k) ** 2).mean(1) + 1e-12)
ref = lee(sys.argv[1], 48000); er = e10(ref); alto = np.percentile(er, 90); pausa = er < np.percentile(er, 90) - 20; voz = er > alto - 8
f = np.fft.rfftfreq(2048, 1 / 48000); B = [(80, 250), (250, 700), (700, 2000), (2000, 4000), (4000, 8000), (8000, 14000)]
def bandas(x, idx): Q = [np.abs(np.fft.rfft(x[j * 480:j * 480 + 2048] * np.hanning(2048))) ** 2 for j in idx if j * 480 + 2048 <= len(x)]; q = np.mean(Q, 0); return np.array([10 * np.log10(q[(f >= a) & (f < b)].sum() + 1e-12) for a, b in B])
br = bandas(ref, np.nonzero(voz)[0])
for p in sys.argv[1:]:
    x = lee(p, 48000); x = x[:len(ref)]; e = e10(x); k = min(len(e), len(er)); s, b, v = mos(lee(p, 16000)); d = bandas(x, np.nonzero(voz)[0]) - br
    print("%-34s SIG %.2f BAK %.2f OVRL %.2f | pausas %.1f dB (voz %.1f, dif %.1f) p10 %.1f | bandas voz %s" % (p.split("/")[-1] if "lim" not in p else p[-26:], s, b, v, np.median(e[:k][pausa[:k]]), np.percentile(e, 90), np.percentile(e, 90) - np.median(e[:k][pausa[:k]]), np.percentile(e, 10), np.round(d, 1)))
