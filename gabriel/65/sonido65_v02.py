"""Video 65 («Roncar parece un chiste», Hostage Tape) · sonidos v02 · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
Sobre los cortes de gabriel65_v02.py. POCOS eventos: cambios de sección, la motosierra, la revelación de la marca, los pedidos
de Shopify (entra el primero; después las notificaciones de venta) y el interruptor que prende la luz ("idea brillante").
Fuera los de los gráficos que ya no están (contador de 2 años, tachados, gráfico y contador de ventas, bombillo).
Receta 3 entera: nunca dos efectos a menos de 0,9 s (separar por defecto; la v01 usaba separar=0).
Nada de Botanical, Deep Mini Whoosh ni approach_2.
Termina con su voz: sin sonido de cierre. "comentarios" se apaga en 71,95-71,99 s (-38 a -51 dB) y el audio del crudo
termina en 72,067 con una respiración a -34 dB: fundido de 0,10 s (72,00-72,10), entero después de la palabra y sin
cortar la respiración de golpe (con 0,03 s quedaría cortada en seco en 72,067).
Uso: python3 sonido65_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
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
    bop(2.14, O1, 'Alex sonriendo: "pero le dieron la mayor bendición de su vida"'),
    suave(7.46, FASTB, 'la motosierra (sube hasta el corte de 8,37; 0,11 s antes que en la v01 para quedar a mas de 0,9 s de la transición)', recorte=[0.0, 0.8]),
    # EL MATRIMONIO
    tr(8.37, MOMO, AIRE_DEEP, 'sección: su esposa se va a otro cuarto'),
    plano(16.63, 'ráfaga: gente que ronca'),
    # PROBÓ DE TODO
    tr(19.10, SLOW, AIRE_BOT, '"Cuando tocó fondo"'),
    # LA CINTA
    suave(24.97, GC10, 'taparse la boca con una cinta', recorte=[0.0, 0.9], pasabajos=5000),
    plano(28.63, 'las cintas de farmacia (Breath FIX) que se despegan'),
    tr(34.07, MOMO, AIRE_BOT, 'revelación: la tira de Hostage Tape a contraluz'),
    # LAS VENTAS
    bop(38.20, L1, 'Shopify: entra el primer pedido ("en un solo año")'),
    bop(39.69, MONEDA, 'Shopify: se apilan las notificaciones de venta ("más de 15 veces")'),
    # LA ENSEÑANZA
    tr(47.63, SLOW, AIRE_DEEP, 'la enseñanza'),
    clic(60.03, MG7, 'aprieta el interruptor y se prende la luz ("idea brillante")'),
    # CIERRE
    suave(64.13, GC10, 'cierre: "Lo que para muchos es un chiste" (se burlan de ella)', recorte=[0.9, 1.6], pasabajos=5000),
    plano(69.37, 'una clienta saca la cinta para usarla: "para decidir tomar acción"'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.10, bajar=max(BAJAR, 7.0), variar=False)[-8:]))
