"""Video 62 («Nueve noches», Navidad) · sonidos v02 · receta 3 (paquete de Naza; nunca Botanical, Deep Mini Whoosh ni approach_2).
Pocos eventos y bajos (7 dB bajo la receta del 31, nunca dos a menos de 0,9 s): un whoosh en cada cambio de seccion
(novena, reencuentro, el giro, Poppi, Grüns, Growth, la herramienta) y un toque suave en lo que entra en los graficos.
Termina con la voz (DUR = crudo, fundido corto).
v02: solo cambia la herramienta (b-roll de Gabriel en vez del grafico provisorio): los dos toques siguen al b-roll.
Uso: python3 sonido62_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
RAW = f'{SP}/crudos_62_68/crudo62.mp4'
DUR = 63.40

EVENTOS = [
    # LA HISTORIA
    plano(1.10, 'entra el calendario de diciembre (16 en rojo)'),
    bop(2.28, O1, 'bandera de Colombia'),
    plano(4.72, 'los dos globos (Colombia y Mexico)'),
    tr(6.44, MOMO, AIRE_DEEP, 'novena: el librito'),
    tr(15.64, SLOW, AIRE_BOT, 'noches de reencuentro: se abre la puerta'),
    # EL GIRO
    tr(19.44, MOMO, AIRE_BOT, 'el giro: las marcas (frascos)'),
    bop(20.70, L2, 'las ventas caen en diciembre'),
    clic(21.71, MG10, '"0 pedidos"'),
    bop(25.24, O2, 'un frasco se enciende entre los grises'),
    clic(26.24, CUENTA, 'las 4 marcas entran de a una'),
    # POPPI
    plano(28.92, 'Poppi: las latas navideñas'),
    foto(34.19, 'el flash de la selfie'),
    bop(35.82, L1, 'las publicaciones (publicidad gratis)'),
    # GRÜNS
    tr(37.54, SLOW, AIRE_DEEP, 'Grüns: la bolsa del Grinch'),
    clic(39.78, MG7, '2025 -> 2026 (segundo año)'),
    bop(44.68, O1, 'clientes nuevos'),
    # GROWTH
    tr(46.84, MOMO, AIRE_DEEP, 'Growth: Brasil'),
    clic(50.79, CUR, 'la galleta -> la proteina'),
    # LA HERRAMIENTA (v02: el b-roll de Gabriel a 0,745x)
    tr(52.76, SLOW, AIRE_BOT, 'la herramienta de ofertas por temporada (b-roll de Gabriel)'),
    clic(54.50, MG13, 'sale la estrella y se arman las ofertas (s1,3 del b-roll)'),
    bop(55.42, O2, 'las ofertas de Navidad listas en los estantes (s2,0)'),
    plano(57.56, 'la grilla con lo mismo de siempre'),
    foco(58.60, 'la grilla se apaga a gris'),
    # CIERRE
    clic(62.24, CUR, 'se escribe OFERTA en el comentario'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=SEPARAR, variar=True)[-9:]))
