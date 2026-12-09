"""Video 57 («Las 3 señales», anuncio de la consultora) · sonidos v04: un whoosh suave en cada film burn (los de 30,77 y 35,57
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
    bop(1.62, O1, 'rafaga 1'), bop(2.01, L2, 'rafaga 2'), bop(2.41, L1, 'rafaga 3'),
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
    plano(13.10, 'cinta de produccion'), foto(14.00, 'un sobre por dia'),
    # SEÑAL 2
    golpe(14.967, 'golpe: señal 2, la mas comun'), quemado(14.967, MOMO, 'film burn: señal 2'), plano(15.66, 'zoom afuera'),
    bop(16.28, L2, 'oferta 1'), bop(16.69, O1, 'oferta 2'), bop(17.10, L1, 'oferta 3'),
    tr(17.50, SLOW, AIRE_BOT, 'golpe de zoom'),
    plano(18.70, 'la medica (confianza)'),
    foto(19.733, 'el desconocido'),
    clic(20.60, CUR, 'pago en el celular'),
    tr(21.34, MOMO, AIRE_DEEP, 'golpe de zoom'),
    plano(22.30, 'frascos'), clic(22.40, MG7, 'X: nadie compro'),
    foto(23.40, 'la clienta que duda'), plano(24.40, 'zoom afuera'),
    plano(25.10, 'gomitas de cerca'), clic(25.76, MG13, 'X: por mas bueno que sea el anuncio'),
    # SEÑAL 3
    golpe(26.10, 'golpe: señal 3, la que impacta'), quemado(26.10, SLOW, 'film burn: señal 3'),
    plano(26.82, 'grafico: tus ingresos'), moneda(27.05, 'las monedas caen'),
    foto(27.90, 'llega la caja'), plano(28.50, 'la abre'),
    plano(29.10, 'grafico: tu margen'), glitch(29.84, 'te come el margen'),
    tr(30.767, SLOW, AIRE_BOT, 'film burn: y esto pasa porque'),
    plano(31.50, 'la clienta que ya compro'), foco(32.25, 'se apaga a gris'),
    bop(33.00, O1, 'mercado 1'), bop(33.21, L2, 'mercado 2'), bop(33.42, L1, 'mercado 3'),
    golpe(34.40, 'golpe: tiburones'),
    # LA OFERTA
    tr(35.567, MOMO, AIRE_DEEP, 'film burn: la oferta, auditar'),
    bop(36.40, O1, 'rafaga marcas 1'), bop(36.80, L2, 'rafaga 2'), bop(37.20, L1, 'rafaga 3'), bop(37.60, O2, 'rafaga 4'),
    bop(38.00, L2, 'rafaga 5'), bop(38.40, O1, 'rafaga 6'),
    plano(38.60, 'zoom'),
    bop(39.50, O1, '10 marcas 1'), bop(39.75, L2, '10 marcas 2'), bop(40.00, L1, '10 marcas 3'),
    tr(40.30, SLOW, AIRE_BOT, 'tira de anuncios'), plano(41.40, 'zoom afuera'),
    # EL CIERRE
    tr(42.40, MOMO, AIRE_DEEP, 'el cierre: 20 minutos'),
    foto(43.55, 'consultoria'),
    plano(44.25, 'grafico: el embudo'), clic(44.60, GR6, 'la lupa'),
    plano(45.667, 'infografia: se ven igual de bien'), plano(46.55, 'infografia: por dentro, no'),
    tr(47.85, SLOW, AIRE_BOT, 'golpe de zoom'),
    plano(48.65, 'mentoria'),
    clic(49.67, GR1, 'tilde 1'), clic(49.89, GR1, 'tilde 2'), clic(50.11, GR1, 'tilde 3'),
    quemado(50.533, MOMO, 'film burn: el llamado'), clic(51.333, CUR, 'toque del cursor en el boton 3D'), bop(51.87, O2, 'Agendado: vuelta y particulas'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo57.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
