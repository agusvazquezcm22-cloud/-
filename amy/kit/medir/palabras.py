"""Arma la voz del video 6 v02 con los trozos dados, la transcribe con tiempos por palabra (whisper medium)
y alinea esas palabras con el guion escrito. Salida: w/voz.wav, w/palabras.json"""
import sys, json, re, unicodedata, numpy as np
KIT, RAW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
import amy_audio as A
P = json.load(open(f"{OUT}/piezas.json"))
voces = {}
piezas = []
for n, a, b, txt in P:
    x = voces.setdefault(n, A.leer(f"{RAW}/{n}"))
    piezas.append(x[int(round(a * A.SR)):int(round(b * A.SR))])
niv = [float(np.percentile(A.energia(p), 90)) for p in piezas]; ref = float(np.median(niv))
piezas = [p * 10 ** (np.clip(ref - l, -8, 8) / 20) for p, l in zip(piezas, niv)]
voz, starts = A.unir(piezas, 0.03)
A.guardar(f"{OUT}/voz.wav", voz)
import whisper
m = whisper.load_model("medium")
r = m.transcribe(f"{OUT}/voz.wav", language="es", word_timestamps=True, fp16=False, condition_on_previous_text=False,
                 initial_prompt="Mi reina, esto no te está engordando. La galletica, el pedacito de pan, el queso de la nevera.")
hw = [(w["word"].strip(), w["start"], w["end"]) for s in r["segments"] for w in s.get("words", [])]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-zñ0-9]", "", s)
# guion: palabras con su trozo
G = []
for i, (n, a, b, txt) in enumerate(P):
    for w in txt.split(): G.append((w, i))
gn = [norm(w) for w, _ in G]; hn = [norm(w) for w, _, _ in hw]
# alineación (Needleman-Wunsch) guion <-> whisper
N, M = len(gn), len(hn); D = np.zeros((N + 1, M + 1)); D[:, 0] = np.arange(N + 1); D[0, :] = np.arange(M + 1); B = np.zeros((N + 1, M + 1), int)
for i in range(1, N + 1):
    for j in range(1, M + 1):
        c = 0 if gn[i - 1] == hn[j - 1] else (0.6 if gn[i - 1][:3] == hn[j - 1][:3] else 1.2)
        opts = (D[i - 1, j - 1] + c, D[i - 1, j] + 1, D[i, j - 1] + 1); k = int(np.argmin(opts)); D[i, j] = opts[k]; B[i, j] = k
i, j = N, M; par = {}
while i > 0 and j > 0:
    k = B[i, j]
    if k == 0: par[i - 1] = j - 1; i -= 1; j -= 1
    elif k == 1: i -= 1
    else: j -= 1
out = []
for gi, (w, pi) in enumerate(G):
    if gi in par: hw_ = hw[par[gi]]; out.append({"w": w, "p": pi, "s": round(hw_[1], 3), "e": round(hw_[2], 3), "ok": gn[gi] == hn[par[gi]]})
    else: out.append({"w": w, "p": pi, "s": None, "e": None, "ok": False})
# huecos: interpolar dentro del trozo
for k, o in enumerate(out):
    if o["s"] is None:
        prev = next((out[q] for q in range(k - 1, -1, -1) if out[q]["s"] is not None), None)
        nxt = next((out[q] for q in range(k + 1, len(out)) if out[q]["s"] is not None), None)
        s = prev["e"] if prev else 0.0; e = nxt["s"] if nxt else s + 0.3
        o["s"], o["e"] = round(s, 3), round(max(e, s + 0.08), 3)
json.dump({"starts": starts, "dur": len(voz) / A.SR, "whisper": r["text"], "palabras": out}, open(f"{OUT}/palabras.json", "w"), ensure_ascii=False, indent=0)
print("dur %.2f" % (len(voz) / A.SR)); print(r["text"])
print("sin alinear:", [o["w"] for o in out if not o["ok"]])
