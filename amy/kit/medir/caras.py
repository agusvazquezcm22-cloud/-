"""Cara de Amy en cada cuadro, automática (antes se marcaba a ojo): detector + malla de cara de MediaPipe (tflite, Apache 2.0).
uso: caras.py kit raw modelos salida.json clip[:t0:t1] [...]
  modelos = carpeta con face_detection_full_range_sparse.tflite y face_landmark.tflite (van dentro del paquete mediapipe de PyPI).
Salida: {clip: {"t0", "fps": 30, "cara": [[ojos_x, ojos_y, mentón_x, mentón_y, frente_x, frente_y, puntaje], ...]}} en
coordenadas del crudo girado 2160x3840 (los crudos de 1080x1920 se llevan a esa misma escala)."""
import sys, json, os, subprocess, numpy as np, cv2

W, H = 540, 960                       # cuadro de trabajo (crudo / 4)
IN = 192


class Modelo:
    def __init__(self, ruta, hilos=2):
        from ai_edge_litert.interpreter import Interpreter
        self.it = Interpreter(model_path=ruta, num_threads=hilos); self.it.allocate_tensors()
        self.i = self.it.get_input_details()[0]["index"]; self.o = self.it.get_output_details()

    def __call__(self, x):
        self.it.set_tensor(self.i, x[None].astype(np.float32)); self.it.invoke()
        return [self.it.get_tensor(o["index"])[0] for o in self.o]


ANCLAS = np.stack(np.meshgrid((np.arange(48) + 0.5) / 48, (np.arange(48) + 0.5) / 48), -1).reshape(-1, 2)


def detectar(m, rgb, minimo=0.5):
    """Mejor cara del cuadro: (puntaje, caja xywh, 6 puntos) en píxeles del cuadro, o None."""
    h, w = rgb.shape[:2]; L = max(h, w); lienzo = np.zeros((L, L, 3), np.uint8); ox, oy = (L - w) // 2, (L - h) // 2
    lienzo[oy:oy + h, ox:ox + w] = rgb
    x = cv2.resize(lienzo, (IN, IN), interpolation=cv2.INTER_AREA).astype(np.float32) / 127.5 - 1
    out = m(x); reg = next(o for o in out if o.shape[-1] == 16); cl = next(o for o in out if o.shape[-1] == 1)[:, 0]
    s = 1 / (1 + np.exp(-np.clip(cl, -80, 80))); k = int(np.argmax(s))
    if s[k] < minimo: return None
    sel = np.where(s > max(minimo, s[k] * 0.6))[0]; r = reg[sel] / IN; a = ANCLAS[sel]
    c = r[:, :2] + a; near = np.linalg.norm(c - (reg[k, :2] / IN + ANCLAS[k]), axis=1) < 0.05
    ww = s[sel][near][:, None]
    caja = np.concatenate([c, r[:, 2:4]], 1)[near]; caja = (caja * ww).sum(0) / ww.sum()
    pts = (r[:, 4:].reshape(-1, 6, 2) + a[:, None])[near]; pts = (pts * ww[:, None]).sum(0) / ww.sum()
    des = np.float64([ox, oy]); return float(s[k]), np.concatenate([caja[:2] * L - des, caja[2:] * L]), pts * L - des


def malla(m, rgb, caja, pts):
    """468 puntos de la cara (píxeles del cuadro) y puntaje, con la caja girada según los ojos."""
    ang = np.arctan2(pts[1, 1] - pts[0, 1], pts[1, 0] - pts[0, 0]); lado = 1.5 * max(caja[2], caja[3])
    c, s = np.cos(ang), np.sin(ang); k = lado / IN
    A = np.float64([[c * k, -s * k, caja[0] - (c - s) * lado / 2], [s * k, c * k, caja[1] - (s + c) * lado / 2]])
    rec = cv2.warpAffine(rgb, A, (IN, IN), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP).astype(np.float32) / 255
    out = m(rec); l = next(o for o in out if o.size == 1404).reshape(468, 3)[:, :2]; pr = float(next(o for o in out if o.size == 1).ravel()[0])
    pr = pr if 0 <= pr <= 1 else 1 / (1 + np.exp(-pr))
    return l @ A[:, :2].T + A[:, 2], pr


def cuadros(kit, ruta, t0, t1, fps=30):
    sys.path.insert(0, kit); import amy_montaje as M
    vf = f"fps={fps},scale={W}:{H}:flags=area" + (f",{M.TM}" if M.es_hdr(ruta) else "")
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}"] + (["-t", f"{t1 - t0:.3f}"] if t1 else []) + ["-i", ruta, "-map", "0:v:0", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 7)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def medir(kit, raw, mod, clip, t0=0.0, t1=None):
    det = Modelo(f"{mod}/face_detection_full_range_sparse.tflite", 1); mal = Modelo(f"{mod}/face_landmark.tflite", 1); f = []
    for im in cuadros(kit, f"{raw}/{clip}", t0, t1):
        d = detectar(det, im)
        if d is None: f.append(None); continue
        s, caja, pts = d; l, pr = malla(mal, im, caja, pts)
        ojos = (l[33] + l[263]) / 2; f.append([*(ojos * 4), *(l[152] * 4), *(l[10] * 4), min(s, pr)])
    ok = [i for i, v in enumerate(f) if v is not None]
    if not ok: return None
    X = np.float64([f[i] for i in ok]); n = len(f)
    Y = np.stack([np.interp(np.arange(n), ok, X[:, j]) for j in range(7)], 1)
    Y[[i for i in range(n) if f[i] is None], 6] = 0
    return {"t0": t0, "fps": 30, "cara": np.round(Y, 2).tolist()}


if __name__ == "__main__":
    kit, raw, mod, out = sys.argv[1:5]; res = json.load(open(out)) if os.path.exists(out) else {}
    for sp in sys.argv[5:]:
        p = sp.split(":"); r = medir(kit, raw, mod, p[0], float(p[1]) if len(p) > 1 else 0.0, float(p[2]) if len(p) > 2 else None)
        if r is None: print(p[0], "sin cara", flush=True); continue
        c = np.float64(r["cara"]); res[p[0]] = r; json.dump(res, open(out, "w"))
        print(p[0], len(c), "cuadros; sin cara %d; puntaje medio %.2f" % ((c[:, 6] == 0).sum(), c[:, 6].mean()), flush=True)
