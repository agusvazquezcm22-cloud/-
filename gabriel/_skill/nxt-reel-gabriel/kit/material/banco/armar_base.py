"""Primera version de un video a partir del crudo y del material ya elegido.
Uso: python3 armar_base.py NN crudo.mp4 pal.json salida.py [--guia texto.txt] [--solo-tiempos]
  1. alinea lo que Gabriel dice de verdad (transcripcion) con las frases de la guia y le da a cada toma su segundo exacto;
  2. reparte las tomas partidas (7, 7b) por su frase, y parte con la alternativa las que duran mas de 2,6 s;
  3. propone las tarjetas de subtitulos: linea blanca + palabra clave, sin cruzar puntos ni cortes, ninguna de menos de 0,7 s;
  4. mide la altura y el centro de la cabeza en el crudo y escribe el config listo para la hoja de cuadros.
Lo que dijo distinto de la guia, lo que se salteo y lo que agrego queda en un informe: es lo primero que hay que leer."""
import sys, re, json, os, difflib, unicodedata, subprocess, argparse
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); KIT = '/home/user/-/gabriel/_kit'; sys.path[:0] = [AQUI, KIT]
FPS = 30
VACIAS = set('''a al ante aquel aquella aun aunque cada como con contra cual cuando cuanto de del desde donde e el ella ellos en entre era eran es esa ese eso esta estaba este esto fue ha habia han hasta hay he iba la las le les lo los mas me mi mis muy ni no nos o para pero por porque pues que quien se sea ser si sin sino so sobre son su sus tan te ti tu tus un una uno unos unas y ya yo tuvo casi solo todo toda algo asi'''.split())
def norm(w): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode())
_c = {}
def sim(a, b):
    if a == b: return 1.0
    if (a, b) not in _c: _c[a, b] = difflib.SequenceMatcher(None, a, b).ratio() if a and b else 0
    return _c[a, b]


def leer_guia(s):
    L, blo = [], ''; cu = s[s.index('LISTA DE TOMAS'):]; fin = cu.rfind('LINKS'); cu = cu[:fin] if fin > 0 else cu
    for l in cu.split('\n')[1:]:
        m = re.match(r'(\d+)\. \(([\d,]+)\s*[–-]\s*([\d,]+) s\)\s*(.*?)\s*→\s*(.*)', l)
        if m: L.append(dict(id=m.group(1), t=[float(m.group(i).replace(',', '.')) for i in (2, 3)], frase=' '.join(re.findall(r'"(.*?)"(?:\s|$)', m.group(4)) or [m.group(4)]), pide=m.group(5), bloque=blo))
        elif l.strip() and not re.match(r'\d', l): blo = l.strip()
    return L


def alinear(tomas, pal):
    """-> dueno[i] = indice de toma de cada palabra dicha; igual[i] = palabra de la guia que le toco (o None)."""
    G = [(norm(w), k, w) for k, t in enumerate(tomas) for w in t['frase'].split() if norm(w)]; P = [norm(w['w']) for w in pal]; n, m = len(G), len(P)
    D = np.zeros((n + 1, m + 1), np.float32); D[:, 0] = -.5 * np.arange(n + 1); D[0] = -.5 * np.arange(m + 1); B = np.zeros((n + 1, m + 1), np.uint8)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            r = sim(G[i - 1][0], P[j - 1]); d = D[i - 1, j - 1] + (r * 2 - .8 if r > .6 else -1.05); u, l = D[i - 1, j] - .5, D[i, j - 1] - .5; b = int(np.argmax((d, u, l))); D[i, j] = (d, u, l)[b]; B[i, j] = b
    i, j = n, m; igual = [None] * m
    while i > 0 and j > 0:
        b = B[i, j]
        if b == 0: igual[j - 1] = i - 1; i -= 1; j -= 1
        elif b == 1: i -= 1
        else: j -= 1
    due = [G[g][1] if g is not None else None for g in igual]
    for j in range(m):                                       # palabras que la guia no tiene: van con la vecina de la que las separa menos silencio
        if due[j] is None:
            a = next((x for x in range(j - 1, -1, -1) if due[x] is not None), None); b = next((x for x in range(j + 1, m) if due[x] is not None), None)
            if a is None or b is None: due[j] = due[b] if a is None else due[a]
            else: due[j] = due[a] if due[a] == due[b] or pal[j]['s'] - pal[a]['e'] <= pal[b]['s'] - pal[j]['e'] else due[b]
    for j in range(1, m): due[j] = max(due[j], due[j - 1])
    return due, [G[g][2] if g is not None else None for g in igual], G


def tiempos(tomas, pal, dur):
    due, igual, G = alinear(tomas, pal); S, inf = [], []
    for k, t in enumerate(tomas):
        ix = [j for j, d in enumerate(due) if d == k]
        if not ix: inf.append(f"NO LA DIJO · toma {t['id']}: \"{t['frase']}\""); continue
        S.append(dict(t, k=k, i0=ix[0], i1=ix[-1] + 1, dicho=' '.join(pal[j]['w'] for j in ix)))
        g = [norm(w) for w in t['frase'].split() if norm(w)]; d = [norm(pal[j]['w']) for j in ix]
        if difflib.SequenceMatcher(None, g, d).ratio() < .86: inf.append(f"DISTINTA · toma {t['id']}: guía \"{t['frase']}\" · dice \"{S[-1]['dicho']}\"")
    for a, s in enumerate(S):
        s['t0'] = 0.0 if a == 0 else round((pal[s['i0']]['s'] - min(.06, max(0, pal[s['i0']]['s'] - pal[s['i0'] - 1]['e']))) * FPS) / FPS
    for a, s in enumerate(S): s['t1'] = S[a + 1]['t0'] if a + 1 < len(S) else dur
    return S, inf, igual


def partir(S, T, pal):
    """tomas con 7b, 7c...: el corte va donde empieza su frase, o en la palabra mas cercana al reparto de duraciones."""
    out = []
    for s in S:
        h = sorted(x for x in T if re.fullmatch(re.escape(s['id']) + r'[b-z]', x) and (T[x].get('elegido') or T[x].get('grafico')))
        if not h: out.append(s); continue
        P = [s['id']] + h; du = [((T.get(x, {}).get('elegido') or {}).get('dura') or 1.0) for x in P]; tot = s['t1'] - s['t0']; co, i = [], s['i0']
        for n, x in enumerate(P[1:], 1):
            fr = [norm(w) for w in (T[x].get('frase') or '').split() if norm(w)]; j = None
            if fr and T[x]['frase'] != s['frase']: j = next((q for q in range(i + 1, s['i1']) if sim(norm(pal[q]['w']), fr[0]) > .8 and (len(fr) < 2 or q + 1 >= s['i1'] or sim(norm(pal[q + 1]['w']), fr[1]) > .7)), None)
            if j is None: ob = s['t0'] + tot * sum(du[:n]) / sum(du); c = [q for q in range(i + 1, s['i1'])]; j = min(c, key=lambda q: abs(pal[q]['s'] - ob)) if c else None
            co.append((x, round(pal[j]['s'] * FPS) / FPS if j else round((s['t0'] + tot * sum(du[:n]) / sum(du)) * FPS) / FPS, j)); i = j or i
        L = [dict(s)]
        for x, t, j in co: L[-1]['t1'] = t; L[-1]['i1'] = j or L[-1]['i1']; L.append(dict(s, id=x, t0=t, t1=s['t1'], i0=j or s['i0'], i1=s['i1']))
        n = 0                                                 # un pedazo de menos de 0,34 s no llega a verse: se lo queda el vecino mas corto (sin dejar huecos)
        while len(L) > 1 and n < len(L):
            if L[n]['t1'] - L[n]['t0'] > .34: n += 1; continue
            v = n - 1 if n and (n == len(L) - 1 or L[n - 1]['t1'] - L[n - 1]['t0'] < L[n + 1]['t1'] - L[n + 1]['t0']) else n + 1
            if v < n: L[v]['t1'], L[v]['i1'] = L[n]['t1'], L[n]['i1']
            else: L[v]['t0'], L[v]['i0'] = L[n]['t0'], L[n]['i0']
            L.pop(n); n = 0
        out += L
    return out


def tarjetas(S, pal, dur, igual=None):
    """programacion dinamica: cada tarjeta 1-6 palabras; precio por cortar mal."""
    from render_verde import font
    f1, f2 = font(86, 'SemiBold'), font(180, 'ExtraBold'); m = len(pal); cor = {s['i0'] for s in S}; W_ = [w['w'] for w in pal]
    if igual:                                                # la puntuacion y las mayusculas de la guia mandan (tildes, nombres) si la palabra es la misma
        bien = {x for s in S for x in range(s['i0'], s['i1']) if difflib.SequenceMatcher(None, [norm(w) for w in s['frase'].split() if norm(w)], [norm(pal[q]['w']) for q in range(s['i0'], s['i1'])]).ratio() > .86}
        W_ = [g if g and n in bien and norm(g) == norm(w) else w for n, (w, g) in enumerate(zip(W_, igual))]
    W_ = [re.sub('[«»"“”]', '', w) for w in W_]
    for x in range(1, m):                                      # la transcripcion arranca con mayuscula donde la guia sigue la frase
        if not re.search(r'[.?!…]$', W_[x - 1]) and norm(W_[x]) in VACIAS and W_[x][0].isupper(): W_[x] = W_[x][0].lower() + W_[x][1:]
    fin = [bool(re.search(r'[.?!…]["»)]?$', w)) for w in W_]; com = [bool(re.search(r'[,;:]["»)]?$', w)) for w in W_]; ini = lambda j: pal[j]['s'] if j < m else dur
    def costo(i, j):                                          # tarjeta = palabras i..j-1
        d = ini(j) - ini(i) if j < m and ini(j) - pal[j - 1]['e'] < .45 else (pal[j - 1]['e'] + .12 - ini(i) if j < m else dur - ini(i)); c = 0
        if any(fin[x] for x in range(i, j - 1)) or not norm(W_[i]): return 1e6, None
        c += 9 * sum(com[x] for x in range(i, j - 1)) + 15 * sum(1 for x in range(i + 1, j) if x in cor)
        c += 40 * max(0, .72 - d) / .3 + (4 if d < .8 else 0) + 5 * max(0, d - 1.55) + 8 * max(0, d - 2.1)
        u = norm(W_[j - 1]); clave = u not in VACIAS and (len(u) > 2 or u.isdigit())
        if u in VACIAS and not (fin[j - 1] or com[j - 1]): c += 14
        sim_ = ' '.join(W_[i:j - 1] if clave else W_[i:j]); a = f1.getlength(sim_); c += 10 * max(0, a - 940) / 200 + (6 if j - i == 1 and not fin[j - 1] else 0)
        if clave: c += 6 * max(0, f2.getlength(W_[j - 1]) - 1000) / 200
        else: c += 5
        return c, clave
    D = [0] + [1e9] * m; B = [None] * (m + 1)
    for j in range(1, m + 1):
        for i in range(max(0, j - 7), j):
            c, k = costo(i, j)
            if D[i] + c < D[j]: D[j] = D[i] + c; B[j] = (i, k)
    out, j = [], m
    while j > 0: i, k = B[j]; w = W_[i:j]; out.append(' '.join(w[:-1] + (['*' + w[-1]] if k else [w[-1]]))); j = i
    return out[::-1]


def cabeza(raw, dur):
    """fila del tope de la cabeza y columna de su centro en el crudo (medianas de 14 cuadros)."""
    ys, xs = [], []
    for t in np.linspace(.6, dur - .8, 14):
        b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', raw, '-frames:v', '1', '-vf', 'scale=1080:1920', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        if len(b) < 1080 * 1920 * 3: continue
        f = np.frombuffer(b, np.uint8).reshape(1920, 1080, 3).astype(np.int16); a = (f[..., 1] - np.maximum(f[..., 0], f[..., 2])) < 34; r = a[:, 260:820].sum(1); q = np.where((r > 70) & (np.arange(1920) > 300))[0]
        q = [y for y in q if (r[y:y + 30] > 70).all()]
        if q: y = q[0]; ys.append(y); z = a[y + 40:y + 190, 200:880]; xs.append(200 + (z * np.arange(680)).sum() / max(1, z.sum()))
    return int(np.median(ys)), int(np.median(xs))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); [p.add_argument(x) for x in ('nn', 'crudo', 'pal', 'salida')]; p.add_argument('--guia'); p.add_argument('--solo-tiempos', action='store_true'); o = p.parse_args()
    dur = float(subprocess.run(['ffprobe', '-v', '0', '-show_entries', 'format=duration', '-of', 'csv=p=0', o.crudo], capture_output=True, text=True).stdout); dur = int(dur * FPS) / FPS; pal = json.load(open(o.pal))
    if o.guia: tomas = leer_guia(open(o.guia, encoding='utf-8').read()); T, C = {}, ''
    else:
        from comun import carpeta
        C = carpeta(o.nn); T = json.load(open(C + '/material.json', encoding='utf-8'))['tomas']; tomas = [dict(T[k], id=k) for k in sorted((x for x in T if x.isdigit()), key=int)]
    S, inf, igual = tiempos(tomas, pal, dur); S = partir(S, T, pal); G = tarjetas(S, pal, dur, igual); cy, cx = cabeza(o.crudo, dur)
    print(f'crudo {dur:.2f} s · {len(pal)} palabras · {len(S)} tomas · {len(G)} tarjetas · CABEZA {cy} CENTRO {cx}'); print('\n'.join(inf) or 'dice lo mismo que la guía')
    if o.solo_tiempos:
        for s in S: print(f"{s['id']:>4} {s['t0']:6.2f}-{s['t1']:6.2f} {s['t1']-s['t0']:.2f}  {s['dicho'][:70]}")
        print(' | '.join(G)); sys.exit()
    from escribir_base import escribir
    escribir(o, S, G, T, C, dur, cy, cx, pal)
