"""Video 53 («La historia que nadie puede copiar», Fatty15) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido53_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v53')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 73.92
EVENTOS = [
    bop(0.30, O1, 'delfines de la Marina'),
    foto(1.26, 'delfin saltando junto al bote'), clic(1.40, MG7, 'U.S. Navy'),
    plano(2.56, 'la caja con el frasco'), clic(2.86, MG13, 'un suplemento?'),
    foto(4.24, 'bote en la bahia'), bop(4.79, CUENTA, 'contador 100 delfines'), bop(5.84, L2, 'San Diego'),
    foto(6.40, 'Stephanie Venn-Watson'), clic(6.90, MG10, 'veterinaria de la Marina'),
    tr(8.66, SLOW, AIRE_BOT, 'capitulo: algo raro'), foto(8.66, 'delfin con su entrenador'), clic(9.56, GR1, 'algo raro'),
    foto(10.80, 'delfin en la bahia'),
    plano(12.42, 'grafico: dos delfines'), bop(13.17, O1, 'mejor'), bop(14.32, O2, 'peor'),
    glitch(15.12, 'que tenian distinto?'),
    tr(16.50, MOMO, AIRE_DEEP, 'capitulo: la pista'), bop(16.75, L1, 'sangre'), bop(17.50, L2, 'encontro la pista'),
    foto(18.36, 'pescado en el balde'), clic(18.56, MG7, 'una grasa del pescado'),
    foto(21.26, 'le dan pescado'), clic(22.16, GR6, 'mas pescado'),
    plano(23.70, 'grafico: examenes'), bop(24.05, O1, 'flecha 1'), bop(24.41, L2, 'flecha 2'), clic(24.70, CUR, 'mejoraron'),
    foto(25.20, 'Stephanie de cerca'), bop(25.50, CUENTA, 'contador 3 anos'),
    tr(27.60, SLOW, AIRE_BOT, 'capitulo: el giro'), plano(27.60, 'grafico: medicamento'), clic(28.50, MG13, 'medicamento'),
    plano(29.62, 'clienta con la capsula'), bop(30.58, CUENTA, 'contador +10 anos'), bop(31.48, MONEDA, 'llega a +10'),
    foto(33.06, 'Stephanie y Eric'), clic(33.96, MG10, 'medico de la Marina'),
    plano(35.28, 'abren la caja'),
    golpe(37.30, 'golpe clave 1 de 2: la marca se llama Fatty15'),
    plano(40.16, 'NutraIngredients: agotado'), clic(40.46, GR1, 'recuadro: seis semanas'), clic(42.06, CUR, 'subrayado: meses de espera'),
    plano(42.54, 'Your fatty15 is here'),
    plano(43.42, 'NutraIngredients: 95 %'), clic(44.12, MG7, 'recuadro: 95 %'),
    plano(45.74, 'sobres de recarga'), bop(46.44, O1, 'mes a mes'),
    tr(47.14, MOMO, AIRE_DEEP, 'capitulo: el porque'), clic(47.44, MG13, 'como vende tanto?'),
    plano(49.78, 'el folleto con el delfin'), bop(50.58, L2, 'esa historia'),
    plano(52.88, 'NutraIngredients: origin story'), clic(53.18, CUR, 'subrayado: not your average origin story'),
    tr(54.78, SLOW, AIRE_BOT, 'capitulo: la leccion'), plano(54.78, 'grafico: todas iguales'),
    bop(55.90, O1, 'premium'), bop(57.50, L2, 'calidad'), glitch(58.10, 'suenan igual'),
    golpe(58.74, 'golpe clave 2 de 2: la historia real'), foto(58.74, 'el salto junto al bote'),
    plano(60.50, 'el frasco y los sobres'), clic(61.44, MG7, 'nadie te la puede copiar'),
    plano(62.76, 'cliente feliz'), bop(62.86, L1, 'tu marca'),
    foto(64.56, 'el dorso del sobre'), clic(66.86, GR6, 'lista de ingredientes'),
    tr(67.90, MOMO, AIRE_DEEP, 'cierre'), bop(68.00, O1, 'entra la tarjeta Seguir'),
    foto(68.30, 'rafaga 2'), foto(68.70, 'rafaga 3'), clic(69.10, CUR, 'toque: Seguir -> Siguiendo'),
    plano(71.00, 'el frasco con el logo'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo53.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
