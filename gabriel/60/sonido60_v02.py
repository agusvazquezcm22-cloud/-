"""Video 60 («Las 3 señales», gancho "Vender suplementos…") · sonidos v02 (los mismos de la v01, movidos a las tomas nuevas de la v02:
bodega de RYZE en 1,32, el cajón se apaga en "olvidarte", el gráfico del anuncio que arrastra las ventas, los recuadros de AG1, la prueba social de
Gabriel y el plan de 6 meses).
v01
Pedido de Agus (2026-12-09): "variar los sonidos y hacerlos un poco más bajos… que no sean tan invasivos".
- POCOS eventos (20 contra ~60 del 57): solo cambios de sección, las palabras grandes que entran detrás de Gabriel, los
  gráficos 3D y el llamado. Ningún sonido por cada corte de ráfaga, sin golpes (Hit Impact) y sin glitch.
- Variados: cada sección abre con un whoosh distinto (Momo, slow woosh, Fast B.Music Transition, Granular Combo 10) y nunca suena
  el mismo archivo dos veces seguidas. Nada de Botanical ni Deep Mini Whoosh.
- Más bajos: todos los efectos al menos 7 dB por debajo de la receta del 31 (bajar=max(BAJAR, 7)).
Uso: python3 sonido60_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v60')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 53.967
FASTB, APPROACH, GC10, ENTER = 'Fast B.Music Transition (1).wav', 'approach_2.wav', 'Granular Combo (10).wav', 'Enter & Back.mp3'


def suave(t, archivo, nota, **k):
    """Whoosh de sección, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO
    bop(1.32, O1, 'v02: entra la bodega de RYZE (un solo sonido para las tres tomas de anuncios)'),
    suave(4.06, GC10, '"3 SEÑALES" entra detrás de Gabriel (v01: approach_2 dejaba un tono de 1 kHz)', recorte=[0.9, 1.6], pasabajos=5000),
    # SEÑAL 1
    tr(6.10, MOMO, AIRE_DEEP, 'film burn: señal 1 (ingresos)'),
    plano(9.16, 'gráfico 3D: los pilares'), clic(10.00, GR6, 'se hunden y se ponen rojos (te come el margen)'),
    foco(12.09, 'v02: el cajón de la que ya compró se apaga a gris (en "olvidarte")'),
    bop(14.43, L2, 'otras marcas (tiburones)'),
    # SEÑAL 2
    tr(15.567, SLOW, AIRE_BOT, 'film burn: señal 2 (la más común)'),
    bop(17.31, O2, 'las ofertas'),
    clic(20.90, CUR, 'v02: el toque de la clienta en el celular (directo a comprar; su dedo toca a los 2,12 s del anuncio, a 0,70x)'),
    # SEÑAL 3
    suave(26.70, FASTB, 'film burn: señal 3 (la más engañosa)', recorte=[0.0, 0.8]),
    plano(28.50, 'v02: gráfico: el anuncio ganador arrastra todas las ventas'),
    bop(31.40, O2, 'v02: entran los recuadros con el formato ganador de AG1'),
    plano(33.50, 'v02: gráfico de patrones (8 anuncios dibujados)'), bop(34.45, L1, 'v02: aparecen en fila los 4 del mismo formato (el patrón)'),
    # LA OFERTA
    tr(37.333, MOMO, AIRE_BOT, 'film burn: la oferta (después de auditar)'),
    suave(38.69, GC10, 'gráfico 3D: los frascos se multiplican', recorte=[0.0, 0.9], pasabajos=5000),
    bop(40.50, O1, 'se encienden las 10 marcas del mes'),
    plano(41.61, 'v02: entra la prueba social de Gabriel (la pared de sus auditorías por videollamada)'),
    clic(44.63, MG13, '"20 MIN" entra detrás de Gabriel (v02: con el corte de la prueba social a él)'),
    plano(45.95, 'gráfico 3D: la esfera escanea el embudo'),
    plano(49.65, 'v02: el plan de 6 meses se arma'),
    # EL LLAMADO
    suave(52.30, SLOW, 'entra la tarjeta 3D (agenda)', pasabajos=5500),
    clic(53.10, MG10, 'toque del cursor en el botón 3D'), bop(53.64, O2, 'Agendado: vuelta y partículas'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo60.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))   # ya curado a mano: la receta 3 no lo toca
