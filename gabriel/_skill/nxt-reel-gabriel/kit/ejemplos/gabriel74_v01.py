"""Video 74 · «Sabía mal» (Pocari Sweat) · v01.
Material juntado antes del crudo (tanda 72–79): personas siempre de video real; el 3D es de objetos (la lata azul, la bolsa de suero, el mapa, las cifras) o letras apoyadas en el video.
- Portada: un hombre escupe la bebida y SABÍA MAL va detrás de su pelo; en «horrible» las letras saltan y se subrayan en rojo.
- La imagen central es la lata azul lisa: sin marca hasta «La marca se llama Pocari Sweat» (30).
- Lo que dice la imagen no se repite en el subtítulo: +1.000 millones, Éxito seguro, el cartel de «no se burlen», 30 millones, +20 países, Agua con sal, ¿Hay otra?
- La guía pedía comparar el precio con Coca-Cola: Gabriel no lo dijo, así que no va.
- Las tomas con personas se reencuadraron (m8/py/componer.py) para que la cara quede siempre arriba del subtítulo.
Uso: GAB_ASSETS=<carpeta 74_pocari_sweat> python3 ../_kit/render_verde.py gabriel74_v01.py --out GABRIEL_74_v01.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import prensa, marco, rel, chico, led, raya, equis
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/74_pocari_sweat')
RAW = f'{SP}/crudos/crudo74.mp4'
DUR = 67.4667
CABEZA, CENTRO = 687, 517
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA, romo=64)
M = Material(C)
OSC = dict(color=(74, 78, 88), sombra=False)                   # texto chico sobre fondo claro: oscuro y sin sombra

# EL GANCHO (sin marca)
toma('1', 0.0000, 1.1667, M.d3('1', 1.17), 'C')                               # Mira lo que hicieron cuando les dijeron
toma('2', 1.1667, 2.5000, M.d3('2', 1.33), 'C')                               # que su marca sabía horrible
# SUBE: LA CIFRA
toma('3', 2.5000, 4.0333, M.d3('3', 1.53), 'C')                               # Esta bebida que compite con Gatorade
toma('4', 4.0333, 4.9000, M.d3('4', .87), 'C')                                # ha vendido más de
toma('4b', 4.9000, 5.8667, M.d3('4b', .97), 'C', chico('según CNN', 540, 532, .10, 42))      # mil millones de dólares
# SUBE: QUIÉN LA HIZO
toma('5', 5.8667, 6.8667, M('5'), 'CI')                                       # Y es una empresa japonesa
toma('6', 6.8667, 8.6000, M('6'), 'CD')                                       # que fabrica suero para los hospitales
toma('6b', 8.6000, 9.4000, M('6b'), 'CD')                                     # pero el de las venas
toma('7', 9.4000, 11.1667, M.d3('7', 1.77), 'C')                              # Y un día decidieron hacer el suero para tomar
toma('8', 11.1667, 12.0667, M('8', subir=55), 'CI')                                     # pero exclusivamente
toma('8b', 12.0667, 13.5333, M('8b'), 'CD')                                   # para cuando sudas
toma('9', 13.5333, 16.2667, M.d3('9', 2.73), 'C')                             # Con la experiencia que tenían, cualquiera diría que era un éxito seguro
# BAJA: LAS TIENDAS
toma('10', 16.2667, 16.9667, M.d3('10', .70), 'C')                            # Pero cuando salió
toma('11', 16.9667, 17.7000, M('11', subir=200), 'CD')                        # las tiendas decían
toma('12', 17.7000, 19.1000, M.d3('12', 1.40), 'C')                           # que eso no se iba a vender
# BAJA MÁS: EL PUNTO MÁS BAJO
toma('14', 19.1000, 20.0000, M('14'), 'C')                                    # Pero lo peor era que la gente
toma('15', 20.0000, 21.5667, M('15'), 'CI')                                   # lo probaba y no les gustaba
toma('16', 21.5667, 23.0000, M('16'), 'C')                                    # Hasta llegaron a decir públicamente
toma('16b', 23.0000, 24.1667, M('16b'), 'C')                                  # que no se burlaran de ellos
toma('16c', 24.1667, 25.8667, M.d3('16c', 1.70), 'C')                         # dándoles este tipo de cosas de tomar
# LA PREGUNTA
toma('17', 25.8667, 28.0333, M.d3('17', 2.17), 'C')                           # ¿Y qué haces cuando nadie quiere tu producto?
toma('18', 28.0333, 30.6667, M.d3('18', 2.63), 'C')                           # Lo normal sería por lo menos bajar un poco el precio
# EL MOMENTO MÁS LOCO
toma('19', 30.6667, 32.3000, M.d3('19', 1.63), 'C')                           # Pero ellos fueron más extremistas
toma('20', 32.3000, 33.5667, M.d3('20', 1.27), 'C')                           # lo empezaron a regalar
toma('21', 33.5667, 35.4333, M.d3('21', 1.87), 'C')                            # Y según la empresa, regalaron 30 millones
toma('21b', 35.4333, 36.9000, M('21b'), 'C')                                  # de muestras en un solo año
# BAJA: LA DUDA
toma('22', 36.9000, 37.8000, M.d3('22', .90), 'C')                            # ¿Pero haría sentido regalar
toma('24', 37.8000, 39.1333, M.d3('24', 1.33), 'C')                           # algo que sabe tan mal?
# SUBE: LA RESPUESTA
toma('25', 39.1333, 41.1000, M.d3('25', 1.97), 'C')                           # El secreto estaba en donde lo regalaban
toma('26', 41.1000, 42.0333, M.d3('26', .93), 'CD')                                 # Se fueron a los saunas
toma('27', 42.0333, 43.2000, M('27'), 'CI')                                   # y a las canchas de béisbol
toma('28', 43.2000, 44.2667, M('28'), 'CD')                                   # O sea, se lo daban a la gente
toma('28b', 44.2667, 46.2333, M('28b'), 'CI')                                 # justo cuando estaban sudando
# SUBE MÁS: EL RESULTADO
toma('29', 46.2333, 48.0333, M.d3('29', 1.80), 'C', chico('según la empresa', 540, 1118, .10, 40))   # Y al verano siguiente ya era un éxito
# LA MARCA
toma('30', 48.0333, 49.4333, M('30'), 'CI')                                   # La marca se llama Pocari Sweat
toma('31', 49.4333, 51.1333, M('31', subir=130), 'CD')                        # y esa bebida que las tiendas no querían
toma('32', 51.1333, 53.1667, M.d3('32', 2.03), 'C', chico('según CNN', 540, 376, .80, 42))    # hoy se vende en más de 20 países
# LA MORAL
toma('33', 53.1667, 55.4000, M.d3('33', 2.23), 'C')                           # El problema no es necesariamente que tu producto sepa mal
toma('34', 55.4000, 57.1333, M.d3('34', 1.73), 'C')                           # Ya que si lo prueba la persona equivocada
toma('35', 57.1333, 58.1000, M('35'), 'C', equis(540, 372, 430, .52))                    # y en el momento que no es
toma('36', 58.1000, 59.5000, M('36'), 'CI')                                   # es imposible que te diga otra cosa
# LA CONCLUSIÓN
toma('37', 59.5000, 61.5000, M('37'), 'CD')                                   # En este caso, si se lo das a alguien sentado en su casa
toma('38', 61.5000, 62.8333, M.d3('38', 1.33), 'CD')                          # te va a decir que sabe a agua con sal
toma('39', 62.8333, 64.4667, M('39'), 'CI')                                   # Ahora dáselo a alguien que acaba de sudar
toma('40', 64.4667, 65.3000, M.d3('40', .83), 'CI')                           # Te va a pedir otra
# EL CIERRE
toma('41', 65.3000, DUR, M('41', z=.03), 'C', tarjeta_seguir(.15, cy=152))                   # No olvides seguirme para más historias como esta
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 'Mira lo que hicieron',
 'cuando les dijeron',
 'que su marca sabía *horrible.',
 'Esta bebida que *compite', 'con *Gatorade',
 'ha *vendido', '~ ~ ~ ~ ~ ~',
 'Y es una empresa *japonesa',
 'que fabrica *suero',
 'para los *hospitales,',
 'pero el de las *venas.',
 'Y un día *decidieron',
 'hacer el suero para *tomar,',
 'pero *exclusivamente',
 'para cuando *sudas.',
 'Con la experiencia que *tenían,',
 'cualquiera diría que era un ~ ~',
 'Pero cuando *salió,',
 'las tiendas *decían',
 'que eso no se iba a *vender.',
 'Pero lo peor era que la *gente',
 'lo probaba y no les *gustaba.',
 'Hasta llegaron a decir *públicamente',
 'que no se burlaran de *ellos', '~ ~ ~ ~ ~ ~ ~',      # el papel dice «¡No se burlen dándome a tomar esto!»
 '¿Y qué haces cuando *nadie',
 'quiere tu *producto?',
 'Lo normal sería por lo *menos',
 'bajar un poco el *precio.',
 'Pero ellos fueron más *extremistas,',
 'lo empezaron a *regalar.',
 'Y según la empresa, *regalaron', '~ ~',
 'de muestras en un solo *año.',
 '¿Pero haría sentido *regalar',
 'algo que sabe tan ~',
 'El secreto *estaba',
 'en donde lo *regalaban.',
 'Se fueron a los *saunas',
 'y a las canchas de *béisbol.',
 'O sea, se lo daban a la *gente',
 'justo cuando estaban *sudando.',
 'Y al verano *siguiente',
 'ya era un *éxito.',
 'La marca se llama ~ *Pocari_Sweat',
 'y esa bebida que',
 'las tiendas no *querían',
 'hoy se *vende', '~ ~ ~ ~ ~',
 'El problema no es *necesariamente',
 'que tu producto sepa ~',
 'Ya que si lo *prueba',
 'la persona *equivocada',
 'y en el momento que no *es,',
 'es imposible que te diga otra *cosa.',
 'En este caso, si se lo *das',
 'a alguien sentado en su *casa,',
 'te va a decir que sabe a ~ ~ ~',
 'Ahora dáselo a *alguien',
 'que acaba de *sudar.',
 'Te va a pedir ~',
 'No olvides *seguirme',
 'para más historias como *esta.',
]
PAL = json.load(open(f'{SP}/v74/pal74_ok.json'))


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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'ha *vendido': .40, 'Y según la empresa, *regalaron': .45, 'hoy se *vende': .45}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .16 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
