"""Redondea el costado del cuerpo cuando el crudo corta los hombros en linea recta (el borde del cuadro, o la franja verde que deja la app
al reencuadrar). Sin tocar el motor: envuelve RV.recortar. En el config, despues de fijar CABEZA y CENTRO (y de recorte_fino, si se usa):
    import hombros; hombros.activar(RV, CABEZA)
Por lado: busca la columna donde termina el cuerpo; si ahi termina en una vertical, recorta la esquina con una elipse para que el hombro
caiga como un brazo. Si por ese costado pasa una mano o un antebrazo, la elipse se corre hacia afuera en 2 cuadros (vuelve en ~8): la mano
nunca se corta. Lo que esta por encima del hombro no se toca. No mueve encuadres ni la pasada de caras (clave_ok.py alcanza)."""
import cv2, numpy as np


def _tapa(m, col, desde, largo=24):
    """primera fila (>= desde) donde empieza un tramo de `largo` filas encendidas en la columna, o None."""
    s = np.convolve(m[desde:, col].astype(np.int32), np.ones(largo, np.int32), 'valid'); k = np.flatnonzero(s == largo)
    return desde + int(k[0]) if len(k) else None


def activar(RV, cabeza, margen=46, rx=250, ry=400, cae=250, pluma=5.0, afuera=140, romo=0):
    """margen: cuanto queda adentro del borde recto · rx, ry: radios de la elipse · cae: cuanto baja su centro respecto del hombro en el borde
    (px del crudo). Con la escala 0,74 del lugar 'C' el hombro termina ~50 px antes de donde estaba el corte.
    romo: radio (px del crudo) para redondear el pico que queda cuando levanta el brazo y la costura del hombro se marca justo en el corte
    (74: remera negra sobre fondo claro). 0 = como siempre."""
    viejo, Y0 = RV.recortar, RV.Y0; est = {-1: [None, None], 1: [None, None]}                  # [fila del hombro en el borde, peso]

    def recortar(fr):
        rgb, a = viejo(fr); h, w = a.shape; cuerpo = a > .5; c = cabeza - Y0; y0, y1 = c + 640, min(h, c + 860)      # pecho: ahi siempre hay cuerpo
        cols = np.flatnonzero(cuerpo[y0:y1].mean(0) > .30)
        if len(cols) < 300: return rgb, a
        M = None; picos = []
        for lado in (-1, 1):
            xb = int(cols[0] if lado < 0 else cols[-1]); fin = 0 if lado < 0 else w - 1; ant, peso = est[lado]
            f0, f1 = c + 260, min(h, c + 900); x0, x1 = (xb, xb + 250) if lado < 0 else (max(0, xb - 249), xb + 1); z = rgb[f0:f1, x0:x1].astype(np.int16)   # solo lo que se ve
            piel = ((z[..., 0] - z[..., 2] > 26) & (z[..., 0] - z[..., 1] > 10) & (z[..., 0] > 80) & cuerpo[f0:f1, x0:x1]).astype(np.uint8)
            d = np.arange(piel.shape[1]) if lado < 0 else np.arange(piel.shape[1])[::-1]; piel[:340, d > 150] = 0            # ahi arriba, mas adentro, es su propia cara
            mano = int(cv2.erode(piel, np.ones((9, 9), np.uint8)).sum()) > 500
            ye = None if mano else _tapa(cuerpo, int(np.clip(xb - lado * 10, 0, w - 1)), c + 420)
            recto = True
            if abs(xb - fin) > 6 and not mano:                                      # termina antes del cuadro: ¿vertical (corte de la app) o su silueta?
                k0 = (ye if ye is not None else c + 700) + 25; q = cuerpo[min(k0, y1 - 50):y1]; k = q.any(1)
                bo = (q.argmax(1) if lado < 0 else w - 1 - q[:, ::-1].argmax(1))[k]; recto = len(bo) >= 40 and np.percentile(bo, 85) - np.percentile(bo, 15) <= 6
            meta = 1.0 if recto and not mano else 0.0; peso = meta if peso is None else peso + float(np.clip(meta - peso, -.5, .12))
            if ye is None: ye = ant if ant is not None else c + 730
            elif ant is not None and abs(ye - ant) < 90: ye = ant + .45 * (ye - ant)
            est[lado] = [float(ye), peso]
            if peso <= .001: continue
            s = peso * peso * (3 - 2 * peso); xe = xb - lado * (margen - (margen + afuera) * (1 - s)); xc = xe - lado * rx; yc = ye + cae; techo = int(max(0, yc - ry))
            ax = np.clip((np.arange(w, dtype=np.float32) - xc) * lado, 0, None)[None, :] / rx
            ay = np.clip(yc - np.arange(techo, h, dtype=np.float32), 0, None)[:, None] / ry
            q = np.clip(.5 + (1 - np.sqrt(ax * ax + ay * ay)) * rx / pluma, 0, 1); q = np.maximum(q, np.clip((np.abs(np.arange(w, dtype=np.float32) - xb) - 150) / 50, 0, 1)[None, :])   # solo la esquina: la cara, aunque se incline, no se toca
            if M is None: M = np.ones((h, w), np.float32)
            M[techo:] = np.minimum(M[techo:], q)
            if romo and s > .6: picos.append((lado, xb, int(ye), s))
        if M is None: return rgb, a
        a = a * M
        for lado, xb, ye, s in picos:                                              # abre la esquina con un disco: el pico se vuelve curva
            x0, x1 = (max(0, xb - 20), min(w, xb + 340)) if lado < 0 else (max(0, xb - 340), min(w, xb + 20)); f0, f1 = max(0, ye - 170), min(h, ye + 420)
            z = a[f0:f1, x0:x1]; g = 4; r = romo; ch = cv2.copyMakeBorder(z, r, r, r, r, cv2.BORDER_REPLICATE); ch = cv2.resize(ch, None, fx=1 / g, fy=1 / g, interpolation=cv2.INTER_AREA)
            k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r // g + 1,) * 2); o = cv2.morphologyEx(ch, cv2.MORPH_OPEN, k, borderType=cv2.BORDER_REPLICATE)
            o = cv2.resize(o, (z.shape[1] + 2 * r, z.shape[0] + 2 * r), interpolation=cv2.INTER_CUBIC)[r:-r, r:-r]; o = np.clip((o - .5) * 1.6 + .5, 0, 1)
            d = np.clip((np.arange(x0, x1) - (xb - lado * 0)) * -lado, 0, None).astype(np.float32); p = np.clip((300 - d) / 80, 0, 1)[None, :] * np.clip((s - .6) / .3, 0, 1)   # se apaga hacia el cuello
            a[f0:f1, x0:x1] = np.minimum(z, z * (1 - p) + o * p)
        return rgb, a
    RV.recortar = recortar
