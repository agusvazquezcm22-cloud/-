"""Video 56 («Ya no se llama Mother», Poppi, pantalla dividida) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos),
final con la voz.
Uso: python3 sonido56_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v56')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 86.53
EVENTOS = [
    bop(0.20, O1, 'Shark Tank'),
    foto(1.26, 'Allison en el set'), bop(1.60, L2, '9 meses de embarazo'),
    plano(2.52, 'la pareja frente a los tiburones'), bop(2.70, L1, 'con su esposo'),
    plano(3.84, 'grafico: Mother'), bop(4.40, O2, 'vinagre de manzana'), clic(5.50, MG7, 'Mother'),
    tr(6.26, SLOW, AIRE_BOT, 'capitulo: el ensayo'), bop(6.50, L2, '6 meses ensayando'),
    plano(7.92, 'Fortune'), clic(8.50, CUR, 'subrayado: could change my life'),
    plano(9.86, 'su propio problema'),
    plano(11.72, 'Entrepreneur'), clic(12.10, GR1, 'subrayado: doctors for seven years'),
    plano(13.60, 'grafico: medicos'), bop(13.70, CUENTA, '7 anos'), bop(13.82, L1, 'medico 1'), bop(14.04, L2, 'medico 2'), bop(14.26, O1, 'medico 3'), bop(14.48, O2, 'medico 4'),
    plano(15.50, 'que tenia'),
    tr(17.42, MOMO, AIRE_DEEP, 'capitulo: los tiburones'), foto(17.84, 'Robert'), foto(18.26, 'Daymond'),
    foto(18.68, 'Mark Cuban'), foto(19.20, "Kevin O'Leary"), glitch(20.00, 'la rechazaron'),
    plano(20.72, 'Lori Greiner'), plano(22.56, 'Lori 2'), clic(22.62, MG10, 'clienta si, socia no'),
    tr(24.06, SLOW, AIRE_BOT, 'capitulo: la oferta'), bop(24.96, CUENTA, 'contador 400 mil'), bop(25.86, MONEDA, 'llega a US$400.000'),
    foto(27.22, 'Rohan Oza'), clic(28.12, MG13, 'experto en marcas de bebidas'),
    plano(30.38, 'un tiburon pide su parte'), plano(31.56, 'grafico: la cuarta parte'), bop(31.90, MONEDA, '25 %'),
    golpe(32.96, 'golpe clave 1 de 2: aceptaron'),
    foto(34.40, 'Allison: nacio su bebe'),
    tr(35.40, MOMO, AIRE_DEEP, 'capitulo: el problema del nombre'),
    plano(36.70, 'grafico: registro de marca'), glitch(37.80, 'se tacha Mother'), clic(38.30, GR6, 'no se podia registrar'),
    plano(39.00, '7-Eleven'), foto(40.00, '7-Eleven 2'), foto(40.95, '7-Eleven 3'),
    plano(42.24, 'grafico: cambiarlo'), bop(42.84, O1, 'de la mano de Rohan'), bop(43.20, L2, 'nuevo nombre'),
    tr(44.88, SLOW, AIRE_BOT, 'capitulo: Pepsi'), bop(45.78, L1, '2025'),
    plano(46.72, 'latas de Pepsi'), bop(47.62, CUENTA, 'contador 1.950 M'), bop(48.62, MONEDA, 'llega'),
    plano(48.22, 'lata de Pepsi'),
    plano(49.84, 'la botella se va'),
    golpe(50.56, 'golpe clave 2 de 2: Poppi'),
    tr(51.32, MOMO, AIRE_DEEP, 'capitulo: como lo transmitieron'), plano(52.88, 'lata de cereza'),
    plano(54.38, 'la lata de cerca'), clic(54.60, MG7, 'sigue siendo vinagre de manzana'),
    plano(56.04, 'amigos con latas'), bop(56.20, L2, 'remedio'), plano(57.52, 'como una gaseosa'), bop(57.60, O1, 'gaseosa'),
    tr(59.14, SLOW, AIRE_BOT, 'la ensenanza'),
    foto(61.80, 'gondola de Poppi'), plano(63.80, 'reponen la gondola'), clic(63.10, GR1, 'con que te asocian'),
    plano(66.52, 'grafico: 25 % para Rohan'), bop(67.20, MONEDA, '25 %'), plano(69.30, 'la lata en estudio'), clic(69.40, MG10, 'sabia de marcas'),
    plano(71.94, 'grafico: Mother tachado'), glitch(72.90, 'se tacha'), plano(73.62, 'la lata de Poppi'),
    tr(74.80, MOMO, AIRE_DEEP, 'saber presentarlo'), plano(77.24, 'con su lata'),
    foto(79.92, 'rafaga 1'), foto(80.28, 'rafaga 2'), foto(80.64, 'rafaga 3'), foto(81.00, 'rafaga 4'), foto(81.36, 'rafaga 5'), foto(81.72, 'rafaga 6'),
    tr(82.62, SLOW, AIRE_BOT, 'cierre'), bop(82.72, O1, 'entra la tarjeta Seguir'), clic(83.82, CUR, 'toque: Seguir -> Siguiendo'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo56.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
