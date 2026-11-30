"""Video 48 · "Lo apostaron todo a una relacion" (Arrae) · v02
Formato pantalla verde, historia de una marca (guia de Gabriel del 29-11) + todo lo que Gabriel fue corrigiendo:
todo a pantalla completa (nada en recuadro sobre fondo desenfocado), videos antes que graficos, hook con los fundadores,
cifras con contador, una sola marca roja (medida con frase_movil.js), Gabriel cambia de lugar toma a toma (CI / CD / C),
termina con su voz (DUR = duracion del crudo).
- La marca se revela en "La marca se llama Arrae" (39,60 s). Antes, "arrae" no se lee: en cada video se desenfoca SOLO la zona
  del logo o del rotulo (ClipZonas), nunca el video entero; los graficos no llevan logo.
- Regla 12 de la guia: sin promesas de salud. De los anuncios se usan tramos sin antes/despues; los rotulos con promesas
  ("snatched waist", "transformations", etc.) y las etiquetas con beneficios se desenfocan o el tramo se descarta.
- Material real: anuncios de Arrae en la Biblioteca de Anuncios de Meta (pagina 108401623899597: los fundadores Siff Haider y
  Nish Samantray aparecen en 4 anuncios), Forbes Argentina (foto de Siff y el parrafo de US$ 100 millones), Wikimedia Commons
  (cartel COVID-19 de Toronto, marzo 2020; la torre CN; logos de Instagram, TikTok, Mercado Libre, etc.).
- No se consiguio (avisar): Smart Marketer, The Zoe Report y arrae.com estan bloqueados en este entorno (se pidio habilitarlos y el
  servicio lo rechazo) -> "#1 en TikTok Shop" va como grafico propio con "Fuente: Smart Marketer"; sin captura de la tienda en
  TikTok Shop; sin fotos de Instagram (pide sesion); sin foto de la boda (el crudo tampoco dice "hoy estan casados").
Tiempos de la transcripcion del crudo (72,53 s).
"""
import os, sys, json, subprocess
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from PIL import ImageFont

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v48')
RAW = f'{A}/dl/crudo48.mp4'
DUR = 72.53                  # termina con la voz (sin cola)
CABEZA = 690                 # fila del crudo donde esta el tope de su cabeza (medido: 658-706)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
ROJO_ARRAE = (176, 56, 35)                                               # rojo de la marca (medido en su anuncio de Black Friday)
GRIS_C = (214, 214, 210)
VERDE_B = (40, 160, 95)
LOGO = Image.open(f'{A}/cap/logo_arrae_blanco.png').convert('RGBA')     # logo blanco recortado del anuncio 1144146098332021
MANO = lambda tam: ImageFont.truetype(f'{A}/cap/caveat.ttf', tam)       # letra manuscrita (Google Fonts, Caveat)


def logo_arrae(w, color=(255, 255, 255)):
    lg = LOGO.resize((w, int(LOGO.height * w / LOGO.width)), Image.LANCZOS)
    c = Image.new('RGBA', lg.size, color + (0,)); c.putalpha(lg.getchannel('A')); return c


def png(n, w=None, h=None):
    im = Image.open(f'{A}/cap/logos/{n}.png').convert('RGBA')
    if w: return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa el logo antes de la revelacion o un rotulo con una promesa."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:                                                    # borde suave (sin franja marcada)
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 22)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 44) * m).astype(np.uint8)
        return fr, tr


def cz(i, ss, nombre, zonas, **k):
    usar(f'anuncio-video:{i} ({nombre})')
    return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas, **k)


def foto(path, v0, v1, nombre, ancla=(0.5, 0.4)):
    """Foto a pantalla completa (cover) con un empuje leve."""
    return lienzo(Image.fromarray(cubrir(Image.open(path).convert('RGB'), ancla=ancla)), v0, v1, nombre=nombre)


def cuadro(i, ss):
    raw = subprocess.run(['ffmpeg', '-v', '0', '-ss', str(ss), '-i', ad(i, 'mp4'), '-frames:v', '1', '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (W, H), raw)


def _txt(d, xy, s, tam, col=TINTA, peso='ExtraBold', ancla='mm'):
    d.text(xy, s, font=font(tam, peso), fill=col, anchor=ancla)


def _persona(col, tam=60):
    c = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([tam * .32, tam * .02, tam * .68, tam * .38], fill=col + (255,)); d.pieslice([tam * .1, tam * .44, tam * .9, tam * 1.3], 180, 360, fill=col + (255,)); return c


def _billete(w=150):
    c = Image.new('RGBA', (w, int(w * 0.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, c.height - 1], radius=10, fill=(126, 190, 120, 255), outline=(60, 120, 60, 255), width=5)
    d.ellipse([w / 2 - c.height * .3, c.height * .2, w / 2 + c.height * .3, c.height * .8], outline=(60, 120, 60, 255), width=4)
    d.text((w / 2, c.height / 2), '$', font=font(int(c.height * .45)), fill=(60, 120, 60, 255), anchor='mm'); return c
BILLETE = _billete()


# ------------------------------------------------------------ graficos propios (y 170-730, elementos grandes, entran por partes)
def g_boda(tl, T):                    # "se gastaron la plata de la boda en..." (ILUSTRATIVA: el sobre de la boda se vacia)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    s = lerp(0.85, 1, pop(tl, 0.0)); x0, y0 = 120, 300
    sob = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); ds = ImageDraw.Draw(sob)
    ds.rounded_rectangle([0, 0, 419, 299], radius=22, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=8)
    ds.line([(8, 10), (210, 170), (412, 10)], fill=TINTA + (255,), width=8)
    pegar(im, sob, 330, 440, s)
    pegar(im, emoji('💍', 120), 330, 300, pop(tl, 0.10))
    pegar(im, pastilla('Boda', 56, fondo=TINTA), 330, 640, pop(tl, 0.15))
    for k in range(14):                                                    # "la plata": los billetes salen del sobre
        t0 = 0.55 + k * 0.08
        if tl < t0: continue
        p = min(1, (tl - t0) / 0.55); x = lerp(360, 800, p); y = 420 - math.sin(p * math.pi) * 230 + (k % 3) * 30
        b = BILLETE.rotate(-25 + p * 50 + k * 7, expand=True, resample=Image.BICUBIC); pegar(im, b, x, y, 0.9)
    frasco = Image.new('RGBA', (260, 330), (0, 0, 0, 0)); df = ImageDraw.Draw(frasco)   # frasco generico (sin marca)
    df.rounded_rectangle([20, 0, 240, 70], radius=14, fill=(250, 250, 248, 255), outline=TINTA + (255,), width=7)
    df.rounded_rectangle([0, 60, 259, 329], radius=36, fill=(240, 214, 196, 255), outline=TINTA + (255,), width=7)
    pegar(im, frasco, 820, 470, pop(tl, 1.55))
    return im


def g_apto(tl, T):                    # "desde un apartamento de 37 metros cuadrados" (plano chico + contador)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    p = ease(tl / 0.6); x0, y0, x1, y1 = 170, 200, 910, 720
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]; total = 2 * ((x1 - x0) + (y1 - y0)); rest = total * p
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); f = max(0, min(1, rest / L)); rest -= L
        if f > 0: d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=TINTA, width=16)
    if tl > 0.45:
        d.line([(560, y0), (560, 430)], fill=TINTA, width=10); d.line([(560, 530), (560, y1)], fill=TINTA, width=10)
        d.line([(x0, 470), (400, 470)], fill=TINTA, width=10)
    for k, (e, x, y) in enumerate([('🛏️', 360, 330), ('💻', 740, 330), ('🍳', 300, 610), ('📦', 760, 620)]):
        pegar(im, emoji(e, 110), x, y, pop(tl, 0.55 + k * 0.12))
    if tl > 1.25:
        d.rounded_rectangle([300, 390, 780, 560], radius=40, fill=(255, 255, 255), outline=TINTA, width=6)
        contador(37, 1.32, dur=0.75, prefijo='', sufijo=' m²', tam=130, color=TINTA)(im, tl, 540, 475)
    return im


def g_costilla(tl, T):                # "a los 20 anos, de tanto toser, se fracturo una costilla" (ILUSTRATIVA)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    contador(20, 0.32, dur=0.55, prefijo='', sufijo=' años', tam=110, color=TINTA)(im, tl, 540, 230)
    cx, top = 540, 330; p = ease(tl / 0.5)
    d.rounded_rectangle([cx - 18, top, cx + 18, top + int(390 * p)], radius=12, fill=(120, 120, 116))
    for i in range(6):
        if tl < 0.08 * i: continue
        y = top + 30 + i * 62; w = 300 - abs(i - 2) * 22
        rojo = (i == 3 and tl > 1.98)
        col = ROJO if rojo else (90, 90, 86)
        for lado in (-1, 1):
            box = [cx - w if lado < 0 else cx, y - 40, cx if lado < 0 else cx + w, y + 70]
            d.arc(box, 180 if lado < 0 else 270, 270 if lado < 0 else 360, fill=col, width=22)
        if rojo:                                                           # la fisura
            xs = cx + w * 0.62; zz = [(xs - 20, y - 50), (xs + 10, y - 30), (xs - 12, y - 12), (xs + 18, y + 8)]
            d.line(zz, fill=(255, 255, 255), width=9)
    if tl > 1.46:                                                          # "toser"
        for k in range(3):
            r = 40 + ((tl - 1.46) * 220 + k * 50) % 150
            d.arc([180 - r, 300 - r, 180 + r, 300 + r], 300, 60, fill=GRIS, width=8)
    return im


def g_quejas(tl, T):                  # "una marca para los problemas de los que todos nos quejamos"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for k, (x, e, t0) in enumerate([(220, '😩', 0.36), (540, '😮‍💨', 0.84), (860, '😣', 1.36)]):
        pegar(im, _persona((120, 120, 116), 230), x, 610, pop(tl, 0.0 + k * 0.06))
        if tl > t0:
            g = Image.new('RGBA', (240, 220), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
            dg.rounded_rectangle([0, 0, 239, 170], radius=40, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=6)
            dg.polygon([(90, 166), (130, 166), (100, 215)], fill=(255, 255, 255, 255), outline=TINTA + (255,))
            g.paste(emoji(e, 120), (60, 25), emoji(e, 120))
            pegar(im, g, x, 330, pop(tl, t0))
    return im


def g_anuncio(tl, T):                 # "y en vez de pagar anuncios" (anuncio con signo de dolar, tachado)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    c = Image.new('RGBA', (560, 460), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rounded_rectangle([0, 0, 559, 459], radius=40, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=8)
    dc.rounded_rectangle([40, 40, 519, 280], radius=24, fill=(230, 230, 226, 255))
    dc.ellipse([200, 80, 360, 240], fill=VERDE_B + (255,)); dc.text((280, 162), '$', font=font(120), fill=(255, 255, 255, 255), anchor='mm')
    dc.rounded_rectangle([40, 320, 300, 410], radius=45, fill=TINTA + (255,)); dc.text((170, 365), 'Anuncio', font=font(48), fill=(255, 255, 255, 255), anchor='mm')
    pegar(im, c, 540, 440, lerp(0.85, 1, pop(tl, 0.0)))
    p = ease((tl - 0.55) / 0.3)
    if p > 0:
        a, b = (230, 180), (850, 700)
        d.line([a, (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)], fill=ROJO, width=34)
        if tl > 0.7:
            q = ease((tl - 0.7) / 0.25); a, b = (850, 180), (230, 700)
            d.line([a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)], fill=ROJO, width=34)
    return im


def _tarjeta_mano(texto_lineas, prog, tam=96, firma=None):
    """Tarjeta crema con texto manuscrito que se va escribiendo (prog 0-1)."""
    c = Image.new('RGBA', (900, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 899, 559], radius=18, fill=(252, 246, 232, 255), outline=(200, 190, 170, 255), width=4)
    total = sum(len(l) for l in texto_lineas); n = int(total * prog); y = 280 - (len(texto_lineas) - 1) * tam * 0.55 - (40 if firma else 0)
    for l in texto_lineas:
        d.text((450, y), l[:max(0, n)], font=MANO(tam), fill=(40, 52, 90, 255), anchor='mm'); n -= len(l); y += tam * 1.1
    if firma and prog >= 1: d.text((700, 470), firma, font=MANO(72), fill=(40, 52, 90, 255), anchor='mm')
    return c.rotate(-3, expand=True, resample=Image.BICUBIC)


def _caja_carton(im):
    d = ImageDraw.Draw(im); d.rectangle([0, 150, W, 760], fill=(196, 160, 118))
    for k in range(0, W, 60): d.line([(k, 150), (k + 40, 760)], fill=(186, 150, 108), width=3)
    d.rectangle([0, 150, W, 176], fill=(170, 136, 96))


def g_nota(tl, T):                    # "con una nota escrita a mano" (ILUSTRATIVA: el texto real de las notas no es publico)
    im = fondo_grafico(); _caja_carton(im)
    pegar(im, _tarjeta_mano(['¡Gracias por', 'probarlo!'], ease(tl / 0.9), firma='S & N'), 540, 455, lerp(0.9, 1, pop(tl, 0.0)))
    return im


POLA = Image.open(f'{A}/cap/pareja_polaroid.png').convert('RGB')          # Siff y Nish (anuncio 1018862344535756, s12)


def g_foto(tl, T):                    # "y una foto de los dos" (foto real de los fundadores, impresa dentro de la caja)
    im = fondo_grafico(); _caja_carton(im)
    p = Image.new('RGBA', (640, 600), (255, 255, 255, 255)); p.paste(POLA.resize((600, 450), Image.LANCZOS), (20, 20))
    ImageDraw.Draw(p).text((320, 540), 'Siff & Nish', font=MANO(64), fill=(40, 52, 90, 255), anchor='mm')
    p = p.rotate(4, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    pegar(im, p, 540, lerp(520, 455, ease(tl / 0.35)), 0.95)
    return im


def g_cambio(tl, T):                  # "No tienes que hacer nada a cambio" (la frase escrita a mano)
    im = fondo_grafico(); _caja_carton(im)
    pegar(im, _tarjeta_mano(['No tienes que hacer', 'nada a cambio'], ease(tl / 1.3), tam=100), 540, 455, 1.0)
    return im


PUB = Image.open(ad('2815222345516186')).convert('RGB')                    # imagen de producto de Arrae sin logo (gomitas en copas)


def g_publica(tl, T):                 # "Una persona cercana con muchos seguidores lo publico" (ILUSTRATIVA, sin cara ni nombre)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    tel = Image.new('RGBA', (380, 600), (0, 0, 0, 0)); dt = ImageDraw.Draw(tel)
    dt.rounded_rectangle([0, 0, 379, 599], radius=52, fill=TINTA + (255,)); dt.rounded_rectangle([14, 14, 365, 585], radius=42, fill=(255, 255, 255, 255))
    dt.ellipse([34, 40, 94, 100], fill=GRIS_C + (255,)); dt.rounded_rectangle([108, 58, 260, 80], radius=10, fill=GRIS_C + (255,))
    foto = PUB.crop((0, 300, PUB.width, 300 + PUB.width)).resize((352, 352), Image.LANCZOS); tel.paste(foto, (14, 118))
    tel.paste(emoji('❤️', 54), (34, 494), emoji('❤️', 54)); dt.rounded_rectangle([100, 506, 300, 530], radius=10, fill=GRIS_C + (255,))
    pegar(im, tel, 330, 455, lerp(0.88, 1, pop(tl, 0.0)))
    for k in range(18):                                                    # los "me gusta" suben
        t0 = 0.35 + k * 0.12
        if tl > t0:
            y = 680 - (tl - t0) * 420; x = 690 + 160 * math.sin(k * 2.3) + (tl - t0) * 30
            if y > 170: pegar(im, emoji('❤️', 74 + (k % 3) * 16), x, y, 1.0)
    if tl > 1.48: pegar(im, pastilla('Muchos seguidores', 50, fondo=TINTA), 740, 700, pop(tl, 1.48))
    return im


BARRAS = [(4000, 0.00, 0.65, 'Mes 1', 150), (8000, 1.98, 0.35, 'Mes 2', 240), (40000, 2.78, 0.45, 'Mes 3', 400), (1000000, 4.44, 0.55, 'Mes 8', 900)]


def g_barras(tl, T):                  # "4 mil dolares ese mes, el siguiente 8 mil, despues 40 mil y al octavo mes ya iban por un millon"
    im = fondo_grafico(); d = ImageDraw.Draw(im); base = 680
    if tl < 2.70: pegar(im, pastilla('Ventas por mes', 56, fondo=TINTA), 540, 215, 1.0)
    d.line([(90, base), (990, base)], fill=TINTA, width=8)
    for k, (v, t0, du, mes, h) in enumerate(BARRAS):
        if tl < t0 - 0.05: continue
        x = 220 + k * 215; p = ease((tl - t0) / du)
        top = base - h * p
        col = VERDE_B if k == 3 else (140, 196, 160)
        d.rounded_rectangle([x - 85, max(-40, top), x + 85, base], radius=18, fill=col)
        _txt(d, (x, base + 32), mes, 44, GRIS)
        ult = max(j for j, b in enumerate(BARRAS[:3]) if tl >= b[1] - 0.05)              # v01b: solo la cifra de la barra que esta contando
        if k < 3 and k == ult and tl < 4.40: contador(v, t0, dur=du, tam=60, color=TINTA)(im, tl, x, top - 48)
    if tl > 4.40:                                                          # el millon: la barra se sale del cuadro y llueven billetes
        d.rounded_rectangle([110, 190, 970, 380], radius=40, fill=(255, 255, 255), outline=VERDE_B, width=8)
        contador(1000000, 4.44, dur=0.55, tam=108, color=VERDE_OSC)(im, tl, 540, 285)
        for k in range(16):
            t0 = 4.5 + k * 0.05
            if tl > t0:
                y = 160 + (tl - t0) * 900 + (k % 4) * 40; x = 80 + (k * 137) % 920
                if y < 720: pegar(im, BILLETE.rotate(k * 37 % 360, expand=True), x, y, 0.7)
    return im


def g_logo(tl, T):                    # "La marca se llama Arrae": el logo, nitido por primera vez
    im = Image.new('RGB', (W, H), ROJO_ARRAE)
    if tl > 0.50:
        k = lerp(0.88, 1.0, ease((tl - 0.50) / 0.25)); lg = logo_arrae(int(860 * k)); im.paste(lg, (540 - lg.width // 2, 450 - lg.height // 2), lg)
    return im


def g_numero1(tl, T):                 # "y se volvieron la marca de suplementos que mas vendia ahi" (Smart Marketer: #1 en TikTok Shop)
    im = fondo_grafico(); d = ImageDraw.Draw(im); base = 700
    pegar(im, pastilla('Suplementos en TikTok Shop', 56, fondo=TINTA), 540, 225, 1.0)
    for k, (x, h, txt, col, t0) in enumerate([(230, 200, '#2', GRIS_C, -0.3), (850, 140, '#3', GRIS_C, -0.2), (540, 360, '#1', ROJO_ARRAE, 0.30)]):
        p = ease((tl - t0) / 0.3)
        if p <= 0: continue
        top = base - h * p; d.rounded_rectangle([x - 150, top, x + 150, base], radius=20, fill=col)
        _txt(d, (x, top + 60), txt, 80, (255, 255, 255) if k == 2 else GRIS)
    if tl > 0.60:
        lg = logo_arrae(250); pegar(im, lg, 540, base - 360 + 170, pop(tl, 0.60))
    _txt(d, (900, 728), 'Fuente: Smart Marketer', 30, GRIS, 'SemiBold')
    return im


def g_canal(tl, T):                   # "cualquier marca tomaria TikTok como su canal principal. Pero ellos no lo hicieron."
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    s = 1.0 if tl < 3.5 else lerp(1.0, 0.36, ease((tl - 3.5) / 0.4))
    cx, cy = lerp(540, 880, 1 - (s - 0.36) / 0.64), lerp(440, 250, 1 - (s - 0.36) / 0.64)
    if tl < 3.5:
        for k, (x, y) in enumerate([(160, 230), (920, 230), (160, 660), (920, 660), (540, 190)][:4]):
            t0 = 0.1 + k * 0.15
            if tl > t0:
                pegar(im, emoji('🛍️', 120), x, y, pop(tl, t0))
                flecha_recta(d, (x + (cx - x) * 0.25, y + (cy - y) * 0.25), (x + (cx - x) * 0.62, y + (cy - y) * 0.62), ease((tl - t0) / 0.3))
        if tl > 2.52: pegar(im, pastilla('Canal principal', 56, fondo=TINTA), 540, 700, pop(tl, 2.52))
    pegar(im, png('tiktok_glyph', w=int(330 * s)), cx, cy, 1.0)
    if tl > 3.7:
        lg = logo_arrae(560, ROJO_ARRAE); pegar(im, lg, 470, 470, pop(tl, 3.7))
        pegar(im, pastilla('No lo hicieron', 56, fondo=ROJO), 470, 640, pop(tl, 3.8))
    return im


def g_logos(tl, T):                   # "en Instagram, en TikTok, en Mercado Libre, en todos lados a la vez"
    im = fondo_grafico()
    if tl < 0.66: pegar(im, png('ig', w=420), 540, 450, lerp(0.85, 1, pop(tl, 0.16)) if tl > 0.16 else 0.85)
    elif tl < 1.14: pegar(im, png('tiktok', w=860), 540, 450, lerp(0.85, 1, pop(tl, 0.66)))
    elif tl < 1.74: pegar(im, png('ml_word', w=760), 540, 450, lerp(0.85, 1, pop(tl, 1.14)))
    else:
        L = [('ig', 230, 230, 260), ('amazon', 330, 760, 230), ('tiktok_glyph', 210, 820, 520), ('facebook', 210, 300, 560), ('ml_word', 380, 560, 680),
             ('whatsapp', 200, 560, 420), ('youtube', 240, 170, 400), ('shopify', 330, 820, 360), ('ig', 150, 960, 220), ('tiktok', 380, 300, 760)]
        for k, (n, w, x, y) in enumerate(L):
            t0 = 1.74 + k * 0.09
            if tl > t0: pegar(im, png(n, w=w), x, y, pop(tl, t0, 0.12))
    return im


def g_caminos(tl, T):                 # "Pero no todo canal que vende te sirve" (camino que vende una vez y termina)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, emoji('🛍️', 220), 170, 470, pop(tl, 0.0))
    pegar(im, pastilla('Tu marca', 44, fondo=TINTA), 170, 640, pop(tl, 0.1))
    p = ease((tl - 0.2) / 0.7)
    if p > 0:
        a, b = (300, 430), (870, 250)
        d.line([a, (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)], fill=TINTA, width=28)
        if p >= 1: d.ellipse([b[0] - 52, b[1] - 52, b[0] + 52, b[1] + 52], fill=ROJO)
    if tl > 1.10: pegar(im, pastilla('Vende una vez', 64, fondo=ROJO), 700, 390, pop(tl, 1.10))
    q = ease((tl - 0.5) / 0.6)
    if q > 0:
        for k in range(int(9 * q)):
            x0 = 300 + k * 64; d.line([(x0, 520 + k * 16), (x0 + 38, 520 + (k + 0.6) * 16)], fill=GRIS_C, width=24)
    if tl > 1.44: pegar(im, pastilla('¿Te sirve?', 60, fondo=TINTA), 700, 690, pop(tl, 1.44))
    return im


def g_vuelve(tl, T):                  # "...el que hace que tu cliente vuelva solito" (el camino que forma un circulo)
    im = fondo_grafico(); d = ImageDraw.Draw(im); cx, cy, r = 540, 440, 230
    p = ease(tl / 0.6)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 340 * p, fill=VERDE_B, width=30)
    if p >= 1:
        ang = math.radians(-90 + 340); ex, ey = cx + r * math.cos(ang), cy + r * math.sin(ang)
        d.polygon([(ex - 10, ey - 50), (ex + 50, ey + 6), (ex - 14, ey + 46)], fill=VERDE_B)
    ang = math.radians(-90 + (tl * 300) % 360)
    pegar(im, _persona(TINTA, 120), cx + r * math.cos(ang), cy + r * math.sin(ang), 1.0)
    pegar(im, emoji('🛍️', 150), cx, cy, pop(tl, 0.1))
    if tl > 0.90: pegar(im, pastilla('El cliente vuelve', 58, fondo=VERDE_B), 540, 710, pop(tl, 0.90))
    return im


# ------------------------------------------------------------ etiquetas encima de videos
def etiqueta_baja(texto, t0=0.0, cy=190, tam=60, circulo=False):
    """Pastilla con una flecha roja hacia abajo (o un circulo tachado): "Ticket bajo", "Margen bajo", "Casi nadie vuelve"."""
    def f(pil, tl, T):
        if tl < t0: return
        k = lerp(0.86, 1, pop(tl, t0)); p = pastilla(texto, tam, fondo=TINTA); pegar(pil, p, 480, cy, k)
        d = ImageDraw.Draw(pil); x = 480 + p.width / 2 + 70
        if circulo:
            d.arc([x - 50, cy - 50, x + 50, cy + 50], 20, 320, fill=(255, 255, 255), width=14); d.line([(x - 60, cy + 60), (x + 60, cy - 60)], fill=ROJO, width=16)
        else:
            q = ease((tl - t0 - 0.1) / 0.25); flecha_recta(d, (x, cy - 60), (x, cy - 60 + 130 * q), q, color=ROJO, ancho=20)
    f.caja_titulo = (100, cy - 70, 980, cy + 70)
    return f


def badge_tiktok_shop(t0=0.0, cy=290):
    def f(pil, tl, T):
        if tl < t0: return
        c = Image.new('RGBA', (560, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([0, 0, 559, 169], radius=85, fill=(255, 255, 255, 255))
        g = png('tiktok_glyph', w=110); c.paste(g, (50, 30), g)
        d.text((340, 85), 'TikTok Shop', font=font(64), fill=TINTA + (255,), anchor='mm')
        pegar(pil, c, 540, cy, lerp(0.85, 1, pop(tl, t0)))
    f.caja_titulo = (260, cy - 90, 820, cy + 90)
    return f


def logo_arriba(cy=200):
    def f(pil, tl, T):
        c = Image.new('RGBA', (520, 170), ROJO_ARRAE + (255,)); m = Image.new('L', c.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, 519, 169], radius=40, fill=255)
        lg = logo_arrae(400); c.paste(lg, (60, 85 - lg.height // 2), lg); pil.paste(c, (540 - 260, cy - 85), m)
    f.caja_titulo = (280, cy - 85, 800, cy + 85)
    return f


# ------------------------------------------------------------ nota de Forbes como tarjeta (frase_movil.js: 360 px CSS, 3 px por px CSS)
class Nota:
    """Ventana de la captura ampliada en una tarjeta de 1040x560 en y 180, sobre un fondo real nitido y oscurecido.
    v0 / v1 = (centro x, centro y, ancho) de la ventana en px de la captura; las marcas van en px de la captura."""
    CX, CY, CW, CH = 20, 180, 1040, 560

    def __init__(self, png_, v0, v1, marcas, fondo, dur_mov=0.6, t_mov=0.0, medio=None):
        self.im = np.asarray(Image.open(png_).convert('RGB')); self.v0, self.v1 = v0, v1 or v0; self.marcas = list(marcas)
        self.fondo = fondo; self.dur_mov = dur_mov; self.t_mov = t_mov

    def _vista(self, tl):
        p = ease((tl - self.t_mov) / self.dur_mov) if self.dur_mov else 0
        return [lerp(a, b, p) for a, b in zip(self.v0, self.v1)]

    def frame(self, tl, T):
        cx, cy, w = self._vista(tl); s = self.CW / w; x0, y0 = cx - w / 2, cy - (self.CH / s) / 2
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        card = cv2.warpAffine(self.im, M, (self.CW, self.CH), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))
        out = self.fondo.copy(); pil = Image.fromarray(out); d = ImageDraw.Draw(pil)
        d.rounded_rectangle([self.CX - 10, self.CY - 10, self.CX + self.CW + 9, self.CY + self.CH + 9], radius=28, fill=(255, 255, 255))
        out = np.asarray(pil).copy(); out[self.CY:self.CY + self.CH, self.CX:self.CX + self.CW] = card
        return out, (x0, y0, s)

    def a_pantalla(self, rect, tr):
        x0, y0, s = tr; x, y, w, h = rect
        return ((x - x0) * s + self.CX, (y - y0) * s + self.CY, w * s, h * s)


FBM = json.load(open(f'{A}/capm/fbmeta.json'))
C3 = lambda r: tuple(v * 3 for v in r)                                   # rect CSS de frase_movil.js -> px de la captura
F_100 = C3(FBM['t'][0])                                                  # "US$ 100 millones" (medido por la pagina; revisado en la hoja)
cen = lambda r: (r[0] + r[2] / 2, r[1] + r[3] / 2)
_fn = cuadro('1115288694234982', 15.5); _fn.paste(_fn.crop((0, 1330, W, 1490)).filter(ImageFilter.GaussianBlur(30)), (0, 1330))   # sin su subtitulo quemado
FONDO_N = (np.asarray(_fn).astype(np.float32) * 0.62).astype(np.uint8)        # anuncio: la bolsa abierta con las gomitas

# ------------------------------------------------------------ zonas (px de pantalla) medidas sobre cuadros con grilla (rev/f*.jpg)
FUND_REC = (520, 924, 60, 356)                       # 1583930306703402: la pareja arriba (caras en y 290-670), sin el rotulo "Reacting to..."
FUND_Z = [(0, 0, 1080, 215), (0, 1220, 1080, 240)]   # resto del rotulo de arriba y el subtitulo quemado
PAR_REC = (520, 924, 40, 356)                        # 3587797331395661: igual, la otra charla de los dos
PAR_Z = [(0, 0, 1080, 230), (0, 1000, 1080, 480)]    # rotulo "Reacting to TONE..." + la bolsa con el logo y el subtitulo

# ------------------------------------------------------------ tomas
toma('01', 0.00, 1.16, cz('1583930306703402', 4.5, 's4.5: Siff y Nish juntos', FUND_Z, recorte=FUND_REC), GAB,
     T_(['Lo apostaron todo'], 150, 70, t0=-1.0, clave={'todo'}))                                                    # "Estaban comprometidos"
toma('02', 1.16, 2.08, foto(f'{A}/cap/covid_sign.jpg', (0, 0, W), (30, 50, W - 60), 'commons.wikimedia.org: cartel COVID-19 en Toronto, marzo 2020', ancla=(0.42, 0.5)), GAB,
     T_(['2020'], 190, 90, t0=0.0))                                                                                   # "y en plena pandemia"
toma('03', 2.08, 3.90, Grafico(g_boda), GAB)                                                                          # "se gastaron la plata de la boda"
S[-1]['fuentes'] = ['grafico: sobre de la boda']
toma('04', 3.90, 4.82, cz('1588672666360877', 5.5, 's5.5: gomitas en la mano, sin marca', []), GAB)               # "en un suplemento"
toma('05', 4.82, 7.54, Grafico(g_apto), GAB)                                                                          # "apartamento de 37 m2"
S[-1]['fuentes'] = ['grafico: plano de 37 m2']
toma('06', 7.54, 8.26, foto(f'{A}/cap/cn_tower.jpg', (0, 0, W), (40, 60, W - 80), 'commons.wikimedia.org: torre CN, Toronto', ancla=(0.5, 0.2)), GAB,
     T_(['Toronto'], 190, 80, t0=0.0))                                                                                # "en Toronto"
toma('07', 8.26, 10.60, cz('1796657248298422', 25.0, 's25: Siff hablando; caja con el logo y subtitulo desenfocados', [(260, 1220, 540, 700)]), GAB,
     T_(['Siff Haider'], 190, 70, t0=0.0))                                                                            # "La fundadora desde nina..."
# v02 (Gabriel, web 2026-11-30: "dos b-rolls, uno tosiendo y despues otro de una radiografia con una costilla rota")
def ilus(pil, tl, T):
    d = ImageDraw.Draw(pil); s_ = 'IMAGEN ILUSTRATIVA'; f = font(26, 'SemiBold'); w = f.getlength(s_)
    d.rounded_rectangle([W - w - 52, 26, W - 22, 70], 12, fill=(0, 0, 0)); d.text((W - 37, 48), s_, font=f, fill=(255, 255, 255), anchor='rm')
toma('08', 10.60, 12.50, cz('1130792392553401', 14.0, 's14: hombre tosiendo en el puno (anuncio sobre asma); texto del anuncio desenfocado', [(0, 1180, 1080, 420)]), GAB,
     varios(ilus, T_(['De tanto toser'], 190, 70, t0=0.0)))                                                       # "de tanto toser"
toma('08b', 12.50, 13.68, foto(f'{A}/cap/costilla_rx.jpg', (0, 0, W), (60, 110, W - 120), 'commons.wikimedia.org: Fracturedribsmarked.jpg (CC BY-SA 3.0), radiografia con la fractura marcada', ancla=(0.82, 0.5)), GAB,
     varios(ilus, T_(['Costilla fracturada'], 190, 70, t0=0.0)))                                                 # "se fracturo una costilla"
toma('09', 13.68, 16.10, cz('1155208260286613', 12.0, 's12: Siff hablando y Nish detras; cajas con el logo desenfocadas', [(0, 1330, 1080, 590)]), GAB)   # "Ella no entendia..."
toma('10', 16.10, 18.16, Grafico(g_quejas), GAB)                                                                      # "los problemas de los que todos nos quejamos"
S[-1]['fuentes'] = ['grafico: quejas']
toma('11', 18.16, 19.86, cz('2592230621223841', 4.6, 's4.6: la bolsa de Bloat; rotulo con promesa, logo y beneficios de la etiqueta desenfocados', [(0, 620, 1080, 260), (420, 1110, 260, 100), (300, 1285, 480, 170)]), GAB)   # "un producto para la digestion"
toma('12', 19.86, 20.96, Grafico(g_anuncio), GAB)                                                                     # "en vez de pagar anuncios"
S[-1]['fuentes'] = ['grafico: anuncio tachado']
toma('13', 20.96, 22.36, foto(f'{A}/cap/siff_forbes.jpg', (0, 0, W), (40, 70, W - 80), 'forbesargentina.com: foto de Siff Haider', ancla=(0.62, 0.3)), GAB)   # "hicieron lo que casi nadie hace"
toma('14', 22.36, 24.42, Serie([(0.00, cz('1144146098332021', 0.6, 's0.6: el bolso de regalo; rotulo y logo desenfocados', [(380, 1150, 560, 300)])),    # "a amigos"
                                (1.02, cz('29259797737014252', 1.0, 's1: la caja que le llego a una creadora; cajas desenfocadas', [(0, 1480, 1080, 440)]))]), GAB)   # "y a algunos influencers"
toma('15', 24.42, 25.52, Grafico(g_nota), GAB)                                                                        # "con una nota escrita a mano"
S[-1]['fuentes'] = ['grafico: nota escrita a mano']
toma('16', 25.52, 26.76, Grafico(g_foto), GAB)                                                                        # "y una foto de los dos"
S[-1]['fuentes'] = ['anuncio-video:1018862344535756 (s12: foto de Siff y Nish, impresa)']
toma('17', 26.76, 28.30, cz('1486398193120545', 6.0, 's6: abre el paquete; logo desenfocado', [(560, 560, 420, 200)]), GAB)   # "Y tenia un mensaje muy especial"
toma('18', 28.30, 29.82, Grafico(g_cambio), GAB)                                                                      # "No tienes que hacer nada a cambio"
S[-1]['fuentes'] = ['grafico: tarjeta "no tienes que hacer nada a cambio"']
toma('19', 29.82, 32.44, Grafico(g_publica), GAB)                                                                     # "Una persona cercana... lo publico"
S[-1]['fuentes'] = ['grafico: publicacion con me gusta (foto anuncio-imagen:2815222345516186)']
toma('20', 32.44, 33.54, cz('1450720093707803', 14.5, 's14.5: prepara su bebida; caja con el logo desenfocada', [(160, 1180, 300, 320)]), GAB)   # "Con eso nomas lograron vender"
toma('21', 33.54, 36.84, Grafico(g_barras), GAB)                                                                      # 4 mil / 8 mil / 40 mil
S[-1]['fuentes'] = ['grafico: barras de ventas']
toma('21b', 36.84, 37.62, clip('1606806057665110', 0.3, nombre='anuncio-video:1606806057665110 (s0.3: la fabrica de gomitas, sin logo)'), GAB)   # "y al octavo mes" (v01b: corta el grafico)
toma('21c', 37.62, 38.86, Grafico(lambda tl, T: g_barras(tl + 4.08, T)), GAB)                                     # "ya iban por un millon"
S[-1]['fuentes'] = ['grafico: barras de ventas (el millon)']
toma('22', 38.86, 39.92, Grafico(g_logo), GAB)                                                                        # "La marca se llama Arrae"
S[-1]['fuentes'] = ['logo de Arrae (anuncio-imagen:1144146098332021)']
toma('23', 39.92, 41.68, Nota(f'{A}/capm/fb_t.png', (540, cen(F_100)[1] - 60, 1060), (540, cen(F_100)[1] - 20, 1040), [('caja', F_100, 0.25)], FONDO_N), GAB,
     contador_toma(100, 0.82, cy=1170, sufijo=' millones', tam=84))                                                  # "y hoy pasa los 100 millones de dolares"
S[-1]['fuentes'] = ['forbesargentina.com: US$ 100 millones', 'anuncio-video:1115288694234982 (s15.5, fondo)']
toma('24', 41.68, 42.84, cz('3587797331395661', 8.6, 's8.6: Siff y Nish', PAR_Z, recorte=PAR_REC), GAB,
     T_(['Sin inversionistas'], 190, 70, t0=0.0))                                                                     # "sin inversionistas"
toma('25', 42.84, 44.46, clip('1410893531024601', 40.0, nombre='anuncio-video:1410893531024601 (s40: creadora con TONE)'), GAB,
     badge_tiktok_shop(0.92))                                                                                         # "llegaron a TikTok Shop"
toma('26', 44.46, 47.12, Grafico(g_numero1), GAB)                                                                     # "la marca de suplementos que mas vendia ahi"
S[-1]['fuentes'] = ['grafico: #1 en TikTok Shop']
toma('27', 47.12, 49.38, Serie([(0.00, clip('3381004575431720', 30.0, nombre='anuncio-video:3381004575431720 (s30: creadora con la bolsa)')),
                                (1.14, clip('1804883014057098', 29.0, nombre='anuncio-video:1804883014057098 (s29: clienta con el frasco)'))]), GAB,
     varios(contador_toma(1000000, 0.0, cy=290, dur=0.5, tam=110), entre(1.14, 9, T_(['en 1 semana'], 470, 66))))   # "Un millon de dolares en solo una semana"
toma('28', 49.38, 53.74, Grafico(g_canal), GAB)                                                                       # "canal principal... pero ellos no lo hicieron"
S[-1]['fuentes'] = ['grafico: TikTok canal principal']
toma('29', 53.74, 54.54, clip('4730099307219471', 10.0, nombre='anuncio-video:4730099307219471 (s10: bebida)'), GAB, etiqueta_baja('Ticket bajo', 0.1))
toma('30', 54.54, 55.42, clip('1409230434425703', 8.0, nombre='anuncio-video:1409230434425703 (s8: corta el sobre)'), GAB, etiqueta_baja('Margen bajo', 0.0))
toma('31', 55.42, 56.88, clip('1030125323433107', 15.0, nombre='anuncio-video:1030125323433107 (s15: clienta con el frasco)'), GAB, etiqueta_baja('Casi nadie vuelve', 0.2, circulo=True))
toma('32', 56.88, 59.16, clip('30236390272629707', 10.5, nombre='anuncio-video:30236390272629707 (s10: las cajas de Arrae)'), GAB)   # "tu marca tiene que estar"
toma('33', 59.16, 61.82, Grafico(g_logos), GAB)                                                                       # Instagram, TikTok, Mercado Libre, todos lados
S[-1]['fuentes'] = ['commons.wikimedia.org: logos de Instagram, TikTok, Mercado Libre, Amazon, Facebook, WhatsApp, YouTube, Shopify']
toma('33b', 61.82, 62.68, clip('1292928849686970', 28.4, nombre='anuncio-video:1292928849686970 (s28: clienta con su sobre de Arrae)'), GAB)   # "Pero no todo canal" (v01b: corta los graficos)
toma('34', 62.68, 63.82, Grafico(lambda tl, T: g_caminos(tl + 0.86, T)), GAB)                                     # "que vende te sirve"
S[-1]['fuentes'] = ['grafico: camino que vende una vez']
toma('35', 63.82, 65.62, clip('4454208674842847', 45.0, nombre='anuncio-video:4454208674842847 (s45: clienta en su cocina)'), GAB)   # "te conviene mucho mas centrarte"
toma('36', 65.62, 67.44, Grafico(g_vuelve), GAB)                                                                      # "que tu cliente vuelva solito"
S[-1]['fuentes'] = ['grafico: el cliente vuelve']
toma('37', 67.44, 70.44, Serie([(0.0, clip('2219919382293378', 5.7, nombre='anuncio-video:2219919382293378 (s5.7)')),
                                (0.5, clip('1667222598748310', 37.0, nombre='anuncio-video:1667222598748310 (s37)')),
                                (1.0, clip('1077564085317108', 20.5, nombre='anuncio-video:1077564085317108 (s20)')),
                                (1.5, clip('1853225802564720', 13.2, nombre='anuncio-video:1853225802564720 (s13)')),
                                (2.0, clip('1520225566815245', 9.0, nombre='anuncio-video:1520225566815245 (s9)')),
                                (2.5, clip('1383834670304336', 21.8, nombre='anuncio-video:1383834670304336 (s21)'))]), GAB,
     tarjeta_seguir(t0=0.1, cy=470, toque=1.2))   # rafaga de clientas
toma('38', 70.44, 72.53, cz('1583930306703402', 6.5, 's6.5: Siff y Nish (cierre: vuelve la portada)', FUND_Z, recorte=FUND_REC), GAB,
     varios(logo_arriba(200), tarjeta_seguir(t0=-2.9, cy=470, toque=1.2)))   # la tarjeta ya entro en la toma 37 ('Sigueme')
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {'anuncio-video:1583930306703402': 'el cierre vuelve a la portada (regla 10 de la guia)'}

GUION = [
 'Estaban *comprometidos', 'y en plena *pandemia', 'se gastaron la plata', 'de la *boda', 'en un *suplemento',
 'Pensaron la marca', 'desde un *apartamento', 'de 37 metros *cuadrados', 'en *Toronto',
 'La *fundadora', 'desde niña había sufrido', 'por las defensas *bajas', 'y a los 20 *años', 'de tanto *toser', 'se fracturó una *costilla',
 'Ella no *entendía', 'cómo era posible', 'que no existiera una *marca', 'para los *problemas', 'que todos nos *quejamos',
 'Comenzaron con un *producto', 'para la *digestión', 'y en vez de pagar *anuncios', 'hicieron lo que', 'casi nadie *hace',
 'Se lo mandaron a *amigos', 'y a algunos *influencers', 'con una nota escrita a *mano', 'y una foto de los *dos',
 'Y tenía un mensaje', 'muy *especial', 'No tienes que hacer', 'nada a *cambio',
 'Una persona *cercana', 'con muchos *seguidores', 'lo *publicó',
 'Con eso nomás', 'lograron *vender', '4 mil *dólares', 'ese mes,', 'el siguiente 8 mil,', 'después 40 mil', 'y al octavo *mes', 'ya iban por un *millón',
 'La marca se llama *Arrae', 'y hoy pasa los', '100 *millones', 'de dólares', 'sin *inversionistas',
 'Después de eso llegaron', 'a TikTok *Shop', 'y se volvieron', 'la marca de *suplementos', 'que más vendía *ahí',
 'Un millón de *dólares', 'en solo una *semana',
 'Con esos números', 'cualquier *marca', 'tomaría *TikTok', 'como su canal *principal', 'pero ellos no lo *hicieron',
 'El ticket era *bajo', 'ganaban muy *poco', 'y casi nadie volvía', 'a *comprar',
 'Y seguramente tú sientes', 'que tu marca tiene que estar', 'en Instagram, en *TikTok', 'en Mercado *Libre', 'en todos lados a la *vez',
 'Pero no todo canal', 'que vende te *sirve',
 'Te conviene mucho *más', 'centrarte en el que hace', 'que tu cliente', 'vuelva *solito',
 '*Sígueme', 'si quieres aprender', 'de las marcas que logran *fidelizar', 'a sus *clientes', 'en vez de pagar por clientes', 'que *desaparecen',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal48.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
