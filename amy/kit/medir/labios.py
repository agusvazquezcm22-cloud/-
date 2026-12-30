"""¿La voz final cae sobre los labios? Por pieza: desfase entre el envolvente de la voz final y el del crudo leído con el reloj de imagen (ms; + = la voz llega tarde). Hasta 20 ms no se nota.
uso: labios.py kit voz sola      (voz = carpeta con voz.wav y palabras.json; sola = salida de voz_sola.py)"""
import sys, json, subprocess, numpy as np
KIT, d, SOLA = sys.argv[1:4]; sys.path.insert(0, KIT); import amy_reel as M
V = M.Voz(f"{d}/palabras.json"); SR = 48000; lee = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
z = lee(f"{d}/voz.wav"); C = {}
def env(x, ts, w=0.012): i = np.clip((ts * SR).astype(int), int(w * SR), len(x) - int(w * SR) - 1); c = np.concatenate([[0], np.cumsum(np.float64(x) ** 2)]); k = int(w / 2 * SR); return np.log10(np.maximum((c[i + k] - c[i - k]) / (2 * k), 1e-7))
L = []
for e in dict.fromkeys(p["e"] for p in V.pz):
    r = V.reloj(e)
    for p in [q for q in V.pz if q["e"] == e]:
        n = p["clip"].split(".")[0]; C.setdefault(n, lee(f"{SOLA}/{n}.wav")); ts = np.arange(p["t0"] + p["m0"], p["t1"] - p["m1"], 0.002); a = env(C[n], np.array([r(t) for t in ts])); a = a - a.mean(); best = max((float((a * (lambda q: q - q.mean())(env(z, ts + s))).sum()), s) for s in np.arange(-0.08, 0.081, 0.002)); L.append(best[1] * 1000)
print("desfase por pieza (ms):", [int(round(q)) for q in L], "| mayor", max(map(abs, L)))
