"""Silencios reales de una voz montada: tramos por debajo del nivel de la voz. uso: silencios.py kit voz.wav palabras.json [min]"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import amy_audio as A
x = A.leer(sys.argv[2]); d = json.load(open(sys.argv[3])); m = float(sys.argv[4]) if len(sys.argv) > 4 else 0.15
e = A.energia(x, 0.005); e = np.convolve(np.pad(e, 1, mode="edge"), np.ones(3) / 3, "valid"); ref = np.percentile(e, 90); q = e < ref - 22
W = [w for w in d["palabras"] if w["s"] is not None]; P = d["piezas"]; i = 0; T = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        a, b = i * 0.005, j * 0.005
        if b - a >= m:
            an = [w for w in W if (w["s"] + w["e"]) / 2 < (a + b) / 2]; de = [w for w in W if (w["s"] + w["e"]) / 2 >= (a + b) / 2]
            pz = max((k for k, p in enumerate(P) if p["t0"] <= a), default=0); jn = any(abs(p["t0"] - (a + b) / 2) < 0.30 and a - 0.05 < p["t0"] < b + 0.05 for p in P); T += b - a
            print("%6.2f–%6.2f  %.2f s  %-6s %s | %s  (pieza %d%s, sale de %.0f dB a %.0f)" % (a, b, b - a, "JUNTA" if jn else "dentro", an[-1]["w"] if an else "·", de[0]["w"] if de else "·", pz, "", ref, e[i:j].mean()))
        i = j
    else: i += 1
print("total en silencios de %.2f s o más: %.2f s de %.2f" % (m, T, len(x) / A.SR))
