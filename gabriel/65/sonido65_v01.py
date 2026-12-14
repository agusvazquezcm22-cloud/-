"""Video 65 («Roncar parece un chiste», Hostage Tape) · sonidos v01 · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
POCOS eventos: cambios de sección, la motosierra, la revelación de la marca, los contadores (2 años; ventas 2023 con
CUENTA al arrancar y MONEDA al llegar), la búsqueda tachada y el bombillo. Nada de Botanical, Deep Mini Whoosh ni approach_2.
Termina con su voz: sin sonido de cierre, fundido de 0,12 s.
Uso: python3 sonido65_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
CRUDO = f'{SP}/crudos_62_68/crudo65.mp4'
DUR = 72.1


def suave(t, archivo, nota, **k):
    """Whoosh de sección, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO
    plano(0.60, 'entra el ronquido (la pareja en la cama)'),
    bop(2.83, O1, 'Alex sonriendo: "la mayor bendición de su vida"'),
    suave(7.57, FASTB, 'la motosierra', recorte=[0.0, 0.8]),
    # EL MATRIMONIO
    tr(8.37, MOMO, AIRE_DEEP, 'sección: su esposa se va a otro cuarto'),
    bop(13.33, CUENTA, 'contador: 2 años'),
    plano(16.63, 'ráfaga: gente que ronca'),
    # PROBÓ DE TODO
    tr(19.10, SLOW, AIRE_BOT, '"Cuando tocó fondo"'),
    clic(22.10, MG10, 'se tachan los remedios ("pero nada funcionó")'),
    # LA CINTA
    suave(24.97, GC10, 'taparse la boca con una cinta', recorte=[0.0, 0.9], pasabajos=5000),
    plano(28.63, 'las cintas de farmacia que se despegan'),
    tr(34.07, MOMO, AIRE_BOT, 'revelación: la caja con el logo de Hostage Tape'),
    # LAS VENTAS
    bop(37.33, L1, 'gráfico de ventas: 2022'),
    bop(38.45, CUENTA, 'contador de 2023: arranca'),
    bop(39.25, MONEDA, 'contador de 2023: llega a US$14 M'),
    # LA ENSEÑANZA
    tr(47.63, SLOW, AIRE_DEEP, 'la enseñanza'),
    clic(52.30, GR1, 'se tacha "ideas de negocio"'),
    bop(60.67, O2, 'se prende el bombillo ("idea brillante")'),
    # CIERRE
    suave(64.13, GC10, 'cierre: "Lo que para muchos es un chiste"', recorte=[0.9, 1.6], pasabajos=5000),
    plano(69.37, 'una clienta se pone la cinta: "para decidir tomar acción"'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))
