"""Voz montada + tiempos por palabra, sin volver a transcribir el montaje (Whisper inventa texto sobre la voz ya cortada):
los tiempos salen de la transcripción de cada crudo entero (medir/transcribir.py) corridos al lugar de cada pieza.
uso: voz_crudos.py kit raw tr out   (out/piezas.json = [[clip, desde, hasta, texto], ...]; tr/<clip>.json)
Salida: out/voz.wav y out/palabras.json"""
import sys, json, re, unicodedata, numpy as np
KIT, RAW, TR, OUT = sys.argv[1:5]
sys.path.insert(0, KIT)
import amy_audio as A
P = json.load(open(f"{OUT}/piezas.json"))
voces = {}; piezas = []
for n, a, b, txt in P:
    x = voces.setdefault(n, A.leer(f"{RAW}/{n}")); piezas.append(x[int(round(a * A.SR)):int(round(b * A.SR))])
niv = [float(np.percentile(A.energia(p), 90)) for p in piezas]; ref = float(np.median(niv))
piezas = [p * 10 ** (np.clip(ref - l, -8, 8) / 20) for p, l in zip(piezas, niv)]
voz, starts = A.unir(piezas, 0.03); A.guardar(f"{OUT}/voz.wav", voz)
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-zñ0-9]", "", s)
out = []
for i, (n, a, b, txt) in enumerate(P):
    tr = json.load(open(f"{TR}/{n.split('.')[0]}.json"))["words"]
    hw = [(w["w"].strip(), w["s"], w["e"]) for w in tr if w["s"] >= a - 0.35 and w["s"] < b - 0.05]
    g = txt.split(); gn = [norm(w) for w in g]; hn = [norm(w) for w, _, _ in hw]
    N, M = len(gn), len(hn); D = np.zeros((N + 1, M + 1)); D[:, 0] = np.arange(N + 1); D[0, :] = np.arange(M + 1); B = np.zeros((N + 1, M + 1), int)
    for x in range(1, N + 1):
        for y in range(1, M + 1):
            c = 0 if gn[x - 1] == hn[y - 1] else (0.6 if gn[x - 1][:3] == hn[y - 1][:3] else 1.2)
            o = (D[x - 1, y - 1] + c, D[x - 1, y] + 1, D[x, y - 1] + 1); k = int(np.argmin(o)); D[x, y] = o[k]; B[x, y] = k
    x, y = N, M; par = {}
    while x > 0 and y > 0:
        k = B[x, y]
        if k == 0: par[x - 1] = y - 1; x -= 1; y -= 1
        elif k == 1: x -= 1
        else: y -= 1
    t0, t1 = starts[i], starts[i] + (b - a); ws = []
    for gi, w in enumerate(g):
        if gi in par:
            _, s, e = hw[par[gi]]; ws.append({"w": w, "p": i, "s": round(min(max(t0 + s - a, t0 + 0.02), t1), 3), "e": round(min(t0 + e - a, t1), 3),
                                              "ok": gn[gi] == hn[par[gi]], "oido": hw[par[gi]][0]})
        else: ws.append({"w": w, "p": i, "s": None, "e": None, "ok": False, "oido": None})
    for k, o in enumerate(ws):
        if o["s"] is None:
            pv = next((ws[q] for q in range(k - 1, -1, -1) if ws[q]["s"] is not None), None)
            nx = next((ws[q] for q in range(k + 1, len(ws)) if ws[q]["s"] is not None), None)
            s = pv["e"] if pv else t0 + 0.02; e = nx["s"] if nx else s + 0.3; o["s"], o["e"] = round(s, 3), round(max(e, s + 0.08), 3)
    out += ws
json.dump({"starts": starts, "dur": len(voz) / A.SR, "palabras": out}, open(f"{OUT}/palabras.json", "w"), ensure_ascii=False, indent=0)
print("dur %.2f" % (len(voz) / A.SR), "starts", [round(s, 3) for s in starts])
print("distintas:", [(o["w"], o["oido"]) for o in out if not o["ok"]])
