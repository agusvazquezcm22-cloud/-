"""Video 68 («Sus propias pruebas», NOW Foods) · sonidos v01 · receta 3 (paquete de Naza; sin Botanical, Deep Mini Whoosh ni approach_2).
Pocos eventos: cambios de seccion, la entrada de los graficos, los recuadros de las notas, la revelacion del logo y el llamado.
El montaje aplica solo la separacion de 0,9 s y la variacion de archivos (receta 3) y baja todo 7 dB respecto del 31.
Termina con la voz (DUR = crudo) y un fundido corto.
Uso: python3 sonido68_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SPD = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SPD}/sonidos')
RAW = f'{SPD}/crudos_62_68/crudo68.mp4'
DUR = 73.66


def suave(t, archivo, nota, **k):
    """Whoosh de seccion, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO
    foco(0.10, 'el laboratorio: frascos sin etiqueta (titulo)'),
    plano(2.34, 'grafico: Trampa (dos frascos, uno vacio)'),
    # LA FAMILIA
    tr(3.36, MOMO, AIRE_BOT, 'seccion: la familia'),
    clic(4.40, MG13, 'contador: casi 60 anos'),
    # EL ATAQUE
    suave(8.62, FASTB, 'seccion: el ataque (flechas rojas)', recorte=[0.0, 0.8]),
    bop(9.80, O1, 'Amazon'),
    bop(11.66, L1, 'grafico: Desconocidas (frascos con signo de pregunta)'),
    clic(13.20, GR6, 'subrayado: la promesa'),
    plano(14.88, 'la decision'),
    bop(15.70, L1, 'La decision mas controversial'),
    # LOS RESULTADOS
    tr(19.16, SLOW, AIRE_DEEP, 'seccion: el laboratorio'),
    clic(23.05, MG10, '12 marcas'),
    bop(24.75, O2, '5 se pintan de rojo'),
    clic(25.74, MG7, 'recuadro: 28,3 mg'),
    clic(26.75, GR1, '33 de berberina'),
    bop(28.20, L2, '30 de 33 fallaron'),
    # LA JUGADA
    suave(29.48, GC10, 'seccion: la jugada', recorte=[0.0, 0.9], pasabajos=5000),
    clic(31.55, CUR, 'toque en Publicar'),
    clic(33.50, MG13, 'recuadro punteado: los nombres'),
    plano(35.80, 'grafico: 0 %'),
    # EL NOMBRE
    tr(36.86, MOMO, AIRE_DEEP, 'la revelacion: el logo de NOW'),
    clic(38.20, MG10, 'recuadro: nine years'),
    # EL PORQUE
    plano(39.38, 'seccion: el porque (billetes)'),
    bop(43.62, O1, 'la capsula se abre vacia'),
    plano(45.74, 'En todas (los frascos se apagan)'),
    # EL CABO SUELTO
    bop(47.70, L1, 'las que fallaron'),
    plano(49.70, 'Nada'),
    clic(50.66, GR6, 'recuadro: la fecha'),
    clic(52.98, MG7, 'recuadro: 12 casi sin vitamina C'),
    # LA ENSENANZA
    tr(53.92, SLOW, AIRE_BOT, 'seccion: la ensenanza'),
    bop(56.50, O2, 'Somos los mejores (se desvanece)'),
    clic(57.55, MG13, 'recuadro: 12 marcas (HPLC)'),
    clic(58.84, GR1, 'recuadro rojo: la columna de resultados de NOW (comunicado)'),
    # EL ANUNCIO DE EJEMPLO
    suave(59.88, FASTB, 'seccion: tu anuncio', recorte=[0.0, 0.8]),
    clic(61.20, GR1, 'subrayado: La mejor calidad'),
    bop(62.05, L2, 'el anuncio gemelo'),
    plano(64.22, 'los logos se cambian'),
    clic(65.00, MG10, 'el signo ='),
    # LA HERRAMIENTA Y EL CIERRE
    tr(65.88, MOMO, AIRE_DEEP, 'Rayos X de tu anuncio'),
    plano(68.88, 'Sube tu anuncio'),
    bop(69.95, O1, 'el analisis'),
    clic(71.05, GR6, 'como mejorarlo'),
    bop(72.10, O2, 'tarjeta Comenta PRUEBA'),
    clic(73.12, CUR, 'Enviado'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-8:]))
