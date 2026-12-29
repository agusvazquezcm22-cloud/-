#!/usr/bin/env python3
"""Limpia una pared: empareja una sombra suelta o borra restos de pegamento, cinta y enchufes que hacen ruido al lado de un gráfico.
Solo tomas en trípode y solo pared: la persona no puede pasar nunca por esa zona (medirlo antes, no suponerlo).

Uso: python3 -I pared.py <kit> <crudo.MOV> <salida.npz> <t1,t2,…> <pared> [--espejo] [--luz cx,cy,rx,ry]… [--tapar "x,y;x,y;…@dx,dy"]…
  t…      momentos del crudo para la mediana (borra lo que se mueve), o un .npy con la mediana ya hecha
  pared   polígono "x,y;x,y;…" de la pared: lo de afuera (techo, lámpara, repisa) no se toca
  --luz   elipse de una sombra: la lleva a la luz de alrededor multiplicando (la textura queda)
  --tapar zona a borrar: copia la pared viva de al lado, corrida dx,dy, y le pone la luz que corresponde a ese lugar. Van en orden (cada
          una ya ve limpia la anterior) y conviene copiar de la misma altura de luz. La de más textura sirve de referencia para seguir la
          vibración del celular (un trípode se mueve cerca de un px)
Todo en px del crudo (2160x3840), ya dado vuelta si va con --espejo. La luz del relleno sale de la ecuación de Laplace: fija en los
bordes de pared, libre contra el techo o la repisa. En el montaje: R.pared("IMG_5001", f"{DAT}/pared_5001.npz")"""
import sys, os, numpy as np, cv2
A = sys.argv[1:]; KIT, SRC, SAL, TS, POL = A[:5]; sys.path.insert(0, KIT)
import amy_camara as C
clip = os.path.splitext(os.path.basename(SRC))[0]; pts = lambda s: np.float32([[float(v) for v in q.split(",")] for q in s.split(";")])
if "--espejo" in A: C.ESPEJO |= {clip}
ims = [np.load(TS)] if TS.endswith(".npy") else []                                            # .npy = mediana ya calculada
for t0 in [] if ims else map(float, TS.split(",")):
    tm = C.Toma(SRC, 0, 1, lambda t, t0=t0: t0, lambda t: (1.0, C.RW / 2, C.RH / 2), clip, 60, (0, 0), 0.0, None); ims.append(np.float32(tm.cuadro(0)[0])); tm.cerrar()
m = np.float32(np.median(ims, 0)); hh, ww = m.shape[:2]; esc = C.RW / ww                                 # m: 1 px = esc px del crudo


def llenar(p): z = np.zeros((hh, ww), np.float32); cv2.fillPoly(z, [np.int32(np.round((p / esc - 0.5) * 16))], 1.0, cv2.LINE_AA, 4); return z


def liso(im, p, s): return cv2.GaussianBlur(im * p[..., None], (0, 0), s) / np.maximum(cv2.GaussianBlur(p, (0, 0), s), 1e-3)[..., None]


def laplace(U, libre, P, n=4000):
    """Rellena U en `libre` con lo que viene de los bordes de P (pared); donde no hay pared el borde queda libre."""
    U = U.copy(); U[libre] = U[P & ~libre].mean(0); Pf = np.pad(P.astype(np.float32), 1); lado = ((slice(1, -1), slice(0, -2)), (slice(1, -1), slice(2, None)), (slice(0, -2), slice(1, -1)), (slice(2, None), slice(1, -1)))
    w = [Pf[q] for q in lado]; s = np.maximum(sum(w), 1)[..., None]
    for _ in range(n): V = np.pad(U, ((1, 1), (1, 1), (0, 0)), "edge"); U[libre] = (sum(V[q] * k[..., None] for q, k in zip(lado, w)) / s)[libre]
    return U


def celdas(x0, y0, nx, ny, e): return [np.float32(q) for q in np.meshgrid((x0 + (np.arange(nx) + 0.5) * e) / esc - 0.5, (y0 + (np.arange(ny) + 0.5) * e) / esc - 0.5)]


pared = llenar(pts(POL)); dentro = cv2.erode(pared, np.ones((5, 5), np.uint8)); S = {}; n = 0; m0 = m; mejor = 0.0
muestra = lambda im, g, dx=0.0, dy=0.0: cv2.remap(im, g[0] + dx / esc, g[1] + dy / esc, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
for i, q in enumerate(A[5:]):
    if q == "--luz":
        cx, cy, rx, ry = map(float, A[5 + i + 1].split(",")); e = 8; x0, y0 = int(max(cx - rx * 1.25, 0)) // e * e, int(max(cy - ry * 1.25, 0)) // e * e
        nx, ny = int(min(cx + rx * 1.25, C.RW) - x0) // e, int(min(cy + ry * 1.25, C.RH) - y0) // e; g = celdas(x0, y0, nx, ny, e); L, P = muestra(liso(m, dentro, 5.0), g), muestra(dentro, g) > 0.5
        r = np.hypot(((g[0] + 0.5) * esc - cx) / rx, ((g[1] + 0.5) * esc - cy) / ry); lib = P & (r < 1); U = laplace(L, lib, P); G = np.ones_like(U); G[lib] = np.clip(U[lib] / np.maximum(L[lib], 1), 0.8, 1.7)
        Pf = P.astype(np.float32); X = G.copy(); ok = P.copy()
        for s in (1.0, 2.0, 4.0): w = cv2.GaussianBlur(Pf, (0, 0), s); q2 = ~ok & (w > 0.03); X[q2] = liso(G, Pf, s)[q2]; ok |= q2
        G = cv2.GaussianBlur(1 + (X - 1) * cv2.GaussianBlur(cv2.dilate(Pf, np.ones((7, 7), np.uint8)), (0, 0), 2.0)[..., None], (0, 0), 1.0)      # sigue de largo unos px hacia el techo y ahí se apaga: sin filo
        S.update({f"tipo{n}": "luz", f"g{n}": np.float16(G), f"pos{n}": (x0, y0, e, 0, 0)}); print(f"luz: {nx}x{ny} celdas desde ({x0}, {y0}) · ganancia {G.min():.2f} a {G.max():.2f}"); n += 1
        gm = np.ones((hh, ww, 3), np.float32); xa, ya, xb, yb = [int(round(v / esc)) for v in (x0, y0, x0 + nx * e, y0 + ny * e)]; gm[ya:yb, xa:xb] = cv2.resize(G, (xb - xa, yb - ya), interpolation=cv2.INTER_LINEAR); m = m * gm
    elif q == "--tapar":
        z, d = A[5 + i + 1].split("@"); z = pts(z); dx, dy = map(float, d.split(",")); e = 2; mx = 44; x0, y0 = int(max(z[:, 0].min() - mx, 0)) // 8 * 8, int(max(z[:, 1].min() - mx, 0)) // 8 * 8
        nx, ny = int(np.ceil((min(z[:, 0].max() + mx, C.RW) - x0) / 8)) * 4, int(np.ceil((min(z[:, 1].max() + mx, C.RH) - y0) / 8)) * 4; g = celdas(x0, y0, nx, ny, e); gg = celdas(x0, y0, nx // 4, ny // 4, 8)
        a = cv2.GaussianBlur(cv2.dilate(llenar(z), np.ones((9, 9), np.uint8)), (0, 0), 2.5)
        fz = muestra(dentro, gg, dx, dy)[muestra(a * pared, gg) > 0.05].min(); base = muestra(liso(m, dentro * (a < 0.02), 3.0), gg) - muestra(liso(m, dentro, 3.0), gg, dx, dy); P = muestra(dentro, gg) > 0.5; Ps = muestra(dentro, gg, dx, dy) > 0.5; lib = P & ((muestra(a, gg) > 0.01) | ~Ps)      # donde la copia se saldría de la pared, no manda
        K = laplace(base, lib, P); ok = P.copy()
        for s in (1.0, 2.0, 4.0, 8.0):                                                       # sigue la luz unos px más allá del borde: que no se contagie lo de afuera
            w = cv2.GaussianBlur(P.astype(np.float32), (0, 0), s); q2 = ~ok & (w > 0.02); K[q2] = liso(K, P.astype(np.float32), s)[q2]; ok |= q2
        K[~ok] = K[P].mean(0); K = cv2.resize(K, (nx, ny), interpolation=cv2.INTER_CUBIC); al = muestra(a * pared, g)
        rf = cv2.cvtColor(np.uint8(np.clip(muestra(m0, g), 0, 255)), cv2.COLOR_BGR2GRAY); tx = float(np.abs(cv2.Laplacian(np.float32(rf), cv2.CV_32F)).sum())
        if tx > mejor: mejor = tx; S.update(ref=rf, refpos=(x0, y0, e))                      # para seguir la vibración del celular: la zona con más textura
        S.update({f"tipo{n}": "tapar", f"a{n}": np.float16(al), f"k{n}": np.float16(K), f"pos{n}": (x0, y0, e, dx, dy)}); print(f"tapar: {nx}x{ny} celdas desde ({x0}, {y0}) · corrección de luz {K.min():.1f} a {K.max():.1f}" + ("" if fz > 0.5 else "  ¡OJO: la zona de donde copia se sale de la pared!")); n += 1
        xa, ya = int(x0 / esc), int(y0 / esc); d = m[ya:ya + ny, xa:xa + nx]; f = m[ya + int(round(dy / esc)):, xa + int(round(dx / esc)):][:ny, :nx]; m = m.copy(); m[ya:ya + ny, xa:xa + nx] = d + (f + K - d) * al[..., None]      # la próxima zona ya ve esta limpia
np.savez_compressed(SAL, n=n, **S); print(SAL.split("/")[-1], f"{os.path.getsize(SAL) / 1024:.0f} KB")
