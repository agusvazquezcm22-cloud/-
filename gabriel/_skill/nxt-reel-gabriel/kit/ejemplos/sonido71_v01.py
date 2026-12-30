"""Video 71 («No eres tú, es enero», Equinox) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que
acompañan, nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`).
Los tiempos salen de cada clip (cuándo toca el botón, cuándo se prende el cartel, cuándo se da vuelta el OPEN) y de cada escena 3D (cuándo se
arranca la hoja, cuándo cierra el candado, cuándo caen los discos). Dos golpes fuertes en todo el video: el aviso y el nombre de la marca.
El aviso negro que cae sobre los carteles y los discos son el mismo golpe pero sordo (pasa-bajos). Termina con su voz: lo último es el mensaje.
Uso: python3 sonido71_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo71.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 61.70


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo pesado que se apoya


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'la cámara entra al gimnasio'),
    glitch(2.70, 'se arranca el 31 de diciembre'),
    bop(4.25, O2, 'el brindis'),
    plano(6.15, 'la lapicera escribe'),
    # EL AVISO
    tr(7.42, SLOW, AIRE_BOT, 'pero imagina que entras'),
    plano(8.92, 'carga la página'),
    clic(10.13, CUR, 'toca Inscribirme'),
    golpe(11.66, 'el aviso'),
    clic(14.20, MG7, 'el candado se cierra'),
    # LA ESTRATEGIA MÁS ESTÚPIDA
    tr(16.86, MOMO, AIRE_BOT, 'suena a la estrategia más estúpida'),
    bop(18.85, L2, 'dice que no con la mano'),
    tr(20.92, SLOW, AIRE_DEEP, 'la tienda repleta'),
    clic(22.01, MG10, 'se enciende el cartel de Black Friday'),
    bop(23.23, O1, 'el cartel queda en CLOSED'),
    # LES CAYERON ENCIMA
    plano(24.15, 'caen los titulares'),
    clic(25.30, GR6, 'el círculo rojo'),
    foto(26.68, 'el jefe de la otra cadena'),
    clic(27.80, MG13, 'recuadro: it\'s just nonsense'),
    # PERO NO SE QUEDA AHÍ
    tr(28.92, MOMO, AIRE_DEEP, 'pero no se queda ahí'),
    clic(29.96, GR1, 'recuadro: a new record'),
    uno(31.00, 'bop', CUENTA, 'la avalancha de visitas', recorte=[0.0, 1.1], pasabajos=6000),
    plano(32.54, 'vuelan las hojas hasta el 11'),
    peso(34.62, 'caen los discos'),
    # LA MARCA
    tr(36.24, SLOW, AIRE_BOT, 'la recepción'),
    golpe(37.15, 'el nombre: Equinox'),
    plano(38.98, 'la etiqueta se balancea'),
    uno(39.93, 'bop', MONEDA, 'la etiqueta se da vuelta: el precio', pasabajos=8000),
    # POR QUÉ FUNCIONÓ
    tr(41.16, MOMO, AIRE_DEEP, '¿por qué les funcionó?'),
    bop(44.95, O2, 'las caminadoras vacías'),
    clic(46.45, GR6, 'subrayado: giving up just a few weeks later'),
    # TODOS IGUALES MENOS UNO
    clic(48.42, MG7, 'los carteles se pegan'),
    peso(50.27, 'el aviso negro cae entre los carteles'),
    clic(52.24, MG13, 'la reina voltea al rey'),
    # EL RESTO DEL AÑO Y LA HERRAMIENTA
    tr(53.14, SLOW, AIRE_BOT, 'el resto del año'),
    bop(54.95, L1, 'la bolsa'),
    foco(56.00, 'escanea la página'),
    bop(58.14, O1, 'las cinco ofertas'),
    clic(60.95, CUR, 'llega el mensaje'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
