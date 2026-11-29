"""Video 52 («Antes que los clientes, la familia», RYZE) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido52_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v52')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 70.60
EVENTOS = [
    bop(0.40, O1, '10 a 20 tazas'),
    plano(1.46, 'tazas de latte'), plano(2.50, 'mujer tomando cafe'), plano(3.40, 'tres bolsas'),
    plano(4.12, 'el deposito'), bop(4.82, CUENTA, 'contador 300 M'), bop(5.82, MONEDA, 'llega a 300 millones'),
    tr(6.46, SLOW, AIRE_BOT, 'capitulo: Kraft Heinz'), foto(6.46, 'Rashad Hossain'), clic(6.96, MG7, 'trabajaba en Kraft Heinz'),
    plano(8.20, 'grafico: cafe tradicional'), bop(9.60, L2, 'Estados Unidos'),
    plano(10.34, 'sale por la puerta'), clic(10.62, MG13, 'renuncio'),
    plano(12.50, 'los hongos'), clic(12.90, GR1, 'cafe con hongos'),
    plano(14.36, 'too good to be true'),
    tr(16.10, MOMO, AIRE_DEEP, 'capitulo: de donde viene'), bop(16.60, L1, 'la cama'), bop(17.00, O2, '1 habitacion'),
    plano(18.96, 'Forbes: papas de Bangladesh'), clic(20.88, CUR, 'subrayado: la comida escaseaba'),
    plano(21.34, 'en la casa'),
    foto(22.30, 'Rashad y Andree'), bop(22.90, O1, 'su mejor amiga'),
    plano(24.88, 'grafico: ahorros'), bop(25.68, CUENTA, 'contador 15.000'), bop(26.66, L1, 'alcancia'),
    plano(27.28, 'clienta con la caja'),
    plano(28.96, 'grafico: la familia'), bop(29.46, CUENTA, 'contador 70.000'), bop(30.26, MONEDA, 'llega a 70.000'),
    plano(31.22, 'la caja del ritual'),
    golpe(32.50, 'golpe clave 1 de 2: eso vale oro'),
    foto(34.08, 'Andree Werner'),
    tr(35.90, SLOW, AIRE_BOT, 'capitulo: el arranque'),
    plano(37.08, 'Forbes: super desorganizados'), clic(37.88, MG10, 'recuadro: desorganizados'),
    plano(39.40, 'grafico: telefonos'), bop(40.80, O1, 'llamadas'),
    plano(41.30, 'el celular'), bop(42.96, L2, 'a cada cliente'),
    golpe(43.60, 'golpe clave 2 de 2: la marca se llama RYZE'),
    plano(44.66, 'las bolsas en la caja'),
    plano(46.38, 'grafico: Forbes'), bop(46.78, CUENTA, 'contador 120.000'),
    plano(49.06, 'la cinta llena de bolsas'), bop(49.16, CUENTA, 'contador 300 M'), bop(50.06, MONEDA, 'llega a 300 millones'),
    tr(50.78, MOMO, AIRE_DEEP, 'capitulo: la comunidad'),
    plano(53.28, 'amigos con sus tazas'), clic(53.40, MG7, 'grupo privado'),
    plano(54.96, 'Forbes: 500.000'), clic(55.26, GR1, 'recuadro: 500.000'), bop(55.28, CUENTA, 'contador 500.000'),
    tr(56.88, SLOW, AIRE_BOT, 'capitulo: la leccion'), clic(57.00, MG13, 'mas clientes'),
    plano(59.40, 'creamer de regalo'), foto(60.80, 'vaso de regalo'), foto(62.10, 'todos los regalos'),
    plano(63.56, 'clienta con todos los productos'),
    foto(65.32, 'clienta con su taza'), foto(65.88, 'bailando'), foto(66.44, 'bailando 2'), foto(67.00, 'otra clienta'),
    tr(67.58, MOMO, AIRE_DEEP, 'cierre'), bop(67.68, O1, 'entra la tarjeta Seguir'), clic(68.78, CUR, 'toque: Seguir -> Siguiendo'),
    plano(69.08, 'clienta con la bolsa'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo52.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
