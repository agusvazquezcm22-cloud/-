#!/usr/bin/env python3
"""bordes.py config.py video.mp4 hoja.jpg
Control del mp4 final: la franja de abajo (y 1440-1920) y la de arriba (y 0-200) de CADA toma, al principio, al medio y al final.
Avisa cuando las ultimas filas son identicas entre si con dibujo a lo ancho (la imagen no llego hasta abajo y el motor estiro la ultima
fila: rayas verticales; paso con la foto del jefe en el 71). Los marcos de un celular o de una puerta tambien avisan: se mira la hoja."""
import sys, os, importlib.util, cv2, numpy as np

def main():
    cfg, video, hoja = sys.argv[1:4]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    s = importlib.util.spec_from_file_location('c', cfg); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    v = cv2.VideoCapture(video); fps = v.get(cv2.CAP_PROP_FPS); filas, avisos = [], []
    for q in m.SHOTS:
        tira = []
        for t in (q['t0'] + .05, (q['t0'] + q['t1']) / 2, q['t1'] - .06):
            v.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps))); ok, f = v.read()
            if not ok: f = np.zeros((1920, 1080, 3), np.uint8)
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
            for lado, x in (('izq', slice(20, 200)), ('der', slice(880, 1060)), ('medio-der', slice(700, 880))):
                z = g[1860:1915, x]; dv = float(np.abs(np.diff(z, axis=0)).mean()); dh = float(np.abs(np.diff(z, axis=1)).mean())
                if dh > 1.2 and dv < .35 * dh: avisos.append((q['id'], round(t, 2), lado, round(dh, 2), round(dv, 2)))
            tira.append(np.vstack([cv2.resize(f[0:200], (270, 50), interpolation=cv2.INTER_AREA), np.full((3, 270, 3), (255, 0, 255), np.uint8),
                                   cv2.resize(f[1440:1920], (270, 120), interpolation=cv2.INTER_AREA)]))
        c = np.hstack(tira); cv2.putText(c, f"{q['id']} {q['t0']:.2f}", (4, 16), 0, .5, (255, 0, 255), 1, cv2.LINE_AA); filas.append(c)
    while len(filas) % 3: filas.append(np.zeros_like(filas[0]))
    cv2.imwrite(hoja, np.vstack([np.hstack(filas[i:i + 3]) for i in range(0, len(filas), 3)]))
    print(len(m.SHOTS), 'tomas;', len(avisos), 'avisos de borde estirado')
    for a in avisos: print('  toma %s  %.2f s  %s  (dibujo a lo ancho %.2f, a lo alto %.2f)' % a)

if __name__ == '__main__': main()
