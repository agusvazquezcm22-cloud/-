"""Palabras grandes DETRAS de Gabriel (video 60; estilo de la referencia del 60: el texto pasa por detras de su cabeza).
Segmenta a la persona en el cuadro ya compuesto (MediaPipe "selfie_segmenter", Apache 2.0, modelos/selfie_segmenter.tflite;
necesita `pip install mediapipe` y libEGL: `apt-get install -y libegl1 libgles2`) y dibuja el texto entre el fondo y el.
Se usa como `texto` de una toma 'GABZ': corre antes que los subtitulos, que quedan encima.

    toma(..., 'GABZ', detras([('SEÑAL', 0.10, 'b', 150), ('1', 0.18, 'v', 640)]))

Cada linea: (texto, tl en que aparece, color 'b' blanco / 'v' verde, tamano). Las lineas se apilan hacia arriba y la ultima
queda a la altura de la coronilla (su cabeza tapa la parte de abajo de esa linea). La altura se mide una vez por toma."""
import os
import numpy as np
import cv2
from PIL import Image, ImageDraw
from render_verde import W, H, font, ease, VERDE

MOD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelos', 'selfie_segmenter.tflite')
_seg = [None]


def _segmentador():
    if _seg[0] is None:
        from mediapipe.tasks.python import vision, BaseOptions
        op = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=MOD), running_mode=vision.RunningMode.IMAGE,
                                          output_confidence_masks=True, output_category_mask=False)
        _seg[0] = vision.ImageSegmenter.create_from_options(op)
    return _seg[0]


def persona(rgb):
    """Mascara 0..1 (float32, H x W) de la persona en un cuadro RGB."""
    import mediapipe as mp
    h, w = rgb.shape[:2]
    sm = np.ascontiguousarray(cv2.resize(rgb, (w // 2, h // 2), interpolation=cv2.INTER_AREA))
    m = _segmentador().segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=sm)).confidence_masks[0].numpy_view()
    m = cv2.resize(np.squeeze(np.asarray(m, np.float32)), (w, h), interpolation=cv2.INTER_LINEAR)
    m = np.clip((m - 0.3) / 0.4, 0.0, 1.0)
    return cv2.GaussianBlur(m, (0, 0), 1.2)


COLORES = {'b': (250, 248, 242), 'v': VERDE}


def _coronilla(m):
    """Fila de arriba de su cabeza (la persona en el tercio central)."""
    c = m[:, W // 3: 2 * W // 3] > 0.5
    filas = np.where(c.sum(1) > 25)[0]
    return int(filas[0]) if len(filas) else int(H * 0.30)


def detras(lineas, entra=0.20, deriva=0.035, solape=0.30, y_min=150, brillo=0.0):
    """Lineas grandes detras de el. solape = cuanto de la ultima linea queda tapado por su cabeza (0..1 de su alto).
    brillo (61 v04): resplandor verde de las lineas verdes ('screen', tambien por detras de el), como las claves con SUB['brillo']."""
    est = {}

    def f(pil, tl, T):
        fr = np.asarray(pil).copy()
        m = persona(fr)
        if 'y' not in est:
            est['y'] = _coronilla(m)
        # capa de texto (centrada), apilada hacia arriba desde la coronilla
        capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
        sombra = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sombra)
        verde = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(verde)
        medidas = []
        for s, t0, col, tam in lineas:
            fnt = font(tam)
            while fnt.getlength(s) > W - 70 and tam > 60:
                tam = int(tam * 0.94); fnt = font(tam)
            a, b = fnt.getbbox(s)[1], fnt.getbbox(s)[3]
            medidas.append((s, t0, col, fnt, b - a, a))
        y_base = est['y'] + int(medidas[-1][4] * solape)          # borde de abajo de la ultima linea
        alto = sum(x[4] for x in medidas) + 18 * (len(medidas) - 1)
        if 'k' not in est:                                         # si no entra arriba de su cabeza, se achica todo (hasta 55 %)
            est['k'] = min(1.0, max(0.55, (y_base - y_min) / max(alto, 1)))
        if est['k'] < 1.0:
            medidas = [(s, t0, col, font(max(40, int(fnt.size * est['k']))), int(h_ * est['k']), a) for s, t0, col, fnt, h_, a in medidas]
            y_base = est['y'] + int(medidas[-1][4] * solape)
            alto = sum(x[4] for x in medidas) + 18 * (len(medidas) - 1)
        y_base = max(y_base, y_min + alto)
        esc = 1.0 + deriva * min(1.0, tl / max(T, 0.01))
        y = y_base
        for s, t0, col, fnt, h_, a in reversed(medidas):
            y_top = y - h_
            if tl >= t0:
                p = ease(min(1.0, (tl - t0) / entra))
                al = int(255 * p); dy = int(40 * (1 - p))
                cy = y_top + h_ / 2 + dy
                ds.text((W / 2, cy), s, font=fnt, fill=int(150 * p), anchor='mm')
                c = COLORES.get(col, col)
                d.text((W / 2, cy), s, font=fnt, fill=c + (al,), anchor='mm')
                if brillo and col == 'v': dv.text((W / 2, cy), s, font=fnt, fill=al, anchor='mm')
            y = y_top - 18
        if esc != 1.0:                                              # deriva lenta (se agranda apenas), anclada en su cabeza
            cx, cy = W / 2, y_base
            A = (1 / esc, 0, cx - cx / esc, 0, 1 / esc, cy - cy / esc)
            capa = capa.transform((W, H), Image.AFFINE, A, resample=Image.BILINEAR)
            sombra = sombra.transform((W, H), Image.AFFINE, A, resample=Image.BILINEAR)
            if brillo: verde = verde.transform((W, H), Image.AFFINE, A, resample=Image.BILINEAR)
        tx = np.asarray(capa, np.float32)
        al = tx[..., 3:4] / 255.0
        sh = cv2.GaussianBlur(np.asarray(sombra, np.float32) / 255.0, (0, 0), 16)[..., None] * 0.45
        fuera = (1.0 - m)[..., None]                               # solo donde NO esta el (el texto pasa por detras)
        out = fr.astype(np.float32)
        out = out * (1 - sh * fuera)
        if brillo:
            v = np.asarray(verde, np.float32) / 255.0
            g = 1 - (1 - cv2.GaussianBlur(v, (0, 0), 12) * 0.95) * (1 - cv2.GaussianBlur(v, (0, 0), 38) * 0.75)
            g = (np.clip(g * 1.2 * brillo, 0, 1)[..., None] * fuera) * (np.array(VERDE, np.float32) / 255.0)
            out = 255.0 * (1 - (1 - out / 255.0) * (1 - g))
        out = out * (1 - al * fuera) + tx[..., :3] * al * fuera
        pil.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)))
    f.detras = True
    return f
