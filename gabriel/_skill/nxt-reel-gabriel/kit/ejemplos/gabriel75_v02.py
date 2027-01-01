"""Video 75 · «Racha» (Peloton) · v02 · las 15 notas de Gabriel (30-12).
- Corte cada segundo y medio como maximo. Desde el primer cuadro se ve gente usando los equipos de la marca, con el nombre tapado hasta «La marca se llama Peloton».
- «Este señor», «él tuvo que hacerse a un lado» y «este hombre» = foto real del fundador (TIME). Lo que penso: la nota real de TIME con la frase marcada.
- Perder toda la plata = billetera vacia y el contador que baja a cero · despidos = el jefe la echa y la gente se va · pesadilla = se despierta sobresaltado.
- Temporal = pandemia y despues gente en el gimnasio · la segunda «mina de oro» = excavadora y lingotes.
- El cierre (contenido, venta, envios, tendencias) y la ultima toma son de la marca. Sin faro, binoculares, hielo ni montaña rusa.
Escenas y recortes: v75b/bicis75.py y v75b/clips75.sh. Uso: GAB_ASSETS=<carpeta 75_peloton> python3 ../_kit/render_verde.py gabriel75_v02.py --out GABRIEL_75_v02.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, raya, placa, chulo
from sobre2 import cartel, palabra
from marcas import A, B, F, V, revisar_marcas_usadas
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
P = f'{SP}/v75b/'; FO = P + 'foley_sin.jpg'; FOL = f'{SP}/marca/fund/foley_time.jpg'
R = lambda n, ss=0.0, que='', **q: A(P + n + '.mp4', ss, que=que or n, **q)                   # recorte nitido o escena hecha para este video
PE = lambda k, ss, que='', **q: B('peloton', k, ss, que='marca: ' + que, **q)
MA = lambda k, ss, que='', **q: V(k, ss, que='marca: ' + que, **q)
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)
MU = ' millones USD'; NEG = (23, 24, 28); BL = (255, 255, 255)
MAR = dict(color=(74, 52, 26), sombra=False)                   # texto chico sobre fondo claro
CITA = [('«No creo que la gente vuelva', 44, 'SemiBold', NEG), ('corriendo a un gimnasio lleno»', 44, 'SemiBold', NEG), ('el fundador, revista Time, mayo de 2020', 30, 'Medium', (96, 100, 110))]

# EL GANCHO: en la bici, nombre tapado · corre · la racha
LIN = [chico('Mira lo que puede causar', 540, 812, -1, 78, color=BL), chico('creer que una buena', 540, 892, -1, 78, color=BL)]
toma('1', 0.0000, 0.8333, R('r_wa', 0, 'marca: pedalea y levanta el brazo', zf=[(.27, .60, .28, .17)]), 'C', varios(*LIN, palabra('RACHA', 946)))
toma('1b', 0.8333, 1.6333, PE('19717', .85, 'corre en la cinta', zf=[(.60, .60, .08, .07)]), 'C', varios(*LIN, palabra('RACHA', 946)))
toma('1c', 1.6333, 2.1000, PE('61164', 20.22, 'corre, de cerca'), 'C', varios(*LIN, palabra('RACHA', 946, .02), raya(270, 810, 1196, .08, 12)))
toma('1d', 2.1000, 2.7667, MA('m14221', .9, 'corre, visto desde arriba', zf=[(.10, .09, .80, .055)]), 'C')
# ESTE SEÑOR
toma('2', 2.7667, 3.5667, F(FO, cx=47, zoom=1.15, cy=55, z=.07, que='el fundador real'), 'CI')
C2 = dict(cy=236, tam=84, prefijo='≈ ', sufijo=MU, arriba='según contó él mismo (2024)')
toma('2b', 3.5667, 4.2333, PE('63755', 8.0, 'entrenan de a dos'), 'CD', cartel(2000, .08, 1.02, **C2))
toma('2c', 4.2333, 4.9000, PE('61164', 6.2, 'entrena sobre la cinta', zf=[(.88, .59, .12, .10)]), 'CD', cartel(2000, .08, 1.02, corre=.6667, **C2))
toma('3', 4.9000, 5.5333, R('r_desp', .05, 'se agarra la cara', subir=170), 'CI')
toma('3b', 5.5333, 6.7667, R('r_bill', .1, 'vacia la billetera: cae la ultima moneda'), 'CI', cartel(0, .20, 1.05, cy=236, tam=84, sufijo=MU, desde=2000))
# NO FUE EL PRODUCTO
toma('4', 6.7667, 7.4667, R('r_gira', .02, 'marca: gira la pantalla de la bici'), 'C')
toma('4b', 7.4667, 8.2000, R('giro', 0, 'marca: la bici girando'), 'C', varios(palabra('MAL PRODUCTO', 896, color=BL), raya(84, 996, 984, .42, 16)))
toma('4c', 8.2000, 9.1667, PE('07898', 10.35, 'tres personas con el equipo', cx=50), 'C', varios(chico('o un', 540, 822, -1, 78, color=BL), palabra('MAL NEGOCIO', 896, color=BL), raya(84, 996, 990, .58, 16)))
toma('5', 9.1667, 9.9000, R('r_compra', .1, 'compra con la tarjeta'), 'CD')
toma('5b', 9.9000, 10.5667, PE('82926', 22.0, 'corre en su casa, contenta', corte=1.0, zf=[(.14, .77, .72, .06)]), 'CI')
toma('5c', 10.5667, 11.1000, R('r_slot', .6, 'marca: pedalea en su estudio'), 'CI')
toma('5d', 11.1000, 11.8000, R('r_espera', .05, 'espera en la ventana'), 'CD')
toma('6', 11.8000, 12.6333, D3('6cz', .30), 'C', chico('8 a 10 semanas (feb-2021)', 540, 1138, .10, 44, **MAR))
toma('7', 12.6333, 13.2000, R('r_courier', .05, 'llega la caja'), 'CI')
toma('7b', 13.2000, 13.9333, F(P + 'ent_sin.jpg', cx=29, z=.06, que='marca: la bici en el living'), 'CI')
# QUÉ VENDÍAN
toma('8', 13.9333, 14.6667, R('colores', 0, 'marca: la bici real'), 'C')
toma('8b', 14.6667, 15.2333, R('r_ride', .1, 'marca: pedalea fuerte'), 'CD')
toma('8c', 15.2333, 15.9667, D3('8', 1.25, subir=-150, correr=62), 'C')
toma('9', 15.9667, 16.5333, R('r_clase', .03, 'marca: la clase en la pantalla', zf=[(.36, .345, .28, .055)]), 'C')
toma('9b', 16.5333, 17.0333, R('r_toca', 0, 'marca: toca la pantalla', vel=.90), 'C')
toma('10', 17.0333, 17.9000, R('r_encierro', .1, 'encerrado en casa', subir=230), 'CI')
toma('10b', 17.9000, 18.9333, D3('9b'), 'C')
toma('11', 18.9333, 19.7667, PE('82926', 16.3, 'camina en su casa', zf=[(.10, .115, .82, .085), (.18, .765, .60, .095), (.66, .78, .36, .17)], corte=1.0), 'CI')
C5 = dict(cy=236, tam=84, prefijo='≈ ', sufijo=MU, arriba='enero de 2021')
toma('11b', 19.7667, 20.7667, MA('m83539', 5.91, 'corre frente al espejo'), 'CD', cartel(50000, .04, 1.55, **C5))
toma('11c', 20.7667, 21.8667, MA('m14221', 7.2, 'corre, de costado', zf=[(.55, .75, .14, .10)]), 'CD', cartel(50000, .04, 1.55, corre=1.0, **C5))
# LO QUE PENSÓ
toma('12', 21.8667, 22.4000, F(FO, cx=48, zoom=1.75, cy=48.6, z=.05, que='el fundador de cerca'), 'CI', placa(CITA, 540, 1172, .12))
toma('12b', 22.4000, 23.4000, R('nota', 0, 'la nota real de TIME con la frase marcada', achicar=(.94, 145)), 'C', placa(CITA, 540, 1172, -1))
toma('13', 23.4000, 24.0667, R('r_wc', .02, 'marca: corre de frente'), 'CD')
toma('13b', 24.0667, 24.7333, D3('11b', .30), 'C')
# LA APUESTA
toma('14', 24.7333, 25.7667, R('r_chips', 0, 'todas las fichas'), 'C')
toma('14b', 25.7667, 26.5000, R('r_planos', .05, 'los planos'), 'CD')
toma('14c', 26.5000, 27.1333, R('r_robot', .1, 'el robot trabajando'), 'CD')
toma('14d', 27.1333, 28.3667, D3('12c', .58, subir=-168), 'C')
# LO INEVITABLE
toma('15', 28.3667, 28.9333, R('r_nurse', .1, 'llega la vacuna'), 'CI')
toma('15b', 28.9333, 29.4333, R('r_mascara', .15, 'se saca el barbijo'), 'CI')
toma('15c', 29.4333, 30.6000, D3('13', .05), 'C')
toma('15d', 30.6000, 31.1000, R('r_gym2', .1, 'vuelven al gimnasio'), 'CD')
toma('15e', 31.1000, 31.6333, V(100529, 6.3, cx=68, que='corren en el gimnasio'), 'CD')
toma('16', 31.6333, 32.6333, R('r_grito', .03, 'grita desesperado', subir=470), 'CI')
toma('16b', 32.6333, 33.7333, R('r_pes', .25, 'se despierta de una pesadilla'), 'CI')
# LO QUE QUEDÓ
toma('17', 33.7333, 34.6000, R('r_cont', .1, 'contenedores varados'), 'CD')
toma('17b', 34.6000, 35.9000, D3('16', .55), 'C', placa([('Miles, sin vender', 74, 'ExtraBold', NEG)], 540, 345, .25, borde=.72))
toma('17c', 35.9000, 37.0333, R('r_forklift', .1, 'mueve la mercaderia en la bodega'), 'CI')
toma('18', 37.0333, 37.8333, R('r_jefe', .05, 'el jefe le da la noticia'), 'CD')
toma('18b', 37.8333, 38.7667, R('r_sale', .05, 'se levanta y se va'), 'CI')
C8 = dict(cy=236, tam=84, sufijo=' personas', arriba='8 de febrero de 2022')
toma('18c', 38.7667, 39.4667, V(39858, 9.0, vel=1.9, que='le caen los papeles encima'), 'CD', cartel(2800, .05, .90, **C8))
toma('18d', 39.4667, 40.2000, R('r_gente', .1, 'se van todos'), 'CD', cartel(2800, .05, .90, corre=.70, **C8))
toma('19', 40.2000, 41.1667, D3('18z', subir=-56), 'C')
toma('20', 41.1667, 41.9667, F(FO, cx=43, zoom=1.38, cy=47, z=.06, fuera=True, que='el fundador real'), 'CI')
toma('20b', 41.9667, 42.7667, R('r_maletin', .1, 'se va caminando con su maletin'), 'CD', chico('dejó de dirigir la empresa', 540, 1150, .10, 46))
# DE 50.000 A 3.000
C6 = dict(cy=236, tam=84, sufijo=MU)
toma('21', 42.7667, 43.6000, MA('m10247', 13.75, 'sigue corriendo', zf=[(.18, .735, .66, .045)]), 'CI')
toma('21b', 43.6000, 44.6000, R('r_velas', .1, 'mira la cotizacion'), 'C', cartel(50000, -2, -1, prefijo='≈ ', arriba='enero de 2021', **C6))
toma('21c', 44.6000, 45.9667, R('r_sola', 0, 'marca: la bici sola, se apaga la luz', vel=.90, zf=[(.36, .55, .20, .10)]), 'C', cartel(3000, .10, .75, desde=50000, prefijo='< ', arriba='valor a diciembre de 2026', **C6))
# EL NOMBRE
toma('22', 45.9667, 46.6333, PE('82926', 27.0, 'corre: las piernas en la cinta', corte=1.0, zf=[(.24, .765, .56, .07)]), 'CI')
toma('22b', 46.6333, 47.3667, R('r_marco', 0, 'marca: el nombre en el marco de la bici', vel=.95), 'C')
toma('22c', 47.3667, 47.9333, MA('m50898', .3, 'arriba de la cinta con el nombre', subir=60), 'CI')
toma('22d', 47.9333, 48.8000, PE('73603', .6, 'el equipo nuevo'), 'C')
toma('22e', 48.8000, 49.6667, PE('73603', 9.12, 'levanta las mancuernas'), 'CI')
toma('23', 49.6667, 50.9667, D3('22', .38, achicar=(.85, 120)), 'C', chico('año fiscal 2026: primer año completo con ganancias', 540, 1138, .30, 40))
# LA PREGUNTA
toma('24', 50.9667, 51.9333, PE('19717', 11.1, 'mira a camara'), 'CI')
toma('25', 51.9333, 52.6000, MA('m14221', 22.7, 'el producto y su nombre'), 'C')
toma('25b', 52.6000, 53.2667, R('chulo', 0, 'marca: la bici real con su nombre'), 'C', chulo(900, 1165, 190, .28))
toma('26', 53.2667, 54.4000, R('r_ventana', .1, 'pandemia: con barbijo en la ventana'), 'CI')
toma('26b', 54.4000, 55.5667, V(100555, 2.5, cx=34, que='gente de vuelta en el gimnasio'), 'CD')
# LES PASA A TODAS
toma('27', 55.5667, 56.3000, R('r_mujer', .1, 'maneja su marca'), 'CD')
toma('27b', 56.3000, 56.9667, R('r_equipo', .1, 'un equipo chico'), 'CI')
toma('28', 56.9667, 58.1000, D3('26', .06, achicar=(.88, 62)), 'C')
toma('29', 58.1000, 59.1000, R('r_excav', .1, 'cavando'), 'CD')
toma('29b', 59.1000, 59.8333, R('r_oro2', .02, 'lingotes de oro'), 'C')
toma('30', 59.8333, 60.7000, R('r_scroll', .1, 'pasa los anuncios de largo'), 'CI')
toma('30b', 60.7000, 61.6333, D3('28', .80, achicar=(.88, 62)), 'C')
toma('31', 61.6333, 62.4667, F(FOL, cx=48, zoom=1.28, cy=50, z=.07, que='el fundador real'), 'CI')
toma('31b', 62.4667, 63.4667, R('r_gym', .1, 'entrena en el gimnasio'), 'CD')
toma('31c', 63.4667, 64.1667, MA('m84887', 11.2, 'dos cintas frente a frente'), 'C')
toma('31d', 64.1667, 64.9000, PE('82926', 34.68, 'pliega la cinta', corte=1.0, zf=[(.26, .765, .50, .06)]), 'CI')
# EL CIERRE: la marca y vender siempre
toma('32', 64.9000, 65.5333, MA('m84887', 13.1, 'corre con la clase'), 'CI')
toma('32b', 65.5333, 66.1667, R('r_wd', .05, 'marca: elige la clase'), 'CI')
NO = [chico('no dependen de una', 540, 892, -1, 78, color=BL)]
toma('33', 66.1667, 66.7667, MA('m10247', 42.30, 'corre de cerca'), 'C', varios(*NO, palabra('RACHA', 946)))
toma('33b', 66.7667, 67.3333, PE('61164', 22.76, 'fuerza con mancuernas'), 'C', varios(*NO, palabra('RACHA', 946, .20), raya(250, 830, 1056, .24, 18)))
toma('34', 67.3333, 68.1333, R('r_graba', .03, 'graba contenido'), 'CD')
toma('34b', 68.1333, 68.9333, R('r_pago', .1, 'una compra mas'), 'CI')
toma('34c', 68.9333, 69.7000, R('r_cajas', .1, 'salen los pedidos'), 'CD')
toma('34d', 69.7000, 70.5333, MA('m14221', 12.0, 'mueve el equipo, desde arriba', zf=[(.10, .09, .80, .055)]), 'CI')
toma('35', 70.5333, 71.2000, R('r_papeles', .1, 'lee los numeros'), 'CD')
toma('35b', 71.2000, 71.8000, R('r_pizarra', .1, 'dibuja la tendencia'), 'CI')
toma('36', 71.8000, 72.4333, PE('19717', .04, 'los pies en la cinta'), 'C')
toma('36b', 72.4333, 73.1333, PE('63755', 9.5, 'avanzan juntos'), 'CI')
toma('36c', 73.1333, DUR, R('r_wb', .02, 'marca: arriba de la cinta con el nombre', subir=190), 'C')
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 '~ ~ ~ ~ ~', '~ ~ ~ ~ ~',                                 # el gancho: dos líneas y RACHA
 'va a durar para *siempre.',
 'Este señor llegó a *tener', '~ ~ ~ ~ ~ ~',              # el cartel: ≈ 2.000 millones USD
 'pero años después *perdió',
 'toda su *plata.',
 'Y no fue por tener un ~ ~',                              # las letras: MAL PRODUCTO, tachado
 '~ ~ ~ ~',                                               # las letras: MAL NEGOCIO, tachado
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
 '~ ~ ~ ~ ~',                                   # vuelve RACHA, tachada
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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'Este señor llegó a *tener': .20, 'que hasta *esperaba': .10, 'Pasó de *valer': .40, 'su empresa tuvo que *despedir': .20, 'su empresa llegó a *valer': .15}), SHOTS)
SUBS[0]['t0'] = 2.1                           # el gancho lo dice la portada (dos líneas y RACHA)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
