"""Video 78 · «Nadie le cree» (Liquid Death) · v01.
Material juntado antes del crudo (tanda 72–79): personas siempre de video real (siluetas y espaldas); el 3D es de objetos (la lata, la claqueta, el tubo de la colecta, los escalones, el muro, las cifras).
- Portada: NADIE LE CREE con el hombre parado en la abertura de la «A», contra el sol (portada78.py).
- Hasta «La marca se llama Liquid Death» (24) solo se ve NUESTRA lata blanca, «MUERTE», sin calavera. Ahí se le prende la luz a la lata real (lata24.py). La cara del fundador aparece recién en la 25.
- Netflix va escrito a mano en la claqueta: sin logo.
- La lata no existía: se dibuja en la computadora (14b), se vacía en «no existía» (15) y vuelve punteada en la bodega (20). Nunca «engañó», «mentira», «preventa» ni «vendió algo que no existía».
- Lo que dice la imagen no se repite en el subtítulo: Netflix, MUERTE, 150.000, 1.500 (dos veces), 3.000.000, 1,6 millones, 1.400 millones.
- Frase que no estaba en la guía: «Pasó de rogar a tener una inversión enorme» → el vaso vacío que pide y la lluvia de billetes.
Uso: GAB_ASSETS=<carpeta 78_liquid_death> python3 ../_kit/render_verde.py gabriel78_v01.py --out GABRIEL_78_v01.mp4"""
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

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/78_liquid_death')
RAW = f'{SP}/crudos/crudo78.mp4'
DUR = 76.90
CABEZA, CENTRO = 661, 536
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA)
M = Material(C)
NEG = (23, 24, 28)
paso = lambda txt, cx=540, t0=.12: placa([(txt, 66, 'ExtraBold', NEG)], cx, 196, t0)

# EL GANCHO
toma('1', 0.0000, 1.0667, M('1'), 'C')                                        # Mira hasta dónde es capaz de llegar
toma('2', 1.0667, 2.5667, M('2'), 'C')                                        # alguien cuando nadie le cree
# ALGO CONOCIDO
toma('3', 2.5667, 4.4667, M.d3('3', 1.90), 'CD')                              # Este señor hacía comerciales para Netflix
toma('4', 4.4667, 6.5333, M('4', ss=0), 'CD')                                  # el trabajo soñado para muchas personas
# LO RARO
toma('5', 6.5333, 7.8667, M('5'), 'CI')                                       # Sin embargo, él quería vender agua
toma('6', 7.8667, 9.0667, M('6', ss=1.30), 'C', chico('Adentro: agua', 540, 1142, .20, 48))      # en lata como las de cerveza
toma('7', 9.0667, 11.3667, M.d3('7', 2.30), 'C')                              # y curiosamente con la palabra muerte en su nombre
# BAJA: NADIE LE CREE
toma('8', 11.3667, 12.3333, M('8'), 'C')                                      # pero nadie le creyó
toma('9', 12.3333, 13.3667, M('9'), 'CI')                                     # Decían que ninguna tienda
toma('9b', 13.3667, 15.0000, M.d3('9b', 1.63), 'CI')                          # iba a vender agua con ese nombre
# SUBE: LA COLECTA
toma('10', 15.0000, 16.0667, M('10'), 'C')                                     # Como nadie le daba la plata
toma('10b', 16.0667, 17.5333, M('10b', subir=180), 'C')                       # decidió pedírsela directamente a la gente
toma('11', 17.5333, 20.3667, M.d3('11', 2.83), 'C')                           # con el objetivo de recolectar 150.000 dólares
# EL PUNTO MÁS BAJO
toma('12', 20.3667, 21.8667, M('12'), 'C')                                    # Pero cuando finalmente acabó la colecta
toma('12b', 21.8667, 22.7667, M('12b'), 'CI')                                 # se llevó la sorpresa de que
toma('13', 22.7667, 24.5333, M.d3('13', 1.77), 'C')                           # solo pudo juntar unos 1.500
# LA IMAGEN
toma('14', 24.5333, 25.7667, M('14'), 'CI')                                   # Y sin saber qué más inventar
toma('14b', 25.7667, 26.9667, M('14b', ss=.15, vel=1.5), 'CD')                # se dibujó la lata en el computador
toma('15', 26.9667, 27.8000, M('15'), 'CD')                                   # porque no existía
toma('16', 27.8000, 29.2667, M.d3('16', 1.47), 'CD')                          # y gastó 1.500 dólares
toma('16_2', 29.2667, 30.6667, M('16', ss=1.8667), 'CD')                       # grabando un solo comercial
toma('16b', 30.6667, 32.0667, M('16b', ss=.50), 'CD')                         # como si el agua ya se vendiera
# SUBE: LA RESPUESTA DE LA GENTE
toma('17a', 32.0667, 33.2000, M('17a'), 'C')                                  # Y para sorpresa de muchos
toma('17', 33.2000, 34.0667, M('17'), 'C')                                    # cuatro meses después
toma('17b', 34.0667, 36.0667, M('17b', ss=.15), 'CD', placa([('CNBC', 38, 'Bold', NEG)], 250, 1160, .30, aire=(26, 14)))         # ese comercial ya tenía 3 millones de vistas
toma('18', 36.0667, 37.7333, M('18'), 'CD')                                   # dueños de tiendas escribiendo para comprarle
toma('19', 37.7333, 39.2333, M('19'), 'C')                                    # y cientos de personas preguntándole
toma('19b', 39.2333, 40.4667, M('19b'), 'CD')                                 # si de verdad existía
# EL GOLPE
toma('20', 40.4667, 42.6667, M.d3('20', 2.20), 'C', placa([('0 latas', 76, 'ExtraBold', NEG)], 540, 186, .85, borde=1.25))                           # Todo eso sin haber fabricado una sola lata
# LE CREEN
toma('21', 42.6667, 44.2667, M('21', ss=0, vel=.80), 'C')                     # Con estas pruebas, ahí sí le creyeron
toma('21b', 44.2667, 45.4000, M('21b'), 'C')                                  # los inversionistas que le pusieron
toma('22', 45.4000, 47.2333, M.d3('22', 1.83), 'C')                           # 1,6 millones de dólares
toma('22b', 47.2333, 48.0333, M('22b'), 'C')                                  # Pasó de rogar
toma('22c', 48.0333, 49.2667, M('22c', ss=.30), 'C')                          # a tener una inversión enorme
toma('23', 49.2667, 51.1000, M('23'), 'CD')                                   # y ahí sí fabricó su primera lata
# EL NOMBRE
toma('24', 51.1000, 52.8000, M('24'), 'CI')                                   # La marca se llama Liquid Death
toma('25', 52.8000, 54.0333, M('25'), 'C')                                      # En cinco años, según la empresa
toma('25b', 54.0333, 55.9333, M.d3('25b', 1.90), 'CI')                        # llegó a valer 1.400 millones de dólares
toma('26', 55.9333, 57.0333, M('26', ss=.10), 'C')                            # vendiendo agua
# LOS TRES PASOS
toma('27', 57.0333, 59.4333, M.d3('27', 2.40), 'C')                           # Y su estrategia se basó en tres pasos que puedes copiar
toma('28', 59.4333, 60.2333, M.d3('28', .80), 'C')                            # Primero, antes
toma('28_2', 60.2333, 61.4667, M('28'), 'C')                                  # de fabricar de manera masiva
toma('29', 61.4667, 63.8000, M('29'), 'CI', paso('1. Muéstralo'))             # muestra tu producto para conseguir esa prueba social
toma('30', 63.8000, 64.5333, M.d3('30', .73), 'C')                            # Luego analiza cómo
toma('30_2', 64.5333, 65.4667, M('30'), 'C', paso('2. Mira cómo responden', t0=.05))             # responde la gente
toma('30b', 65.4667, 66.5000, M('30b'), 'CD')                                 # cuando ya ve tu marca
toma('31', 66.5000, 68.9333, M('31'), 'C')                                    # y verifica si realmente hay una oportunidad de mercado
toma('32', 68.9333, 69.8333, M.d3('32', .90), 'C')                            # Y tercero, usa esos
toma('32_2', 69.8333, 70.8333, M('32'), 'C', paso('3. Usa esos números', t0=.05))                # números para abrir puertas
toma('33', 70.8333, 71.9333, M.d3('33', 1.10), 'C')                           # Con la prueba social, la barrera
toma('33b', 71.9333, 73.9333, M('33b', ss=1.25), 'C')                         # para demostrar el potencial baja muchísimo
# EL CIERRE
toma('34', 73.9333, 75.4667, M('34'), 'CI', tarjeta_compartir(0.15))          # Mándaselo a la persona que necesita verlo
toma('34b', 75.4667, DUR, M('34b'), 'CI')                                     # antes de sacar nuevos productos
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 'Mira hasta dónde es capaz de *llegar',
 'alguien cuando nadie le *cree.',
 'Este señor hacía *comerciales', '~ ~',                   # la claqueta: Netflix
 'El trabajo *soñado',
 'para muchas *personas.',
 'Sin embargo, él quería vender *agua',
 'en lata como las de *cerveza,',
 'y curiosamente con la *palabra',
 '~ en su *nombre,',                                       # la lata: MUERTE
 'pero nadie le *creyó.',
 'Decían que ninguna *tienda',
 'iba a vender agua con ese *nombre.',
 'Como nadie le daba la *plata,',
 'decidió *pedírsela',
 'directamente a la *gente',
 'con el objetivo de *recolectar', '~ ~ ~',                # el tubo: 150.000 USD
 'Pero cuando finalmente',
 'acabó la *colecta,',
 'se llevó la *sorpresa',
 'de que solo pudo *juntar', '~ ~',                        # el cartel: 1.500 de 150.000 USD
 'Y sin saber qué más *inventar,',
 'se dibujó la lata en el *computador',
 'porque no *existía,',
 'y *gastó', '~ ~',                                        # el cartel: 1.500 USD
 'grabando un solo *comercial,',
 'como si el agua ya se *vendiera.',
 'Y para sorpresa de *muchos,',
 'cuatro meses *después,',
 'ese comercial ya *tenía', '~ ~ ~ ~',                     # la tablet: 3.000.000 de vistas
 'dueños de tiendas *escribiendo',
 'para *comprarle',
 'y cientos de personas *preguntándole',
 'si de verdad *existía.',
 'Todo eso sin haber *fabricado',
 'una sola *lata.',
 'Con estas *pruebas,',
 'ahí sí le *creyeron',
 'los inversionistas que le *pusieron', '~ ~ ~ ~',         # el cartel: 1,6 millones USD
 'Pasó de *rogar',
 'a tener una inversión *enorme',
 'y ahí sí *fabricó',
 'su primera *lata.',
 'La marca se llama *Liquid_Death,', '~',
 'en cinco años, según la *empresa,',
 'llegó a *valer', '~ ~ ~ ~',                              # el cartel: 1.400 millones USD
 'vendiendo *agua.',
 'Y su estrategia se basó en *tres',
 'pasos que puedes *copiar.',
 'Primero, antes de *fabricar',
 'de manera *masiva,',
 'muestra tu producto para *conseguir',
 'esa prueba *social.',
 'Luego analiza cómo',
 'responde la *gente',
 'cuando ya ve tu *marca',
 'y verifica si *realmente',
 'hay una oportunidad de *mercado.',
 'Y tercero, usa esos *números',
 'para abrir *puertas.',
 'Con la prueba social, la *barrera',
 'para demostrar el *potencial',
 'baja *muchísimo.',
 'Mándaselo a la *persona',
 'que necesita *verlo',
 'antes de sacar nuevos *productos.',
]
PAL = json.load(open(f'{SP}/v78/pal78_ok.json'))
PAL[97]['s'] = 24.50                                      # «Yyyy sin saber»: la tarjeta entra con la imagen, no con la «Y» alargada
PAL[202]['e'] = PAL[203]['e']                             # «Liquid Death» va junto en una sola palabra clave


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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'y *gastó': .42, 'llegó a *valer': .30, 'con el objetivo de *recolectar': .10}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .16 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
