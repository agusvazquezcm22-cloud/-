"""Video 63 («Lo que nadie se atrevía a decir», Happy V) · sonidos v02. Receta 3 (como el 60): pocos efectos, solo el paquete
de Naza, 7 dB por debajo de la receta del 31, nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas.
Sin Botanical, sin Deep Mini Whoosh, sin approach_2. Nada en el primer segundo (el gancho es la cara de Daniella).
v02: los efectos siguen a los cortes y a las animaciones nuevas (anuncio rechazado, notificaciones, puertas, mensajes directos);
sin contador. Termina con su voz: después de "escucharlo" (72,78 s) no suena nada; fundido de 0,10 s.
Uso: python3 sonido63_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
RAW = f'{SP}/crudos_62_68/crudo63.mp4'
DUR = 72.96


def suave(t, archivo, nota, **k):
    """Whoosh de seccion, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO (sin sonido en el primer segundo)
    bop(1.60, O1, 'justo después de "vergüenza": Daniella y Hans'),
    # CINCO AÑOS DE MÉDICO EN MÉDICO
    tr(6.32, MOMO, AIRE_DEEP, 'pantalla completa: vuelve a la farmacia'),
    plano(12.46, 'la doctora (a pantalla completa)'),
    # LA IDEA
    plano(16.80, 'la farmacia: la sección femenina'),
    plano(18.96, 'Hans, su novio'),
    suave(20.78, GC10, 'el laboratorio: crean algo para mujeres', recorte=[0.0, 0.9], pasabajos=5000),
    # NO PODÍAN ANUNCIARLO
    tr(24.10, SLOW, AIRE_BOT, 'el anuncio de Daniella'),
    glitch(25.12, 'el anuncio queda rechazado'),
    bop(26.40, O2, 'llega la primera notificación de rechazo'),
    clic(27.40, MG7, 'llega la tercera notificación'),
    clic(30.20, GR1, 'se cierra la primera puerta'),
    golpe(31.20, 'se cierra la última puerta'),
    # PRENDIÓ LA CÁMARA
    tr(36.18, MOMO, AIRE_BOT, 'Daniella se pone a grabar'),
    foco(38.40, '"prendió la cámara": Daniella grabándose'),
    plano(40.00, 'la clienta grabándose en el espejo'),
    bop(42.62, O1, 'llega el primer mensaje'),
    bop(43.97, L1, 'siguen llegando mensajes'),
    # LA MARCA
    suave(46.50, FASTB, 'revelación: La marca se llama Happy V', recorte=[0.0, 0.8]),
    plano(47.76, 'la línea de empaque'),
    bop(51.30, L2, 'Daniella y Hans en su stand: sin inversionistas'),
    # LA ENSEÑANZA
    tr(52.567, SLOW, AIRE_DEEP, 'Daniella, segura (otro video)'),
    plano(54.70, 'las clientas'),
    plano(60.967, 'ráfaga de videos de Daniella'),
    # CIERRE
    tr(67.32, MOMO, AIRE_DEEP, 'cierre: "Así que no esperes más"'),
    bop(70.96, O2, 'entra la tarjeta de compartir'), clic(72.06, CUR, 'toque en Enviar'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.10, bajar=max(BAJAR, 7.0))[-12:]))
