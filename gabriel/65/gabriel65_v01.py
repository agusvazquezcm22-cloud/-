"""Video 65 · "Roncar parece un chiste" (Hostage Tape, Alex Neist) · v01
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True): Gabriel recortado sobre la otra mitad desenfocada y
oscurecida. Vistas de la guia: 'DIV' = YO ABAJO (video arriba), 'ARR' = YO ARRIBA, None = COMPLETA (solo su voz).
Nunca DIV -> ARR (ni al reves) sin una COMPLETA en el medio. Subtitulos sobre la linea que divide (y 960).
- Termina con su voz (DUR = crudo, 72,1 s). Sin tarjeta final: el llamado es "Cuentame que piensas en los comentarios".
- La marca no se ve hasta "Y la nombro Hostage Tape" (34,06 s): antes se desenfocan remeras, gorras y cajas.
- Material: Biblioteca de Anuncios de Meta (anuncios de Hostage Tape, donde sale Alex, y escenas genericas de anuncios de
  otras marcas con sus textos desenfocados). hostagetape.com y Modern Retail estan bloqueados: las cifras de ventas van
  como grafico propio con "Fuente: Modern Retail".
- Gabriel no dijo la linea de la guia "Y su empresa ya vendio 14 millones de dolares en un año" (no esta en el crudo).
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos65 as G65
from graficos65 import vp, vc, GP, GC

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v65')
RAW = f'{SP}/crudos_62_68/crudo65.mp4'
DUR = 72.1                   # termina con la voz (crudo 72,1 s; "comentarios" termina en 71,9)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 650            # tope de su cabeza en la fila ~875 del crudo: en DIV queda 140 px bajo la linea (la tarjeta no le toca la frente)
CY_ARR = 830                 # en ARR (Gabriel arriba) se sube: su menton termina antes de la tarjeta de la linea
configurar(A, logo=None)
G65.set_assets(A)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide

G65.T_VENTAS[0] = 1.12       # la barra de 2023 arranca con "logró" (38,50)
G65.T_LUZ[0] = 0.80          # el bombillo se prende con "brillante" (60,70)
G65.T_TACHA[0] = 1.30        # se tacha con "una idea" (52,30)

AD, GEN, GEN2, LIM = 'ads', 'gen', 'gen2', 'limpio'
ALEX_ENTREGA = '1583407523547137'       # anuncio "In-Person Delivery by Our Founder" (Alex Neist)
ALEX_CABEZAS = '4741773516143772'       # anuncio de Alex con las cabezas de maniqui
ALEX_CINTA = '1228448053175439'         # anuncio donde Alex se pone la cinta
CARA_ALEX2 = (720, 480, 0, 20)          # igual, 20 px mas abajo: la cara sube y no toca la tarjeta en DIV
CARA_ALEX = (720, 440, 0, 0)            # recorte (w, h, x, y): su cara y la pared, sin la remera con la marca ni los textos del anuncio
TOP_CAP = [(0, 120, W, 330)]            # textos quemados arriba (anuncios genericos), en px de pantalla
TOP_CAP2 = [(0, 100, W, 470)]

S.clear()
# ---------------------------------------------------------------- 1 · gancho
toma('01', 0.00, 0.60, vc(LIM, 'alex_serio', 0.0, 'portada: Alex Neist serio a camara (anuncio 1583407523547137 s16, limpio)'), None)
toma('02', 0.60, 1.68, vc(GEN, '1175410297771509', 10.7, 'generico:1175410297771509 s11 (ronca con la boca abierta, ella al lado)',
                          zonas=[(0, 1250, W, 330)]), None)
toma('03', 1.68, 2.78, vp(GEN2, '733798719504055', 8.9, 'generico:733798719504055 s9 (la mano con el anillo)', av=0.55), 'DIV')
toma('04', 2.78, 4.04, vc(AD, ALEX_ENTREGA, 0.0, 'alex:1583407523547137 s0 (Alex sonriendo)', recorte=(600, 840, 60, 0)), None)
toma('05', 4.04, 5.00, vp(AD, ALEX_ENTREGA, 22.35, 'alex:1583407523547137 s22 (Alex en el aeropuerto)', av=0.92), 'DIV')
toma('06', 5.00, 6.40, vp(AD, ALEX_CABEZAS, 38.0, 'alex:4741773516143772 s38 (Alex con las camisetas de futbol americano detras)',
                          recorte=(720, 440, 0, 50), ax=1.0, zonas=[(0, 900, W, 60)]), 'DIV')
toma('07', 6.40, 7.58, vc(GEN2, '3647775295379447', 6.0, 'generico:3647775295379447 s6 (hombre barbudo roncando)'), None)
toma('08', 7.58, 8.34, vc(GEN, '1358226399419139', 6.2, 'generico:1358226399419139 s6 (motosierra cortando un tronco)'), None)
# ---------------------------------------------------------------- 2 · el matrimonio
toma('09', 8.34, 9.36, vp(GEN, '1823747412164797', 18.0, 'generico:1823747412164797 s18 (ella, despierta y furiosa al lado de el)', av=0.25), 'DIV')
toma('10', 9.36, 10.50, vp(GEN, '1823747412164797', 6.3, 'generico:1823747412164797 s6 (ella duerme sola en el sillon)', av=0.35,
                          zonas=[(0, 820, W, 140)]), 'DIV')
toma('11', 10.50, 11.56, vc(AD, '1988300825479755', 54.5, 'anuncio:1988300825479755 s55 (el pasillo y la puerta cerrada)',
                            zonas=[(0, 1100, W, 420)]), None)
toma('12', 11.56, 12.38, vp(GEN, '2518320895246010', 0.6, 'generico:2518320895246010 s1 (la pareja en la cama, de noche)', av=0.4), 'ARR')
toma('13', 12.38, 13.32, vp(GEN, '2518320895246010', 9.2, 'generico:2518320895246010 s9 (la pelea)', av=0.15), 'ARR')
toma('14', 13.32, 14.46, GC(G65.g_dos_anios), None)
toma('15', 14.46, 15.46, vp(GEN2, '2772981663034328', 10.7, 'generico:2772981663034328 s11 (la pareja, de noche, cada uno por su lado)', av=0.0), 'DIV')
toma('16', 15.46, 16.64, vp(GEN2, '2772981663034328', 0.0, 'generico:2772981663034328 s0 (la pareja que se pierde)', av=0.0), 'DIV')
# ---------------------------------------------------------------- 3 · "un chiste"
toma('17', 16.64, 18.30, Serie([(0.00, vc(GEN, '1426377640551092', 0.2, 'generico:1426377640551092 (ronca con la boca abierta)', recorte=(720, 935, 0, 345))),
                                (0.54, vc(GEN, '1847099973120393', 0.2, 'generico:1847099973120393 (ronca con la boca abierta)', recorte=(720, 860, 0, 420))),
                                (1.08, vc(GEN, '987724930817681', 1.7, 'generico:987724930817681 s2 (su marido ronca y ella lo cuenta tranquila)',
                                          zonas=[(0, 1080, W, 520)]))]), None)
toma('18', 18.30, 19.14, vc(GEN2, '1309960237131674', 15.2, 'generico:1309960237131674 s15 (lo graban roncando con el celular)'), None)
toma('19', 19.14, 19.90, vp(GEN2, '1546531150012960', 4.7, 'generico:1546531150012960 s5 (no aguanta mas)', av=0.22), 'ARR')
toma('20', 19.90, 20.84, vp(GEN2, '1546531150012960', 1.7, 'generico:1546531150012960 s2 (la maquina CPAP)', av=0.15), 'ARR')
toma('21', 20.84, 22.10, vc(GEN2, '1254091776834851', 0.2, 'generico:1254091776834851 (el protector bucal en la mano)', zonas=[(0, 1150, W, 400)]), None)
toma('22', 22.10, 23.00, GC(G65.g_nada), None)          # grafico propio: almohadas, sprays, aparatos, protector bucal, tachados
# ---------------------------------------------------------------- 4 · la cinta
toma('23', 23.00, 24.96, vp(AD, ALEX_CINTA, 4.40, 'alex:1228448053175439 s4 (el truco loco: curitas y pajitas en la boca)', av=0.76), 'DIV')
toma('24', 24.96, 26.76, vp(AD, ALEX_CINTA, 11.25, 'alex:1228448053175439 s11 (Alex se tapa la boca con la cinta)', av=0.76), 'DIV')
toma('25', 26.76, 27.83, vp(AD, '1486015970410601', 0.2, 'anuncio:1486015970410601 s0 (duerme con la cinta)', av=0.88), 'DIV')
toma('25b', 27.83, 28.62, vc(AD, '1486015970410601', 7.6, 'anuncio:1486015970410601 s8 (a la mañana se saca la cinta)', zonas=[(0, 370, W, 195)]), None)
toma('26', 28.62, 30.04, vc(AD, '1481187014152262', 2.0, 'anuncio:1481187014152262 s2 (la cinta de farmacia)', zonas=[(0, 1010, W, 390)]), None)
toma('27', 30.04, 31.14, vp(AD, '1481187014152262', 15.5, 'anuncio:1481187014152262 s15 (se le despega en la barba)', av=0.3), 'DIV')
toma('28', 31.14, 34.06, vc(AD, '1653726589044323', 4.65, 'anuncio:1653726589044323 s5 (se pone la cinta en la barba)'), None)
# ---------------------------------------------------------------- 5 · la marca y las ventas
toma('30', 34.06, 35.56, vc(AD, ALEX_ENTREGA, 29.3, 'marca:1583407523547137 s29 (la caja con el logo de Hostage Tape)', vel=0.7,
                            zonas=[(0, 520, W, 260)]), None)
toma('31', 35.56, 37.34, vc(AD, ALEX_ENTREGA, 26.0, 'marca:1583407523547137 s26 (la caja de Hostage Tape en el aeropuerto)', zonas=[(0, 560, W, 200)]), None)
toma('32', 37.34, 40.03, GC(G65.g_ventas), None)
toma('33', 40.03, 40.58, GP(G65.g_x15), 'DIV')
toma('34', 40.58, 42.38, vp(GEN, '1304560228541008', 0.3, 'generico:1304560228541008 (pareja riendose en la cocina)', av=0.7), 'DIV')
toma('35', 42.38, 44.00, vp(GEN, '2112192126368267', 4.7, 'generico:2112192126368267 s5 (pareja feliz en el lago)', av=0.52), 'DIV')
toma('36', 44.00, 44.78, vp(AD, '2115375009155324', 10.5, 'anuncio:2115375009155324 s10 (ronca con la boca abierta)',
                            recorte=(720, 640, 0, 0), zonas=[(0, 800, W, 260)]), 'DIV')
toma('37', 44.78, 46.43, vp(AD, '1703489824755406', 0.2, 'anuncio:1703489824755406 s0 (con la cinta en la boca)', av=0.78), 'DIV')
toma('38', 46.43, 47.64, Serie([(0.00, vp(AD, '2026256701386550', 1.0, 'anuncio:2026256701386550 s1 (otro que ronca)', av=0.85)),
                                (0.60, vp(AD, '1815743769703589', 1.0, 'anuncio:1815743769703589 s1 (otro con el CPAP)', av=0.6))]), 'DIV')
# ---------------------------------------------------------------- 6 · la enseñanza
toma('39', 47.64, 49.06, vp(AD, ALEX_CABEZAS, 3.3, 'alex:4741773516143772 s3 (Alex en su oficina)', recorte=(720, 480, 0, 30), ax=0.0), 'DIV')
toma('40', 49.06, 51.00, vp(AD, ALEX_CABEZAS, 41.0, 'alex:4741773516143772 s41 (Alex hablando)', recorte=(720, 480, 0, 63), ax=0.6), 'DIV')
toma('41', 51.00, 53.07, GC(G65.g_busqueda), None)
toma('42', 53.07, 54.26, vp(AD, '1194521736251219', 19.7, 'anuncio:1194521736251219 s20 (sentado al borde de la cama)', av=0.18), 'ARR')
toma('43', 54.26, 55.26, vc(AD, '2118426682140342', 5.0, 'anuncio:2118426682140342 s5 (la pareja en la cama)', zonas=[(0, 1280, W, 200)]), None)
toma('44', 55.26, 56.58, vp(GEN2, '1644422620716462', 276.45, 'generico:1644422620716462 s276 (un protector bucal mas, en las manos)',
                            recorte=(720, 620, 0, 0)), 'DIV')
toma('45', 56.58, 58.40, GC(G65.g_mercado), None)        # grafico propio: las cintas del mercado; para barba, ninguna
toma('46', 58.40, 59.86, vc(GEN, '1020701783946791', 6.5, 'generico:1020701783946791 s6 (trabaja en su escritorio)', zonas=[(0, 832, W, 328)]), None)
toma('47', 59.86, 61.06, GP(G65.g_bombillo), 'DIV')
toma('48', 61.06, 62.26, vp(AD, '4506090456295742', 1.0, 'anuncio:4506090456295742 s1 (con la cinta en la mano)', av=0.18), 'DIV')
toma('49', 62.26, 64.14, vc(GEN, '1117736017619155', 0.0, 'generico:1117736017619155 (duerme boca arriba)', vel=0.64, subir=160,
                          zonas=[(0, 975, W, 150)]), None)
# ---------------------------------------------------------------- 7 · cierre
toma('50', 64.14, 65.62, GC(G65.g_chiste), None)        # grafico propio: risas ("jajaja") alrededor del subtitulo
toma('51', 65.62, 66.92, vc(AD, ALEX_ENTREGA, 37.0, 'alex:1583407523547137 s37 (Alex y su cliente, los dos con la cinta)', zonas=[(0, 730, W, 170)]), None)
toma('52', 66.92, 68.06, vc(AD, '2959798657728140', 3.2, 'anuncio:2959798657728140 s3 (esperar)', zonas=[(0, 1280, W, 240)]), None)
toma('53', 68.06, 69.38, vp(AD, '1203543585348545', 26.0, 'anuncio:1203543585348545 s26 (todo lo que paso)', av=0.3), 'ARR')
toma('54', 69.38, 70.66, vc(AD, '1019276101249895', 12.0, 'marca:1019276101249895 s12 (una clienta saca la cinta para usarla)'), None)
toma('55', 70.66, DUR, vp(AD, ALEX_ENTREGA, 33.2, 'alex:1583407523547137 s33 (Alex entrega la caja)', av=0.45), 'DIV')

GUION = [
 'A este hombre unos *ronquidos', 'le costaron el *matrimonio,', 'pero le dieron', 'la mayor bendición de su *vida.',
 'Se llama ~ *Alex_Neist,', 'fue quarterback de fútbol *americano', 'y aún así *roncaba', 'como una *motosierra.',
 'Esto causaba que su *esposa', 'se fuera a dormir cada *noche', 'a otro cuarto, y con los *años', 'se fueron *alejando.',
 'Una pelea llevó a *otra', 'y en menos de dos *años', 'estaban *divorciados.',
 'Imagínate perder a tu *familia', 'por algo que mucha *gente', 've como normal', 'o como un *chiste.',
 'Cuando tocó *fondo,', 'probó de *todo,', 'hasta protectores para la *boca,', 'pero nada *funcionó.',
 'Pero encontró *algo', 'que parecía una *locura:',
 'taparse la *boca', 'con una cinta para *dormir.', 'Y para sorpresa de *muchos,', 'le *funcionó.',
 'Pero todas las cintas que *encontraba', 'se le despegaban por la *barba.',
 'Así que hizo la *suya,', 'pensada *únicamente', 'para hombres como *él.',
 'Y la nombró ~ *Hostage_Tape,', 'que en español *significa', 'cinta de *secuestro.',
 'Según él, en un solo *año', 'logró multiplicar sus *ventas', 'más de ~ *15_veces.',
 'Y aparte de eso, logró *recuperar', 'su relación que ya daba por *perdida.',
 'Ese problema le tenía *secuestrada', 'la vida, y esa *historia', 'es más común de lo que *crees.',
 'Muchas marcas *empiezan', 'por algo que el *fundador', 'tiene, siente o *necesita.',
 'Él en *específico', 'no buscó una idea de *negocio,',
 'solo resolvió el *problema', 'que le estaba destruyendo la *vida.',
 'Como ya lo había probado *todo,', 'sabía *exactamente', 'que no existía en el *mercado.',
 'Seguramente piensas que para *empezar', 'necesitas una idea *brillante,',
 'pero muchas veces la *mejor', 'está en un *problema', 'que tú mismo *vives.',
 'Lo que para muchos es un *chiste,', 'para él fue el negocio de su *vida.',
 '¿Pero realmente tenía que *esperar', 'a que pasara todo eso en su *vida', 'para decidir tomar *acción?',
 'Cuéntame qué piensas en los *comentarios.',
]
_PAL = [w for w in json.load(open(f'{A}/pal65.json'))]
_PAL = _PAL[:-3] if _PAL[-1]['w'].startswith('canal') else _PAL      # whisper invento "¡Suscríbete al canal!" despues de la voz
SUBS = armar_tarjetas(_PAL, GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)

# los cortes de toma coinciden con los de las tarjetas cercanas (una tarjeta no cruza un cambio de vista por un cuadro)
_bordes = sorted({c['t0'] for c in SUBS})          # valor exacto (n/30): round(.., 3) dejaba la tarjeta nueva 1 cuadro sobre la toma vieja
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.07: _a['t1'] = _b['t0'] = _c
for _sh in S:
    if _sh['gab'] == 'ARR': _sh['cy0'] = CY_ARR
SHOTS = S
REPETICION_PERMITIDA = {}   # la portada no se repite (ni a mitad ni en el cierre)

