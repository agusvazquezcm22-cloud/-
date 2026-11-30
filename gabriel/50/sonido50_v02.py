"""Video 50 («El frasco a medio terminar», Cymbiotika) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido50_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v50')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 74.76
EVENTOS = [
    foto(0.80, 'The Weeknd'), foto(1.54, 'Post Malone'),
    plano(2.08, 'el sobre sin logo'), bop(2.72, O1, 'misma marca'),
    clic(4.14, MG13, 'signo de pregunta'), plano(5.34, 'grafico: frascos iguales'), bop(6.36, L2, 'pocas marcas: el sobre'),
    tr(8.02, SLOW, AIRE_BOT, 'capitulo: los fundadores'), foto(8.94, 'Durana'),
    plano(9.80, 'grafico: 4 empresas'), bop(10.72, CUENTA, 'contador 4'), clic(10.88, GR1, 'vendida'),
    plano(11.76, 'Durana de cerca'),
    plano(13.54, 'grafico: su papa'), bop(14.96, L1, 'su abuelo'),
    plano(16.60, 'urgencias: hombre con dolor'), foto(18.10, 'en el consultorio'),
    plano(19.64, 'Durana y Shahab'), bop(20.68, O2, 'padres de dos hijas'),
    plano(22.12, 'rutina de manana'),
    tr(24.42, MOMO, AIRE_DEEP, 'capitulo: 2019'), bop(25.80, MONEDA, 'plata propia'),
    plano(26.54, 'clienta'), bop(28.22, CUENTA, 'contador US$3 M'), bop(29.20, MONEDA, 'llega a 3 millones'),
    golpe(29.38, 'golpe clave 1 de 2: que los hacia especiales'),
    plano(31.32, 'grafico: pastillas'), glitch(32.06, 'se tacha la pastilla'),
    plano(33.32, 'el sobrecito'), foto(34.92, 'en el auto'), foto(35.50, 'caminando'), foto(35.96, 'a la cartera'),
    tr(36.44, SLOW, AIRE_BOT, 'capitulo: el ritual'), plano(38.84, 'ritual frente al espejo'), clic(40.08, MG7, 'ritual diario'),
    foto(40.72, 'gimnasio'), foto(41.64, 'el sobre en la mano'), bop(42.80, CUENTA, 'contador 200 M'), bop(43.88, MONEDA, '200 millones de sobres'),
    plano(44.34, 'SoFi Stadium'), bop(46.34, L1, 'x3'),
    golpe(47.14, 'golpe clave 2 de 2: la marca se llama Cymbiotika'),
    plano(48.62, 'Fortune: 150 M'), clic(48.88, MG10, 'recuadro: US$150 M'), bop(48.90, CUENTA, 'contador 150'), bop(50.10, MONEDA, 'llega a 150'),
    plano(52.42, 'grafico: la puerta'), bop(53.08, O1, 'se abre la puerta'),
    bop(54.34, O1, 'The Weeknd'), bop(54.54, L2, 'Post Malone'), bop(54.74, L1, 'Peso Pluma'),
    plano(55.40, 'Fortune: seis meses'), clic(57.56, GR6, 'recuadro: six months'), bop(57.58, CUENTA, 'contador +6'),
    tr(58.64, MOMO, AIRE_DEEP, 'capitulo: la leccion'), glitch(59.70, 'dia 5 tachado'), clic(60.74, MG13, 'lo deja'),
    plano(62.08, 'frascos a medio terminar'), plano(63.54, 'grafico: frasco a medio terminar'), glitch(64.92, 'carrito tachado'),
    plano(65.62, 'la formula'), plano(67.46, 'grafico: tareas'), clic(68.98, MG7, 'una tarea mas'),
    tr(69.60, SLOW, AIRE_BOT, 'cierre'), foto(70.54, 'en la naturaleza'), foto(71.62, 'sus sobres'),
    plano(72.72, 'cierre: los famosos y los sobres'), bop(72.82, O1, 'entra la tarjeta Seguir'), clic(73.92, CUR, 'toque: Seguir -> Siguiendo'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo50.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
