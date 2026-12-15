"""Video 62 («Nueve noches», Navidad) · sonidos v03 · receta 3 (paquete de Naza; nunca Botanical, Deep Mini Whoosh ni approach_2).
Pocos eventos y bajos (7 dB bajo la receta del 31, nunca dos a menos de 0,9 s): un whoosh en cada cambio de seccion
(novena, reencuentro, el giro, Poppi, Grüns, Growth, la herramienta, el cierre) y un toque suave en lo que entra en los graficos.
v02: solo cambia la herramienta (b-roll de Gabriel en vez del grafico provisorio): los dos toques siguen al b-roll.
v03 (correcciones de Gabriel del 2026-12-15): sin los toques de los graficos que salieron ("0 pedidos", "2.º año", las personas,
el tarro dibujado, la burbuja de OFERTA); whoosh cuando entra el adjunto de la herramienta (59,96). Termina con su voz
("Final con la voz"): "envio" cierra en 63,38 y el crudo corta en 63,41, DUR = 63,50 (ultimo cuadro quieto) y el fundido de
0,03 s cae ENTERO despues de la palabra (63,47-63,50, sobre el silencio), sin sonido de cierre.
Uso: python3 sonido62_v03.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
RAW = f'{SP}/crudos_62_68/crudo62.mp4'
DUR = 63.50

EVENTOS = [
    # LA HISTORIA
    plano(1.10, 'entra el calendario de diciembre (16 en rojo)'),
    bop(2.28, O1, 'bandera de Colombia'),
    plano(4.72, 'novena | posada en pantalla partida, con las banderas'),
    tr(6.44, MOMO, AIRE_DEEP, 'novena: el librito'),
    tr(15.64, SLOW, AIRE_BOT, 'noches de reencuentro: se abre la puerta'),
    # EL GIRO
    tr(19.44, MOMO, AIRE_BOT, 'el giro: la gondola llena de marcas'),
    bop(21.12, L2, 'las ventas caen en diciembre'),
    bop(25.30, O2, 'un tarro se enciende entre los grises'),
    clic(26.24, CUENTA, 'las 4 marcas entran de a una'),
    # POPPI
    plano(28.92, 'Poppi: las latas navideñas'),
    foto(34.19, 'el flash de la selfie'),
    bop(35.82, L1, 'las publicaciones (publicidad gratis)'),
    # GRÜNS
    tr(37.54, SLOW, AIRE_DEEP, 'Grüns: la bolsa del Grinch'),
    # GROWTH
    tr(46.84, MOMO, AIRE_DEEP, 'Growth: Brasil'),
    # LA HERRAMIENTA (v02: el b-roll de Gabriel a 0,745x)
    tr(52.76, SLOW, AIRE_BOT, 'la herramienta de ofertas por temporada (b-roll de Gabriel)'),
    clic(54.50, MG13, 'sale la estrella y se arman las ofertas (s1,3 del b-roll)'),
    bop(55.42, O2, 'las ofertas de Navidad listas en los estantes (s2,0)'),
    plano(57.56, 'la grilla con lo mismo de siempre'),
    foco(58.82, 'la grilla se apaga a gris y pasa de largo'),
    # CIERRE (v03): el adjunto de la herramienta, sin nada despues de la voz
    tr(59.96, SLOW, AIRE_BOT, 'cierre: el adjunto de la herramienta (Gabriel, 2026-12-15)'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03, bajar=max(BAJAR, 7.0), separar=SEPARAR, variar=True)[-9:]))
