"""Video 54 («Lo que decides no tener», WHOOP) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido54_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v54')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 64.82
EVENTOS = [
    foto(0.00, 'LeBron'), foto(0.22, 'Cristiano'), foto(0.44, 'Niall'),
    plano(0.66, 'LeBron James (video)'), plano(1.68, 'Cristiano Ronaldo (video)'), plano(2.76, 'Niall Horan (video)'), plano(3.52, 'Niall en vivo'), bop(3.52, L2, 'One Direction'),
    plano(4.92, 'en el barco'), bop(5.50, MONEDA, 'millonarios'),
    plano(7.14, 'yate'), plano(7.74, 'al timon'),
    plano(8.34, 'Yahoo: los inversionistas'), clic(8.64, MG7, 'recuadro: Cristiano Ronaldo, LeBron James'), clic(9.30, GR1, 'recuadro: Niall Horan'),
    plano(10.50, 'la pulsera'), bop(10.74, O2, 'una pulsera'),
    tr(12.50, SLOW, AIRE_BOT, 'capitulo: lo que no tiene'),
    bop(12.94, L1, 'sin hora'), bop(13.74, O1, 'sin pantalla'), bop(14.52, L2, 'sin notificaciones'),
    plano(15.74, 'corriendo'), bop(16.10, O2, 'sin pasos'),
    plano(17.16, 'grafico: le falta todo'), glitch(17.60, 'se tachan'), clic(18.06, MG13, 'le falta todo'),
    tr(18.84, MOMO, AIRE_DEEP, 'capitulo: el origen'), foto(18.84, 'Will Ahmed'), foto(20.24, 'squash'),
    plano(21.54, 'bici a fondo'), plano(23.28, 'gimnasio'), plano(24.36, 'agotado'),
    plano(25.54, 'grafico: articulos'), bop(26.04, CUENTA, 'contador articulos'),
    plano(27.38, 'la pulsera en la mano'), bop(29.44, O1, 'sueno'), bop(30.04, L2, 'recuperacion'), bop(30.90, L1, 'esfuerzo'),
    golpe(31.54, 'golpe clave 1 de 2: la marca se llama WHOOP'),
    plano(32.80, 'Yahoo: valuacion'), bop(33.00, CUENTA, 'contador 10.100 M'), clic(33.10, MG10, 'recuadro: $10.1 billion'), bop(34.20, MONEDA, 'llega a 10,1 mil millones'),
    tr(35.30, SLOW, AIRE_BOT, 'capitulo: la jugada'), glitch(35.48, 'signo de pregunta'),
    foto(37.24, 'Will Ahmed, fundador'),
    plano(38.68, 'si tiene pantalla es un reloj'), clic(38.80, CUR, 'la frase'),
    plano(40.42, 'grafico: dos relojes'), bop(40.74, O2, 'segundo reloj'), glitch(41.28, 'se tacha'),
    foto(42.00, 'Apple Watch'), bop(43.20, L2, 'Apple'),
    plano(44.10, 'con cualquier reloj'), plano(45.58, 'escondida en la ropa'),
    tr(47.28, MOMO, AIRE_DEEP, 'la membresia'), plano(47.28, 'el estuche'),
    plano(49.02, 'Yahoo: membresia'), clic(49.40, GR6, 'recuadro: included at no up-front cost'),
    golpe(51.50, 'golpe clave 2 de 2: 2,5 millones de miembros'), bop(52.08, CUENTA, 'contador 2,5 M'),
    plano(53.82, 'la app en la mano'), bop(54.06, CUENTA, 'contador 83 %'), plano(55.42, 'la app a la manana'),
    tr(56.96, SLOW, AIRE_BOT, 'la leccion'), bop(57.20, O1, 'lo que le agregas'),
    plano(58.56, 'lo que le quitas'), bop(58.80, L1, 'lo que le quitas'),
    plano(59.96, 'ciclista'), foto(60.58, 'dominadas'), foto(61.22, 'boxeo'),
    foto(61.96, 'rafaga 1'), foto(62.13, 'rafaga 2'), foto(62.30, 'rafaga 3'), foto(62.47, 'rafaga 4'), foto(62.64, 'logo'),
    bop(62.06, O1, 'entra la tarjeta Seguir'), clic(63.26, CUR, 'toque: Seguir -> Siguiendo'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo54.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
