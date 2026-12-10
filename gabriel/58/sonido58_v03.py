"""Video 58 · sonidos v03 (correcciones de Gabriel, 2026-12-10): los eventos de la v02 (receta 3: 7 dB más bajo, nunca dos
efectos a menos de 0,9 s, nunca el mismo archivo dos veces seguidas) con los cambios de imagen de la v03:
montaña de dinero que va a Meta (monedas), las tres imágenes de las señales, Meta mandando el dinero a un solo anuncio,
la semana de contenido y 2 ofertas en vez de 3. En "Después de auditar más de 120 marcas" (38,83-41,87) va el video de
prueba social de Gabriel: queda solo el film burn de 38,83 (sin los 6 golpes de la ráfaga).
2.ª vuelta: sin los efectos de los cortes que se fueron (planilla y unboxing de IM8, la segunda toma de la infografía);
un bop cuando se llena la semana 2 (17,0) y otro cuando llegan los clientes nuevos (20,33).
Uso: python3 sonido58_v03.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

AQUI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('s58v2', os.path.join(AQUI, 'sonido58_v02.py'))
s2 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s2)
s57 = s2.s57
A, SON, DUR = s2.A, s2.SON, s2.DUR

FUERA = {'grafico: el presupuesto sube', 'sube el presupuesto', 'sube mas', 'grafico: el anuncio arrastra las ventas', 'todas las ventas',
         'Gabriel frente a las pantallas', 'cinta de produccion', 'oferta 2', 'oferta 3', 'la medica (confianza)',
         'rafaga marcas 1', 'rafaga 2', 'rafaga 3', 'rafaga 4', 'rafaga 5', 'rafaga 6', 'alerta 1', 'alerta 2', 'alerta 3',
         'un sobre por dia', 'llega la caja', 'la abre', 'infografia: por dentro, no'}      # 2.ª vuelta: esos cortes ya no están
EVENTOS = [e for e in s2.EVENTOS if e['nota'] not in FUERA]
EVENTOS += [
    plano(2.10, 'v03: la montaña de dinero'), s57.moneda(2.45, 'v03: el dinero vuela hacia Meta'),
    bop(6.67, O1, 'v03: imagen de la señal 1'), bop(6.84, L2, 'v03: imagen de la señal 2'), bop(7.01, L1, 'v03: imagen de la señal 3'),
    plano(9.37, 'v03: Meta y los 3 anuncios de la misma marca'), s57.moneda(9.62, 'v03: el dinero cae en un solo anuncio'),
    plano(10.67, 'v03: Gabriel frente a la computadora (sigue a las 11,57 la mujer estresada, sin efecto: quedan a 0,9 s)'),
    plano(16.37, 'v03: la semana de contenido'),
    bop(17.00, L1, 'v03 (2.ª vuelta): se llena la semana 2, "de contenido predecible" (sin la planilla de IM8)'),
    bop(20.33, L2, 'v03 (2.ª vuelta): llegan los clientes nuevos, +1 (sin el unboxing de IM8)'),
    bop(29.62, O1, 'oferta 2 (v03: son 2)'),
    plano(31.43, 'v03: confianza'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo58.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
