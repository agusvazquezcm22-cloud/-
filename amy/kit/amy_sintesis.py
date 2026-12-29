#!/usr/bin/env python3
"""Sonidos propios, secos y sin cola (desde los videos 9 y 10): no salen de ninguna carpeta, se calculan.
Uso: python3 -I amy_sintesis.py <carpeta_wav>
  pelota.wav  goma que rebota: golpe sordo que cae de tono en 60 ms, sin silbido
  plato.wav   plato de goma que se apoya sobre otro: golpe corto con un segundo contacto más suave
  rasga.wav   papel que se parte: ruido que se abre y se corta
Nada de brillos, campanitas ni colas: regla para todos los clientes."""
import sys, os, wave, numpy as np
SR = 48000


def _modo(n, f0, f1, caida, cae): t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / cae); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / caida)


def _banda(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6) / np.sqrt(1 + (f / hi) ** 6); return np.fft.irfft(X * g, len(x))


def _cierra(x, ataque=0.0012, fin=0.012):
    n, m = int(ataque * SR), int(fin * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x / np.abs(x).max() * 0.9


def pelota(semilla=3):
    n = int(0.20 * SR); r = np.random.RandomState(semilla); t = np.arange(n) / SR
    x = 0.62 * _modo(n, 215, 128, 0.034, 0.018) + 0.80 * _modo(n, 430, 286, 0.024, 0.014) + 0.60 * _modo(n, 760, 560, 0.013, 0.010) + 1.30 * _banda(r.randn(n), 380, 3000) * np.exp(-t / 0.0075)
    return _cierra(_banda(np.tanh(1.5 * x), 60, 5200))


def plato(semilla=5):
    n = int(0.20 * SR); r = np.random.RandomState(semilla); t = np.arange(n) / SR
    def toque(k, s): z = 0.60 * _modo(n, 162, 112, 0.030, 0.014) + 0.70 * _modo(n, 338, 250, 0.019, 0.012) + 0.40 * _modo(n, 610, 520, 0.010, 0.008) + 1.10 * _banda(s.randn(n), 300, 2300) * np.exp(-t / 0.012) + 0.30 * _banda(s.randn(n), 1800, 4800) * np.exp(-t / 0.005); d = int(k * SR); return np.r_[np.zeros(d), z[:n - d]]
    return _cierra(_banda(np.tanh(1.4 * (toque(0, r) + 0.30 * toque(0.036, r))), 60, 5200))


def rasga(semilla=11, dur=0.27):
    n = int(dur * SR); r = np.random.RandomState(semilla); t = np.arange(n) / SR; u = t / dur
    im = (r.rand(n) < 0.010 + 0.040 * u) * r.uniform(0.3, 1.0, n) * np.sign(r.randn(n)); fib = _banda(np.convolve(im, np.exp(-np.arange(220) / 34.0))[:n], 900, 9000); aire = _banda(r.randn(n), 1400, 7800)
    ond = 0.72 + 0.28 * np.interp(t, np.linspace(0, dur, 15), r.uniform(-1, 1, 15)); env = np.clip(u / 0.10, 0, 1) * np.clip((1 - u) / 0.16, 0, 1) ** 1.4 * (0.65 + 0.35 * u) * ond
    return _cierra((fib / np.abs(fib).max() + 0.42 * aire / np.abs(aire).max()) * env, 0.004, 0.02)


def guardar(ruta, x):
    w = wave.open(ruta, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == "__main__":
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k in (pelota, plato, rasga): guardar(f"{d}/{k.__name__}.wav", k()); print(k.__name__, "ok")
