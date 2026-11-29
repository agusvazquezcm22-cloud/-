"""Video 49 («La receta regalada», LMNT) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos); termina con la voz.
Uso: python3 sonido49_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v49')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 65.97
EVENTOS = [
    plano(2.54, 'receta: la lista con gramos'),
    clic(4.38, MG13, 'recuadro: 2,500 mg'), clic(5.36, MG7, 'recuadro: 385 mg'), clic(6.20, GR1, 'recuadro: magnesio'),
    tr(6.94, SLOW, AIRE_BOT, 'grafico: receta = sobre'), bop(7.94, O1, 'signo ='),
    tr(9.98, MOMO, AIRE_DEEP, 'capitulo: el fundador'),
    foto(11.76, 'libro The Paleo Solution'),
    plano(13.00, 'Our Story'), clic(13.30, CUR, 'subrayado: holding me back'), clic(14.50, MG10, 'subrayado: my coaches'),
    clic(16.82, GR6, 'recuadro: I NEEDED MORE SALT'),
    plano(17.92, 'grafico: nevera'), bop(19.60, L1, 'mucho azucar'),
    plano(19.88, 'Our Story 2'), clic(19.93, MG13, 'subrayado: too high in sugar'), clic(20.68, MG7, 'subrayado: lacking'), clic(22.33, CUR, 'subrayado: our own at home'),
    plano(23.42, 'grafico: la cocina'),
    bop(24.72, O2, 'ano 1'), bop(24.97, L2, 'ano 2'), bop(25.22, L1, 'ano 3'), bop(25.47, O1, 'ano 4'),
    plano(27.30, 'receta: messes'), clic(27.70, GR1, 'subrayado: many messes'),
    tr(30.30, SLOW, AIRE_BOT, 'el sobre'),
    golpe(32.86, 'golpe clave 1 de 2: la marca se llama LMNT'),
    plano(34.66, 'Sherwood'), clic(34.71, MG10, 'recuadro: LMNT'),
    bop(36.16, CUENTA, 'contador'), clic(36.24, GR6, 'recuadro: $206 million'), bop(37.22, MONEDA, 'llega a 200 M'),
    tr(37.54, MOMO, AIRE_DEEP, 'el porque'),
    plano(41.66, 'grafico: pesar'), bop(42.14, L2, 'mezclar'), bop(42.62, O2, 'ensuciar todo'),
    plano(43.42, 'pagina de producto'), clic(44.30, MG7, 'recuadro: Add to cart'),
    foto(45.96, 'vaso con las cantidades'),
    plano(47.06, "What's inside"), clic(47.16, MG13, 'sodio'), clic(47.61, GR1, 'magnesio'), clic(48.06, MG10, 'potasio'),
    tr(49.60, SLOW, AIRE_BOT, 'la leccion'),
    glitch(51.02, 'se tacha la formula'), golpe(51.05, 'golpe clave 2 de 2: no paga por la formula'),
    plano(51.44, 'clientes tomando'), bop(52.70, L1, 'no pensar'), bop(53.74, O1, 'confiar'),
    tr(55.74, MOMO, AIRE_DEEP, 'la boveda'), bop(56.62, L2, 'tu formula'), clic(57.94, CUR, 'receta secreta'),
    plano(58.96, 'grafico: la copia'), bop(59.82, O2, 'la copia'), bop(60.40, L1, 'tu cliente'), clic(61.34, GR6, 'signo ?'),
    tr(62.86, SLOW, AIRE_DEEP, 'cierre: clientes tomando LMNT'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo49.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
