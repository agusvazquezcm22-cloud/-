"""Video 64 («De a cucharada», The Coconut Cult) · sonidos v03 · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
Los efectos siguen a las tomas nuevas de la v03: el salon oscuro, el sello TOP SECRET (el unico golpe), la pagina del guion
que se rompe, los mensajes, el sello de cera y la invitacion, el microscopio, las secciones y la tarjeta de Seguir.
Fuera los contadores (US$39, +1 millon, +140 %): esos numeros ya no se dibujan. Dos efectos nunca a menos de 0,9 s (a mano).
Nada de Botanical, Deep Mini Whoosh ni approach_2. Termina con su voz ("estas" llega al final del crudo): DUR = 72,667 y
fundido de 0,03 s, entero despues de la ultima palabra.
Uso: python3 sonido64_v03.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
CRUDO = f'{SP}/crudos_62_68/crudo64.mp4'
DUR = 72.667


def suave(t, archivo, nota, **k):
    """Whoosh de seccion, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO (oscuro, de suspenso)
    plano(1.70, 'manos que escriben en la compu ("Este guionista de comedia")'),
    tr(2.63, MOMO, AIRE_DEEP, 'se entra al salon oscuro con humo rojo ("monto una secta")'),
    plano(3.63, 'la reunion secreta con mascaras y velas'),
    golpe(5.67, 'cae el sello TOP SECRET sobre el carnet negro ("por pertenecer a ella")'),
    # LOS ANGELES Y EL GUION
    tr(6.57, SLOW, AIRE_BOT, 'seccion: Los Angeles (letrero de Hollywood)'),
    plano(7.73, 'se escribe la pagina del guion'),
    plano(9.61, 'la pagina del guion se rompe ("termino odiandolo")'),
    # LA COCINA
    tr(12.30, MOMO, AIRE_BOT, 'seccion: la cocina de su mama'),
    bop(17.40, O2, 'entran los mensajes ("¿Te queda mas?")'),
    # EL COMEDIANTE Y SU CULTO
    tr(19.27, SLOW, AIRE_DEEP, 'seccion: "Como buen comediante"'),
    clic(21.20, GR6, 'se rompe el sello de cera de la carta'),
    bop(22.15, O1, 'sube la invitacion ("Estas invitado")'),
    tr(23.43, MOMO, AIRE_DEEP, 'seccion: el ritual de sus seguidores'),
    plano(26.93, 'la chica que advierte con el dedo'),
    plano(30.23, 'el estadio lleno ("un millon de personas")'),
    # UN YOGURT
    tr(34.88, SLOW, AIRE_BOT, 'revelacion: "Un yogurt"'),
    foco(39.17, 'el microscopio ("probioticos")'),
    bop(40.90, O2, 'cara de sorpresa ("caro")'),
    tr(42.77, MOMO, AIRE_BOT, 'seccion: se graban en TikTok'),
    plano(44.07, 'la famosa cucharada'),
    plano(46.30, 'el frasco en la cocina ("nacio en la cocina de su mama")'),
    # COCONUT CULT
    tr(48.03, SLOW, AIRE_DEEP, 'revelacion: "hoy se llama Coconut Cult"'),
    bop(50.47, L1, 'los frascos con la cuchara ("mas del 140 %")'),
    # LA ENSENANZA
    suave(55.40, GC10, 'la ensenanza ("Y aqui esta lo interesante")', recorte=[0.0, 0.9], pasabajos=5000),
    clic(61.83, GR1, 'la cucharita medidora ("exactamente")'),
    bop(64.40, L2, 'la app marca el dia ("habito")'),
    # CIERRE
    suave(67.03, FASTB, 'cierre: "nada mas valioso" (el frasco Vitamin C Punch)', recorte=[0.0, 0.8]),
    bop(68.80, O2, 'el carrito del super ("vuelve a comprar")'),
    bop(71.00, O1, 'entra la tarjeta de Seguir'),
    clic(72.10, CUR, 'toque en Seguir'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))
