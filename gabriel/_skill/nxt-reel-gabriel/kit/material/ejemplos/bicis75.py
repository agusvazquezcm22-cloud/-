"""Peloton (75 v02): escenas con las fotos OFICIALES de la bicicleta (su web) y la nota real de TIME. Uso: bicis75.py nombre … (o todo)"""
import sys, glob, math; sys.path.insert(0, '/tmp/claude-0/s/362676770452/scratchpad/m8/py')
from sabores import *
D = SP + '/v75b/'; PEL = SP + '/m8/web/pel/'; NT = D + 'nota/'; ST = SP + '/stock/'
def recorta(pref, salida, pantalla):
    """la bicicleta sin su fondo gris: el fondo se estima fila por fila y se despega; lo claro de adentro (pantalla, plasticos) queda solido."""
    a = np.asarray(Image.open(glob.glob(PEL + pref + '*')[0]).convert('RGB')).astype(np.float32); h, w = a.shape[:2]
    bg = np.median(np.concatenate([a[:, 24:110], a[:, w - 90:w - 24]], 1), 1); bg[:14] = bg[14]; bg[-14:] = bg[-15]; bg = cv2.GaussianBlur(bg[:, None], (1, 31), 0).reshape(h, 1, 3)
    al = np.clip(1 - (a / bg).min(2), 0, 1); al = np.clip((al - .035) / .80, 0, 1); s = (al > .30).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    c, j = cv2.findContours(s, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    for i, k in enumerate(c):
        if j[0][i][3] >= 0 and cv2.contourArea(k) < 260: cv2.drawContours(s, c, i, 1, -1)
    x0, y0, x1, y1 = pantalla; cv2.rectangle(s, (x0, y0), (x1, y1), 1, -1); so = cv2.GaussianBlur(s.astype(np.float32), (0, 0), .8); so = np.clip((so - .35) / .5, 0, 1); al = np.maximum(al, so); al[:, :12] = 0; al[:, -12:] = 0; al[:10] = 0; al[-10:] = 0
    co = (a - (1 - al[..., None]) * bg) / np.maximum(al[..., None], .06); co = np.where(so[..., None] > .5, a, np.clip(co, 0, 255)); y = np.arange(h); al *= np.clip((h - 14 - y) / 40, 0, 1)[:, None]
    Image.fromarray(np.dstack([np.clip(co, 0, 255), al * 255]).astype(np.uint8)).save(D + salida)
def bici(n, w=1000, tapa=None):
    s = sprite(D + n + '.png', w)
    if tapa: s = tapar(s, *tapa, sig=.022)
    return s
E = {}
def escena(f): E[f.__name__] = f; return f
@escena
def colores(d=.75, cada=.17):
    F = [color(c) for c in ('#ff5a4f', '#ffc83d', '#4db8ff', '#6fdcb0')]; s = bici('b09', 1000, (.52, .75, .40, .57))
    def c(t): u = (t % cada) / cada if t < cada * 3 else (t - cada * 3) / cada; p = math.exp(-u * 3.2); return dict(cx=540, cy=560, w=960 * (1 + .075 * p + .03 * t), giro=(3.2, -2.4, 2.0, -1.0)[min(3, int(t / cada))] * p, sombra=0)
    return Escena(lambda t: F[min(3, int(t / cada))]).pone(s, c), d
@escena
def chulo(d=.75):
    s = bici('b03', 1000)
    def c(t): u = sale(t / .26, 1.1); return dict(cx=540 + 1050 * (1 - u), cy=520, w=960 * (1 + .03 * t), giro=-5 * (1 - u), sombra=0)
    return Escena(color('#6fdcb0')).pone(s, c), d
@escena
def giro(d=.80):
    """el video oficial de la bicicleta girando (600x500), agrandado y con su mismo fondo celeste estirado a pantalla completa; el nombre del marco va desenfocado."""
    k = 1.75; h0, w0 = 500, 600
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '0.05', '-i', ST + 'w15.mp4', '-t', str(d * 2.1 + .2), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; a = np.frombuffer(r, np.uint8).reshape(-1, h0, w0, 3)
    dy = 735 - int(.92 * h0 * k); dx = 540 - int(.47 * w0 * k)
    def fr(t):
        z = a[min(len(a) - 1, int(t * 2.0 * 30))].astype(np.float32); z = cv2.resize(z, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); q = cv2.GaussianBlur(z, (0, 0), 1.8); z = np.clip(z + (z - q) * .8, 0, 255); H1, W1 = z.shape[:2]
        x = np.clip(np.arange(W) - dx, 0, W1 - 1); y = np.arange(H) - dy; o = z[np.clip(y, 6, H1 - 8)][:, x]; b = cv2.GaussianBlur(o, (0, 0), 26); m = np.clip(np.maximum(8 - y, y - (H1 - 26)) / 18., 0, 1)[:, None, None]; return o * (1 - m) + b * m
    return Escena(fr), d
@escena
def nota(d=1.05):
    """la nota real (TIME, 21-5-2020): del titular a la frase sobre los gimnasios llenos; la marca va desenfocada hasta que se revela."""
    k = W / 1290; g = lambda z: cv2.resize(z, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); q = 3 * k
    a = np.asarray(Image.open(NT + 'tel_tit.png').convert('RGB')).astype(np.float32).copy(); b = np.asarray(Image.open(NT + 'tel_gim.png').convert('RGB')).astype(np.float32).copy(); papel = b[1500:1520, 40:80].mean((0, 1)); b[int(3 * 219):] = papel; b[:int(3 * 58)] = papel
    def borra(z, x, y, w, h, s=17): x, y, w, h = (int(3 * v) for v in (x, y, w, h)); p = z[y:y + h, x:x + w]; m = np.zeros(p.shape[:2], np.float32); cv2.rectangle(m, (16, 10), (w - 16, h - 10), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]; z[y:y + h, x:x + w] = p * (1 - m) + cv2.GaussianBlur(p, (0, 0), s) * m
    borra(a, 14, 124, 107, 42); borra(a, 178, 376, 74, 78, 14); borra(a, 14, 536, 66, 25, 12); a, b = g(a), g(b); L = np.concatenate([a[int(66 * q):int(620 * q)], np.full((500, W, 3), papel, np.float32), b, np.full((900, W, 3), papel, np.float32)]); y_b = int(620 * q) - int(66 * q) + 500; fin = y_b + 4 * q; oscu = np.clip(1 - np.clip((np.arange(H) - 560) / 330., 0, 1) * .40, 0, 1)[:, None, None].astype(np.float32)
    R = [(24 * q, y_b + 170 * q, 337 * q, 18 * q), (24 * q, y_b + 196 * q, 111 * q, 18 * q)]
    def fr(t):
        out = np.zeros((H, W, 3), np.float32); u = suave((t - .14) / .28); n = 1 if u in (0, 1) else 7
        for i in range(n): Y = fin * suave((t + i * .5 / FPS / n - .14) / .28) + 10 * t; out += cv2.warpAffine(L, np.float32([[1, 0, 0], [0, 1, -Y]]), (W, H), flags=cv2.INTER_LINEAR, borderValue=tuple(float(v) for v in papel))
        o = np.clip(out / n, 0, 255).astype(np.uint8).copy()
        for j, (x, y, w, h) in enumerate(R):
            p = min(1, max(0, (t - .46 - .10 * j) / .11))
            if p > 0: Y = fin + 10 * t; cv2.rectangle(o, (max(6, int(x - 14)), int(y - Y - 11)), (min(W - 6, int(x - 14 + (w + 28) * p)), int(y - Y + h + 11)), (224, 36, 36), 7, cv2.LINE_AA)
        return o.astype(np.float32) * oscu
    return Escena(fr), d
def _uno(n): e, d = E[n](); e.render(D + n + '.mp4', d); print(n, d, flush=True)
if __name__ == '__main__':
    import multiprocessing as mp; L = sys.argv[1:] or list(E); L = list(E) if L == ['todo'] else L; cv2.setNumThreads(1)
    if not os.path.exists(D + 'b09.png') or 'recorta' in L: recorta('03_CT', 'b03.png', (568, 40, 754, 168)); recorta('09_CT', 'b09.png', (577, 36, 748, 155)); L = [x for x in L if x != 'recorta']
    with mp.get_context('fork').Pool(min(3, len(L) or 1)) as p: list(p.imap_unordered(_uno, L))
