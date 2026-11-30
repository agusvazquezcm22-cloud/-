"""Video 51 («Al lado de qué te ponen», Jolie) · v02 · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos); termina con la voz.
Uso: python3 sonido51_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v51')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 72.73
EVENTOS = [
    bop(0.20, O1, '3 personas'),
    plano(1.06, 'la ducha dorada'), plano(2.22, 'clienta bajo la ducha'), plano(3.48, 'la ducha de cerca'),
    plano(4.82, 'el handheld plateado'), bop(5.16, CUENTA, 'contador US$165'), bop(5.86, MONEDA, 'llega a 165'),
    plano(6.90, 'la ducha en la mano'),
    plano(8.42, 'grafico: la ferreteria'), clic(9.68, MG7, 'ferreteria'),
    tr(10.36, MOMO, AIRE_DEEP, 'capitulo: el origen (Nueva York)'),
    plano(11.78, 'Ryan Babenzien, el fundador'), bop(11.88, L1, 'etiqueta fundador'), plano(13.64, 'la piel'),
    plano(15.52, 'la ducha de cerca'), plano(17.60, 'el agua'),
    tr(19.46, SLOW, AIRE_BOT, 'zapatillas GREATS'), bop(20.96, L2, 'etiqueta GREATS'), plano(21.78, 'tienda de Steve Madden'), bop(21.92, O2, 'Steve Madden'),
    plano(22.52, 'brushing'), bop(23.50, L1, 'vanidad'), plano(24.22, 'pelo mojado'),
    tr(26.00, MOMO, AIRE_DEEP, 'capitulo: la jugada'), glitch(28.28, 'se tacha plomeria'),
    plano(28.56, 'productos de belleza'), bop(29.84, O1, 'belleza'),
    plano(30.24, 'ruleros'), bop(31.62, L2, 'peluquerias'),
    plano(32.10, 'grafico: el estante'), bop(32.45, L1, 'la ducha'), clic(33.56, GR1, 'skincare'),
    plano(34.08, 'handheld plateado'), bop(35.46, CUENTA, 'contador 4 M'), bop(36.06, MONEDA, 'llega a 4 M'),
    plano(36.06, 'clienta instalando'), bop(36.84, O2, 'rentable'),
    plano(37.98, 'grafico: ventas por ano'), bop(38.70, CUENTA, 'contador 28 M'), bop(39.60, MONEDA, 'llega a 28 M'),
    golpe(40.08, 'golpe clave 1 de 2: la marca se llama Jolie'),
    plano(41.08, 'los 4 colores'),
    tr(43.98, SLOW, AIRE_BOT, 'la pregunta'),
    bop(44.50, O1, 'rafaga 2'), bop(45.01, L2, 'rafaga 3'), bop(45.53, L1, 'rafaga 4'), bop(46.04, O2, 'rafaga 5'),
    bop(46.56, L2, 'rafaga 6'), bop(47.07, O1, 'rafaga 7'), bop(47.59, L1, 'rafaga 8'),
    tr(48.10, MOMO, AIRE_DEEP, 'capitulo: el ticket de entrada'), clic(48.96, MG13, 'ticket de entrada'),
    plano(49.80, 'el filtro de repuesto'), bop(49.92, L2, 'cada 3 meses'), bop(51.52, CUENTA, 'contador US$33'), bop(52.02, MONEDA, 'llega a 33'),
    plano(52.40, 'el filtro dorado'), bop(53.08, CUENTA, 'contador 80 %'), clic(54.40, GR6, 'suscritos'),
    tr(55.32, SLOW, AIRE_BOT, 'la leccion: caro'), bop(56.86, CUENTA, 'contador US$165'), golpe(57.96, 'golpe clave 2 de 2: carisimo'),
    plano(58.96, 'crema en la mano'), bop(61.34, O1, 'barato'),
    plano(61.76, 'grafico: la balanza'), bop(62.58, L1, 'percepcion'), glitch(63.38, 'se inclina la balanza'),
    plano(64.96, 'la Classic roja'),
    plano(66.88, 'grafico: la farmacia'), clic(68.24, MG7, 'el mas barato'), bop(68.76, L2, 'farmacia'),
    tr(69.22, SLOW, AIRE_DEEP, 'cierre: la ducha de Jolie'), bop(69.32, O1, 'entra la tarjeta Compartir'), clic(70.42, CUR, 'toque: Enviar -> Enviado'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo51.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
