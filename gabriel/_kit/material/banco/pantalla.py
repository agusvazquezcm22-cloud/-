"""Mete un video (o un dibujo por cuadro) en la PANTALLA VERDE de un video real: el celular en la mano, la tele del living, la compu.
    from pantalla import en_pantalla, de_video, de_foto
    en_pantalla(47168, 2.0, 1.4, de_video(ruta_anuncio, 8.0), salida, cx=74, zoom=1.0)           # 9:16 a 1080x1920
base = numero del banco o ruta · ss, dur = tramo · fuente(k, w, h) -> cuadro RGB (h, w) para el cuadro k
solido=radio: nadie tapa la pantalla -> el contenido la cubre entera con esquinas de ese radio (fraccion del ancho; 0 = tele, .13 = celular) y borra las marcas de rastreo; muesca=True dibuja la isla negra del celular.
giro: cuantos cuartos de vuelta hay que girar el contenido si el aparato esta acostado. quieto=True: usa las mismas cuatro esquinas en todo el tramo (camara fija).
lleno=True: el verde llena el cuadro (chroma de fondo): no busca esquinas, pone el contenido detras."""
import subprocess, sys, os, json
import numpy as np, cv2
SP = '/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0] = ['/home/user/-/gabriel/_kit', f'{SP}/m8/py']
FPS = 30


def leer(f, ss, n, w, h, vf=''):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', f, '-frames:v', str(n), '-vf', f'{vf}fps={FPS},scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)


def tam(f):
    d = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]; return d['width'], d['height']


def de_video(f, ss, vel=1.0, luz=1.0, cx=50, cy=50, zoom=1.0, zonas=(), tapa=None, sigma=None):
    """contenido = un video real, recortado para llenar la pantalla. zonas = [(x, y, w, h)] en fraccion (0-1) del contenido que se desenfocan (el logo)."""
    W0, H0 = tam(f); mem = {}
    def g(k, w, h):
        if 'v' not in mem:
            e = max(w / W0, h / H0) * zoom; a, b = int(np.ceil(W0 * e / 2) * 2), int(np.ceil(H0 * e / 2) * 2); mem['v'] = leer(f, ss, 200, a, b, f'setpts=PTS/{vel},'); mem['x'], mem['y'] = int((a - w) * cx / 100), int((b - h) * cy / 100)
        v = mem['v']; q = v[min(k, len(v) - 1)][mem['y']:mem['y'] + h, mem['x']:mem['x'] + w].copy()
        for x, y, ww, hh in zonas:
            x0, y0, x1, y1 = max(0, int(x * w)), max(0, int(y * h)), min(w, int((x + ww) * w)), min(h, int((y + hh) * h)); p_ = q[y0:y1, x0:x1]; m_ = np.zeros(p_.shape[:2], np.float32); g_ = max(2, min(p_.shape[:2]) // 9); m_[g_:-g_, g_:-g_] = 1; m_ = cv2.GaussianBlur(m_, (0, 0), g_ / 2)[..., None]; q[y0:y1, x0:x1] = (p_ * (1 - m_) + cv2.GaussianBlur(p_, (0, 0), max(6, w / 45) if sigma is None else max(6, w * sigma)) * m_).astype(np.uint8)
        if tapa: q = tapa(q, k)
        return np.clip(q * luz, 0, 255).astype(np.uint8) if luz != 1 else q
    return g


def de_foto(im, z=.05, dur=45):
    from PIL import Image
    im = np.asarray((Image.open(im) if isinstance(im, str) else im).convert('RGB'))
    def g(k, w, h):
        e = max(w / im.shape[1], h / im.shape[0]) * (1 + z * min(1, k / dur)); a = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_AREA); y, x = (a.shape[0] - h) // 2, (a.shape[1] - w) // 2; return a[y:y + h, x:x + w]
    return g


def _verde(fr, t=(28, 90)):
    f = fr.astype(np.int16); d = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); return np.clip((d - t[0]) / (t[1] - t[0]), 0, 1).astype(np.float32)


def _esquinas(m, chico=.004):
    b = cv2.morphologyEx((m > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs: return None
    c = max(cs, key=cv2.contourArea)
    if cv2.contourArea(c) < chico * m.size: return None
    h = cv2.convexHull(c); P = None; L = cv2.arcLength(h, True)
    for e in np.linspace(.01, .14, 40):
        q = cv2.approxPolyDP(h, e * L, True)
        if len(q) == 4: P = q[:, 0].astype(np.float32); break
    if P is None: P = cv2.boxPoints(cv2.minAreaRect(h)).astype(np.float32)
    # los lados salen de los puntos del contorno (las puntas redondeadas no cuentan)
    H = h[:, 0].astype(np.float32); C = c[:, 0].astype(np.float32); ls = []
    for i in range(4):
        a, d = P[i], P[(i + 1) % 4]; u = (d - a) / np.linalg.norm(d - a); r = C - a; t = r @ u / np.linalg.norm(d - a); dist = np.abs(r[:, 0] * u[1] - r[:, 1] * u[0]); s = C[(t > .2) & (t < .8) & (dist < .06 * np.linalg.norm(d - a) + 4)]
        if len(s) > 12: vx, vy, x0, y0 = cv2.fitLine(s, cv2.DIST_HUBER, 0, .01, .01).ravel(); ls.append((x0, y0, vx, vy))
        else: ls.append((a[0], a[1], u[0], u[1]))
    Q = []
    for i in range(4):
        x1, y1, a1, b1 = ls[i - 1]; x2, y2, a2, b2 = ls[i]; D = a1 * b2 - b1 * a2
        if abs(D) < 1e-4: Q.append(P[i]); continue
        s = ((x2 - x1) * b2 - (y2 - y1) * a2) / D; Q.append((x1 + a1 * s, y1 + b1 * s))
    Q = np.float32(Q); ce = Q.mean(0); an = np.arctan2(Q[:, 1] - ce[1], Q[:, 0] - ce[0]); Q = Q[np.argsort(an)]          # sentido horario desde arriba a la izquierda
    k = int(np.argmin(Q.sum(1))); return np.roll(Q, -k, 0)


def en_pantalla(base, ss, dur, fuente, salida, cx=50, zoom=1.0, cy=50, giro=0, quieto=False, lleno=False, t=(28, 90), espejo=False, luz=1.0, aspecto=None, esquinas=None, brillo=.0, subir=0, saca_verde=True, solido=None, muesca=False, crece=1.012, tapar=(), resto=None):
    from material_tomas import caja
    f = f'{SP}/stock/{base}.mp4' if not os.path.exists(str(base)) else str(base); w, h = tam(f); n = int(round(dur * FPS)) + 3; A = leer(f, ss, n, w, h); n = len(A)
    if espejo: A = A[:, :, ::-1]
    Ms = [_verde(a, t) for a in A]; E = [None] * n
    if not lleno:
        E = [np.float32(esquinas)] * n if esquinas is not None else [_esquinas(m) for m in Ms]; ok = [i for i in range(n) if E[i] is not None]
        if not ok: raise SystemExit(f'{base}: no encuentro la pantalla verde')
        for i in range(n):
            if E[i] is None: E[i] = E[min(ok, key=lambda j: abs(j - i))]
        E = np.stack(E); K = 1e9 if quieto else 4; E = np.stack([np.median(E, 0) if quieto else np.average(E[max(0, i - 4):i + 5], 0, np.exp(-np.abs(np.arange(max(0, i - 4), min(n, i + 5)) - i) / 2.0)) for i in range(n)])
    cw, ch, x0, y0 = caja(w, h, cx, zoom, cy); e = 1920 / ch
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', salida], stdin=subprocess.PIPE)
    for k in range(n):
        T = np.float32([[1080 / cw, 0, -x0 * 1080 / cw], [0, e, -y0 * e]]); fr = cv2.warpAffine(A[k], T, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); m = cv2.warpAffine(Ms[k], T, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if lleno: c = fuente(k, 1080, 1920).astype(np.float32); a = m
        else:
            Q = (E[k] * [1080 / cw, e] - [x0 * 1080 / cw, y0 * e]).astype(np.float32); an = (np.linalg.norm(Q[1] - Q[0]) + np.linalg.norm(Q[2] - Q[3])) / 2; al = (np.linalg.norm(Q[3] - Q[0]) + np.linalg.norm(Q[2] - Q[1])) / 2
            if aspecto: al = an * aspecto
            r = max(1.0, min(2.0, 900 / max(an, al))); pw, ph = int(an * r / 2) * 2, int(al * r / 2) * 2; c0 = np.ascontiguousarray(fuente(k, *((ph, pw) if giro % 2 else (pw, ph)))); c0 = np.rot90(c0, giro).copy() if giro else c0
            s = crece; ce = Q.mean(0); Q2 = (Q - ce) * s + ce; P = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), Q2.astype(np.float32)); c = cv2.warpPerspective(c0, P, (1080, 1920), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            z = np.zeros((1920, 1080), np.uint8); cv2.fillConvexPoly(z, np.int32(np.round((Q - ce) * 1.03 + ce)), 1); a = m * z
            b = (a > .5).astype(np.uint8); g = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))); hueco = ((g == 1) & (b == 0)).astype(np.uint8); nn, lab, st, _ = cv2.connectedComponentsWithStats(hueco)          # cruces y puntos de rastreo: chicos y rodeados de verde
            for i in range(1, nn):
                if st[i, 4] < .004 * an * al: a[lab == i] = 1
            for u, v, r_, *mo in [z_ for z_ in tapar if len(z_) < 5]:          # marcas de rastreo grandes (circulos blancos y negros): se tapan con el contenido; modo 2 = solo lo gris/blanco/negro (hay alguien adelante)
                q_ = np.zeros((ph, pw), np.uint8); cv2.circle(q_, (int(u * pw), int(v * ph)), int(r_ * pw), 255, -1, cv2.LINE_AA); q_ = cv2.warpPerspective(q_, P, (1080, 1920)).astype(np.float32) / 255
                if mo and mo[0] == 2: d_ = fr.max(-1) - fr.min(-1); q_ *= cv2.GaussianBlur(((d_ < 34) & ((fr.mean(-1) > 150) | (fr.mean(-1) < 46))).astype(np.float32), (0, 0), 1.5)
                a = np.maximum(a, q_)
            for u0, v0, u1, v1, _ in [z_ for z_ in tapar if len(z_) == 5]:          # rectangulo entero de pantalla (reflejo blanco que no es verde)
                q_ = np.zeros((ph, pw), np.uint8); q_[int(v0 * ph):int(v1 * ph), int(u0 * pw):int(u1 * pw)] = 255; a = np.maximum(a, cv2.warpPerspective(q_, P, (1080, 1920)).astype(np.float32) / 255)
            if solido is not None:
                mm = np.zeros((ph, pw), np.uint8); r_ = int(solido * min(pw, ph)); cv2.rectangle(mm, (r_, 0), (pw - r_, ph), 255, -1); cv2.rectangle(mm, (0, r_), (pw, ph - r_), 255, -1); [cv2.circle(mm, q_, r_, 255, -1, cv2.LINE_AA) for q_ in ((r_, r_), (pw - r_, r_), (r_, ph - r_), (pw - r_, ph - r_))] if r_ else None
                if muesca: aw, ah = int(pw * .30), int(pw * .085); y_ = int(pw * .045); q0 = np.zeros((ph, pw, 3), np.float32); cv2.rectangle(q0, ((pw - aw) // 2 + ah // 2, y_), ((pw + aw) // 2 - ah // 2, y_ + ah), (1, 1, 1), -1); [cv2.circle(q0, (x_, y_ + ah // 2), ah // 2, (1, 1, 1), -1, cv2.LINE_AA) for x_ in ((pw - aw) // 2 + ah // 2, (pw + aw) // 2 - ah // 2)]; c = c * (1 - cv2.warpPerspective(q0, P, (1080, 1920)))
                a = cv2.warpPerspective(mm, P, (1080, 1920), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
            a = cv2.GaussianBlur(a, (0, 0), 1.2)
        a = a[..., None]
        if saca_verde: q = np.maximum(fr[..., 0], fr[..., 2]); fr[..., 1] = np.minimum(fr[..., 1], q * 1.04 + 4) if lleno else np.where(cv2.dilate((a[..., 0] > .05).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0, np.minimum(fr[..., 1], q * 1.05 + 4), fr[..., 1])
        if solido is not None and not lleno: fr = fr * (1 - np.clip(m * 1.4, 0, 1)[..., None]) + np.float32([9, 9, 11]) * np.clip(m * 1.4, 0, 1)[..., None]          # verde que quedo afuera del contenido = marco negro del aparato
        if resto is not None: q_ = np.clip(m * 1.6, 0, 1)[..., None]; fr = fr * (1 - q_) + np.float32(resto) * q_          # verde que no es de esta pantalla (otra compu)
        o = fr * (1 - a) + (c * luz + brillo * 255) * a
        if subir: b_ = cv2.resize(cv2.GaussianBlur(cv2.resize(o[-subir:][::-1], None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), 14, borderType=cv2.BORDER_REFLECT), (1080, subir)); g_ = np.linspace(0, 1, 60)[:, None, None]; b_[:60] = o[-60:][::-1] * (1 - g_) + b_[:60] * g_; o = np.concatenate([o[subir:], b_], 0)
        p.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); return salida
