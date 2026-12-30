"""Bombo y bajo de fondo en el video terminado: energía de 40 a 130 Hz en cuadros de 20 ms donde ella no habla. uso: graves_voz.py antes.mp4 despues.mp4"""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
SR = 16000
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); q = lambda z: 10 * np.log10((z[:len(z) // 320 * 320].reshape(-1, 320) ** 2).mean(1) + 1e-12)
    g = q(sosfiltfilt(butter(4, [40, 130], "band", fs=SR, output="sos"), x)); v = q(sosfiltfilt(butter(4, [250, 4000], "band", fs=SR, output="sos"), x)); al = np.percentile(v, 90); c = v < al - 22; h = v > al - 8
    print("%-32s graves sin voz: mediana %.0f dB, picos (p95) %.0f dB, %d cuadros | graves con voz: mediana %.0f | medios sin voz: mediana %.0f, p95 %.0f" % (p.split("/")[-1], np.median(g[c]), np.percentile(g[c], 95), c.sum(), np.median(g[h]), np.median(v[c]), np.percentile(v[c], 95)))
