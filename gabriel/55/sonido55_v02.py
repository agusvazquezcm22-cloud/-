"""Video 55 («El vape saludable», Climatic) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Pantalla dividida: un plano por corte, golpes de aire en los cambios de vista (mitad -> completa) y en los capitulos.
Uso: python3 sonido55_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v55')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 72.37
EVENTOS = [
    plano(0.58, 'corredora con lentes rojos'), plano(1.16, 'corredor sin remera'),
    plano(1.72, 'mitades: el estuche'), clic(1.82, MG7, 'aparece: vape saludable?'),
    bop(3.70, L1, 'sin humo'), bop(4.44, L2, 'sin nicotina'),
    tr(5.24, SLOW, AIRE_BOT, 'completa: la caja'), plano(6.90, 'le pasan el inhalador'), clic(6.24, GR1, 'agotado en 1 semana'),
    tr(8.78, MOMO, AIRE_DEEP, 'yo arriba: rafaga de creadores'), plano(9.30, 'creador 2'), plano(9.82, 'creadora 3'), plano(10.34, 'creadora 4'),
    plano(10.86, 'el cartucho'), clic(11.16, MG13, 'un inhalador'), plano(12.60, 'el cartucho entra'), bop(12.70, O1, 'menta y eucalipto'),
    plano(13.86, 'a la manana'), clic(14.16, MG10, '1 vez al dia'),
    tr(15.98, SLOW, AIRE_BOT, 'completa: el precio'), bop(16.23, CUENTA, 'contador US$95'), bop(16.93, MONEDA, 'llega a 95'),
    plano(17.60, 'Gabriel'),
    tr(19.24, MOMO, AIRE_DEEP, 'tarjeta de Glossy'), clic(19.64, CUR, 'subrayado: COO de Seed'),
    plano(21.98, 'los pulmones'), plano(23.92, 'Gabriel'),
    tr(25.44, SLOW, AIRE_BOT, 'capitulo: Nueva York con humo'), foto(25.44, 'Nueva York'), foto(26.92, 'cielo naranja'),
    plano(28.26, 'grafico: filtros de aire'), bop(28.96, O2, 'filtros de aire'),
    plano(30.62, 'el inhalador en la mesa'), glitch(31.12, 'signo de pregunta'),
    tr(33.26, MOMO, AIRE_DEEP, 'capitulo: vendieron una idea'),
    tr(34.64, SLOW, AIRE_BOT, 'completa: todos los dias'), clic(34.94, MG7, 'todos los dias'),
    plano(36.38, 'como el sueno'), bop(36.58, L1, 'como dormir'),
    tr(38.08, MOMO, AIRE_DEEP, 'completa: en 10 anos'), clic(38.68, GR6, 'en 10 anos'),
    plano(40.40, 'en la cocina'), bop(41.30, L2, 'lavarse los dientes'),
    plano(42.48, 'el lanzamiento'), clic(42.68, MG13, 'el lanzamiento'),
    foto(44.82, 'atletas de HYROX'), bop(45.02, O1, 'no a todo el mundo'),
    tr(46.34, SLOW, AIRE_BOT, 'completa: clubes de corredores'), clic(46.64, GR1, 'clubes de corredores'),
    plano(47.96, 'pantallas de HRV'),
    golpe(50.10, 'golpe clave 1 de 2: la marca se llama Climatic'),
    foto(51.44, 'atleta de HYROX'), bop(51.74, CUENTA, 'contador 10 millones'), bop(52.64, MONEDA, 'llega a 10 millones'),
    tr(54.50, MOMO, AIRE_DEEP, 'capitulo: la leccion'),
    plano(56.60, 'en la cocina'), clic(57.40, MG7, '1 el habito'),
    plano(58.58, 'el estuche'), clic(58.68, MG10, '2 el producto'),
    plano(59.96, 'cliente con el buzo'), plano(62.78, 'en la cinta'),
    golpe(64.94, 'golpe clave 2 de 2: el trabajo de tu marketing'),
    tr(67.36, SLOW, AIRE_BOT, 'rafaga del cierre'), foto(67.74, 'club'), foto(68.12, 'pulgar arriba'), foto(68.50, 'su mama'), foto(68.88, 'atleta'),
    plano(69.26, 'cierre'), bop(69.36, O1, 'entra la tarjeta Compartir'), clic(70.46, CUR, 'toque: Enviar -> Enviado'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo55.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
