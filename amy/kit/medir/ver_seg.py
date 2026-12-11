"""Hoja para verificar un seguimiento: cuadros de fr/ (10 cps, crudo/4) con el punto seguido dibujado."""
import sys, json, cv2, numpy as np
seg = json.load(open(sys.argv[1])); nom = sys.argv[2]; out = sys.argv[3]; paso = float(sys.argv[4]) if len(sys.argv) > 4 else 0.2
s = seg[nom]; clip = s["clip"].split(".")[0]; a, fps, n = open(f"fr/{clip}_info.txt").read().split(); a, fps = float(a), float(fps)
ims = []; t = s["t0"]
while True:
    k = int(round((t - s["t0"]) * 30))
    if k >= len(s["xy"]): break
    i = int(round((t - a) * fps)); im = cv2.imread(f"fr/{clip}_{i:04d}.jpg")
    if im is not None:
        x, y = s["xy"][k]; cv2.circle(im, (int(x / 4), int(y / 4)), 14, (0, 0, 255), 2); cv2.circle(im, (int(x / 4), int(y / 4)), 2, (0, 0, 255), -1)
        cv2.putText(im, f"{t:.2f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
        ims.append(cv2.resize(im, (270, 480)))
    t += paso
while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)])); print(out, len(ims))
