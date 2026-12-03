"""Audio para los reels de Amy: lectura, cortes en silencio con fundido, cama de sonido ambiente
y normalización en dos pasadas (lineal, sin bombeo).

Criterio «que no parezca IA»: nada de silencio digital entre frases ni reducción de ruido fuerte.
La voz va lo más natural posible y el ambiente real de la toma queda por debajo, bajito."""
import json, subprocess, wave, numpy as np

SR = 48000


def leer(path, t0=None, dur=None, ch=1, af=None):
    """Audio de cualquier archivo como float32 (mono: forma (n,); estéreo: (n, 2))."""
    cmd = ["ffmpeg", "-v", "error"]
    if t0 is not None: cmd += ["-ss", f"{t0:.4f}"]
    cmd += ["-i", path]
    if dur is not None: cmd += ["-t", f"{dur:.4f}"]
    if af: cmd += ["-af", af]
    cmd += ["-vn", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x.reshape(-1, ch) if ch > 1 else x


def guardar(path, x):
    x = np.clip(x, -1, 1); ch = 1 if x.ndim == 1 else x.shape[1]
    w = wave.open(path, "wb"); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()


def energia(x, hop=0.01):
    """Energía en dB por ventana de 10 ms (para elegir cortes en lo más silencioso)."""
    n = int(SR * hop); m = len(x) // n
    e = (x[:m * n].reshape(m, n) ** 2).mean(axis=1)
    return 10 * np.log10(e + 1e-12)


def punto_quieto(x, t, rango=0.07):
    """El instante más silencioso a ±rango de t (centro de la ventana de 10 ms más baja)."""
    e = energia(x); i0 = max(int((t - rango) / 0.01), 0); i1 = min(int((t + rango) / 0.01) + 1, len(e))
    return (i0 + int(np.argmin(e[i0:i1]))) * 0.01 + 0.005


def unir(piezas, xf=0.03):
    """Concatena trozos con fundido cruzado de igual potencia (xf s). Devuelve el audio y el
    instante de inicio de cada trozo en la salida."""
    n = int(xf * SR); out = np.zeros(0, np.float32); starts = []
    w_in = np.sin(np.linspace(0, np.pi / 2, n)) ** 1; w_out = np.cos(np.linspace(0, np.pi / 2, n)) ** 1
    for p in piezas:
        p = p.astype(np.float32)
        if len(out) == 0:
            starts.append(0.0); out = p.copy(); continue
        k = min(n, len(out), len(p))
        head = out[:-k] if k else out
        mixed = out[len(out) - k:] * (w_out[:k] if p.ndim == 1 else w_out[:k, None]) + p[:k] * (w_in[:k] if p.ndim == 1 else w_in[:k, None])
        starts.append((len(out) - k) / SR)
        out = np.concatenate([head, mixed, p[k:]])
    return out, starts


def loudnorm(path_in, path_out, I=-14.0, TP=-1.5, LRA=11.0):
    """Normalización EBU R128 en dos pasadas, modo lineal: sube o baja todo por igual, sin bombear."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path_in, "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1]; m = json.loads(txt)
    af = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path_in, "-af", af, "-ar", str(SR), path_out], check=True)
    return float(m["input_i"])


def lufs(x):
    """Sonoridad integrada aproximada (LUFS) de un audio en memoria."""
    tmp = "/dev/shm/_amy_lufs.wav" if __import__("os").path.isdir("/dev/shm") else "_amy_lufs.wav"
    guardar(tmp, x)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", tmp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    lines = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")]
    return float(lines[-1].split()[1])


def a_lufs(x, objetivo):
    """Escala x para que su sonoridad integrada quede en `objetivo` LUFS."""
    return x * 10 ** ((objetivo - lufs(x)) / 20)
