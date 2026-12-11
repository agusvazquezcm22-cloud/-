"""Sigue un producto con flujo óptico (Lucas-Kanade) desde un cuadro ancla, hacia adelante y hacia atrás.
uso: seguir.py kit raw salida.json nombre:clip:t0:t1:ta:x:y:r [...]   (coordenadas del crudo girado 2160x3840)
Salida: {nombre: {"t0":, "fps": 30, "xy": [[x,y],...]}} suavizado."""
import sys, json, subprocess, numpy as np, cv2
sys.path.insert(0, sys.argv[1]); import amy_montaje as M
raw, out = sys.argv[2], sys.argv[3]; S = 0.5; W, H = int(2160 * S), int(3840 * S)
res = json.load(open(out)) if __import__("os").path.exists(out) else {}
def frames(clip, t0, t1):
    vf = f"fps=30,scale={W}:{H}:flags=area,{M.TM},format=gray"
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", f"{raw}/{clip}", "-vf", vf,
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, H, W)
def track(fr, i0, p, r):
    n = len(fr); xy = np.zeros((n, 2), np.float32); xy[i0] = p
    lk = dict(winSize=(31, 31), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
    for paso in (1, -1):
        c = np.float32(p); pts = None; i = i0
        while 0 <= i + paso < n:
            a, b = fr[i], fr[i + paso]
            if pts is None or len(pts) < 12:
                m = np.zeros_like(a); cv2.circle(m, (int(c[0]), int(c[1])), int(r), 255, -1)
                pts = cv2.goodFeaturesToTrack(a, 60, 0.01, 4, mask=m)
                if pts is None: xy[i + paso] = c; i += paso; continue
            q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, **lk)
            pb, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, **lk)
            ok = (st[:, 0] == 1) & (st2[:, 0] == 1) & (np.linalg.norm(pb - pts, axis=2)[:, 0] < 1.0)
            if ok.sum() >= 4:
                d = np.median((q - pts)[ok][:, 0], axis=0); c = c + d; pts = q[ok]
                far = np.linalg.norm(pts[:, 0] - c, axis=1) < r * 1.3; pts = pts[far]
            else:
                pts = None
            xy[i + paso] = c; i += paso
    return xy
for spec in sys.argv[4:]:
    nom, clip, t0, t1, ta, x, y, r = spec.split(":"); t0, t1, ta, x, y, r = map(float, (t0, t1, ta, x, y, r))
    fr = frames(clip, t0, t1); i0 = int(round((ta - t0) * 30))
    xy = track(fr, i0, (x * S, y * S), r * S) / S
    k = 5; ker = np.ones(k) / k                                # suavizado (media móvil de 5 cuadros, bordes replicados)
    sm = np.stack([np.convolve(np.pad(xy[:, j], k // 2, mode="edge"), ker, "valid") for j in range(2)], 1)
    res[nom] = {"clip": clip, "t0": t0, "fps": 30, "xy": np.round(sm, 1).tolist()}
    print(nom, len(xy), "desde", xy[0].round(), "ancla", xy[i0].round(), "hasta", xy[-1].round())
json.dump(res, open(out, "w"))
