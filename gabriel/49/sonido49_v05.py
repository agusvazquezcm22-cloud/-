"""Video 49 («La receta regalada», LMNT) · v05 · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos); termina con la voz.
Uso: python3 sonido49_v05.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v49')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 65.97
EVENTOS = [
    plano(1.30, 'la guia en el celular'),
    plano(2.54, 'tarjeta: la receta en gramos'), clic(4.38, MG13, 'recuadro: 2,500 mg'),
    plano(5.00, 'clienta en su casa'),
    tr(6.94, SLOW, AIRE_BOT, 'grafico: receta = sobre'), bop(7.94, O1, 'signo ='),
    tr(9.98, MOMO, AIRE_DEEP, 'capitulo: el fundador'),
    foto(11.76, 'libro The Paleo Solution'),
    plano(13.00, 'campo'), plano(14.50, 'entrenando'),
    foto(16.82, 'MORE SALT'),
    plano(17.92, 'tarjeta: Our Story'), clic(19.60, MG7, 'subrayado: too high in sugar'),
    plano(20.40, 'ciclista'), plano(22.02, 'familia en casa'),
    plano(24.44, 'grafico: la cocina'),
    bop(24.72, O2, 'ano 1'), bop(24.97, L2, 'ano 2'), bop(25.22, L1, 'ano 3'), bop(25.47, O1, 'ano 4'),
    plano(27.30, 'agua que salpica'), glitch(28.42, 'muchos desastres'),
    plano(29.42, 'agotada'),
    tr(30.24, SLOW, AIRE_BOT, 'el sobre'),
    golpe(32.86, 'golpe clave 1 de 2: la marca se llama LMNT'),
    plano(34.66, 'tarjeta: Sherwood'),
    bop(35.86, CUENTA, 'contador'), clic(36.16, GR6, 'subrayado: $206 million'), bop(36.76, MONEDA, 'llega a 200 M'),
    tr(37.16, MOMO, AIRE_DEEP, 'el porque'),
    plano(41.66, 'grafico: pesar'), bop(42.14, L2, 'mezclar'), bop(42.62, O2, 'ensuciar todo'),
    plano(43.42, 'la caja en la puerta'),
    plano(45.96, 'sobre en el vaso'), plano(47.06, 'las cantidades'), bop(48.26, L1, 'el sobre'),
    tr(49.60, SLOW, AIRE_BOT, 'la leccion'),
    glitch(51.02, 'se tacha la formula'), golpe(51.05, 'golpe clave 2 de 2: no paga por la formula'),
    plano(51.44, 'clientes tomando'), bop(52.70, L1, 'no pensar'), bop(53.74, O1, 'confiar'),
    tr(55.74, MOMO, AIRE_DEEP, 'la boveda abierta'), bop(56.62, L2, 'tu formula'), foto(56.92, 'entra la Coca-Cola'), bop(57.58, O1, 'la botella entra a la caja'), clic(57.94, CUR, 'receta secreta'), clic(58.58, MG7, 'se cierra la caja fuerte'),
    plano(58.96, 'caja de sobres'), bop(59.82, O2, 'la copia'),
    plano(60.40, 'grafico: la copia'), bop(60.52, L1, 'tu cliente'), clic(61.34, GR6, 'signo ?'),
    tr(62.86, SLOW, AIRE_DEEP, 'cierre: clientes tomando LMNT'), bop(62.96, O1, 'entra la tarjeta Compartir'), clic(64.06, CUR, 'toque: Enviar -> Enviado'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo49.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
