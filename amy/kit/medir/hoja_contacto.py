#!/usr/bin/env python3
"""Hoja de contacto de un crudo: un cuadro cada <paso> s, con el tiempo escrito.
Uso: python3 -I hoja_contacto.py <kit> <crudo> <salida.jpg> <paso> [ancho=200] [por_fila=8] [desde hasta]"""
import sys, json, subprocess, numpy as np, cv2
sys.path.insert(0, sys.argv[1]); from amy_montaje import TM
src, out, paso = sys.argv[2], sys.argv[3], float(sys.argv[4])
an = int(sys.argv[5]) if len(sys.argv) > 5 else 200
fila = int(sys.argv[6]) if len(sys.argv) > 6 else 8
t0, t1 = (float(sys.argv[7]), float(sys.argv[8])) if len(sys.argv) > 8 else (0.0, None)
s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams", "-of", "json", src], capture_output=True, text=True).stdout)["streams"][0]
w, h = s["width"], s["height"]; rot = [abs(int(x["rotation"])) for x in s.get("side_data_list", []) if "rotation" in x]
if rot and rot[0] == 90: w, h = h, w
W, H = an, int(round(an * h / w / 2)) * 2
hdr = s.get("color_transfer") in ("arib-std-b67", "smpte2084")
vf = f"fps=1/{paso},scale={W}:{H}:flags=area" + (f",{TM}" if hdr else "")
cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{t0:.3f}"] if t0 else []) + (["-t", f"{t1 - t0:.3f}"] if t1 else []) + ["-i", src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
b = subprocess.run(cmd, capture_output=True, check=True).stdout
fr = np.frombuffer(b, np.uint8); n = len(fr) // (W * H * 3); fr = fr[:n * W * H * 3].reshape(n, H, W, 3).copy(); ims = []
for i in range(n):
    im = fr[i]; cv2.putText(im, f"{t0 + (i + 0.5) * paso:.1f}", (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 5)
    cv2.putText(im, f"{t0 + (i + 0.5) * paso:.1f}", (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2); ims.append(im)
while len(ims) % fila: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + fila]) for i in range(0, len(ims), fila)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(out, n, "cuadros")
