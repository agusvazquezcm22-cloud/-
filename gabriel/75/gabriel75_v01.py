"""Video 75 · «Buena racha» (Peloton) · v01.
Material juntado antes del crudo (tanda 72–79): personas siempre de video real; el 3D es de objetos (la bici sin marca, la curva, el cartel del gimnasio, las cifras) o letras apoyadas en el video.
- Portada: BUENA RACHA está escrito en la pantalla gigante del lugar, con la curva que despega, y el hombre festeja adelante (pantalla75.py). Vuelve al final, tachado en rojo (31b).
- La marca y el logo no se ven hasta «La marca se llama Peloton» (21): antes, la bici sin nombre.
- El fundador es siempre una silueta y no se lo nombra. Nunca «quebró».
- Lo que dice la imagen no se repite en el subtítulo: ≈ 2.000 millones, Mal producto, Semana 10, ≈ 2.000 USD, Cerrado / Abierto, ≈ 50.000 millones, 400 millones, 2.800 personas, Buena racha.
- OJO: en 42,8–46,0 Gabriel dice «casi 50 millones a menos de 3 mil». En pantalla van las cifras de su guía (≈ 50.000 millones y menos de 3.000 millones de dólares) y esas palabras se callan en el subtítulo.
Uso: GAB_ASSETS=<carpeta 75_peloton> python3 ../_kit/render_verde.py gabriel75_v01.py --out GABRIEL_75_v01.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, chulo, placa
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/75_peloton')
RAW = f'{SP}/crudos/crudo75.mp4'
DUR = 73.80
CABEZA, CENTRO = 692, 531
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA, romo=64)
M = Material(C)
MAR, NEG = dict(color=(74, 52, 26), sombra=False), (23, 24, 28)   # texto chico sobre el fondo claro del calendario: oscuro y sin sombra
CITA = [('«No creo que la gente vuelva', 44, 'SemiBold', NEG), ('corriendo a un gimnasio lleno»', 44, 'SemiBold', NEG), ('el fundador, revista Time, mayo de 2020', 30, 'Medium', (96, 100, 110))]

# EL GANCHO
toma('1', 0.0000, 1.0000, M('1'), 'C')                                        # Mira lo que puede causar
toma('2', 1.0000, 1.9000, M('2'), 'C')                                        # creer que una buena racha
toma('2b', 1.9000, 2.7667, M('2b'), 'C')                                      # va a durar para siempre
# LO QUE ESTÁ EN JUEGO
toma('3', 2.7667, 3.5667, M('3'), 'C')                                        # Este señor llegó a tener
toma('3b', 3.5667, 4.8667, M.d3('3b', 1.30), 'C')                             # casi 2 mil millones de dólares
toma('4', 4.8667, 6.7667, M.d3('4', 1.90), 'C')                               # pero años después perdió toda su plata
# LA CONTRADICCIÓN
toma('5', 6.7667, 8.2000, M.d3('5', 1.43), 'C')                               # Y no fue por tener un mal producto
toma('5b', 8.2000, 9.1667, M('5b'), 'CD')                                     # o un mal negocio
toma('6a', 9.1667, 10.5667, M('6a'), 'CI')                                    # Incluso la gente quería tanto su producto
toma('6b', 10.5667, 11.4333, M('6b'), 'CI')                                   # que hasta esperaba
toma('6c', 11.4333, 12.6333, M.d3('6c', 1.20), 'C', chico('8 a 10 semanas (feb-2021)', 540, 1138, .30, 44, **MAR))                           # 10 semanas
toma('7', 12.6333, 13.9333, M('7'), 'CI')                                     # con tal de tenerlo en su casa
# SUBE: EL PRODUCTO Y LA CIFRA
toma('8', 13.9333, 15.9333, M.d3('8', 2.00), 'CD')                            # Vendieron una bicicleta estática de 2 mil dólares
toma('8b', 15.9333, 17.0333, M('8b', ss=.10), 'C')                            # con clases en la pantalla
toma('9', 17.0333, 17.9000, M('9'), 'CD')                                     # Y en la pandemia
toma('9b', 17.9000, 18.9333, M.d3('9b', 1.03), 'C')                           # con los gimnasios cerrados
toma('10', 18.9333, 21.8667, M.d3('10', 2.93), 'C')                           # su empresa llegó a valer casi 50 mil millones de dólares
toma('11', 21.8667, 23.4000, M('11', subir=125), 'C', placa(CITA, 540, 1172, .22))                                    # Aquí cualquiera habría pensado lo mismo
toma('11b', 23.4000, 24.7333, M.d3('11b', 1.33), 'C', placa(CITA, 540, 1172))                         # que encontraron su mina de oro
toma('12', 24.7333, 25.7667, M('12'), 'C')                                    # Así que apostó en grande
toma('12b', 25.7667, 26.5000, M('12b'), 'CI')                                 # e invirtieron en una
toma('12c', 26.5000, 28.3667, M.d3('12c', 1.87), 'C')                         # fábrica de 400 millones de dólares
# BAJA: ABREN LOS GIMNASIOS
toma('13a', 28.3667, 29.4333, M('13a'), 'CI')                                 # Pero sucedió lo inevitable
toma('13', 29.4333, 30.7333, M.d3('13', 1.30), 'C')                           # los gimnasios abrieron
toma('14', 30.7333, 31.6333, M('14'), 'CD')                                   # y la gente volvió
toma('15', 31.6333, 33.7333, M.d3('15', 2.10), 'C')                           # Y esto se convirtió en su peor pesadilla
toma('16a', 33.7333, 35.1333, M('16a'), 'CI')                                 # De esta manera quedaron miles de
toma('16', 35.1333, 37.0333, M.d3('16', 1.90), 'C', placa([('Miles, sin vender', 74, 'ExtraBold', NEG)], 540, 190, .30, borde=.72))                           # bicicletas estáticas guardadas en bodegas
# BAJA MÁS: EL PUNTO MÁS BAJO
toma('17a', 37.0333, 37.8333, M('17a'), 'CD')                                 # En un solo día
toma('17', 37.8333, 40.2000, M.d3('17', 2.37), 'C')                           # su empresa tuvo que despedir a 2.800 personas
toma('18', 40.2000, 41.1667, M.d3('18', .97), 'C')                            # cancelar la fábrica
toma('19', 41.1667, 41.9667, M('19'), 'CI')                                   # y él tuvo
toma('19b', 41.9667, 42.7667, M('19b'), 'CD', chico('dejó de dirigir la empresa', 540, 1150, .10, 46))                                 # que hacerse a un lado
toma('20', 42.7667, 44.7333, M.d3('20', 1.97), 'C')                           # Pasó de valer casi 50.000 millones
toma('20b', 44.7333, 46.0000, M.d3('20b', 1.27), 'C', chico('valor a diciembre de 2026', 540, 322, .62, 44))                         # a menos de 3.000
# EL NOMBRE
toma('21', 46.0000, 47.1667, M('21'), 'CI')                                   # La marca se llama Peloton
toma('22a', 47.1667, 47.9333, M('22a'), 'C')                                  # y sigue viva
toma('22b', 47.9333, 49.2667, M('22b'), 'CI')                                 # En 2026, por primera vez
toma('22', 49.2667, 50.9667, M.d3('22', 1.70), 'C', chico('año fiscal 2026: primer año completo con ganancias', 540, 1138, .55, 40))                           # cerró el año con ganancias
# LA PREGUNTA
toma('23', 50.9667, 51.9333, M.d3('23', .97), 'C')                            # Pero entonces, ¿qué falló?
# LA RESPUESTA
toma('24', 51.9333, 53.2667, M('24'), 'CD', chulo(880, 250, 250, .86))                                   # El problema no estaba atado al producto
toma('25', 53.2667, 55.5667, M('25', subir=70), 'CI')                                   # fue no leer que era una situación temporal
# EL EJEMPLO
toma('26a', 55.5667, 56.9000, M('26'), 'C')                                   # Y a muchas marcas les pasa igual
toma('26', 56.9000, 58.1000, M.d3('26', 1.20), 'C')                           # Cuando un anuncio se pega
toma('27', 58.1000, 59.1000, M('27'), 'CD')                                   # creen que encontraron
toma('27b', 59.1000, 59.8333, M.d3('27b', .73), 'C')                          # su mina de oro
toma('28', 59.8333, 61.6333, M.d3('28', 1.80), 'C')                           # Pero es inevitable que ese anuncio deje de funcionar
toma('29', 61.6333, 62.4667, M('29'), 'CI')                                   # Así como a este hombre
toma('29b', 62.4667, 63.4667, M('29b'), 'CD')                                 # le abrieron los gimnasios
toma('30', 63.4667, 64.9000, M('30'), 'C')                                    # y su imperio empezó a tambalear
# EL CIERRE
toma('31', 64.9000, 66.1667, M('31'), 'CI')                                   # Por eso las marcas más exitosas
toma('31b', 66.1667, 67.3333, M.d3('31b', 1.17), 'C')                         # no dependen de una racha
toma('32', 67.3333, 68.2000, M('32'), 'C')                                    # Crean sistemas
toma('32b', 68.2000, 69.1000, M('32b'), 'CD')                                 # que siguen vendiendo
toma('32c', 69.1000, 70.5333, M('32c'), 'CI')                                 # sin importar las circunstancias
toma('33', 70.5333, 72.2333, M('33'), 'CD')                                   # Y aprenden a leerlas
toma('33b', 72.2333, DUR, M('33b'), 'CI')                                     # para estar siempre un paso adelante
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 'Mira lo que puede *causar',
 'creer que una buena *racha',
 'va a durar para *siempre.',
 'Este señor llegó a *tener', '~ ~ ~ ~ ~ ~',              # el cartel: ≈ 2.000 millones USD
 'pero años después *perdió',
 'toda su *plata.',
 'Y no fue por tener un ~ ~',                              # las letras: MAL PRODUCTO, tachado
 'o un mal *negocio.',
 'Incluso la gente *quería',
 'tanto su *producto',
 'que hasta *esperaba', '~ ~',                             # el calendario: SEMANA 10
 'con tal de tenerlo en su *casa.',
 'Vendieron una bicicleta *estática', '~ ~ ~ ~',           # la etiqueta: ≈ 2.000 USD
 'con clases en la *pantalla.',
 'Y en la *pandemia,',
 'con los gimnasios ~',                                    # el cartel: CERRADO
 'su empresa llegó a *valer', '~ ~ ~ ~ ~ ~',               # el cartel: ≈ 50.000 millones USD
 'Aquí cualquiera habría *pensado',
 'lo mismo, que *encontraron',
 'su mina de *oro.',
 'Así que apostó en *grande',
 'e invirtieron en una *fábrica', '~ ~ ~ ~ ~',             # el cartel: 400 millones USD
 'Pero sucedió lo *inevitable,',
 'los gimnasios ~',                                        # el cartel: ABIERTO
 'y la gente *volvió.',
 'Y esto se *convirtió',
 'en su peor *pesadilla.',
 'De esta manera *quedaron',
 'miles de *bicicletas',
 'estáticas guardadas en *bodegas.',
 'En un solo *día,',
 'su empresa tuvo que *despedir', '~ ~ ~',                 # el cartel: 2.800 personas
 '~ la *fábrica',                                          # el sello: CANCELADA
 'y él tuvo',
 'que hacerse a un *lado.',
 'Pasó de *valer', '~ ~ ~', '~ ~ ~ ~ ~',                   # los carteles: ≈ 50.000 millones → menos de 3.000 millones USD
 'La marca se llama *Peloton',
 'y sigue *viva.',
 'En *2026,',
 'por primera *vez,',
 'cerró el año con *ganancias.',
 'Pero entonces, ¿qué *falló?',
 'El problema no estaba',
 'atado al *producto,',
 'fue no leer que era',
 'una situación *temporal.',
 'Y a muchas marcas les pasa *igual.',
 'Cuando un anuncio se *pega,',
 'creen que *encontraron',
 'su mina de *oro.',
 'Pero es inevitable que ese *anuncio',
 'deje de *funcionar.',
 'Así como a este *hombre',
 'le abrieron los *gimnasios',
 'y su imperio empezó a *tambalear.',
 'Por eso las marcas más *exitosas',
 'no dependen de una ~',                                   # las letras: BUENA RACHA, tachado
 'Crean sistemas que siguen *vendiendo',
 'sin importar las *circunstancias.',
 'Y aprenden a *leerlas',
 'para estar *siempre',
 'un paso *adelante.',
]
PAL = json.load(open(f'{SP}/v75/pal75_ok.json'))


def armar(palabras, guion, alarga={}):
    """armar_tarjetas, pero los tramos que se callan ('~ ~ ~': lo dice la imagen) no ocupan lugar. alarga: {tarjeta: s} = cuanto puede
    quedarse una tarjeta despues de su ultima palabra cuando la sigue un tramo callado."""
    p2, g2, i = [], [], 0
    for tj in guion:
        n = len(tj.split(' ')); ws = [dict(w) for w in palabras[i:i + n]]; i += n
        if set(tj.split(' ')) == {'~'}: continue
        ws[-1]['e'] += alarga.get(tj, 0.0); p2 += ws; g2.append(tj)
    assert i == len(palabras), (i, len(palabras))
    return armar_tarjetas(p2, g2, dur=DUR, min_tarjeta=0.7, min_clave=0.8)


SUBS = pegar_a_cortes(armar(PAL, GUION, {'Pasó de *valer': .40, 'que hasta *esperaba': .10, 'su empresa tuvo que *despedir': .20, 'Este señor llegó a *tener': .20}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .16 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
