"""Voz sin la música de fondo (la del gimnasio, grabada junto con ella) para los crudos hablados de un video.

uso: voz_sola.py modelo.onnx raw piezas.json salida [hilos]
  modelo.onnx = red MDX pública de separar voz: UVR-MDX-NET-Voc_FT.onnx (github.com/TRvlvr/model_repo, versión all_public_uvr_models)
  salida/<clip>.wav = la voz a 48 kHz mono, del mismo largo que el crudo y sin correr nada; solo se procesa lo que usan las piezas (con 2 s de aire)
Después: voz_crudos.py kit raw tr out --sola salida

Qué se midió (Amy, videos 9 y 10): la música baja unos 25 dB en las pausas, su voz queda igual (menos de 1 dB por banda, las eses también) y la nota
de fondo del medidor DNSMOS pasa de 2,6 a 3,9. Tarda unas 1,6 veces lo que dura el audio con 4 hilos."""
import os, sys, json, subprocess, numpy as np, torch, onnxruntime as o
MOD, RAW, PZ, OUT = sys.argv[1:5]; HIL = int(sys.argv[5]) if len(sys.argv) > 5 else 4
SR, N, HOP, DF, DT = 44100, 7680, 1024, 3072, 256; CH, TR = HOP * (DT - 1), N // 2; G = CH - 2 * TR; COMP = 1.009 if "Kim" in MOD else 1.021      # ajuste de nivel de cada red
so = o.SessionOptions(); so.intra_op_num_threads = HIL; red = o.InferenceSession(MOD, so); ent = red.get_inputs()[0].name; win = torch.hann_window(N, periodic=True)


def ida(q): z = torch.stft(torch.from_numpy(q), N, HOP, window=win, center=True, return_complex=True); return torch.stack([z[0].real, z[0].imag, z[1].real, z[1].imag])[None, :, :DF, :DT].numpy().copy()


def vuelta(e):
    z = torch.zeros(4, N // 2 + 1, DT); z[:, :DF] = torch.from_numpy(e[0]); return torch.istft(torch.stack([torch.complex(z[0], z[1]), torch.complex(z[2], z[3])]), N, HOP, window=win, center=True, length=CH).numpy()


def separar(x, solape=0.25):
    """x (2, n) a 44,1 kHz → voz (2, n). Promedia la red sobre x y sobre -x: menos ruido propio."""
    L = x.shape[1]; pico = max(np.abs(x).max(), 1e-6); x = x / pico * 0.9; pad = np.concatenate([np.zeros((2, TR), np.float32), x, np.zeros((2, 2 * CH), np.float32)], 1); y, w = np.zeros((2, L + 2 * CH), np.float32), np.zeros(L + 2 * CH, np.float32); h = np.hanning(G + 2)[1:-1].astype(np.float32) + 1e-3
    for i in range(0, L, int(G * (1 - solape))):
        e = ida(pad[:, i:i + CH]); e[:, :, :3] = 0; r = (vuelta(red.run(None, {ent: e})[0]) - vuelta(red.run(None, {ent: -e})[0])) / 2; y[:, i:i + G] += r[:, TR:TR + G] * h; w[i:i + G] += h
    return (y / np.maximum(w, 1e-6))[:, :L] * COMP * pico / 0.9


def ff(args, dato=None): return subprocess.run(["ffmpeg", "-v", "error", "-y", *args], input=dato, capture_output=True, check=True).stdout


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); usa = {}
    for p in json.load(open(PZ)): usa.setdefault(p["clip"], []).append([max(p["a"] - 2, 0), p["b"] + 2])
    for n, L in usa.items():
        sal = f"{OUT}/{n.split('.')[0]}.wav"
        if os.path.exists(sal): continue
        L.sort(); J = [L[0]]
        for a, b in L[1:]:
            if a <= J[-1][1] + 1: J[-1][1] = max(b, J[-1][1])
            else: J.append([a, b])
        x = np.frombuffer(ff(["-i", f"{RAW}/{n}", "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).reshape(-1, 2).T; y = np.zeros_like(x)
        for a, b in J: i, k = int(a * SR), min(int(b * SR), x.shape[1]); y[:, i:k] = separar(x[:, i:k].copy())
        ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-ac", "1", "-ar", "48000", "-c:a", "pcm_f32le", sal], y.T.astype(np.float32).tobytes()); print("listo", n, [[round(q, 1) for q in j] for j in J], flush=True)
