"""Video 63 v02 · graficos propios (Happy V, "Lo que nadie se atrevía a decir").
Gabriel, 2026-12-15: "las representaciones están flojas, tenemos que mejorarlas todas". Cada grafico es ahora un OBJETO o
una PANTALLA reconocible con fotos reales que se mueve (nada de palabras sueltas ni numeros que repiten el subtitulo):
- g_anuncio (mitad de arriba, 'DIV'): una publicacion patrocinada de Instagram con la foto de Daniella que se rechaza.
- g_notificaciones (pantalla completa, 'C'): pantalla bloqueada; llegan de a una las notificaciones de Instagram, Facebook y
  TikTok con el anuncio rechazado (logos reales).
- g_puertas (pantalla completa, 'C'): tres puertas con la foto de una influencer del rubro adentro; se cierran una tras otra.
- g_dms (mitad de abajo, 'ARR'): la bandeja de mensajes directos de Instagram; los mensajes de mujeres (caras de anuncios
  reales de clientas) llegan de a uno arriba de la lista.
Pantalla completa: lo importante entre y 100 y 890 (los subtitulos van en ~930-1040 y su cabeza desde y 1300).
Mitad 'DIV' (1080x960, arriba): libre y 830-960. Mitad 'ARR' (abajo): libre y 0-130. Sin cajas negras, sin emojis,
sin iconos dibujados, sin "Fuente". Nada de la marca (todo esto pasa antes de la revelacion de 46,52 s)."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from render_verde import W, H, ROJO, TINTA, font, ease, lerp

PH = 960
AZUL = (0, 149, 246)
GRIS = (142, 142, 147)
GRIS_C = (219, 219, 222)


def _ease(x): return ease(min(1.0, max(0.0, x)))


def cubrir_img(im, w, h, ancla=(0.5, 0.5)):
    """La imagen cubre w x h (recorta lo que sobra alrededor de `ancla`)."""
    im = im.convert('RGB'); k = max(w / im.width, h / im.height)
    nw, nh = int(math.ceil(im.width * k)), int(math.ceil(im.height * k))
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int((nw - w) * ancla[0]); y0 = int((nh - h) * ancla[1])
    return im.crop((x0, y0, x0 + w, y0 + h))


def mascara_red(w, h, r):
    m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def circulo(im, d):
    im = cubrir_img(im, d, d)
    m = Image.new('L', (d * 3, d * 3), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=255)
    c = im.convert('RGBA'); c.putalpha(m.resize((d, d), Image.LANCZOS)); return c


def sombra(capa, rad=18, op=70, dy=10):
    """Capa RGBA -> capa mas grande con sombra suave debajo (margen 2*rad)."""
    m = 2 * rad; out = Image.new('RGBA', (capa.width + 2 * m, capa.height + 2 * m), (0, 0, 0, 0))
    a = capa.split()[3].point(lambda v: v * op // 255)
    sh = Image.new('RGBA', capa.size, (0, 0, 0, 255)); sh.putalpha(a)
    tmp = Image.new('RGBA', out.size, (0, 0, 0, 0)); tmp.paste(sh, (m, m + dy)); tmp = tmp.filter(ImageFilter.GaussianBlur(rad))
    out.alpha_composite(tmp); out.alpha_composite(capa, (m, m)); return out, m


def fondo_claro(h=H):
    """Fondo claro liso con un degrade muy suave (no compite con la pieza del centro)."""
    y = np.linspace(0, 1, h)[:, None, None]
    a = np.array([246, 245, 242], np.float32); b = np.array([232, 230, 226], np.float32)
    arr = (a * (1 - y) + b * y).repeat(W, 1).astype(np.uint8)
    return Image.fromarray(arr)


# ------------------------------------------------------------------ 1 · anuncio patrocinado que se rechaza
def g_anuncio(foto, nombre='Daniella Levy', t_rechazo=1.02, panel=True):
    """Publicacion patrocinada de Instagram (foto real de Daniella a camara). En t_rechazo ("no podían") la publicacion se
    sacude, la foto se apaga a gris y entra la franja roja de anuncio rechazado; el boton "Más información" queda gris.
    panel=True: mitad de arriba ('DIV', 1080x960, la publicacion entera entre y 56 y 790); False: pantalla completa."""
    CW, HEAD, IMG_H, CTA = (700, 94, 566, 74) if panel else (820, 104, 660, 80)
    Y_TOP = 56 if panel else 92
    foto_c = cubrir_img(foto, CW, IMG_H, ancla=(0.5, 0.35))
    gris = ImageOps.grayscale(foto_c).convert('RGB')
    gris = Image.blend(gris, Image.new('RGB', gris.size, (40, 40, 44)), 0.35)
    avatar = circulo(foto.crop((200, 140, 460, 400)), 64)
    base = fondo_claro(PH if panel else H)

    def tarjeta(k_gris, k_franja):
        c = Image.new('RGBA', (CW, HEAD + IMG_H + CTA), (255, 255, 255, 255)); d = ImageDraw.Draw(c)
        c.alpha_composite(avatar, (24, (HEAD - 64) // 2))
        d.text((104, 34), nombre, font=font(32, 'SemiBold'), fill=TINTA, anchor='lm')
        d.text((104, 70), 'Publicidad', font=font(26, 'Regular'), fill=GRIS, anchor='lm')
        for i in range(3): d.ellipse((CW - 64 + i * 14, 46, CW - 56 + i * 14, 54), fill=TINTA)
        im = foto_c if k_gris <= 0 else Image.blend(foto_c, gris, k_gris)
        c.paste(im, (0, HEAD))
        if k_franja > 0:                                   # franja roja que sube desde el borde de abajo de la foto
            fh = int(CW * 0.18); y1 = HEAD + IMG_H; y0 = int(y1 - fh * _ease(k_franja))
            fr = Image.new('RGBA', (CW, y1 - y0), ROJO + (240,)); df = ImageDraw.Draw(fr)
            df.text((34, int(fh * 0.36)), 'Anuncio rechazado', font=font(int(CW * 0.056), 'ExtraBold'), fill=(255, 255, 255), anchor='lm')
            df.text((34, int(fh * 0.74)), 'No cumple con nuestras políticas de publicidad', font=font(int(CW * 0.033), 'SemiBold'), fill=(255, 232, 232), anchor='lm')
            c.alpha_composite(fr, (0, y0))
        y = HEAD + IMG_H
        col = lerp(np.array((239, 239, 241)), np.array((246, 246, 247)), k_gris)
        d.rectangle((0, y, CW, y + CTA), fill=tuple(int(v) for v in col))
        tc = tuple(int(v) for v in lerp(np.array(TINTA), np.array((180, 180, 184)), k_gris))
        d.text((28, y + CTA // 2), 'Más información', font=font(30, 'SemiBold'), fill=tc, anchor='lm')
        d.line((CW - 48, y + CTA // 2 - 12, CW - 36, y + CTA // 2, CW - 48, y + CTA // 2 + 12), fill=tc, width=4)
        return Image.composite(c, Image.new('RGBA', c.size, (0, 0, 0, 0)), mascara_red(c.width, c.height, 28))

    def f(tl, T):
        im = base.copy().convert('RGBA')
        a = _ease(tl / 0.30); dy = int(46 * (1 - a))
        kr = (tl - t_rechazo) / 0.30
        c = tarjeta(_ease(kr) if kr > 0 else 0.0, (tl - t_rechazo - 0.12) / 0.28 if tl > t_rechazo + 0.12 else 0.0)
        c, m = sombra(c, 20, 60, 12)
        dx = 0
        if 0 <= tl - t_rechazo < 0.34:
            u = (tl - t_rechazo) / 0.34; dx = int(18 * math.sin(u * math.pi * 6) * (1 - u))
        if a < 1:
            c.putalpha(c.split()[3].point(lambda v: int(v * a)))
        im.alpha_composite(c, ((W - CW) // 2 - m + dx, Y_TOP - m + dy))
        return im.convert('RGB')
    return f


# ------------------------------------------------------------------ 2 · notificaciones en la pantalla bloqueada
def g_notificaciones(logos, llegadas=(0.22, 0.70, 1.22, 2.66), alto=H):
    """Pantalla bloqueada (fondo oscuro con degrade, hora grande). Las notificaciones entran arriba de a una (la nueva empuja
    a las otras hacia abajo, como en el telefono): Instagram, Facebook, TikTok y otra de Instagram. alto=H: pantalla completa
    ('C', las notificaciones entre y 402 y 850); alto=PH: mitad de arriba ('DIV')."""
    ig, fb, tt = [Image.open(p).convert('RGBA') for p in logos]

    def icono(im, negro=False):
        s = 84
        if negro:                                         # TikTok: la nota (silueta real del logo) blanca con sus bordes
            b = Image.new('RGBA', (s, s), (0, 0, 0, 255))   # cian y rojo, sobre el cuadrado negro
            al = im.getchannel('A').crop(im.getchannel('A').getbbox()); al.thumbnail((54, 54), Image.LANCZOS)
            ox, oy = (s - al.width) // 2, (s - al.height) // 2
            for col, dx in (((37, 244, 238, 255), -2), ((254, 44, 85, 255), 2), ((255, 255, 255, 255), 0)):
                capa = Image.new('RGBA', al.size, col); capa.putalpha(al); b.alpha_composite(capa, (ox + dx, oy + dx))
            im = b
        else:
            im = im.convert('RGBA').resize((s, s), Image.LANCZOS)
        im.putalpha(Image.fromarray(np.minimum(np.array(im.split()[3]), np.array(mascara_red(s, s, 20)))))
        return im
    NOTI = [(icono(ig), 'INSTAGRAM', 'Anuncio rechazado', 'Tu anuncio no cumple con nuestras políticas.'),
            (icono(fb), 'FACEBOOK', 'No se publicó tu anuncio', 'Menciona un tema que no está permitido.'),
            (icono(tt, negro=True), 'TIKTOK', 'Anuncio no aprobado', 'Tu anuncio infringe las normas de publicidad.'),
            (icono(ig), 'INSTAGRAM', 'Cuenta publicitaria restringida', 'Ya no puedes crear anuncios.')]
    NW, NH, GAP, Y0 = (940, 150, 18, 300) if alto == PH else (940, 142, 14, 402)

    def noti(i):
        ic, app, tit, txt = NOTI[i]
        c = Image.new('RGBA', (NW, NH), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((0, 0, NW - 1, NH - 1), 38, fill=(245, 245, 247, 236))
        c.alpha_composite(ic, (26, (NH - 84) // 2))
        e = NH / 150
        d.text((136, int(40 * e)), app, font=font(24, 'SemiBold'), fill=(120, 120, 126), anchor='lm')
        d.text((NW - 30, int(40 * e)), 'ahora', font=font(24, 'Regular'), fill=(120, 120, 126), anchor='rm')
        d.text((136, int(80 * e)), tit, font=font(33, 'Bold'), fill=TINTA, anchor='lm')
        d.text((136, int(117 * e)), txt, font=font(27, 'Regular'), fill=(60, 60, 66), anchor='lm')
        return c
    CAP = [noti(i) for i in range(len(NOTI))]
    y = np.linspace(0, 1, alto)[:, None, None]; x = np.linspace(0, 1, W)[None, :, None]
    a = np.array([22, 30, 66], np.float32); b = np.array([92, 52, 110], np.float32); c2 = np.array([16, 18, 30], np.float32)
    arr = a * (1 - y) + b * y * (0.6 + 0.4 * x); arr = arr * (1 - 0.25 * y) + c2 * 0.25 * y
    fondo = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(fondo)
    yf, yh = (70, 178) if alto == PH else (128, 252)
    d.text((W // 2, yf), 'martes, 14 de mayo', font=font(36, 'SemiBold'), fill=(235, 235, 245), anchor='mm')
    d.text((W // 2, yh), '9:41', font=font(176 if alto == PH else 190, 'SemiBold'), fill=(245, 245, 250), anchor='mm')

    def f(tl, T):
        im = fondo.copy().convert('RGBA')
        llegaron = [i for i, t in enumerate(llegadas) if tl >= t]
        for orden, i in enumerate(reversed(llegaron)):        # la mas nueva arriba
            t = tl - llegadas[i]
            if orden == 0:
                k = _ease(t / 0.30); yy = Y0 - 60 * (1 - k); al = k; esc = 0.94 + 0.06 * k
            else:
                tn = tl - llegadas[llegaron[-1]]                  # la llegada de la mas nueva empuja a las demas
                k = _ease(tn / 0.30)
                yy = Y0 + (orden - 1) * (NH + GAP) + (NH + GAP) * k; al = 1.0; esc = 1.0
                if orden >= 3: al = 1 - k                      # la cuarta se va por abajo
            if al <= 0.01: continue
            c = CAP[i]
            if esc != 1.0: c = c.resize((int(NW * esc), int(NH * esc)), Image.LANCZOS)
            if al < 1: c = c.copy(); c.putalpha(c.split()[3].point(lambda v: int(v * al)))
            im.alpha_composite(c, (int((W - c.width) / 2), int(yy + (NH - c.height) / 2)))
        return im.convert('RGB')
    return f


# ------------------------------------------------------------------ 3 · tres puertas que se cierran
def g_puertas(fotos, nombres, cierres=(0.74, 1.24, 1.74)):
    """Pasillo claro con tres puertas abiertas; adentro de cada una, la foto de una influencer del rubro (fotos reales de
    Wikimedia Commons). En cada t de `cierres` la hoja de madera gira y cierra esa puerta (golpe chico al llegar).
    fotos: [(Image, ancla)] ; nombres: textos chicos debajo de cada puerta."""
    DW, DH, MARCO = 300, 640, 16
    XS = [182, 540, 898]; YT = 150
    MADERA = (176, 132, 92); MADERA_O = (138, 98, 64); MADERA_C = (198, 156, 114)
    fotos_c = [cubrir_img(im, DW, DH, ancla=an) for im, an in fotos]
    base = fondo_claro()
    d = ImageDraw.Draw(base)
    d.rectangle((0, 862, W, H), fill=(214, 206, 194))                 # piso
    d.rectangle((0, 854, W, 866), fill=(198, 188, 174))                # zocalo
    for i, x in enumerate(XS):
        x0, y0 = x - DW // 2, YT
        d.rectangle((x0 - MARCO, y0 - MARCO, x0 + DW + MARCO, y0 + DH), fill=(252, 252, 250))   # marco blanco
        d.rectangle((x0 - MARCO, y0 - MARCO, x0 + DW + MARCO, y0 + DH), outline=(220, 218, 212), width=2)
        d.text((x, y0 + DH + 38), nombres[i], font=font(29, 'SemiBold'), fill=(70, 70, 76), anchor='mm')

    def hoja(w):
        h = Image.new('RGB', (max(2, w), DH), MADERA); dh = ImageDraw.Draw(h)
        if w > 40:
            m = max(6, int(w * 0.12))
            for (a, b) in ((0.07, 0.45), (0.52, 0.93)):
                dh.rectangle((m, int(DH * a), w - m, int(DH * b)), outline=MADERA_O, width=4)
                dh.rectangle((m + 4, int(DH * a) + 4, w - m - 4, int(DH * b) - 4), outline=MADERA_C, width=2)
            r = max(5, int(w * 0.05)); cx = w - int(w * 0.11); cy = int(DH * 0.5)
            dh.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 186, 120), outline=(150, 120, 70), width=2)
        return h

    def f(tl, T):
        im = base.copy()
        k0 = _ease(tl / 0.25)
        for i, x in enumerate(XS):
            x0, y0 = x - DW // 2, YT
            ph = fotos_c[i]
            if k0 < 1: ph = Image.blend(Image.new('RGB', ph.size, (252, 252, 250)), ph, k0)
            im.paste(ph, (x0, y0))
            u = (tl - cierres[i]) / 0.30
            k = _ease(u) if u > 0 else 0.0
            ancho = int(lerp(0.10, 1.0, k) * DW)              # la hoja gira sobre la bisagra izquierda
            sh = Image.new('L', (DW, DH), 0)
            if k < 1:                                          # sombra de la hoja sobre la foto
                ImageDraw.Draw(sh).rectangle((ancho, 0, min(DW, ancho + 40), DH), fill=int(90 * (1 - k)))
                sh = sh.filter(ImageFilter.GaussianBlur(14))
                im.paste((20, 16, 12), (x0, y0), sh)
            hj = hoja(ancho)
            if k < 1:                                          # la hoja abierta se ve en escorzo: mas oscura
                hj = Image.blend(hj, Image.new('RGB', hj.size, MADERA_O), 0.35 * (1 - k))
            im.paste(hj, (x0, y0))
            if 0 <= u - 1 < 0.25:                              # golpe chico al cerrar
                pass
        if k0 < 1: im = Image.blend(fondo_claro(), im, k0)
        return im
    return f


# ------------------------------------------------------------------ 4 · bandeja de mensajes directos de Instagram
def g_dms(avatares, mensajes, cada=0.45, t1=0.10):
    """Bandeja de mensajes de Instagram (modo claro). Los mensajes llegan de a uno ARRIBA de la lista (la fila nueva baja las
    otras), en negrita con el punto azul de no leido. avatares: [Image] (caras de clientas de anuncios reales);
    mensajes: [(usuario, texto)]. Panel 1080x960 para 'ARR' (la franja de arriba, 0-130, queda para el subtitulo)."""
    RH, Y0, AV = 150, 262, 112
    avs = [circulo(a, AV) for a in avatares]
    base = Image.new('RGB', (W, PH), (255, 255, 255)); d = ImageDraw.Draw(base)
    d.text((54, 196), 'Mensajes', font=font(44, 'Bold'), fill=TINTA, anchor='lm')
    d.text((W - 54, 196), 'Solicitudes', font=font(34, 'SemiBold'), fill=AZUL, anchor='rm')
    d.line((0, 244, W, 244), fill=(236, 236, 238), width=2)

    def fila(i, nuevo):
        c = Image.new('RGBA', (W, RH), (255, 255, 255, 0)); dd = ImageDraw.Draw(c)
        c.alpha_composite(avs[i % len(avs)], (54, (RH - AV) // 2))
        u, txt = mensajes[i]
        dd.text((196, 52), u, font=font(33, 'SemiBold' if nuevo else 'Regular'), fill=TINTA, anchor='lm')
        dd.text((196, 98), txt + '  ·  ahora', font=font(30, 'Bold' if nuevo else 'Regular'), fill=TINTA if nuevo else GRIS, anchor='lm')
        if nuevo: dd.ellipse((W - 74, RH // 2 - 10, W - 54, RH // 2 + 10), fill=AZUL)
        return c
    FN = [fila(i, True) for i in range(len(mensajes))]
    llegadas = [t1 + i * cada for i in range(len(mensajes))]

    def f(tl, T):
        im = base.copy().convert('RGBA')
        n = sum(1 for t in llegadas if tl >= t)
        if n:
            tn = tl - llegadas[n - 1]; k = _ease(tn / 0.24)
            for orden in range(n):                              # orden 0 = la mas nueva (arriba)
                i = n - 1 - orden
                y = Y0 + (orden - 1 + k) * RH if orden > 0 else Y0 - RH * 0.35 * (1 - k)
                if y > PH: continue
                c = FN[i]
                if orden == 0:
                    if k < 1: c = c.copy(); c.putalpha(c.split()[3].point(lambda v: int(v * k)))
                    hl = Image.new('RGBA', (W, RH), (0, 149, 246, int(34 * max(0.0, 1 - tn / 0.9))))
                    im.alpha_composite(hl, (0, int(y)))
                im.alpha_composite(c, (0, int(y)))
        return im.convert('RGB')
    return f
