"""Video 66 · gráficos propios y fuentes para pantalla dividida con crudo de pantalla verde (CRUDO_VERDE).
Base copiada de 65/graficos65.py (ClipPanel, ClipZ, GP, GC, sombra_texto, _hoja_cal, _tachar, bombillo) + los gráficos del 66
al final: una sola condición, todos dicen "no", ningún niño (X), azúcar tachado, socios, calendario sin años, ventas
+US$100 millones (Fuente: Entrepreneur), frasco gris, cita de Entrepreneur, 2 personas, el que paga, 1.ª compra, meses."""
import os, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from verde_ayudas import *
from render_verde import _perimetro

PY0, PH = 480, 960                      # filas del cuadro donde se arma la mitad (DIV_ANCLA = 0.5)
CREMA = (250, 249, 245)
NOCHE = (16, 20, 34)
GRIS_C = (214, 214, 210)
_A = {'A': '.'}


def set_assets(a): _A['A'] = a


def p(carpeta, i): return f"{_A['A']}/{carpeta}/{i}.mp4"


def _desenfocar(fr, zonas, borde=44):
    """v02: cada rectangulo queda desenfocado ENTERO y el fundido suave queda AFUERA (en la v01 el borde suave entraba
    ~50 px en el rectangulo y dejaba leer un fantasma de lo que se queria tapar: "@rancho.brands", "this one chewable can",
    "Birthday list", "OUTGROWING THEIR"...)."""
    if not zonas: return fr
    fr = np.ascontiguousarray(fr)
    m = np.zeros(fr.shape[:2], np.float32)
    for z in zonas:                      # (x, y, w, h) o (x, y, w, h, borde): borde chico al lado de una cara
        x, y, w, h = z[:4]; b = z[4] if len(z) > 4 else borde
        m[max(0, y - b):max(0, y + h + b), max(0, x - b):max(0, x + w + b)] = 1
    m = cv2.GaussianBlur(m, (0, 0), 16)
    for z in zonas:
        x, y, w, h = z[:4]
        m[max(0, y):max(0, y + h), max(0, x):max(0, x + w)] = 1
    m = m[..., None]
    return (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 30) * m).astype(np.uint8)


class ClipPanel(Clip):
    """Video para una mitad: 'cover' a 1080x960 (av = qué franja vertical del video, 0 arriba .. 1 abajo), puesto en las
    filas 480-1440 del cuadro (las que toma dividida() con DIV_ANCLA 0.5). zonas = rectángulos a desenfocar EN LA MITAD."""
    def __init__(self, path, ss=0.0, av=0.5, zonas=(), vel=1.0, recorte=None, ax=0.5):
        super().__init__(path, ss, vel=vel, recorte=recorte); self.av, self.zonas, self.ax = av, zonas, ax

    def _cmd(self, ss, n=None):
        pre = "crop=%d:%d:%d:%d," % tuple(self.recorte) if self.recorte else ""
        vf = (f"{pre}setpts=PTS/{self.vel},fps={FPS},scale={W}:{PH}:force_original_aspect_ratio=increase,"
              f"crop={W}:{PH}:(iw-{W})*{self.ax}:(ih-{PH})*{self.av},pad={W}:{H}:0:{PY0}")
        c = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', self.path, '-vf', vf, '-an']
        if n: c += ['-frames:v', str(n)]
        return c + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        return _desenfocar(fr, [(z[0], z[1] + PY0) + tuple(z[2:]) for z in self.zonas]), tr


class ClipZ(Clip):
    """Video a pantalla completa con zonas desenfocadas (px de pantalla)."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        return _desenfocar(fr, self.zonas), tr


def vp(carpeta, i, ss, nombre, av=0.5, zonas=(), **k):
    usar(nombre); return ClipPanel(p(carpeta, i), ss, av=av, zonas=zonas, **k)


def vc(carpeta, i, ss, nombre, zonas=(), **k):
    usar(nombre); return ClipZ(p(carpeta, i), ss, zonas=zonas, **k)


def _en_panel(pan):
    im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(pan, (0, PY0)); return im


def GP(fn):
    """Gráfico propio dibujado en una mitad (1080x960)."""
    usar('grafico:' + fn.__name__)
    return Grafico(lambda tl, T: _en_panel(fn(tl, T)))


def GC(fn):
    """Gráfico propio a pantalla completa."""
    usar('grafico:' + fn.__name__)
    return Grafico(fn)


def cuadro_de(path, t):
    c = cv2.VideoCapture(path); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def sombra_texto(im, xy, s, f, color=(255, 255, 255), ancla='mm', r=10, a=0.75):
    """Texto sin caja con sombra suave (regla: nada de cajas negras de texto)."""
    capa = Image.new('L', im.size, 0); ImageDraw.Draw(capa).text(xy, s, font=f, fill=255, anchor=ancla)
    sh = capa.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a))
    im.paste((0, 0, 0), (0, 0), sh); ImageDraw.Draw(im).text(xy, s, font=f, fill=color, anchor=ancla)


def fuente_txt(im, s, xy, tam=34, color=(235, 235, 235), ancla='mm'):
    sombra_texto(im, xy, s, font(tam, 'SemiBold'), color=color, ancla=ancla, r=6, a=0.8)


# ------------------------------------------------------------ contadores y cifras
def _num(v):
    return f"{int(round(v)):,}".replace(',', '.')


def fondo_oscuro(img, w=W, h=H, osc=0.5, ancla=(0.5, 0.5)):
    """Foto real NÍTIDA oscurecida (las tarjetas y cifras van sobre fondo real, no desenfocado)."""
    c = Image.fromarray(cubrir(img, w, h, ancla=ancla))
    return Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)


def g_millones_panel(bodega, t_num=0.0, dur=0.9):
    """Mitad de abajo (vista 'ARR'): la bodega real oscurecida y el contador US$14 millones (Fuente: Modern Retail)."""
    base = fondo_oscuro(bodega, W, PH, osc=0.55, ancla=(0.5, 0.75))
    c = contador(14, t_num, dur=dur, prefijo='US$', sufijo=' millones', tam=118, color=VERDE)
    def f(tl, T):
        im = base.copy()
        c(im, tl, 540, 470)
        if tl >= t_num + dur * 0.6: fuente_txt(im, 'Fuente: Modern Retail', (540, 600), 36)
        return im
    f.__name__ = 'g_millones_panel'
    return f


def g_en_un_anio(bodega):
    """Pantalla completa: la bodega real oscurecida, US$14 millones fijo arriba y "en 1 año" que entra."""
    base = fondo_oscuro(bodega, osc=0.58, ancla=(0.5, 0.8))
    def f(tl, T):
        im = base.copy(); d = ImageDraw.Draw(im)
        texto_con_brillo(im, (540, 430), 'US$14 millones', font(124), color=VERDE, fuerza=0.6)
        k = pop(tl, 0.05, 0.16)
        if k > 0:
            fz = font(int(150 * (0.85 + 0.15 * k)))
            sombra_texto(im, (540, 640), 'en 1 año', fz)
        fuente_txt(im, 'Fuente: Modern Retail', (540, 1760), 34)
        return im
    f.__name__ = 'g_en_un_anio'
    return f


MESES = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC']


def _hoja_cal(d, cx, cy, w, h, mes, anio, rojo=ROJO):
    d.rounded_rectangle([cx - w // 2 + 10, cy - h // 2 + 14, cx + w // 2 + 10, cy + h // 2 + 14], 34, fill=(205, 205, 200))
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], 34, fill=(255, 255, 255), outline=(225, 225, 220), width=4)
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + int(h * 0.30)], 34, fill=rojo)
    d.rectangle([cx - w // 2, cy - h // 2 + int(h * 0.20), cx + w // 2, cy - h // 2 + int(h * 0.30)], fill=rojo)
    for k in (-1, 1):
        x = cx + k * w // 4; d.rounded_rectangle([x - 14, cy - h // 2 - 40, x + 14, cy - h // 2 + 30], 12, fill=(60, 60, 66))
    d.text((cx, cy - h // 2 + int(h * 0.15)), mes, font=font(int(h * 0.17)), fill=(255, 255, 255), anchor='mm')
    d.text((cx, cy + int(h * 0.17)), str(anio), font=font(int(h * 0.30)), fill=TINTA, anchor='mm')


def g_calendario(tl, T):
    """"y con los años": el calendario pasa años rápido (pantalla completa, fondo claro)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    p0 = min(1.0, max(0.0, tl / max(T * 0.9, 0.1)))
    n = int(p0 * 40)                                  # 40 hojas en la toma: los meses vuelan y el año sube
    anio = 2014 + n // 12 * 1 + (1 if n % 12 > 6 else 0)
    anio = 2014 + int(p0 * 5.99)
    _hoja_cal(d, 540, 470, 560, 560, MESES[n % 12], anio)
    return im


def g_dos_anios(tl, T):
    """"y en menos de dos años": contador de 0 a 2 años arriba y la barra del tiempo abajo (el subtitulo va en el medio)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    p0 = ease(min(1.0, tl / max(T * 0.85, 0.1)))
    v = 2 * p0
    s = ('%.1f' % v).replace('.', ',') if v < 1.95 else '2'
    d.text((540, 430), s, font=font(330), fill=TINTA, anchor='mm')
    d.text((540, 690), 'años', font=font(96), fill=TINTA, anchor='mm')
    y = 1330
    d.rounded_rectangle([140, y, 940, y + 70], 35, fill=(228, 228, 224))
    d.rounded_rectangle([140, y, 140 + max(70, int(800 * p0)), y + 70], 35, fill=ROJO)
    d.text((150, y + 130), '0', font=font(64), fill=GRIS, anchor='mm')
    d.text((930, y + 130), '2', font=font(64), fill=TINTA, anchor='mm')
    return im


T_VENTAS = [1.1]


def g_ventas(tl, T):
    """"en un solo año logró multiplicar sus ventas": arriba las cifras (2022 US$900.000 -> 2023 contador a US$14 M) y abajo
    las barras (el subtitulo queda en el medio). Cifras de Modern Retail (bloqueado): van con la fuente."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    t2 = T_VENTAS[0]
    a1 = ease(min(1, tl / 0.35))
    d.text((270, 300), '2022', font=font(70), fill=GRIS, anchor='mm')
    if tl > 0.1: d.text((270, 440), 'US$900.000', font=font(64), fill=TINTA, anchor='mm')
    d.text((790, 300), '2023', font=font(70), fill=VERDE_OSC, anchor='mm')
    c = contador(14, 0, dur=0.8, prefijo='US$', sufijo=' M', tam=100, color=VERDE)
    if tl > t2: c(im, tl - t2, 790, 440)
    d = ImageDraw.Draw(im)
    fuente_txt(im, 'Fuente: Modern Retail', (540, 640), 38, color=(110, 112, 118))
    d = ImageDraw.Draw(im)
    base_y = 1760
    h1 = int(44 * a1)
    d.rounded_rectangle([180, base_y - h1, 400, base_y], 16, fill=(150, 154, 162))
    if tl > t2:
        a2 = ease(min(1, (tl - t2) / 0.8)); h2 = int(600 * a2)
        d.rounded_rectangle([680, base_y - h2, 900, base_y], 16, fill=VERDE)
    d.line([(120, base_y), (960, base_y)], fill=(170, 170, 166), width=6)
    return im


def g_x15(tl, T):
    """"más de 15 veces": x15 enorme que entra con golpe (mitad de arriba, vista 'DIV')."""
    im = Image.new('RGB', (W, PH), CREMA); d = ImageDraw.Draw(im)
    for yy in range(22, PH, 44):
        for xx in range(30, W, 44): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(214, 214, 210))
    k = pop(tl, 0.0, 0.16)
    s = 1.25 - 0.25 * k
    f = font(int(330 * s)); texto_con_brillo(im, (540, 430), 'x15', f, color=VERDE, fuerza=0.5)
    return im


T_LUZ = [0.8]


def g_bombillo(tl, T):
    """"necesitas una idea brillante": un bombillo que se prende (mitad de abajo, vista 'ARR'), sin texto."""
    im = Image.new('RGB', (W, PH), NOCHE); d = ImageDraw.Draw(im)
    on = tl > T_LUZ[0]
    cx, cy, r = 540, 470, 210
    if on:
        a = min(1.0, (tl - T_LUZ[0]) / 0.15)
        glow = Image.new('L', (W, PH), 0); ImageDraw.Draw(glow).ellipse([cx - r - 170, cy - r - 170, cx + r + 170, cy + r + 170], fill=int(200 * a))
        glow = glow.filter(ImageFilter.GaussianBlur(90))
        im.paste((255, 214, 90), (0, 0), glow); d = ImageDraw.Draw(im)
        for k in range(10):
            ang = -math.pi / 2 + (k - 4.5) * 0.36
            x0, y0 = cx + math.cos(ang) * (r + 50), cy + math.sin(ang) * (r + 50)
            x1, y1 = cx + math.cos(ang) * (r + 50 + 70 * a), cy + math.sin(ang) * (r + 50 + 70 * a)
            if y1 < cy + 40: d.line([(x0, y0), (x1, y1)], fill=(255, 226, 120), width=14)
    vidrio = (255, 232, 140) if on else (70, 74, 88)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=vidrio)
    d.polygon([(cx - 120, cy + r - 60), (cx + 120, cy + r - 60), (cx + 92, cy + r + 70), (cx - 92, cy + r + 70)], fill=vidrio)
    for k in range(4):
        y = cy + r + 70 + k * 34; d.rounded_rectangle([cx - 100, y, cx + 100, y + 28], 12, fill=(150, 154, 162) if k % 2 == 0 else (120, 124, 132))
    d.rounded_rectangle([cx - 60, cy + r + 206, cx + 60, cy + r + 236], 14, fill=(90, 92, 100))
    fil = (255, 150, 40) if on else (130, 134, 146)
    d.line([(cx - 60, cy + 40), (cx - 30, cy - 40), (cx, cy + 40), (cx + 30, cy - 40), (cx + 60, cy + 40)], fill=fil, width=12)
    return im


def g_busqueda(tl, T):
    """"Él en específico no buscó una idea de negocio": un buscador donde se escribe "ideas de negocio" y queda tachado
    en rojo cuando dice "no buscó" (pantalla completa, fondo claro, sin logos de buscadores)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 90, 520, 990, 680
    d.rounded_rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], 80, fill=(214, 214, 210))
    d.rounded_rectangle([x0, y0, x1, y1], 80, fill=(255, 255, 255), outline=(200, 200, 196), width=5)
    # lupa
    cx, cy = x0 + 95, (y0 + y1) // 2
    d.ellipse([cx - 34, cy - 40, cx + 30, cy + 24], outline=(120, 124, 132), width=10)
    d.line([(cx + 22, cy + 16), (cx + 50, cy + 46)], fill=(120, 124, 132), width=12)
    frase = 'ideas de negocio'
    n = int(len(frase) * min(1.0, max(0.0, (tl - 0.1) / 0.8)))
    f = font(70, 'SemiBold')
    d.text((x0 + 170, cy), frase[:n], font=f, fill=TINTA, anchor='lm')
    if n < len(frase) and int(tl * 3) % 2 == 0:
        xw = x0 + 170 + f.getlength(frase[:n]) + 6; d.line([(xw, cy - 40), (xw, cy + 40)], fill=TINTA, width=5)
    t_x = T_TACHA[0]
    if tl > t_x:
        k = min(1.0, (tl - t_x) / 0.18)
        xa, xb = x0 + 160, x0 + 170 + f.getlength(frase) + 14
        d.line([(xa, cy), (xa + (xb - xa) * k, cy)], fill=ROJO, width=14)
        if k >= 1.0:
            kk = pop(tl, t_x + 0.18, 0.16); r = int(150 * (0.8 + 0.2 * kk))
            ccx, ccy = 540, 1400
            d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=ROJO)
            w = int(r * 0.45)
            d.line([(ccx - w, ccy - w), (ccx + w, ccy + w)], fill=(255, 255, 255), width=34)
            d.line([(ccx - w, ccy + w), (ccx + w, ccy - w)], fill=(255, 255, 255), width=34)
    return im


T_TACHA = [1.0]


# ------------------------------------------------------------ v01b (pedido del coordinador): reemplazos sin repetir
def _tachar(d, f, txt, cx, cy, tl, t0, dur=0.14, ancho=12):
    """Texto centrado que se tacha en rojo de izquierda a derecha desde t0; tachado queda gris."""
    k = 0.0 if tl < t0 else min(1.0, (tl - t0) / dur)
    d.text((cx, cy), txt, font=f, fill=GRIS if k >= 1.0 else TINTA, anchor='mm')
    if k > 0:
        w = f.getlength(txt); xa = cx - w / 2 - 18; xb = cx + w / 2 + 18
        d.line([(xa, cy + 4), (xa + (xb - xa) * k, cy + 4)], fill=ROJO, width=ancho)


def g_nada(tl, T):
    """"pero nada funcionó": lo que probó (almohadas, sprays, aparatos, protector bucal), tachado uno tras otro.
    Dos arriba y dos abajo: el subtítulo queda en el medio."""
    im = fondo_grafico(); d = ImageDraw.Draw(im); f = font(96)
    for n, (txt, y) in enumerate((('Almohadas', 300), ('Sprays', 540), ('Aparatos', 1380), ('Protector bucal', 1620))):
        _tachar(d, f, txt, 540, y, tl, 0.06 + 0.16 * n)
    return im


T_NINGUNA = [0.84]          # "ninguna" entra con "no existía" (57,42); "Para barba:" con "que" (57,18)


def _tira(im, cx, cy, w=230, h=104, ang=0.0, a=1.0):
    """Una tira de cinta genérica (sin marca): píldora clara con borde suave."""
    capa = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    dc.rounded_rectangle([20, 20, 20 + w, 20 + h], h // 2, fill=(236, 222, 200, int(255 * a)), outline=(196, 180, 156, int(255 * a)), width=5)
    dc.rounded_rectangle([20 + w * 0.18, 20 + h * 0.34, 20 + w * 0.82, 20 + h * 0.66], h // 6, fill=(222, 206, 182, int(255 * a)))
    capa = capa.rotate(ang, resample=Image.BICUBIC, expand=True)
    im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa)


def g_mercado(tl, T):
    """"sabía exactamente que no existía en el mercado": arriba las cintas que había en el mercado (genéricas, sin marca);
    abajo "Para barba: ninguna" en rojo cuando dice "no existía"."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.text((540, 230), 'En el mercado', font=font(64, 'SemiBold'), fill=GRIS, anchor='mm')
    for n, (cx, ang) in enumerate(((235, 8), (540, -5), (845, 6))):
        k = pop(tl, 0.05 + 0.1 * n, 0.2)
        if k > 0: _tira(im, cx, 470 - 30 * (1 - k), ang=ang, a=min(1.0, k))
    d = ImageDraw.Draw(im)
    t0 = T_NINGUNA[0]
    kb = pop(tl, t0 - 0.26, 0.16)
    if kb > 0:
        d.text((540, 1330 + 24 * (1 - kb)), 'Para barba:', font=font(96), fill=TINTA, anchor='mm')
    if tl > t0:
        k = pop(tl, t0, 0.18); sz = int(150 * (0.85 + 0.15 * k))
        d.text((540, 1540), 'ninguna', font=font(sz), fill=ROJO, anchor='mm')
    return im


def g_chiste(tl, T):
    """"Lo que para muchos es un chiste": risas escritas ("jajaja") que van apareciendo arriba y abajo del subtítulo."""
    im = fondo_grafico()
    risas = [('jajaja', 160, 540, 330, -6, TINTA), ('jaja', 110, 250, 560, 8, GRIS), ('jajaja', 104, 800, 610, -9, GRIS),
             ('jajajaja', 128, 520, 1330, 5, TINTA), ('jaja', 110, 230, 1600, -8, GRIS), ('jajaja', 112, 810, 1640, 7, GRIS)]
    for n, (txt, sz, cx, cy, ang, col) in enumerate(risas):
        k = pop(tl, 0.04 + 0.15 * n, 0.16)
        if k <= 0: continue
        f = font(int(sz * (0.75 + 0.25 * k)))
        w = int(f.getlength(txt)) + 60; h = int(sz * 1.6)
        capa = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(capa).text((w / 2, h / 2), txt, font=f, fill=col + (255,), anchor='mm')
        capa = capa.rotate(ang, resample=Image.BICUBIC, expand=True)
        im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa)
    return im


# ================================================================ VIDEO 66 (Hiya, Darren Litt)
_F66 = {}                       # fotos de prensa ya cargadas (rutas en el config)


def foto_c(path, nombre, ancla=(0.5, 0.4), empuje=0.07):
    """Foto real a pantalla completa con un empuje lento (vista COMPLETA)."""
    usar(nombre)
    base = Image.fromarray(cubrir(Image.open(path).convert('RGB'), W, H, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1))
        w2, h2 = int(W / z), int(H / z); x0, y0 = (W - w2) // 2, int((H - h2) * ancla[1])
        return base.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)
    return Grafico(f)


def foto_p(path, nombre, ancla=(0.5, 0.5), empuje=0.06):
    """Foto real en una mitad (1080x960) con empuje lento."""
    usar(nombre)
    base = Image.fromarray(cubrir(Image.open(path).convert('RGB'), W, PH, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1))
        w2, h2 = int(W / z), int(PH / z); x0, y0 = (W - w2) // 2, int((PH - h2) * ancla[1])
        return _en_panel(base.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, PH), Image.LANCZOS))
    return Grafico(f)


def _panel_crema():
    im = Image.new('RGB', (W, PH), CREMA); d = ImageDraw.Draw(im)
    for yy in range(22, PH, 44):
        for xx in range(30, W, 44): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(214, 214, 210))
    return im


def _silueta(d, cx, base, alto, color):
    """Silueta simple de persona (cabeza + cuerpo redondeado), parada sobre `base`, de `alto` px."""
    r = alto * 0.13
    d.ellipse([cx - r, base - alto, cx + r, base - alto + 2 * r], fill=color)
    w = alto * 0.42; y0 = base - alto + 2 * r + alto * 0.04
    d.rounded_rectangle([cx - w / 2, y0, cx + w / 2, base], int(alto * 0.16), fill=color)


def g_condicion(tl, T):
    """"pero le puso una sola condición": "Una sola" + "condición" arriba y un 1 en un sello rojo abajo (el subtítulo, en el medio)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    k = pop(tl, 0.0, 0.16)
    d.text((540, 330), 'Una sola', font=font(int(104 * (0.85 + 0.15 * k))), fill=TINTA, anchor='mm')
    texto_con_brillo(im, (540, 500), 'condición', font(int(150 * (0.85 + 0.15 * k))), color=ROJO, fuerza=0.35)
    d = ImageDraw.Draw(im)
    if tl > 0.12:
        k2 = pop(tl, 0.12, 0.16); r = int(200 * (0.8 + 0.2 * k2)); cx, cy = 540, 1470
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ROJO, width=26)
        d.text((cx, cy + 6), '1', font=font(int(250 * (0.8 + 0.2 * k2))), fill=ROJO, anchor='mm')
    return im


def _globo(d, cx, cy, w, h, txt, f, cola=1):
    d.rounded_rectangle([cx - w // 2 + 8, cy - h // 2 + 10, cx + w // 2 + 8, cy + h // 2 + 10], 44, fill=(210, 210, 205))
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], 44, fill=(255, 255, 255), outline=(200, 200, 196), width=4)
    x = cx + cola * w // 4
    d.polygon([(x - 26, cy + h // 2 - 4), (x + 26, cy + h // 2 - 4), (x + cola * 40, cy + h // 2 + 58)], fill=(255, 255, 255))
    d.text((cx, cy + 4), txt, font=f, fill=ROJO, anchor='mm')


def g_todos_no(tl, T):
    """"Pero todo el mundo le decía lo mismo": globos de diálogo con "No" que aparecen uno tras otro (arriba y abajo)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im); f = font(110)
    pos = [(300, 330, -1), (780, 420, 1), (540, 600, -1), (290, 1330, 1), (790, 1420, -1), (540, 1640, 1)]
    for n, (cx, cy, c) in enumerate(pos):
        t0 = 0.05 + 0.11 * n
        if tl < t0: continue
        k = pop(tl, t0, 0.14); s = 0.7 + 0.3 * k
        _globo(d, cx, cy, int(330 * s), int(190 * s), 'No', font(int(110 * s)), c)
    return im


def g_ningun_nino(tl, T):
    """"a ningún niño le va a gustar": "Ningún niño" arriba; abajo una silueta de niño y una X roja que se dibuja."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.text((540, 450), 'Ningún niño', font=font(132), fill=TINTA, anchor='mm')
    _silueta(d, 540, 1760, 520, (150, 154, 162))
    cx, cy, r = 540, 1500, 250
    k1 = min(1.0, max(0.0, (tl - 0.10) / 0.16)); k2 = min(1.0, max(0.0, (tl - 0.28) / 0.16))
    if k1 > 0: d.line([(cx - r, cy - r), (cx - r + 2 * r * k1, cy - r + 2 * r * k1)], fill=ROJO, width=62)
    if k2 > 0: d.line([(cx + r, cy - r), (cx + r - 2 * r * k2, cy - r + 2 * r * k2)], fill=ROJO, width=62)
    return im


T_AZU = [0.48]                  # se tacha con "sin" (25,86)


def g_azucar(tl, T):
    """"una versión sin azúcar": "Azúcar" grande que se tacha en rojo (mitad de abajo, vista 'ARR')."""
    im = _panel_crema(); d = ImageDraw.Draw(im)
    _tachar(d, font(200), 'Azúcar', 540, 500, tl, T_AZU[0], dur=0.16, ancho=30)
    return im


def g_socios(tl, T):
    """"Pero aun así, con un excompañero del trabajo": dos siluetas (no hay foto de Adam Gillman) con sus nombres."""
    im = Image.new('RGB', (W, PH), NOCHE); d = ImageDraw.Draw(im)
    for n, (cx, nombre) in enumerate(((330, 'Darren Litt'), (750, 'Adam Gillman'))):
        t0 = 0.0 if n == 0 else 0.30
        if tl < t0: continue
        k = pop(tl, t0, 0.16)
        _silueta(d, cx, 720, int(430 * (0.85 + 0.15 * k)), (92, 98, 118))
        d.text((cx, 800), nombre, font=font(60), fill=(240, 240, 240), anchor='mm')
    if tl > 0.45: d.text((540, 470), '+', font=font(150), fill=VERDE, anchor='mm')
    if tl > 0.55: fuente_txt(im, 'su socio', (750, 870), 44, color=(190, 194, 204))
    return im


def g_falta(tl, T):
    """"Pero algo le faltaba…": un frasco sin etiqueta abajo y un signo de pregunta grande arriba."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    k = pop(tl, 0.0, 0.18)
    texto_con_brillo(im, (540, 440), '?', font(int(380 * (0.8 + 0.2 * k))), color=VERDE_OSC, fuerza=0.3)
    d = ImageDraw.Draw(im)
    cx = 540
    d.rounded_rectangle([cx - 150, 1230, cx + 150, 1290], 18, fill=(130, 134, 146))
    d.rounded_rectangle([cx - 190, 1290, cx + 190, 1760], 60, fill=(200, 202, 206), outline=(160, 162, 170), width=6)
    return im


T_LUZ66 = [0.46]                # el bombillo se prende con "cuenta" (35,66)


def g_idea(tl, T):
    """"hasta que se dio cuenta": bombillo que se prende (mitad de arriba, vista 'DIV'), sin texto. Igual al del 65, más arriba."""
    T_LUZ[0] = T_LUZ66[0]
    im = g_bombillo(tl, T)
    return Image.fromarray(np.roll(np.asarray(im), -90, axis=0))


def _hoja_mes(d, cx, cy, w, h, mes):
    d.rounded_rectangle([cx - w // 2 + 10, cy - h // 2 + 14, cx + w // 2 + 10, cy + h // 2 + 14], 34, fill=(205, 205, 200))
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], 34, fill=(255, 255, 255), outline=(225, 225, 220), width=4)
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + int(h * 0.30)], 34, fill=ROJO)
    d.rectangle([cx - w // 2, cy - h // 2 + int(h * 0.20), cx + w // 2, cy - h // 2 + int(h * 0.30)], fill=ROJO)
    for k in (-1, 1):
        x = cx + k * w // 4; d.rounded_rectangle([x - 14, cy - h // 2 - 40, x + 14, cy - h // 2 + 30], 12, fill=(60, 60, 66))
    d.text((cx, cy - h // 2 + int(h * 0.15)), mes, font=font(int(h * 0.17)), fill=(255, 255, 255), anchor='mm')
    for fila in range(4):                                  # los días, como puntos (sin números ni años)
        for col in range(7):
            x = cx - w // 2 + int(w * (0.12 + col * 0.127)); y = cy - h // 2 + int(h * (0.42 + fila * 0.14))
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(200, 202, 206))


def g_calendario66(tl, T):
    """"Y con el tiempo eso terminó": las hojas de un calendario vuelan (meses, sin años: Gabriel no dice ninguno)."""
    im = _panel_crema(); d = ImageDraw.Draw(im)
    p0 = min(1.0, tl / max(T * 0.92, 0.1)); n = int(p0 * 36)
    _hoja_mes(d, 540, 440, 520, 520, MESES[(n + 1) % 12])
    if p0 < 1.0:                                           # la hoja que se va, hacia arriba
        fr = (p0 * 36) % 1.0
        capa = Image.new('RGBA', (W, PH), (0, 0, 0, 0)); _hoja_mes(ImageDraw.Draw(capa), 540, 440, 520, 520, MESES[n % 12])
        capa = capa.transform((W, PH), Image.AFFINE, (1, 0, 0, 0, 1, int(fr * 520)))
        a = capa.split()[3].point(lambda v: int(v * (1 - fr))); im.paste(capa, (0, 0), a)
    return im


T_VENTAS66 = [0.86]             # el contador arranca con "100" (47,12)


def g_ventas66(foto):
    """"y vende más de 100 millones de dólares al año" (vista 'ARR', mitad de abajo): foto real de los productos oscurecida,
    contador +US$100 y "millones al año". Cifra de Entrepreneur (dic. 2025): "over $100 million in annual sales"."""
    foto = foto if isinstance(foto, Image.Image) else Image.open(foto)
    base = fondo_oscuro(foto.convert('RGB'), W, PH, osc=0.62)
    def g_ventas66(tl, T):
        im = base.copy(); t0 = T_VENTAS66[0]
        c = contador(100, t0, dur=0.7, prefijo='+US$', sufijo='', tam=190, color=VERDE)
        c(im, tl, 540, 360)
        d = ImageDraw.Draw(im)
        if tl > t0 + 0.35: sombra_texto(im, (540, 540), 'millones al año', font(84), color=(255, 255, 255))
        if tl > t0 + 0.6: fuente_txt(im, 'Fuente: Entrepreneur', (540, 680), 38)
        return im
    return g_ventas66


def g_frasco_gris(tl, T):
    """"los niños no se emocionan / por las vitaminas…": un nene (silueta, de espaldas) frente a un frasco genérico gris,
    sin etiqueta, y unas zzz cuando dice "vitaminas" (mitad de arriba, vista 'DIV'). Reemplaza el video del nene de la
    toma 56: en el único que había, el subtítulo propio del anuncio le caía sobre la cabeza (desenfocarlo parecía censura)."""
    im = Image.new('RGB', (W, PH), (232, 232, 230)); d = ImageDraw.Draw(im)
    cx = 650
    k = pop(tl, 0.0, 0.16)
    _silueta(d, 290, 800, int(430 * (0.9 + 0.1 * k)), (96, 100, 112))
    d.rounded_rectangle([cx - 120, 220, cx + 120, 278], 18, fill=(120, 124, 132))
    d.rounded_rectangle([cx - 160, 278, cx + 160, 760], 56, fill=(176, 178, 184), outline=(150, 152, 160), width=6)
    for n, (x, y, s) in enumerate(((860, 330, 70), (930, 240, 90), (1000, 140, 110))):
        if tl > 1.0 + 0.12 * n: d.text((x, y), 'z', font=font(s), fill=(140, 144, 152), anchor='mm')
    return im


def g_cita(tl, T):
    """"en este caso, las princesas": la frase textual de Darren Litt en Entrepreneur (dic. 2025), con el recuadro rojo en
    "Disney princesses". Tarjeta propia (no imita la página): arriba la cita, abajo la fuente; el subtítulo, en el medio."""
    im = Image.new('RGB', (W, H), NOCHE); d = ImageDraw.Draw(im)
    f = font(56, 'SemiBold')
    lineas = ['“Kids don\'t wake up excited', 'about vitamins per se…', 'but they wake up excited',
              'about Disney princesses,', 'Pixar characters…”']
    y0 = 170
    for k, s in enumerate(lineas):
        if tl > 0.04 * k: d.text((540, y0 + k * 92), s, font=f, fill=(244, 244, 244), anchor='mm')
    s4 = lineas[3]; x_ini = 540 - f.getlength(s4) / 2 + f.getlength('about '); x_fin = x_ini + f.getlength('Disney princesses')
    yc = y0 + 3 * 92
    if tl > 0.30:
        _perimetro(d, (int(x_ini - 16), int(yc - 46), int(x_fin - x_ini + 32), 92), min(1.0, (tl - 0.30) / 0.30), ancho=9)
    d.text((540, 1380), '— Darren Litt', font=font(60), fill=(244, 244, 244), anchor='mm')
    fuente_txt(im, 'Entrepreneur, diciembre de 2025', (540, 1470), 40, color=(170, 176, 190))
    return im


def g_dos_personas(tl, T):
    """"tienes que convencer a dos personas": "2 personas" arriba; abajo una silueta grande (el papá) y una chica (el niño)."""
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    k = pop(tl, 0.0, 0.16)
    texto_con_brillo(im, (540, 430), '2 personas', font(int(140 * (0.85 + 0.15 * k))), color=TINTA, fuerza=0.2)
    d = ImageDraw.Draw(im)
    if tl > 0.10: _silueta(d, 400, 1800, int(620 * (0.85 + 0.15 * pop(tl, 0.10, 0.16))), (52, 60, 84))
    if tl > 0.26: _silueta(d, 720, 1800, int(400 * (0.85 + 0.15 * pop(tl, 0.26, 0.16))), VERDE)
    return im


def g_paga(tl, T):
    """"al papá que está pagando": una tarjeta de pago genérica (sin marca) que entra y un check verde (vista 'DIV')."""
    im = _panel_crema(); d = ImageDraw.Draw(im)
    d.text((540, 150), 'El que paga', font=font(92), fill=TINTA, anchor='mm')
    k = ease(min(1.0, tl / 0.25)); x = int(-400 + 940 * k)
    d.rounded_rectangle([x - 300 + 10, 300 + 14, x + 300 + 10, 680 + 14], 40, fill=(200, 200, 196))
    d.rounded_rectangle([x - 300, 300, x + 300, 680], 40, fill=(38, 52, 92))
    d.rounded_rectangle([x - 230, 400, x - 130, 470], 14, fill=(222, 190, 92))
    for j in range(4): d.rounded_rectangle([x - 230 + j * 125, 560, x - 230 + j * 125 + 95, 590], 10, fill=(150, 164, 200))
    if tl > 0.45:
        k2 = pop(tl, 0.45, 0.16); r = int(80 * (0.7 + 0.3 * k2)); cx, cy = 820, 690
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERDE)
        d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=(255, 255, 255), width=18)
    return im


T_COMPRA = [0.98]               # "1.ª compra" entra con "primera" (64,46)


def g_primera_compra(tl, T):
    """"Porque el que paga decide la primera compra": una bolsa de compras y "1.ª compra" (vista 'DIV')."""
    im = _panel_crema(); d = ImageDraw.Draw(im)
    cx, cy = 540, 400
    k = pop(tl, 0.0, 0.18); s = 0.85 + 0.15 * k
    bw, bh = int(300 * s), int(330 * s)
    if tl >= T_COMPRA[0]: cx = 250
    d.arc([cx - 90, cy - bh // 2 - 110, cx + 90, cy - bh // 2 + 70], 180, 360, fill=(52, 60, 84), width=22)
    d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], 30, fill=VERDE)
    if tl >= T_COMPRA[0]:
        k2 = pop(tl, T_COMPRA[0], 0.16); s2 = 1.2 - 0.2 * k2
        d.text((700, 330), '1.ª', font=font(int(200 * s2)), fill=ROJO, anchor='mm')
        d.text((700, 520), 'compra', font=font(int(100 * s2)), fill=TINTA, anchor='mm')
    return im


def g_meses(tl, T):
    """"define el tiempo": los 12 meses en dos bloques (arriba y abajo del subtítulo) que se van marcando uno por uno."""
    im = fondo_grafico(); d = ImageDraw.Draw(im); f = font(54)
    n_on = int(min(1.0, tl / max(T * 0.9, 0.1)) * 12 + 0.999)
    for k, mes in enumerate(MESES):
        fila, col = divmod(k, 3)
        x = 220 + col * 320; y = (250 + fila * 200) if fila < 2 else (1300 + (fila - 2) * 200)
        on = k < n_on
        d.rounded_rectangle([x - 130, y - 75, x + 130, y + 75], 30, fill=VERDE if on else (232, 232, 228),
                            outline=None if on else (210, 210, 206), width=4)
        d.text((x, y), mes, font=f, fill=(255, 255, 255) if on else GRIS, anchor='mm')
    return im
