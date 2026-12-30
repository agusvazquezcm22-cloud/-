# python3 -I sr.py <2|4> entrada.png salida.png [entrada salida ...]  ESRGAN (modelo de @upscalerjs/esrgan-thick) en PyTorch, por mosaicos
import json, sys, os, time, numpy as np, torch, torch.nn.functional as F
from PIL import Image
esc = int(sys.argv[1]); D = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'node_modules/@upscalerjs/esrgan-thick/models/x{esc}')
m = json.load(open(D + '/model.json')); L = m['modelTopology']['model_config']['config']['layers']; W = {}
for g in m['weightsManifest']:
    b = b''.join(open(os.path.join(D, p), 'rb').read() for p in g['paths']); o = 0
    for w in g['weights']:
        n = int(np.prod(w['shape'])); assert 'quantization' not in w; W[w['name']] = torch.from_numpy(np.frombuffer(b, np.float32, n, o).reshape(w['shape']).copy()); o += 4 * n
for k in list(W):
    if k.endswith('/kernel'): W[k] = W[k].permute(3, 2, 0, 1).contiguous()
usos = {}
for l in L:
    for i in (l['inbound_nodes'][0] if l['inbound_nodes'] else []): usos[i[0]] = usos.get(i[0], 0) + 1
@torch.inference_mode()
def red(x):
    T, u = {}, dict(usos)
    for l in L:
        c, n = l['class_name'], l['name']; I = [i[0] for i in l['inbound_nodes'][0]] if l['inbound_nodes'] else []
        if c == 'InputLayer': y = x
        elif c == 'Conv2D': y = F.conv2d(T[I[0]], W[n + '/kernel'], W[n + '/bias'], padding='same')
        elif c == 'Activation': y = F.relu(T[I[0]])
        elif c == 'Concatenate': y = torch.cat([T[i] for i in I], 1)
        elif c == 'Add': y = sum(T[i] for i in I[1:]) + T[I[0]]
        elif c == 'MultiplyBeta': y = T[I[0]] * 0.2
        elif c.startswith('PixelShuffle'):
            z = T[I[0]]; C = z.shape[1] // esc ** 2; z = z.view(z.shape[0], esc * esc, C, *z.shape[2:]).transpose(1, 2).reshape(z.shape); y = F.pixel_shuffle(z, esc)
        T[n] = y
        for i in I:
            u[i] -= 1
            if not u[i]: del T[i]
    return y
def subir(im, lado=192, m0=12):
    a = np.asarray(im.convert('RGB'), np.float32) / 255; H, w, _ = a.shape; out = np.zeros((H * esc, w * esc, 3), np.float32)
    p = np.pad(a, ((m0, m0), (m0, m0), (0, 0)), 'reflect')
    for y in range(0, H, lado):
        for x in range(0, w, lado):
            h1, w1 = min(lado, H - y), min(lado, w - x); q = p[y:y + h1 + 2 * m0, x:x + w1 + 2 * m0]
            r = red(torch.from_numpy(q).permute(2, 0, 1)[None])[0].permute(1, 2, 0).numpy(); out[y * esc:(y + h1) * esc, x * esc:(x + w1) * esc] = r[m0 * esc:(m0 + h1) * esc, m0 * esc:(m0 + w1) * esc]
    return Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8))
if __name__ == '__main__':
    A = sys.argv[2:]
    for k in range(0, len(A), 2):
        t = time.time(); im = Image.open(A[k]); subir(im).save(A[k + 1]); print(os.path.basename(A[k + 1]), im.size, f'{time.time() - t:.1f}s', flush=True)
