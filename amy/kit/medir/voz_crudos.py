"""Voz montada + tiempos por palabra, sin volver a transcribir el montaje (Whisper inventa texto sobre la voz ya cortada):
los tiempos salen de la transcripción de cada crudo (medir/transcribir.py) corridos al lugar de cada pieza.

uso: voz_crudos.py kit raw tr out [--sola dir] [--vel 0.93]
  --sola dir = la voz de cada crudo ya separada de la música del gimnasio (medir/voz_sola.py → dir/<clip>.wav, mismo largo que el crudo);
               debajo queda un tono de habitación neutro y muy bajo, para que las pausas no suenen a silencio digital
  --vel 0.93 = habla un 7 % más despacio sin cambiar el tono (o "vel" en una pieza, solo para esa). Los tiempos que se guardan ya son
               los finales y la imagen va a la misma velocidad (cada pieza lleva "vel": lo usa amy_reel.Voz.reloj); los "gap" van en tiempo final
  out/piezas.json = [{"clip", "a", "b", "gap", "txt", "e"}, ...]   a / b = primera y última energía de la voz en el crudo,
                    gap = silencio que se quiere hasta la pieza siguiente (s), e = escena
                    ("fix": {"palabra": s} opcional = dónde empieza de verdad en el crudo una palabra que la transcripción ubicó mal)
  tr/<clip>.json  = {"words": [{"w", "s", "e"}]} en tiempos del crudo
Qué hace: iguala el nivel de cada pieza; en las pausas baja la respiración hasta el ruido de la habitación (no la corta ni
mete silencio digital); si el crudo no tiene pausa suficiente completa con tono de habitación del mismo clip.
Salida: out/voz.wav y out/palabras.json {"piezas": [{clip, t0, t1, src0, m0, m1, e}], "palabras": [{w, s, e, p, esc}]}
  (t0, t1, src0, m0, m1) es justo lo que pide amy_camara.reloj_bloques."""
import sys, os, json, re, subprocess, unicodedata, numpy as np
KIT, RAW, TR, OUT = sys.argv[1:5]; _op = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
SOLA, VEL = _op("--sola"), float(_op("--vel") or 1)
sys.path.insert(0, KIT)
import amy_audio as A
SR, XF, HEAD = A.SR, 0.03, 0.06
P = json.load(open(f"{OUT}/piezas.json")); CL = {}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)


def clip(n):
    if n not in CL:
        x = A.leer(f"{SOLA}/{n.split('.')[0]}.wav" if SOLA else f"{RAW}/{n}"); e = A.energia(x, 0.01); e = np.convolve(np.pad(e, 1, mode="edge"), np.ones(3) / 3, "valid")
        piso = float(np.percentile(e, 6)); k = 30; s = np.convolve(e, np.ones(k) / k, "valid"); i = int(np.argmin(s))
        CL[n] = (x, e, piso, x[int(i * 0.01 * SR):int((i + k) * 0.01 * SR)])
    return CL[n]


def tono(n, largo):
    """Tono de habitación del clip, del largo pedido (muestras)."""
    q = clip(n)[3]; out = q.copy(); f = int(0.03 * SR); w = np.linspace(0, 1, f)
    while len(out) < largo: r = q[::-1].copy() if len(out) // len(q) % 2 else q.copy(); out = np.concatenate([out[:-f], out[-f:] * (1 - w) + r[:f] * w, r[f:]])
    return out[:largo]


def despacio(x, v):
    """La misma voz a v de velocidad, sin cambiar el tono (atempo: estira por ondas enteras; al medirlo quedó más natural que rubberband)."""
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={v:.6f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32); n = int(round(len(x) / v)); y = np.pad(y, (int(0.008 * SR), 0)); return np.pad(y, (0, max(n - len(y), 0)))[:n]      # atempo adelanta la voz 8 ms


piezas, info = [], []
for i, p in enumerate(P):
    x, e, piso, _ = clip(p["clip"]); a, b = p["a"], p["b"]; vel = float(p.get("vel") or VEL); v = e > np.percentile(e[int(a * 100):int(b * 100)], 90) - 19
    prev = next((q for q in range(int(a * 100) - 4, -1, -1) if v[q]), 0) / 100 + 0.02          # fin de lo que se oye antes
    sig = next((q for q in range(int(b * 100) + 5, len(v)) if v[q]), len(v)) / 100 - 0.03      # comienzo de lo que se oye después
    h = min(HEAD, max(a - prev, 0.012)); quiere = (p["gap"] + XF) * vel - HEAD; t = min(quiere, max(sig - b, 0.02)); falta = quiere - t
    y = x[int(round((a - h) * SR)):int(round((b + t) * SR))].copy()
    g = np.zeros(int(np.ceil(len(y) / SR * 100)) + 1); i0 = int(round((a - h) * 100))        # ganancia en dB cada 10 ms, solo en los silencios
    for k in range(len(g)):
        q = (i0 + k) / 100
        if q < a - 0.015 or q > b + 0.035: g[k] = np.clip(piso + 3 - e[min(i0 + k, len(e) - 1)], -22, 0)
    g = np.convolve(np.pad(g, 2, mode="edge"), np.ones(5) / 5, "valid"); g = np.where([(i0 + k) / 100 >= a - 0.005 and (i0 + k) / 100 <= b + 0.02 for k in range(len(g))], 0, g)
    y *= 10 ** (np.interp(np.arange(len(y)) / SR * 100, np.arange(len(g)) + 0.5, g) / 20)
    if falta > 0.005:
        r = tono(p["clip"], int((falta + 0.02) * SR)); f = int(0.02 * SR); w = np.linspace(0, 1, f); y = np.concatenate([y[:-f], y[-f:] * (1 - w) + r[:f] * w, r[f:]])
    info.append((a - h, h / vel, (len(y) / SR - h - (b - a)) / vel, vel)); piezas.append(y if vel == 1 else despacio(y, vel))
niv = [float(np.percentile(A.energia(y), 90)) for y in piezas]; ref = float(np.median(niv))
piezas = [y * 10 ** (np.clip(ref - l, -8, 8) / 20) for y, l in zip(piezas, niv)]
voz, starts = A.unir(piezas, XF)


def habitacion(n, db):
    """Aire de una habitación tranquila: ruido suave sin notas, entre 90 Hz y 7 kHz, a `db` dBFS."""
    f = np.fft.rfftfreq(n, 1 / SR); q = np.fft.rfft(np.random.RandomState(7).randn(n)) * np.where(f > 0, 1 / np.sqrt(np.maximum(f, 60)), 0) / (1 + (90 / np.maximum(f, 1)) ** 4) / (1 + (f / 7000) ** 4); y = np.fft.irfft(q, n); return (y / y.std() * 10 ** (db / 20)).astype(np.float32)


if SOLA: voz = voz + habitacion(len(voz), ref - 50)                                            # 50 dB por debajo de su voz
A.guardar(f"{OUT}/voz.wav", voz)

out = []; pz = []
for i, p in enumerate(P):
    n, a, b, txt = p["clip"], p["a"], p["b"], p["txt"]; s0, m0, m1, vel = info[i]; t0 = starts[i]; t1 = t0 + len(piezas[i]) / SR; e = clip(n)[1]
    pz.append(dict(clip=n, t0=round(t0, 4), t1=round(t1, 4), src0=round(s0, 4), m0=round(m0, 4), m1=round(m1, 4), e=p.get("e"), **({"sub": True} if p.get("sub") else {}), **({"vel": vel} if vel != 1 else {})))
    tr = json.load(open(f"{TR}/{n.split('.')[0]}.json"))["words"]
    hw = [(w["w"].strip(), w["s"], w["e"]) for w in tr if w["e"] > a + 0.03 and w["s"] < b - 0.03]
    g = txt.split(); gn = [norm(w) for w in g]; hn = [norm(w) for w, _, _ in hw]
    N, M = len(gn), len(hn); D = np.zeros((N + 1, M + 1)); D[:, 0] = np.arange(N + 1); D[0, :] = np.arange(M + 1); B = np.zeros((N + 1, M + 1), int)
    for r in range(1, N + 1):
        for y in range(1, M + 1):
            c = 0 if gn[r - 1] == hn[y - 1] else (0.6 if gn[r - 1][:3] == hn[y - 1][:3] else 1.2)
            o = (D[r - 1, y - 1] + c, D[r - 1, y] + 1, D[r, y - 1] + 1); k = int(np.argmin(o)); D[r, y] = o[k]; B[r, y] = k
    r, y = N, M; par = {}
    while r > 0 and y > 0:
        k = B[r, y]
        if k == 0: par[r - 1] = y - 1; r -= 1; y -= 1
        elif k == 1: r -= 1
        else: y -= 1
    um = np.percentile(e[int(a * 100):int(b * 100)], 90) - 17; ws = []
    for gi, w in enumerate(g):
        if gi not in par: ws.append(dict(w=w, p=i, esc=p.get("e"), s=None, e=None, ok=False, oido=None)); continue
        _, s, f = hw[par[gi]]; s, f = max(s, a), min(f, b)
        if gi == 0: s = a
        else:                                                                                  # si cae en silencio, va al comienzo de la voz
            q = int(s * 100); lim = int(min(f, b) * 100)
            if e[min(q + 2, len(e) - 1)] < um:
                while q < lim and not (e[q] > um and e[q + 1] > um and e[q + 2] > um): q += 1
                if q < lim: s = q / 100
        ws.append(dict(w=w, p=i, esc=p.get("e"), s=round(t0 + (s - s0) / vel, 3), e=round(t0 + (f - s0) / vel, 3), ok=gn[gi] == hn[par[gi]], oido=hw[par[gi]][0]))
    for w, q in p.get("fix", {}).items():                                                      # palabra mal ubicada por la transcripción: su comienzo real en el crudo
        k = next(k for k, o in enumerate(ws) if norm(o["w"]) == norm(w)); ws[k].update(s=round(t0 + (q - s0) / vel, 3)); ws[k]["e"] = max(ws[k]["e"] or 0, ws[k]["s"] + 0.08); (ws[k - 1].update(e=ws[k]["s"]) if k else None)
    for k, o in enumerate(ws):
        if o["s"] is None:
            pv = next((ws[q] for q in range(k - 1, -1, -1) if ws[q]["s"] is not None), None); nx = next((ws[q] for q in range(k + 1, len(ws)) if ws[q]["s"] is not None), None)
            s = pv["e"] if pv else t0 + m0; f = nx["s"] if nx else s + 0.3; o["s"], o["e"] = round(s, 3), round(max(f, s + 0.08), 3)
    out += ws
json.dump({"dur": len(voz) / SR, "piezas": pz, "palabras": out}, open(f"{OUT}/palabras.json", "w"), ensure_ascii=False, indent=0)
print("dur %.2f" % (len(voz) / SR), "| niveles", [round(l - ref, 1) for l in niv])
print("distintas:", [(o["w"], o["oido"]) for o in out if not o["ok"]])
