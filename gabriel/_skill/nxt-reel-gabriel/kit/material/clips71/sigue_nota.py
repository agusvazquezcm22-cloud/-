# La pagina sigue: el texto que viene despues en la misma nota, en gris al 35 %, abajo de la franja de los subtitulos (la frase marcada no se toca)
import cv2, numpy as np
C='/tmp/claude-0/s/362676770452/scratchpad/v71/cap/'
def gris(t, bg, k=.35): return (bg + (t.astype(np.float32) - bg) * k).clip(0, 255).astype(np.uint8)
# Fox: el resto de la misma frase ("If you're doing a great job, and ... quit."), que en la captura va pegado
f = cv2.imread(C+'fox_290.png'); bg = f[300, 1400].astype(np.float32); o = np.full((3000, f.shape[1], 3), bg, np.uint8); o[425:1090] = f[425:1090]; o[940:1090, 1300:] = gris(f[940:1090, 1300:], bg)
blo = f[1090:1770]; o[1760:1760 + len(blo)] = gris(blo, bg); cv2.imwrite(C+'fox_p.png', o); print('fox', o.shape, bg)
# Fortune: el parrafo de las redes, mas abajo en la misma nota (el que sigue adelanta el 30 %)
g = cv2.imread(C+'fort_q.png'); s = cv2.imread(C+'fort_s.png'); bg = g[300, 1500].astype(np.float32); o = np.full((3400, g.shape[1], 3), bg, np.uint8); o[:1135] = g[:1135]
blo = s[455:1870]; y = 1900; o[y:y + len(blo)] = gris(blo, bg)[:3400 - y]; cv2.imwrite(C+'fort_p.png', o); print('fort', o.shape, bg)
