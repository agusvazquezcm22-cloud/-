"""Pausas dentro de una toma hablada, para decidir dónde comprimir.
uso: pausas.py kit raw clip:desde:hasta ... [--min 0.18] [--umbral -19]
Imprime cada silencio (energía por debajo del umbral respecto del percentil 90 de la voz) con su inicio, fin y largo."""
import sys, numpy as np
sys.path.insert(0, sys.argv[1]); import amy_audio as A
a = sys.argv[3:]; mn, um = 0.18, -19.0
if "--min" in a: i = a.index("--min"); mn = float(a[i + 1]); del a[i:i + 2]
if "--umbral" in a: i = a.index("--umbral"); um = float(a[i + 1]); del a[i:i + 2]
for sp in a:
    c, t0, t1 = sp.split(":"); t0, t1 = float(t0), float(t1); x = A.leer(f"{sys.argv[2]}/{c}", t0, t1 - t0)
    e = A.energia(x, 0.01); e = np.convolve(np.pad(e, 1, mode="edge"), np.ones(3) / 3, "valid"); q = e < np.percentile(e, 90) + um; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * 0.01 >= mn: out.append((t0 + i * 0.01, t0 + j * 0.01))
            i = j
        else: i += 1
    print(c, " ".join(f"{u:.2f}-{v:.2f}({v - u:.2f})" for u, v in out))
