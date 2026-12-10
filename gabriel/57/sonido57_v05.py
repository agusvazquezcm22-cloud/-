"""Video 57 («Las 3 señales», anuncio de la consultora) · sonidos v05 (imagen v05, receta 3 de `sonido_verde.py`):
la ráfaga del gancho y las ofertas con 2 sonidos (2 b-rolls), el calendario de contenido (entra + se tildan), el evento de
"confianza", la prueba social de Gabriel (entra con el film burn de 35,57; sin los bops de la ráfaga de marcas) y la imagen
del plan (entra + se desliza) en lugar de la mentoría y sus tildes.
v05 rev (2 fps): la infografía "Se ven igual de bien" es una sola toma (fuera el plano de 46,55); en 19,73 el clic
acompaña al gráfico del desconocido (antes el hombre del celular); el zoom afuera pasa a 24,267 y el mercado a 33,033
(los cortes siguen el fin de sus tarjetas).
v04: un whoosh suave en cada film burn (los de 30,77 y 35,57
ya eran whoosh de transición) y fuera los clics de las etiquetas que se sacaron ("3 señales", "Vender primero", "Desconocido").
v02: Receta 2 (sin el sonido "angelical", efectos bajos),
con más impactos (pedido de Agus: "más impactos y cortes más rápidos"): golpe en cada señal y en los tiburones, whoosh en
cada cambio de vista, bops en las ráfagas, clic en cada X y en cada tilde. Termina con la voz.
Uso: python3 sonido57_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v57')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 52.20


def moneda(t, nota): return bop(t, MONEDA, nota)


def quemado(t, grave, nota):
    """Film burn: whoosh suave (slow woosh / Momo), con el pico en el corte, nivel de 'plano'."""
    return uno(t, 'plano', grave, nota, pasabajos=6500)


EVENTOS = [
    # EL GANCHO
    plano(0.00, 'abre: la videollamada'), clic(0.30, MG13, 'X sobre la llamada (cambiar de agencia)'),
    plano(0.66, 'grafico: tus ventas'), clic(1.21, GR6, 'la flecha roja'),
    bop(1.62, O1, 'rafaga 1: Goli'), bop(2.21, L2, 'rafaga 2: la gomita'),
    tr(2.80, MOMO, AIRE_DEEP, 'golpe de zoom'),
    # SEÑAL 1
    golpe(4.333, 'golpe: señal 1, la más engañosa'), quemado(4.333, SLOW, 'film burn: señal 1'),
    foto(5.24, 'el anuncio (arriba)'),
    plano(6.10, 'grafico: el anuncio arrastra las ventas'), bop(6.40, O2, 'todas las ventas'),
    plano(7.40, 'Gabriel frente a las pantallas'), glitch(8.62, 'se caiga'),
    plano(8.967, 'grafico: variaciones'), bop(9.07, L1, 'lugar vacio 1'), bop(9.17, L2, 'lugar vacio 2'), bop(9.27, O1, 'lugar vacio 3'),
    foto(9.82, 'el anuncio que funciono'), clic(10.57, GR1, 'tilde: ya funciono'),
    tr(11.133, MOMO, AIRE_DEEP, 'golpe de zoom'), plano(11.80, 'zoom mas cerca'),
    plano(12.45, 'grafico: patrones'), clic(12.55, MG10, 'recuadros rojos'),
    plano(13.10, 'grafico: calendario de contenido'), clic(14.02, GR1, 'se tildan las piezas (predecible)'),
    # SEÑAL 2
    golpe(14.967, 'golpe: señal 2, la mas comun'), quemado(14.967, MOMO, 'film burn: señal 2'), plano(15.66, 'zoom afuera'),
    bop(16.28, L2, 'oferta 1'), bop(16.89, O1, 'oferta 2'),
    tr(17.50, SLOW, AIRE_BOT, 'golpe de zoom'),
    plano(18.70, 'evento de una marca (confianza)'),
    foto(19.733, 'el desconocido'),
    clic(20.60, CUR, 'pago en el celular'),
    tr(21.34, MOMO, AIRE_DEEP, 'golpe de zoom'),
    plano(22.30, 'frascos'), clic(22.40, MG7, 'X: nadie compro'),
    foto(23.40, 'la clienta que duda'), plano(24.267, 'zoom afuera'),
    plano(25.10, 'gomitas de cerca'), clic(25.76, MG13, 'X: por mas bueno que sea el anuncio'),
    # SEÑAL 3
    golpe(26.10, 'golpe: señal 3, la que impacta'), quemado(26.10, SLOW, 'film burn: señal 3'),
    plano(26.82, 'grafico: tus ingresos'), moneda(27.05, 'las monedas caen'),
    foto(27.90, 'llega la caja'), plano(28.50, 'la abre'),
    plano(29.10, 'grafico: tu margen'), glitch(29.84, 'te come el margen'),
    tr(30.767, SLOW, AIRE_BOT, 'film burn: y esto pasa porque'),
    plano(31.50, 'la clienta que ya compro'), foco(32.25, 'se apaga a gris'),
    bop(33.033, O1, 'mercado 1'), bop(33.243, L2, 'mercado 2'), bop(33.453, L1, 'mercado 3'),
    golpe(34.40, 'golpe: tiburones'),
    # LA OFERTA
    tr(35.567, MOMO, AIRE_DEEP, 'film burn: la oferta, auditar'),
    plano(38.60, 'zoom'),
    bop(39.50, O1, '10 marcas 1'), bop(39.75, L2, '10 marcas 2'), bop(40.00, L1, '10 marcas 3'),
    tr(40.30, SLOW, AIRE_BOT, 'tira de anuncios'), plano(41.40, 'zoom afuera'),
    # EL CIERRE
    tr(42.40, MOMO, AIRE_DEEP, 'el cierre: 20 minutos'),
    foto(43.55, 'consultoria'),
    plano(44.25, 'grafico: el embudo'), clic(44.60, GR6, 'la lupa'),
    plano(45.667, 'infografia: se ven igual de bien (una sola toma desde la revisión)'),
    tr(47.85, SLOW, AIRE_BOT, 'entra el plan de 6 meses (la imagen de Gabriel)'),
    plano(48.80, 'el plan se acerca y se desliza'),
    quemado(50.533, MOMO, 'film burn: el llamado'), clic(51.333, CUR, 'toque del cursor en el boton 3D'), bop(51.87, O2, 'Agendado: vuelta y particulas'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo57.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
