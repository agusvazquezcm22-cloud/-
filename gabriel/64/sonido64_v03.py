"""Video 64 («De a cucharada», The Coconut Cult) · sonidos v02 (los mismos tiempos que v01) · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
POCOS eventos: cambios de sección, los contadores (US$39, +1 millón, +140 %), la compu que se cierra, los mensajes, el
sticker de advertencia, la X roja, las dos revelaciones ("Un yogurt" y "Coconut Cult") y la tarjeta de Seguir.
Nada de Botanical, Deep Mini Whoosh ni approach_2. Termina con su voz: fundido de 0,12 s.
Uso: python3 sonido64_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
CRUDO = f'{SP}/crudos_62_68/crudo64.mp4'
DUR = 72.667


def suave(t, archivo, nota, **k):
    """Whoosh de sección, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO
    plano(1.70, 'el guion en el celular ("Este guionista de comedia")'),
    bop(2.92, O1, 'se levantan las cucharas (la "secta", en broma)'),
    bop(4.22, CUENTA, 'contador: US$39'),
    # LOS ANGELES Y LA COCINA
    tr(6.58, MOMO, AIRE_DEEP, 'sección: Los Ángeles (letrero de Hollywood)'),
    clic(9.63, GR1, 'subrayado rojo de la cita de TODAY'),
    clic(10.94, MG13, 'se cierra la compu de golpe'),
    tr(12.94, SLOW, AIRE_BOT, 'sección: la cocina de su mamá'),
    bop(17.60, O2, 'entran los mensajes ("¿Te queda más?")'),
    # EL COMEDIANTE Y SU CULTO
    tr(19.26, MOMO, AIRE_BOT, 'sección: "Como buen comediante"'),
    bop(20.95, O1, 'globo "¡Únete al culto!"'),
    tr(23.44, SLOW, AIRE_DEEP, 'sección: el ritual de sus seguidores'),
    bop(25.62, O2, 'la silueta del frasco con "?"'),
    clic(27.90, GR6, 'sticker de advertencia'),
    clic(29.83, MG10, 'X roja sobre el frasco ("entero")'),
    bop(31.52, MONEDA, 'el contador llega a +1.000.000 de vistas'),
    # UN YOGURT
    tr(34.88, MOMO, AIRE_BOT, 'revelación: "Un yogurt"'),
    bop(35.94, O1, 'círculo rojo en el frasco ("no uno cualquiera")'),
    bop(39.26, L2, 'los probióticos en la cuchara'),
    clic(41.78, MG13, '"caro": entra el dinero'),
    tr(42.74, SLOW, AIRE_BOT, 'sección: se graban en TikTok'),
    plano(44.06, 'la famosa cucharada'),
    plano(45.58, 'amanecer: cada mañana'),
    # COCONUT CULT
    tr(48.04, MOMO, AIRE_DEEP, 'revelación: "hoy se llama Coconut Cult"'),
    bop(50.78, CUENTA, 'contador: +140 %'),
    # LA ENSEÑANZA
    suave(55.36, GC10, 'la enseñanza ("Y aquí está lo interesante")', recorte=[0.0, 0.9], pasabajos=5000),
    clic(63.22, GR1, 'reloj: "cuándo"'),
    bop(64.40, L1, 'hábito: se llenan los días'),
    # CIERRE
    suave(67.02, FASTB, 'cierre: "nada más valioso" (el frasco Vitamin C Punch en primer plano)', recorte=[0.0, 0.8]),
    bop(67.83, O2, 'aparece el diamante ("valioso")'),
    bop(68.99, O1, 'caen los frascos al carrito'),
    bop(71.00, O1, 'entra la tarjeta de Seguir'),
    clic(72.10, CUR, 'toque en Seguir'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))
