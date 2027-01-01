"""Video 74 · «Sabía mal» (Pocari Sweat) · v02 · las 12 notas de Gabriel (30-12).
- Corte cada segundo y medio como maximo (antes habia tomas de mas de 2 s), gente y videos de salud en todo el video.
- La marca aparece desde el primer segundo con el nombre tapado (botella, sobres, sus videos oficiales) y se destapa en «La marca se llama Pocari Sweat».
- Gatorade = sus anuncios reales · «nadie quiere tu producto» = gente frustrada y una que rechaza · el precio = etiquetas y la oferta en movimiento.
- Del nombre en adelante, todo lo que era grafico simple paso a ser video o foto oficial de la marca.
Escenas y recortes: v74b/pocari74.py y v74b/clips74.sh. Uso: GAB_ASSETS=<carpeta 74_pocari_sweat> python3 ../_kit/render_verde.py gabriel74_v02.py --out GABRIEL_74_v02.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, raya, equis
from sobre2 import cartel, palabra
from marcas import A, revisar_marcas_usadas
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
P = f'{SP}/v74b/'
R = lambda n, ss=0.0, que='', **q: A(P + n + '.mp4', ss, que=que or n, **q)                   # recorte nitido o escena hecha para este video
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)
BL = (255, 255, 255)

# EL GANCHO: lo escupe · la botella con el nombre tapado · la mala cara · pulgar abajo
LIN = [chico(t, 540, y, -1, 74, color=BL) for t, y in (('Mira lo que hicieron', 770), ('cuando les dijeron que', 846), ('su marca sabía', 922))]
HO = lambda *a: palabra('HORRIBLE', 968, *a)
toma('1', 0.0000, 0.7667, R('c_escupe', .02, 'escupe la bebida'), 'C', varios(*LIN, HO()))
toma('1b', 0.7667, 1.4000, R('t_iones', .03, 'marca: la botella, nombre tapado', subir=330), 'C', varios(*LIN, HO()))
toma('1c', 1.4000, 2.1000, R('c_rubio2', .1, 'mala cara', subir=250), 'C', varios(*LIN, HO()))
toma('1d', 2.1000, 2.5333, R('c_pulgar2', .05, 'pulgar abajo', subir=300), 'C', varios(*LIN, HO(.04), raya(170, 910, 1218, .10, 13)))
# COMPITE CON GATORADE
toma('2', 2.5333, 3.1333, R('t_lluvia', .18, 'marca: llueven botellas, nombre tapado'), 'C')
toma('2b', 3.1333, 3.5667, R('c_gat3', .1, 'Gatorade: su anuncio', subir=415), 'CI')
toma('2c', 3.5667, 4.0333, R('c_gat4', .02, 'Gatorade: caen las botellas', subir=330), 'C')
C1 = dict(cy=236, tam=84, prefijo='+', sufijo=' millones USD', arriba='según CNN')
toma('3', 4.0333, 4.7000, R('t_salpica', .12, 'marca: la botella con salpicon, nombre tapado'), 'C', cartel(1000, .35, 1.50, **C1))
toma('3b', 4.7000, 5.3000, R('c_plata', .1, 'dolares'), 'CD', cartel(1000, .35, 1.50, corre=.6667, **C1))
toma('3c', 5.3000, 5.9333, R('t_sobres', .12, 'marca: llueven sobres, nombre tapado'), 'C', cartel(1000, .35, 1.50, corre=1.2667, **C1))
# QUIÉN LA HIZO
toma('4', 5.9333, 6.4000, R('c_tokio', .1, 'oficinas en Tokio'), 'CI')
toma('4b', 6.4000, 6.8667, R('c_tokio2', .1, 'Tokio'), 'CI')
toma('5', 6.8667, 7.6333, R('c_gotero', .1, 'el suero cae gota a gota'), 'CD')
toma('5b', 7.6333, 8.6000, R('c_cama', .1, 'internada con suero', subir=300), 'CD')
toma('5c', 8.6000, 9.4000, R('k_sangre', .1, 'marca: su video, la sangre por dentro'), 'CI')
toma('6', 9.4000, 10.1000, R('c_lab', .1, 'los cientificos deciden'), 'CI')
toma('6b', 10.1000, 11.2000, D3('7', .60), 'C')
toma('7', 11.2000, 11.8667, R('k_voley', .1, 'marca: su video, voley'), 'CD')
toma('7b', 11.8667, 12.6000, R('k_cara', .1, 'marca: su video, transpirada', subir=230), 'CD')
toma('7c', 12.6000, 13.5333, R('k_pesa', .1, 'marca: su video, entrena con pesas', subir=250), 'CI')
# LA EXPERIENCIA
toma('8', 13.5333, 14.1000, R('c_lab2', .1, 'el cientifico camina por la planta'), 'CI')
toma('8b', 14.1000, 14.7667, R('c_lab3', .1, 'el cientifico, seguro'), 'CD')
toma('9', 14.7667, 16.2667, D3('9', 1.18), 'C')
# LAS TIENDAS
toma('10', 16.2667, 16.9333, D3('10', subir=-195), 'C')
toma('11', 16.9333, 17.7000, R('c_encargado', .1, 'el encargado dice que no'), 'CI')
toma('12', 17.7000, 18.4000, R('c_super', .1, 'lo mira en el super'), 'CD')
toma('12b', 18.4000, 19.1000, R('c_traje2', .1, 'el comerciante no lo ve', subir=250), 'CD')
# LO PEOR
toma('13', 19.1000, 20.0333, R('c_soda', .1, 'la gente con sus botellas'), 'CI')
toma('14', 20.0333, 20.7333, R('c_trago', .1, 'lo prueba', subir=330), 'CI')
toma('14b', 20.7333, 21.5667, R('c_asco3', .2, 'no le gusta'), 'CI')
toma('15', 21.5667, 22.3000, R('c_prensa', .1, 'lo dicen en publico'), 'CD')
toma('15b', 22.3000, 23.0000, R('c_diario', .1, 'lo leen en el diario'), 'CI')
toma('16', 23.0000, 23.6000, R('c_cine2', .1, 'se rien todos', subir=250), 'CD')
toma('16b', 23.6000, 24.1667, R('c_rie', .1, 'se rie a carcajadas'), 'CI')
toma('16c', 24.1667, 25.3000, D3('16c', .35, subir=-180), 'C')
toma('16d', 25.3000, 25.8667, R('c_taza', .25, 'le sirven la taza', subir=350), 'C')
# NADIE QUIERE TU PRODUCTO
toma('17', 25.8667, 26.6000, R('c_frustra', .05, 'frustrado', subir=250), 'CI')
toma('17b', 26.6000, 27.2667, R('c_rechaza', .1, 'lo rechaza: no, gracias', subir=330), 'CD')
toma('17c', 27.2667, 28.0333, R('c_equipo2', .1, 'se agarra la cabeza', subir=250), 'CI')
# BAJAR EL PRECIO
toma('18', 28.0333, 28.6667, R('c_carrito', .1, 'el changuito con plata'), 'CD')
toma('18b', 28.6667, 29.3667, R('c_tags', .1, 'escribe los descuentos', subir=330), 'CD')
toma('18c', 29.3667, 30.6667, R('oferta', 0, 'marca: la oferta, el precio baja un poco'), 'C')
# LA REGALARON
toma('19', 30.6667, 31.2000, R('k_chispas', .1, 'marca: su video, chispas'), 'CI')
toma('19b', 31.2000, 32.3000, D3('19', .50, achicar=(.78, 150)), 'C')
toma('20', 32.3000, 33.5667, D3('20', subir=-230), 'C')
toma('21', 33.5667, 34.2000, R('t_sobre', .03, 'marca: una muestra en la mano, nombre tapado'), 'CD')
toma('21b', 34.2000, 35.4333, D3('21', .60, subir=-95), 'C')
toma('21c', 35.4333, 36.1500, R('c_shibuya', .1, 'el cruce de Shibuya'), 'CI')
toma('21d', 36.1500, 36.9000, D3('22'), 'C')
# LA DUDA
toma('22', 36.9000, 37.8000, R('c_duda', .1, 'lo piensa', subir=450), 'CI')
toma('23', 37.8000, 38.4667, R('c_mal1', .05, 'arruga toda la cara'), 'CI')
toma('23b', 38.4667, 39.1333, R('c_mal2', .1, 'otro que no le gusta', subir=200), 'CD')
# DÓNDE LO REGALABAN
toma('24', 39.1333, 39.8000, R('h_macro', 0, 'marca: su video, el envase helado'), 'CD')
toma('25', 39.8000, 41.1333, D3('25', .60), 'C')
toma('26', 41.1333, 42.0333, D3('26'), 'CD')
toma('27', 42.0333, 42.6500, R('c_bateo', .15, 'el batazo', subir=120), 'CI')
toma('27b', 42.6500, 43.2000, R('c_beis', .1, 'el jugador de beisbol'), 'CI')
toma('28', 43.2000, 43.7500, R('c_brazo', .1, 'le dan para tomar'), 'CD')
toma('28b', 43.7500, 44.2667, R('c_bosque', .05, 'toma despues de entrenar', subir=250), 'CD')
toma('29', 44.2667, 44.9000, R('k_corre', .1, 'marca: su video, corre'), 'CI')
toma('29b', 44.9000, 45.5500, R('c_boxeo', .1, 'la boxeadora, sin aire', subir=300), 'CI')
toma('29c', 45.5500, 46.2333, R('c_sudor4', .1, 'chorreando de sudor', subir=380), 'CD')
# EL VERANO SIGUIENTE: ya entra la marca, con el nombre tapado
toma('30', 46.2333, 46.9000, R('rie', .03, 'marca: su foto, feliz al sol'), 'CI')
toma('30b', 46.9000, 47.4500, R('h_transp', .1, 'marca: su video, el envase se llena'), 'C')
toma('30c', 47.4500, 48.0333, R('h_escarcha', .1, 'marca: su video, nombre tapado', subir=300, zf=[(.20, .36, .60, .46)]), 'C', chico('según la empresa', 540, 1150, .08, 42))
# EL NOMBRE
toma('31', 48.0333, 49.4333, R('revela', 0, 'marca: la botella y su nombre'), 'C')
toma('32', 49.4333, 50.1000, R('h_sube', .02, 'marca: su video, sale del humo', subir=250, vel=.79), 'C')
toma('32b', 50.1000, 50.6000, R('etiqueta', .02, 'marca: el nombre de cerca', vel=1.7), 'C')
toma('32c', 50.6000, 51.1333, R('tapa', .08, 'marca: la tapa'), 'C')
toma('33', 51.1333, 51.8000, R('h_vuela', .05, 'marca: su video, el envase gira', subir=300), 'C')
C2 = dict(cy=236, tam=100, prefijo='+', sufijo=' países', arriba='según CNN')
toma('34', 51.8000, 52.5000, R('ruleta', 0, 'marca: la botella, un color por pais', subir=-130), 'C', cartel(20, .05, .75, **C2))
toma('34b', 52.5000, 53.1667, R('gama', .02, 'marca: todo lo que vende', subir=-150), 'C', cartel(20, .05, .75, corre=.70, **C2))
# LA MORAL
toma('35', 53.1667, 54.2000, R('c_aburridos', .1, 'preocupado por su producto', subir=250), 'CI')
SM = [chico('que tu producto', 540, 822, -1, 78, color=BL)]
toma('36', 54.2000, 54.8000, R('h_hielo', 0, 'marca: su video, cae helado', vel=.90), 'C', varios(*SM, palabra('SEPA MAL', 896, color=BL)))
toma('36b', 54.8000, 55.4000, R('h_monte', .05, 'marca: su video, helado servido'), 'C', varios(*SM, palabra('SEPA MAL', 896, color=BL), raya(190, 890, 990, .22, 17)))
toma('37', 55.4000, 56.0500, R('c_frio', .1, 'muerta de frio', subir=430), 'CD')
toma('37b', 56.0500, 57.1333, R('c_manta', .1, 'tapada con una manta', subir=280), 'CD')
toma('38', 57.1333, 58.1000, R('c_escrit', .1, 'aburrido en la oficina', subir=270), 'CI', equis(262, 450, 320, .45))
toma('39', 58.1000, 58.8000, R('h_abre', 0, 'marca: su video, lo abre', vel=.84), 'C')
toma('39b', 58.8000, 59.5000, R('foto10', .03, 'marca: lo toma', subir=260), 'CI')
# LA CONCLUSIÓN
toma('40', 59.5000, 60.3000, R('foto9', .03, 'marca: te lo da en la mano', subir=330), 'C')
toma('41', 60.3000, 61.5000, R('c_sofa', .1, 'tirado en el sillon', subir=100), 'CD')
toma('42', 61.5000, 62.8333, D3('38', subir=-205), 'CD')
toma('43', 62.8333, 63.5000, R('k_bombero', .1, 'marca: su video, el bombero', subir=180), 'CI')
toma('43b', 63.5000, 64.4667, R('bebe', .03, 'marca: lo toma toda transpirada'), 'CI')
toma('44', 64.4667, 65.3000, R('h_sube', .55, 'marca: su video, el salpicon', subir=200), 'C')
# EL CIERRE: la marca y gente tomándola
SG = tarjeta_seguir(.12, cy=1180, esc=.89)          # zona segura: entre el subtitulo y la cabeza de Gabriel, sin tocar la interfaz de Instagram
def sigue(c): return lambda pil, tl, T: SG(pil, tl + c, T)
toma('45', 65.3000, 66.0000, R('promo13', .03, 'marca: la botella y el termo', subir=400), 'C', SG)
toma('45b', 66.0000, 66.7333, R('foto7', .03, 'marca: lo toma', subir=200), 'CI', sigue(.70))
toma('45c', 66.7333, DUR, R('japon', .04, 'marca: lo toma, el sol de Japon'), 'C', sigue(1.4333))
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 '~ ~ ~ ~', '~ ~ ~', '~ ~ ~ ~ ~',                         # el gancho: tres líneas y HORRIBLE
 'Esta bebida que *compite', 'con *Gatorade',
 'ha *vendido', '~ ~ ~ ~ ~ ~',                            # el cartel: +1.000 millones USD
 'Y es una empresa *japonesa',
 'que fabrica *suero',
 'para los *hospitales,',
 'pero el de las *venas.',
 'Y un día *decidieron',
 'hacer el suero para *tomar,',
 'pero *exclusivamente',
 'para cuando *sudas.',
 'Con la experiencia que *tenían,',
 'cualquiera diría que era un ~ ~',                       # el sello: Éxito seguro
 'Pero cuando *salió,',
 'las tiendas *decían',
 'que eso no se iba a *vender.',
 'Pero lo peor era que la *gente',
 'lo probaba y no les *gustaba.',
 'Hasta llegaron a decir *públicamente',
 'que no se burlaran de *ellos', '~ ~ ~ ~ ~ ~ ~',          # el papel dice «¡No se burlen dándome a tomar esto!»
 '¿Y qué haces cuando *nadie',
 'quiere tu *producto?',
 'Lo normal sería por lo *menos',
 'bajar un poco el *precio.',
 'Pero ellos fueron más *extremistas,',
 'lo empezaron a *regalar.',
 'Y según la empresa, *regalaron', '~ ~',                  # la pared: 30 millones
 'de muestras en un solo *año.',
 '¿Pero haría sentido *regalar',
 'algo que sabe tan *mal?',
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
 'hoy se *vende', '~ ~ ~ ~ ~',                             # el cartel: +20 países
 'El problema no es *necesariamente',
 '~ ~ ~ ~ ~',                                              # las letras: SEPA MAL, tachado
 'Ya que si lo *prueba',
 'la persona *equivocada',
 'y en el momento que no *es,',
 'es imposible que te diga otra *cosa.',
 'En este caso, si se lo *das',
 'a alguien sentado en su *casa,',
 'te va a decir que sabe a ~ ~ ~',                         # el globo: Agua con sal
 'Ahora dáselo a *alguien',
 'que acaba de *sudar.',
 'Te va a pedir *otra.',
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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'ha *vendido': .40, 'Y según la empresa, *regalaron': .45, 'hoy se *vende': .10}), SHOTS)
SUBS[0]['t0'] = 2.5333                        # el gancho lo dice la portada (tres líneas y HORRIBLE)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
