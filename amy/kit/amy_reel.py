"""Motor de montaje por escenas para los reels de Amy (desde el video 8).

Un video = voz ya montada (medir/voz_crudos.py) + tomas (crudo, reloj, cámara) + gráficos con tiempo + subtítulos.
El script de cada video solo define eso; acá está lo común: buscar palabras, componer un cuadro, revisar (hojas de
contacto, choques con la cara y con la interfaz de Instagram), renderizar en paralelo y mezclar el sonido.

  R = Reel(datos, raw, fondos=..., modelo=..., fu=...)
  R.toma(clip, t0, t1, camara, reloj=..., nombre=...)     # imagen
  R.graf(t0, t1, dibujar, atras=False, par=0.0)           # dibujar(c, t) sobre un lienzo Skia de 1080x1920
  R.recorte(j, t0, t1); R.film(t, 1)                      # recorte de cine para lo que va detrás de ella · quemado de película sobre un corte
  R.frases([...]); R.ev(t, "clave")                        # subtítulos y sonidos
  R.main(sys.argv)"""
import os, sys, json, math, time, subprocess, unicodedata, numpy as np, cv2
import amy_audio as A, amy_camara as C, amy_dinamico as D, amy_escena as E, amy_seguir as CARD

W, H, FPS = 1080, 1920, 30
XF = 0.03
# Corte de graves de la voz (48 dB por octava a 140 Hz). Su voz empieza en 170 Hz: lo que hay abajo son las «p», las «c» y el aire pegando en el micrófono que tiene en la mano, y el bajo del gimnasio
GRAVES = ",".join("highpass=f=140:t=q:w=%s" % q for q in (0.51, 0.601, 0.9, 2.563))
fr = lambda t: int(round(t * FPS))


def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"); return "".join(c for c in w if c.isalnum() or c == "%")


def limpia(w): return "".join(c for c in w.lower() if c.isalnum() or c == "%")


class Voz:
    """Palabras y piezas de la voz montada (palabras.json)."""

    def __init__(self, ruta):
        d = json.load(open(ruta)); self.pal, self.pz, self.dur = d["palabras"], d["piezas"], d["dur"]

    def _b(self, w, e, n):
        ig = (lambda q: limpia(q) == limpia(w)) if limpia(w) != norm(w) else (lambda q: norm(q) == norm(w))      # con tilde: exacta («qué» no es «que»)
        ws = [q for q in self.pal if ig(q["w"]) and (e is None or q["esc"] == e)]
        if not ws: raise KeyError((w, e))
        return ws[n - 1] if n > 0 else ws[n]

    def t(self, w, e=None, n=1): return self._b(w, e, n)["s"]
    def fin(self, w, e=None, n=1): return self._b(w, e, n)["e"]
    def corte(self, e): return next(p["t0"] for p in self.pz if p["e"] == e) + XF / 2          # mitad del fundido de la voz
    def _grupos(self, e):
        """Piezas de la escena e; una pausa interna recortada («sub») va con la pieza anterior y no corre los números."""
        g = []
        for p in self.pz:
            if p["e"] == e: (g[-1].append(p) if p.get("sub") and g else g.append([p]))
        return g

    def pieza(self, e, n): return self._grupos(e)[n][0]

    def reloj(self, e, desde=0, hasta=None, holgura=0.05):
        """Reloj de imagen de las piezas [desde:hasta) de la escena e (mismo crudo), con las pausas comprimidas sin salto. Si la voz va más despacio que en el crudo ("vel" en las piezas), la imagen también."""
        ps = [p for g in self._grupos(e)[desde:hasta] for p in g]; k = ps[0].get("vel", 1); r = C.reloj_bloques([(p["t0"] * k, p["t1"] * k, p["src0"], p["m0"] * k, p["m1"] * k) for p in ps], holgura); return r if k == 1 else (lambda t: r(t * k))


class Caras:
    """Pistas de cara (medir/caras.py): puntos del crudo suavizados para la cámara y caja sin suavizar para el control."""

    def __init__(self, ruta):
        self.d = {k.split(".")[0]: v for k, v in json.load(open(ruta)).items()}

    def ojos(self, clip, s=9): v = self.d[clip]; return C.Pista(v["t0"], v["fps"], np.float64(v["cara"])[:, :2]).suave(s)

    def caja(self, clip, ts):
        """(x0, y0, x1, y1) de la cara en el crudo (frente a mentón) y puntaje, o None."""
        v = self.d.get(clip)
        if v is None: return None
        i = int(np.clip(round((ts - v["t0"]) * v["fps"]), 0, len(v["cara"]) - 1)); ex, ey, mx, my, fx, fy, p = v["cara"][i][:7]
        h = math.hypot(mx - fx, my - fy); cx = (ex + mx + fx) / 3; return cx - 0.44 * h, min(fy, my) - 0.10 * h, cx + 0.44 * h, max(fy, my) + 0.03 * h


class X:
    """Estado del cuadro que se está dibujando (lo reciben los gráficos que piden `ctx`)."""


class Reel:
    def __init__(self, voz, caras, raw, fu, fondos=None, modelo=None, mano=2.2):
        self.v, self.caras, self.raw, self.fondos, self.modelo, self.mano = voz, caras, raw, fondos, modelo, mano; self.broll = None
        self.T, self.G, self.EV, self.TR, self.LIMP = [], [], [], [], []; self.FIX, self.REF = {}, {}; self.SUB = D.Subtitulos(fu); self.NF = fr(voz.dur); self._per = {}; self._red = None; self.pos_sub = []; self.MATE, self._mt, self.dir_mate, self.dir_film, self.previa = {}, {}, None, None, None

    # ------------------------------------------------------------ definición
    def ruta(self, clip): return next(f"{self.raw}/{f}" for f in sorted(os.listdir(self.raw)) if f.split(".")[0] == clip and not f.endswith(".tmp"))

    def toma(self, clip, t0, t1, kf, reloj, nombre=None, mano=None, fps_dec=60, margen=(0, 0), obturador=0.6, lut=None):
        j = len(self.T); f0, f1 = fr(t0), min(fr(t1), self.NF); cam = C.Camara(kf, self.mano if mano is None else mano, semilla=j + 1)
        src = self.ruta(clip); fd = 30 if C.info(src)[0] < 1 else fps_dec
        self.T.append(C.Toma(src, f0, f1, reloj, cam, nombre or clip, fd, margen, obturador, lut)); self.T[-1].clip = clip; self.T[-1].pre = lambda *a: self._arreglar(clip, *a); self._incluir(self.T[-1], clip); return j

    def ojos(self, clip, reloj, t0, t1, mezcla=0.8, s=9):
        """Ancla de cámara en los ojos entre t0 y t1 (salida); con mezcla<1 acompaña sin perseguir (el resto queda en el
        punto medio de su recorrido en ese tramo)."""
        p = self.caras.ojos(clip, s); m = np.median([p(reloj(t)) for t in np.arange(t0, t1, 0.1)], axis=0); return C.en_salida(p, reloj, mezcla, tuple(m))

    def graf(self, t0, t1, fn, atras=False, par=0.0, ref=None, mov=None, ctx=False, z=0, nm=9):
        """fn(c, t) dibuja en un lienzo; atras = pasa por detrás de Amy; par 0..1 = cuánto acompaña a la cámara respecto del
        instante ref (0 pegado al vidrio, 1 pegado a la pared); mov = intervalos con desenfoque de movimiento (nm = muestras: más si va rápido y lleva texto)."""
        self.G.append(dict(t0=t0, t1=t1, fn=fn, atras=atras, par=par, ref=t0 if ref is None else ref, mov=[(t0 - 0.02, t0 + 0.30), (t1 - 0.22, t1)] if mov is None else mov, ctx=ctx, z=z, nm=nm))

    def recorte(self, j, t0, t1, cabeza=None, sombra=0.24, rescate=True, objeto=None):
        """Entre t0 y t1 (salida) lo que va `atras` en la toma j usa el recorte de cine (amy_mate; hay que correr --mates una vez). cabeza = (cx, cy, alto)
        de la cara en px del crudo si el clip no tiene pista de cara. sombra = cuánta sombra deja ella sobre lo de atrás. rescate: ver amy_mate.afinar.
        objeto = polígono (px de 1080x1920 sobre el fondo) de un poste o barra oscura que asoma pegado a su pelo: ver amy_mate.contra_objeto."""
        tm = self.T[j]; ts = [tm.reloj(f / FPS) for f in range(tm.rango[0], tm.rango[1] + 1)]; tm.fase = (np.floor(max(min(ts) - 0.04, 0.0) * 60) + 0.5) / 60
        self.MATE[j] = dict(f0=max(fr(t0), tm.f0), f1=min(fr(t1) + 1, tm.f1), cab=cabeza, sombra=sombra, rescate=rescate, objeto=objeto)

    def _npz(self, j): return f"{self.dir_mate}/{self.T[j].nombre}.npz"

    def _mate(self, j, f, t, v, g, img):
        import amy_mate as MT
        if self.previa and not os.path.exists(self._npz(j)):       # vista previa sin el recorte hecho: la red sola sobre este cuadro (alcanza para ver la composición, no para entregar)
            if "previa" not in self._mt: self._mt["previa"] = MT.Red(self.previa, 2)
            r = self._mt["previa"]; r.nueva(); return [r(img) for _ in range(3)][-1]
        if j not in self._mt: self._mt[j] = MT.Mate(self._npz(j))
        return self._mt[j](f, self.T[j].reloj(t), v, g, img, self.MATE[j]["sombra"])

    def hacer_mate(self, j, red, hilos):
        """Fondo vacío del clip (si falta) y un recorte por cuadro de la toma j."""
        import amy_mate as MT
        q, tm = self.MATE[j], self.T[j]; fo = f"{self.dir_mate}/fondo_{tm.clip}.png"
        if not os.path.exists(fo): MT.fondo(tm.src, red, fo, hilos=hilos, ref=tm.reloj((q["f0"] + q["f1"]) / 2 / FPS))
        cab = (lambda ts: q["cab"]) if q["cab"] else (lambda ts: (lambda c: None if c is None else ((c[0] + c[2]) / 2, (c[1] + c[3]) / 2, c[3] - c[1]))(self.caras.caja(tm.clip, ts)))
        MT.recortes(tm.src, red, fo, [tm.reloj(f / FPS) for f in range(q["f0"], q["f1"])], tm.fase, self._npz(j), q["f0"], cab, hilos, q["rescate"], q["objeto"])

    FILM = {1: ((-6, 0.6), (-4, 2.4), (-2, 4.5), (0, 7), (1, 10), (2, 11.4), (4, 13), (6, 15), (8, 16.4), (10, 18)), 2: ((-5, 4.6), (-3, 6.4), (-1, 8), (0, 9.5), (1, 11.4), (3, 12.4), (5, 13.6), (7, 15.4)),
            3: ((-5, 1.6), (-3, 2.8), (-1, 4), (1, 5.2), (3, 6.6), (5, 7.8), (7, 9.4)), 4: ((-6, 6.4), (-4, 8.2), (-2, 9.6), (0, 11.5), (1, 14.2), (2, 15), (4, 16.4), (6, 17.4), (8, 19.4))}

    def film(self, t, n, giro=1, espejo=False, k=0.94, sat=0.14):
        """Quemado de película (los overlays de NXT, burn1..4.mov) sobre el corte que cae en t: lo más claro tapa justo el cambio de toma. giro = 1 o -1 (los
        originales son apaisados). El color se lleva a crema y durazno (Amy es minimalista; los originales tiran a naranja, azul o verde y ensucian la piel): sat = cuánto
        queda del color original. Nunca dos iguales en un video."""
        m = self.FILM[n]; f0 = fr(t)
        def dib(x, _):
            p = float(np.interp(x.f - f0, [a for a, _ in m], [b for _, b in m])); B = self._film(n, giro, espejo); a = int(p); b = min(a + 1, len(B) - 1); q = B[a].astype(np.float32) * (1 - p + a) + B[b].astype(np.float32) * (p - a)
            g = q.mean(2); q = np.stack([np.interp(g, (0, 60, 150, 236, 255), c) for c in ((0, 30, 118, 226, 246), (0, 44, 156, 240, 251), (0, 74, 208, 252, 255))], 2).astype(np.float32) * (1 - sat) + q * sat; q = cv2.resize(np.clip(q * k, 0, 255), (W, H), interpolation=cv2.INTER_CUBIC); q = np.clip(q, 0, 255); x.img[:] = np.clip(255 - (255 - x.img.astype(np.float32)) * (255 - q) / 255 + 0.5, 0, 255).astype(np.uint8)
        self.graf(t + m[0][0] / FPS, t + (m[-1][0] + 1) / FPS, dib, ctx=True, z=90)

    def _film(self, n, giro, espejo):
        c = (n, giro, espejo)
        if c not in self._mt:
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{self.dir_film}/burn{n}.mov", "-vf", f"transpose={1 if giro > 0 else 2},scale=270:480:flags=area" + (",hflip" if espejo else ""), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
            a = np.frombuffer(r, np.uint8).reshape(-1, 480, 270, 3).astype(np.float32); base = np.minimum(a[0].reshape(-1, 3).mean(0), a[-1].reshape(-1, 3).mean(0)); a = np.clip((a - base) * 255 / (236 - base), 0, 255); self._mt[c] = np.stack([cv2.GaussianBlur(q, (0, 0), 1.6) for q in a])
        return self._mt[c]

    # ------------------------------------------------------------ textura de película (amy_pelicula: los film overlays de NXT)
    def luz(self, t0, t1, archivo, desde, k=0.9, zona=(0, 0, 1, 1), giro=0, espejo=False, cabeza=False, vel=1.0, entra=0.10, sale=0.18, sat=0.36, centro=0.25):
        """Luz de película que se filtra por un borde entre t0 y t1: el pedazo de `archivo` (en dir_film/ov) que empieza en `desde`. zona = qué parte del cuadro original
        (fracciones); giro, espejo y cabeza (de abajo hacia arriba) para que no haya dos iguales; centro = cuánto deja pasar en el medio, donde están la cara y la frase."""
        import amy_pelicula as P
        c = ("luz", archivo, desde, zona, giro, espejo, cabeza)
        def dib(x, _):
            if c not in self._mt: self._mt[c] = P.lector(f"{self.dir_film}/ov/{archivo}", desde, (t1 - t0) * vel, zona, giro, espejo, cabeza)
            B, fps = self._mt[c]; p = min(max((x.f / FPS - t0) * vel * fps, 0), len(B) - 1.001) if len(B) > 1 else 0; a = int(p); q = B[a] * (1 - p + a) + B[min(a + 1, len(B) - 1)] * (p - a)
            P.pantalla(x.img, P.tono(q, sat) * (k * E.suave((x.t - t0) / entra) * E.suave((t1 - x.t) / sale)) * P.centro_libre(centro))
        self.graf(t0, t1, dib, ctx=True, z=92)

    def textura(self, t0, t1, polvo=1.0, raya=0.55, grano=5.0, desde=0, paso=2, bordes=0.3, color=0.8):
        """Polvo, rayas y grano de película sobre la imagen entre t0 y t1 (por debajo de las frases). Cada capa de polvo dura `paso` cuadros. bordes = 1 deja limpio el medio;
        color = cuánto del color de película (amy_pelicula.color). Los pelos largos quedan cerca de los bordes y sobre la cara no pasa nada (R.broll)."""
        import amy_pelicula as P
        def dib(x, _):
            if color > 0: P.color(x.img, color)
            if grano > 0:
                if "grano" not in self._mt: self._mt["grano"] = P.Grano()
                self._mt["grano"](x.img, x.f, grano)
            if polvo > 0 or raya > 0:
                if "polvo" not in self._mt: self._mt["polvo"] = P.Polvo(f"{self.dir_film}/ov/particulas02.mp4")
                i = desde + x.f // paso; b = np.ones((H, W), np.float32) if bordes <= 0 else cv2.resize(P.centro_libre(1 - bordes), (W, H)); o = cv2.resize(P.centro_libre(0.0), (W, H)); c = self.cara_salida(x.j, x.t, True)
                if c is not None: Y, X_ = np.ogrid[0:H, 0:W]; d = np.hypot((X_ - (c[0] + c[2]) / 2) / (0.78 * (c[2] - c[0])), (Y - (c[1] + c[3]) / 2) / (0.74 * (c[3] - c[1]))); q = np.clip((d - 1) / 0.45, 0, 1).astype(np.float32); b = b * q * q * (3 - 2 * q)
                P.motas(x.img, self._mt["polvo"](i, polvo, raya, o) * b, self._mt["polvo"](i + 997, 0.6 * polvo, 0.45 * raya, o) * b)
        self.graf(t0, t1, dib, ctx=True, z=91)

    def limpiar(self, clip, punto, radio, desde):
        """Tapa algo chico y fijo del fondo (un detector, un enchufe) que hace ruido al lado de un gráfico, con la textura de al lado: punto y radio
        en px del crudo (ya dado vuelta), desde = (dx, dy) de dónde se copia. Solo sirve si la cámara estaba en trípode; nunca sobre la persona."""
        self.LIMP.append((clip, punto, radio, desde))

    def pared(self, clip, archivo):
        """Pared limpia con un archivo de medir/pared.py: empareja sombras sueltas y borra restos de pegamento o cinta, en el crudo (antes del zoom
        y del desenfoque). Solo tomas en trípode y zonas por donde la persona no pasa nunca (medir/zonas_libres.py)."""
        q = np.load(archivo); self.FIX.setdefault(clip, []).extend(dict(tipo=str(q[f"tipo{i}"]), pos=tuple(map(float, q[f"pos{i}"])), **{k: np.float32(q[f"{k}{i}"]) for k in "gak" if f"{k}{i}" in q}) for i in range(int(q["n"])))
        if "ref" in q: g = np.float32(q["ref"]); self.REF[clip] = (g - g.mean(), tuple(map(float, q["refpos"])), cv2.createHanningWindow(g.shape[::-1], cv2.CV_32F))

    def _incluir(self, tm, clip):
        """Lo que se decodifica tiene que llegar hasta la pared de donde se copia (y hasta la zona que mide la vibración), aunque quede fuera de cuadro."""
        x0, y0, x1, y1 = c = list(tm.caja); L = [(q["pos"][:3], q["pos"][3:], q["a"].shape[:2]) for q in self.FIX.get(clip, []) if q["tipo"] == "tapar"]
        L = [(a, b, a + n[1] * e, b + n[0] * e, d) for (a, b, e), d, n in L]; L = [q for q in L if q[2] > x0 and q[0] < x1 and q[3] > y0 and q[1] < y1]
        R = [(a + d[0], b + d[1], A + d[0], B + d[1]) for a, b, A, B, d in L]
        if L and clip in self.REF: g, (a, b, e), _ = self.REF[clip]; R.append((a, b, a + g.shape[1] * e, b + g.shape[0] * e))
        for r in R: c = [min(c[0], r[0]), min(c[1], r[1]), max(c[2], r[2]), max(c[3], r[3])]
        tm.caja = (max(int(c[0]), 0) // 4 * 4, max(int(c[1]), 0) // 4 * 4, min(-(-int(c[2]) // 4) * 4, C.RW), min(-(-int(c[3]) // 4) * 4, C.RH)); return tm

    def _deriva(self, clip, fr, ox, oy, sx, sy):
        """Cuánto vibró el celular en este cuadro (px del crudo) respecto de la mediana con la que se armó la pared."""
        if clip not in self.REF: return 0.0, 0.0
        g, (x0, y0, e), h = self.REF[clip]; A = np.float64([[e * sx, 0, (x0 - ox) * sx + 0.5 * e * sx - 0.5], [0, e * sy, (y0 - oy) * sy + 0.5 * e * sy - 0.5]])
        q = np.float32(cv2.cvtColor(cv2.warpAffine(fr, A, g.shape[::-1], flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), cv2.COLOR_BGR2GRAY)); (dx, dy), r = cv2.phaseCorrelate(g, q - q.mean(), h)
        return (dx * e, dy * e) if r > 0.15 and max(abs(dx), abs(dy)) < 4 else (0.0, 0.0)

    def _arreglar(self, clip, fr, ox, oy, sx, sy):
        L = self.FIX.get(clip)
        if not L: return fr
        ddx, ddy = self._deriva(clip, fr, ox, oy, sx, sy); fr = fr.copy(); hh, ww = fr.shape[:2]; ref = lambda v, n: np.where(np.abs(v) >= n, 2 * n - 2 - np.abs(v), np.abs(v))
        for q in L:
            x0, y0, e, dx, dy = q["pos"]; b = q["g"] if q["tipo"] == "luz" else q["a"]; ny, nx = b.shape[:2]; xa, ya = (x0 + ddx - ox) * sx, (y0 + ddy - oy) * sy
            ia, ja, ib, jb = max(int(np.floor(xa)), 0), max(int(np.floor(ya)), 0), min(int(np.ceil(xa + nx * e * sx)), ww), min(int(np.ceil(ya + ny * e * sy)), hh)
            if ia >= ib or ja >= jb: continue
            A = np.float64([[e * sx, 0, xa + 0.5 * e * sx - 0.5 - ia], [0, e * sy, ya + 0.5 * e * sy - 0.5 - ja]]); lle = lambda m, bm=cv2.BORDER_REPLICATE: cv2.warpAffine(m, A, (ib - ia, jb - ja), flags=cv2.INTER_LINEAR, borderMode=bm)
            d = fr[ja:jb, ia:ib].astype(np.float32)
            if q["tipo"] == "luz": d *= lle(q["g"])
            else:
                f = fr[np.ix_(ref(np.arange(ja, jb) + int(round(dy * sy)), hh), ref(np.arange(ia, ib) + int(round(dx * sx)), ww))].astype(np.float32); d += (f + lle(q["k"]) - d) * lle(q["a"], cv2.BORDER_CONSTANT)[..., None]
            fr[ja:jb, ia:ib] = np.clip(d + 0.5, 0, 255).astype(np.uint8)
        return fr

    def _limpiar(self, img, clip, v, g):
        L = [q for q in self.LIMP if q[0] == clip]
        if not L: return img
        img = np.ascontiguousarray(img).copy(); k = W / v[2]
        for _, p, r, d in L:
            cx, cy = C.a_salida(p, v, g); r = r * k; n = int(np.ceil(r * 1.7)); ox, oy = int(round(cx)), int(round(cy)); xa, xb, ya, yb = max(ox - n, 0), min(ox + n + 1, W), max(oy - n, 0), min(oy + n + 1, H)
            if xa >= xb or ya >= yb: continue
            yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32); dst = img[ya:yb, xa:xb].astype(np.float32); src = cv2.remap(img, xx + d[0] * k, yy + d[1] * k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
            q = np.hypot(xx - cx, yy - cy) / r; a = np.clip((1.35 - q) / 0.35, 0, 1); a = (a * a * (3 - 2 * a))[..., None]; an = (q > 1.25) & (q < 1.65)
            if an.sum() > 20: src += dst[an].mean(0) - src[an].mean(0)                      # misma luz que alrededor
            img[ya:yb, xa:xb] = np.clip(dst + (src - dst) * a + 0.5, 0, 255).astype(np.uint8)
        return img

    def ev(self, t, tipo, **k): self.EV.append(dict(t=t, tipo=tipo, **k))

    def aclarar_ev(self, sep=0.34, orden=("seguir", "toque", "latido", "pelota", "plato", "rasga", "clave", "camara", "barrido", "rotulador", "interruptor", "aire", "pop", "papel")):
        """Deja respirar los sonidos: si dos caen a menos de `sep` s, queda el más importante según `orden`."""
        out = []
        for e in sorted(self.EV, key=lambda e: (orden.index(e["tipo"]), e["t"])):
            if all(abs(e["t"] - q["t"]) >= sep for q in out): out.append(e)
        self.EV = sorted(out, key=lambda e: e["t"])

    def transicion(self, f0, n, a, b, fn): self.TR.append((f0, n, a, b, fn))

    # ------------------------------------------------------------ subtítulos
    def frases(self, l):
        """Cada ítem: "a | *b" (frase blanca y clave), * con clic, ~ sin clic, {palabra} verde, [palabras] = no se escriben
        (ya están en un gráfico). También (texto, {"base":, "base_clave":, "hasta":, "claro": True}) para moverla, acortarla o reforzar la sombra sobre una imagen clara."""
        pal = self.v.pal; cur = 0; bl = []
        for it in l:
            s, op = it if isinstance(it, tuple) else (it, {})
            if s.startswith("["):
                ws = s.strip("[]").split()
                for w in ws: assert norm(w) == norm(pal[cur]["w"]), (w, pal[cur]["w"]); cur += 1
                bl.append((pal[cur - len(ws)]["s"], pal[cur - 1]["e"], None, None, op)); continue
            blanco, clave = [q.strip() for q in s.split("|")] if "|" in s else ((None, s) if s[0] in "*~" else (s, None)); b = []
            for tok in (blanco or "").split():
                v = tok.startswith("{"); txt = tok.strip("{}"); w = pal[cur]; assert norm(txt) == norm(w["w"]), (txt, w["w"], cur); cur += 1; b.append((txt, w["s"], v))
            k = None
            if clave:
                txt = clave[1:]; ws = []
                for tok in txt.split(): w = pal[cur]; assert norm(tok) == norm(w["w"]), (tok, w["w"], cur); cur += 1; ws.append(w)
                k = (txt, ws[0]["s"], ws[-1]["e"], clave[0] == "*")
            bl.append(((b[0][1] if b else k[1]) - 1 / FPS, k[2] if k else pal[cur - 1]["e"], b, k, op))
        assert cur == len(pal), (cur, len(pal), pal[cur]["w"] if cur < len(pal) else None)
        cortes = sorted({next((q[0] + q[1] // 3 for q in self.TR if q[0] < tm.f0 < q[0] + q[1]), tm.f0) / FPS for tm in self.T[1:]})      # la frase no pasa a la toma siguiente
        for i, (ini, fin, b, k, op) in enumerate(bl):
            if b is None: continue
            sig = bl[i + 1][0] if i + 1 < len(bl) else self.v.dur; t1 = op.get("hasta") or (min(sig, fin + 0.55) if i + 1 < len(bl) else self.v.dur); base = op.get("base", D.Y_LINEA)
            if not op.get("hasta"): t1 = next((c for c in cortes if fin - 0.10 <= c < t1), t1)
            if b:
                an = self.SUB.linea(ini, t1, b, base, op.get("claro", False))
                if an > 960: print("¡frase ancha!", [p for p, _, _ in b], round(an))
            if k: self.SUB.clave(k[1] - 1 / FPS, t1, k[0], base=op.get("base_clave", (base + D.Y_CLAVE - D.Y_LINEA) if b else base + D.Y_CLAVE_SOLA - D.Y_LINEA), clic=k[3], sola=not b, claro=op.get("claro", False))
        self.EV += [dict(t=t, tipo=tp) for t, tp in self.SUB.eventos]

    # ------------------------------------------------------------ composición
    def toma_de(self, f): return next((j for j, tm in enumerate(self.T) if tm.f0 <= f < tm.f1), len(self.T) - 1)

    def vista(self, j, t): tm = self.T[j]; return C.ventana(*tm.cam(t)), tm.giro(t), tm.reloj(t)

    def _persona(self, clip):
        if clip not in self._per:
            import amy_persona as P
            if self._red is None: self._red = P.Red(self.modelo, 1)
            f = f"{self.fondos}/{clip}"; self._per[clip] = P.Persona(self._red, f if os.path.exists(f + ".png") else None)
        return self._per[clip]

    def _cuadro(self, j, f, suelto):
        tm = self.T[j]
        if not suelto: return tm.cuadro(f)
        q = C.Toma(tm.src, f, f + 1, tm.reloj, tm.cam, tm.nombre, tm.fps_dec, (0, 0), tm.ob, tm.lut); q.pre = tm.pre; q.fase = tm.fase; self._incluir(q, tm.clip); r = q.cuadro(f); q.cerrar(); return r

    def componer(self, f, suelto=False, graficos=True):
        t = f / FPS; tr = next((q for q in self.TR if q[0] <= f < q[0] + q[1]), None); j = self.toma_de(f)
        if tr: a, _, _ = self._cuadro(tr[2], f, suelto); b, _, _ = self._cuadro(tr[3], f, suelto); img = tr[4](a, b, (f - tr[0] + 0.5) / tr[1]); v = self.vista(j, t)[0]
        else: img, v, _ = self._cuadro(j, f, suelto); img = self._limpiar(img, self.T[j].clip, v, self.T[j].giro(t))
        if not graficos: return img, j
        img = np.ascontiguousarray(img).copy(); act = sorted([g for g in self.G if g["t0"] - 0.02 <= t and f < fr(g["t1"])], key=lambda g: g["z"]); m = None
        if any(g["atras"] for g in act):
            assert not (tr and j in self.MATE), ("algo va detrás de ella en plena transición", round(t, 2)); m = self._mate(j, f, t, v, self.T[j].giro(t), img) if j in self.MATE else self._persona(self.T[j].clip)(img, v, self.T[j].giro(t))
        x = X(); x.img, x.f, x.t, x.j, x.v, x.g, x.m, x.R = img, f, t, j, v, self.T[j].giro(t), m, self; x.limpio = img
        for g in act: self._graf(x, g, t)
        self.SUB.dibujar(img, t); return img, j

    def _graf(self, x, g, t):
        fn = g["fn"]
        if g["ctx"]: fn(x, t); return
        if g["par"] > 0:
            tm = self.T[x.j]; vr = C.ventana(*tm.cam(min(max(g["ref"], tm.f0 / FPS), (tm.f1 - 1) / FPS))); q = g["par"]; fn0 = fn
            def fn(c, ti):
                v = C.ventana(*tm.cam(ti)); S = vr[2] / v[2]; k = W / v[2]; Tx, Ty = (vr[0] - v[0]) * k, (vr[1] - v[1]) * k; c.save(); c.translate(Tx * q, Ty * q); c.scale(1 + (S - 1) * q, 1 + (S - 1) * q); fn0(c, ti); c.restore()
        if any(a <= t <= b for a, b in g["mov"]): E.capa_movida(x.img, fn, t, x.m if g["atras"] else None, g["nm"], 0.6)
        else:
            with E.Capa(x.img, x.m if g["atras"] else None) as c: fn(c, t)

    # ------------------------------------------------------------ control
    def cara_salida(self, j, t, broll=False):
        """Caja de la cara en la salida, o None. broll = también en los clips suyos (self.broll = Caras(ruta), hecho con medir/caras.py)."""
        v, g, ts = self.vista(j, t); c = self.caras.caja(self.T[j].clip, ts); c = self.broll.caja(self.T[j].clip, ts) if c is None and broll and self.broll else c
        if c is None: return None
        p = [C.a_salida(q, v, g) for q in ((c[0], c[1]), (c[2], c[1]), (c[0], c[3]), (c[2], c[3]))]; return min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)

    def control(self, libre=(), a=0, b=None):
        """Cara contra subtítulos y gráficos, cara cortada por el borde y gráficos fuera de la zona segura (cada 2 cuadros). libre = [(t0, t1)] sin revisar."""
        malos = []
        for f in range(a, min(b or self.NF, self.NF), 2):
            t = f / FPS; j = self.toma_de(f); cj = self.cara_salida(j, t)
            if cj is None or any(a <= t <= b for a, b in libre): continue
            if cj[1] < -20 or cj[0] < -20 or cj[2] > W + 20: malos.append((round(t, 2), "cara cortada por el borde", [round(q) for q in cj]))
            for (a, b, c, d) in self.SUB.caja(t):
                if cj[3] > b and cj[1] < d and cj[2] > a and cj[0] < c: malos.append((round(t, 2), "subtítulo", [round(q) for q in cj])); break
            for g in self.G:
                if g["ctx"] or not g["t0"] + 0.12 <= t < g["t1"] - 0.15: continue
                im = np.zeros((H, W, 3), np.uint8); x = X(); x.img, x.j, x.m, x.t = im, j, None, t; s = g["mov"]; g["mov"] = []; self._graf(x, g, t); g["mov"] = s; o = im.max(2) > 90
                x0, y0, x1, y1 = [int(np.clip(q, 0, l)) for q, l in zip(cj, (W, H, W, H))]
                if not g["atras"] and x1 > x0 and y1 > y0 and o[y0:y1, x0:x1].mean() > 0.02: malos.append((round(t, 2), "gráfico en la cara", [round(q) for q in cj], round(float(o[y0:y1, x0:x1].mean()), 2)))
                if o[:170].mean() > 0.002 or o[1610:].mean() > 0.002 or o[:, :24].mean() > 0.002 or o[:, -24:].mean() > 0.002: malos.append((round(t, 2), "gráfico fuera de zona segura", round(g["t0"], 2)))
        return malos

    def choque_cuerpo(self, red, a=0, b=None, paso=3, margen=5, libre=()):
        """Gráficos encima de Amy: resta el cuadro con y sin gráficos y lo cruza con la máscara de persona (sin subtítulos ni tarjeta
        Seguir). Devuelve [(t, puntos tapados, caja)]. En los videos sin recortes tiene que dar vacío, salvo lo que se apoya a propósito."""
        out = []; g0, s0 = self.G, self.SUB; self.SUB = type("Nada", (), {"dibujar": lambda *_: None})(); g1 = [g for g in self.G if g["t0"] < self.v.dur and not g.get("tarjeta") and not g["atras"] and g["z"] < 90]
        for f in range(a, min(b or self.NF, self.NF), paso):
            t = f / FPS
            if any(p <= t <= q for p, q in libre) or not any(g["t0"] - 0.02 <= t and f < fr(g["t1"]) for g in g1): continue
            lim_, j = self.componer(f, True, False); x = X(); im = np.ascontiguousarray(lim_).copy(); x.img, x.f, x.t, x.j, x.v, x.g, x.m, x.R, x.limpio = im, f, t, j, self.vista(j, t)[0], self.T[j].giro(t), None, self, im
            for g in sorted([g for g in g1 if g["t0"] - 0.02 <= t and f < fr(g["t1"])], key=lambda g: g["z"]): self._graf(x, g, t)
            d = np.abs(im.astype(np.int16) - lim_).max(2) > 46; m = cv2.resize(red(lim_), (W, H), interpolation=cv2.INTER_CUBIC) > 0.55; m = cv2.dilate(m.astype(np.uint8), np.ones((2 * margen + 1, 2 * margen + 1), np.uint8)) > 0; h = d & m; n = int(h.sum())
            if n > 250: ys, xs = np.nonzero(h); out.append((round(t, 2), self.T[j].nombre, n, [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]))
        self.G, self.SUB = g0, s0; return out

    def variedad(self, salto=0.12):
        """Por toma: el rato más largo en que el tamaño de plano no cambia al menos `salto`. Más de 5 s seguidos se siente quieto."""
        for j, tm in enumerate(self.T):
            z = [self.vista(j, f / FPS)[0][2] for f in range(tm.f0, tm.f1, 3)]; i = 0; largo = (0, 0, 0)
            for k in range(1, len(z) + 1):
                if k == len(z) or max(z[i:k + 1]) / min(z[i:k + 1]) > 1 + salto: largo = max(largo, (3 * (k - 1 - i) / FPS, (tm.f0 + 3 * i) / FPS, (tm.f0 + 3 * (k - 1)) / FPS)); i = k
            yield tm.nombre, round(tm.f0 / FPS, 1), round(tm.f1 / FPS, 1), round(largo[0], 1), (round(largo[1], 1), round(largo[2], 1))

    def hoja(self, ts, salida, cols=8, alto=480, guias=True, suelto=True):
        an = alto * 9 // 16; ims = []
        for t in ts:
            f = min(max(fr(t), 0), self.NF - 1); img, j = self.componer(f, suelto)
            if guias:
                cj = self.cara_salida(j, f / FPS)
                if cj: cv2.rectangle(img, (int(cj[0]), int(cj[1])), (int(cj[2]), int(cj[3])), (0, 0, 255), 2)
                cv2.putText(img, "%.2f %s" % (f / FPS, self.T[j].nombre), (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.7, (0, 0, 255), 4)
            ims.append(cv2.resize(img, (an, alto), interpolation=cv2.INTER_AREA))
        while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(salida, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])

    # ------------------------------------------------------------ salida
    def tramo(self, a, b, salida, crf=14, preset="medium", escala=1):
        ow, oh = W // escala, H // escala
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{ow}x{oh}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-threads", "2",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", salida], stdin=subprocess.PIPE)
        for tm in self.T:
            if tm.f0 < a < tm.f1: tm.rango = (a, tm.rango[1])
        for f in range(a, b):
            img, _ = self.componer(f); enc.stdin.write((img if escala == 1 else cv2.resize(img, (ow, oh), interpolation=cv2.INTER_AREA)).tobytes())
            for tm in self.T:
                if tm.lector and f >= tm.rango[1] - 1: tm.cerrar()
            if f % 60 == 0: print(f"{f - a}/{b - a}", flush=True)
        enc.stdin.close(); enc.wait(); [tm.cerrar() for tm in self.T]

    def tramos(self, largo=420):
        """Tramos para renderizar en paralelo: cortan en los cambios de toma (nunca dentro de una transición) y los largos se
        parten en pedazos parejos. Cada cuadro se calcula solo, así que el resultado no depende de dónde se corte."""
        en_tr = lambda f: any(q[0] < f < q[0] + q[1] for q in self.TR); lim = [tm.f0 for tm in self.T if not en_tr(tm.f0)] + [self.NF]; out = []
        for a, b in zip(lim, lim[1:]):
            n = max(1, round((b - a) / largo)); c = [round(a + (b - a) * i / n) for i in range(n + 1)]; c = [q if not en_tr(q) else next(x for x in range(q, b) if not en_tr(x)) for q in c]; out += list(zip(c, c[1:]))
        return out

    def mezclar(self, base, voz, sfx, kit, salida, trabajo, niveles):
        """Voz (compresión suave, -14 LUFS) + efectos sobre el video base."""
        vc = A.leer(voz, af=GRAVES + ",acompressor=threshold=-24dB:ratio=2:attack=15:release=180:makeup=2"); n = int(self.NF / FPS * A.SR); mez = np.zeros(n, np.float32); mez[:min(n, len(vc))] = vc[:n]
        A.guardar(f"{trabajo}/mezcla.wav", mez); A.loudnorm(f"{trabajo}/mezcla.wav", f"{trabajo}/mezcla_norm.wav", I=-14, TP=-1.5)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{trabajo}/mezcla_norm.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-ac", "2", "-c:a", "pcm_s16le", "-shortest", f"{trabajo}/basea.mov"], check=True)
        ev = sorted([dict({k: v for k, v in e.items() if k != "t"}, f=fr(e["t"])) for e in self.EV], key=lambda e: e["f"]); json.dump({"fps": FPS, "eventos": ev, "niveles": niveles}, open(f"{trabajo}/eventos.json", "w"))
        subprocess.run([sys.executable, "-I", f"{kit}/amy_sonidos.py", f"{trabajo}/basea.mov", f"{trabajo}/eventos.json", sfx, salida], check=True)

    # ------------------------------------------------------------ línea de comandos
    def main(self, arg, script, base_args, salida, trabajo, voz, sfx, kit, niveles, libre=()):
        """--hoja a,b,paso | --t a,b,c  (hoja de contacto a --salida x.jpg [--cols n] [--alto n] [--limpia])
           con --previa <rvm.onnx> las tomas que todavía no tienen su recorte usan uno rápido, solo para mirar
           --cuadro t (1080x1920 a --salida x.png) · --tramo f0 f1 x.mp4 [--rapido] · --control · --par n (todo, en n procesos)
           --solo 12-15,80-84 (rehace solo los tramos que tocan esos segundos) · --mezcla (solo vuelve a mezclar el sonido)"""
        op = lambda k, n=1: arg[arg.index(k) + 1:arg.index(k) + 1 + n] if k in arg else None; self.previa = (op("--previa") or [None])[0]
        sal_ = (op("--salida") or [f"{trabajo}/hoja.jpg"])[0]; rap = "--rapido" in arg
        if "--hoja" in arg or "--t" in arg:
            if "--hoja" in arg: a, b, p = map(float, op("--hoja")[0].split(",")); ts = np.arange(a, b, p)
            else: ts = [float(q) for q in op("--t")[0].split(",")]
            self.hoja(ts, sal_, int((op("--cols") or [8])[0]), int((op("--alto") or [480])[0]), "--limpia" not in arg, "--seguido" not in arg); return
        if "--mate" in arg: self.hacer_mate(int(op("--mate")[0]), op("--rvm")[0], int((op("--hilos") or [2])[0])); return
        if "--mates" in arg:                                       # recortes de cine que faltan (o todos con --rehacer), de a dos
            os.makedirs(self.dir_mate, exist_ok=True); cola = [j for j in self.MATE if "--rehacer" in arg or not os.path.exists(self._npz(j))]; act = {}; print("recortes por hacer:", [self.T[j].nombre for j in cola], flush=True)
            while cola or act:
                en = {self.T[j].clip for j in act}; sig = next((j for j in cola if self.T[j].clip not in en), None)      # dos del mismo clip no van a la vez: comparten el fondo
                if len(act) < 2 and sig is not None: cola.remove(sig); act[sig] = subprocess.Popen([sys.executable, "-I", script, *base_args, "--mate", str(sig), "--rvm", op("--rvm")[0], "--hilos", "2"]); continue
                for j, p in list(act.items()):
                    if p.poll() is not None: del act[j]; print("hecho" if p.returncode == 0 else "FALLÓ", self.T[j].nombre, flush=True)
                time.sleep(0.4)
            return
        if "--cuadro" in arg: cv2.imwrite(sal_, self.componer(fr(float(op("--cuadro")[0])), True)[0]); return
        if "--eventos" in arg:
            cl = [e["t"] for e in self.EV if e["tipo"] == "clave"]; [print("%6.2f %s" % (e["t"], e["tipo"])) for e in self.EV]; print(len(self.EV), "sonidos,", len(cl), "clics de clave; el par más junto:", round(min(np.diff(cl)), 2) if len(cl) > 1 else None); return
        if "--variedad" in arg:
            for q in self.variedad(): print("%-10s %6.1f-%6.1f s · más quieto %4.1f s, entre %s" % q, "  <-- revisar" if q[3] > 5 else "")
            return
        if "--control" in arg:
            r = op("--control"); r = [fr(float(q)) for q in r[0].split(",")] if r and "," in r[0] else (0, None); m = self.control(libre, *r); print("CONTROL:", len(m), "avisos"); tipo = lambda q: q[1] if "zona segura" not in q[1] else f"{q[1]}: el que entra a los {q[2]} s"
            for k in sorted({tipo(q) for q in m}): L = [q for q in m if tipo(q) == k]; print(f"  {len(L):4d} · {k} · entre {L[0][0]} y {L[-1][0]} s", "" if "zona segura" in k else L[:12])
            return
        if "--cuerpo" in arg:                                      # --cuerpo a,b (segundos) --red selfie_segmentation.tflite
            import amy_persona as P
            a, b = map(float, op("--cuerpo")[0].split(",")); m = self.choque_cuerpo(P.Red(op("--red")[0], 1), fr(a), fr(b), int((op("--paso") or [3])[0]), libre=libre); print("CUERPO %.0f-%.0f s: %d cuadros con gráficos sobre ella" % (a, b, len(m))); [print("  ", *q) for q in m[:80]]; return
        if "--tramo" in arg: a, b, o = op("--tramo", 3); self.tramo(int(a), int(b), o, 24 if rap else 14, "veryfast" if rap else "medium", 2 if rap else 1); return
        n = int((op("--par") or [4])[0]); tr = self.tramos(); arch = lambda q: f"{trabajo}/seg_{q[0]:05d}_{q[1]:05d}.mp4"
        if "--mezcla" not in arg:
            solo = [tuple(map(float, q.split("-"))) for q in op("--solo")[0].split(",")] if "--solo" in arg else None      # en segundos: rehace solo los tramos que tocan esos momentos
            cola = [q for q in tr if solo is None or not os.path.exists(arch(q)) or any(a * FPS < q[1] and b * FPS >= q[0] for a, b in solo)]; cola.sort(key=lambda q: q[0] - q[1]); act, mal = {}, []; print(len(cola), "de", len(tr), "tramos", flush=True)
            while cola or act:
                while cola and len(act) < n:
                    q = cola.pop(0); act[q] = subprocess.Popen([sys.executable, "-I", script, *base_args, "--tramo", str(q[0]), str(q[1]), arch(q) + ".tmp.mp4"] + [z for z in arg if z in ("--prox", "--rapido")], stdout=open(arch(q) + ".log", "w"), stderr=subprocess.STDOUT)
                for q, p in list(act.items()):
                    if p.poll() is None: continue
                    del act[q]
                    if p.returncode: mal.append(q)
                    else: os.replace(arch(q) + ".tmp.mp4", arch(q)); print("hecho", q, "quedan", len(cola) + len(act), flush=True)
                time.sleep(0.4)
            if mal: print("fallaron los tramos", mal); sys.exit(1)
        open(f"{trabajo}/partes.txt", "w").write("".join(f"file '{arch(q)}'\n" for q in tr)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{trabajo}/partes.txt", "-c", "copy", f"{trabajo}/base.mp4"], check=True)
        self.mezclar(f"{trabajo}/base.mp4", voz, sfx, kit, salida, trabajo, niveles); print("listo", salida)
