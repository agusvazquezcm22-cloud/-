"""Video 65 · "Roncar parece un chiste" (Hostage Tape, Alex Neist) · v02 (correcciones de Gabriel del 2026-12-15)
Crudo de PANTALLA VERDE. Combinacion de los dos formatos (Gabriel: "no quiero salir con el fondo borroso cada vez que
salgo... partes en las que estoy pantalla completa verde y el fondo completo"):
  - pantalla verde completa: 'CI' / 'C' / 'CD' = el video a pantalla completa y el recortado abajo (izquierda, centro,
    derecha; cambia de lugar con cada idea nueva, 'C' con fondos centrados);
  - pantalla dividida: 'DIV' = YO ABAJO (video arriba), 'ARR' = YO ARRIBA; None = sin el (rafagas).
  Nunca de el abajo (DIV/CI/C/CD) a el arriba (ARR) ni al reves sin una toma None en el medio.
- Termina con su voz (DUR = crudo, 72,1 s). Sin tarjeta final: el llamado es "Cuentame que piensas en los comentarios".
- La marca no se ve hasta "Y la nombro Hostage Tape" (34,06 s).
- Fuera todos los graficos de texto/numeros de la v01 (0,7 años, ventas con "Fuente: Modern Retail", 15X, tachados,
  busqueda, "para barba: ninguna", bombillo dibujado, "jajaja"): ahora todo es video real.
- Material nuevo en v65/c1215 (Biblioteca de Anuncios de Meta, busqueda por texto en todos los anunciantes).
- Todo el material a pantalla completa en CI/C/CD: sin `entero` ni `subir` (nada arriba con el resto borroso).
- Ningun corte de la PROPIA fuente al borde de una toma (se veian 1-5 cuadros de otra escena en 05, 18, 20, 42, 46,
  47 y 53, y el "Cha-ching" del anuncio al final de 33): arranques corridos, revisado con v65/c1215/scripts/cortes.py.
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos65 as G65
from graficos65 import vp, vc

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v65')
RAW = f'{SP}/crudos_62_68/crudo65.mp4'
DUR = 72.1                   # termina con la voz (crudo 72,1 s; "comentarios" termina en 71,9)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
CABEZA = 870                 # tope de su cabeza en el crudo (medido: filas 850-890)
Y0 = 470
CENTRO = 540                 # columna del centro de su cabeza en el crudo
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 650            # como la v01: en DIV la tarjeta de la linea no le toca la frente
CY_ARR = 830                 # en ARR (Gabriel arriba) se sube: su menton termina antes de la tarjeta de la linea
configurar(A, logo=None)
G65.set_assets(A)


def _desenfocar_fuerte(fr, zonas):
    """Como graficos65._desenfocar pero mas fuerte (sigma 40) y solo en la zona: las leyendas en ingles de los anuncios
    (caja blanca, letra grande) con el desenfoque de la v01 todavia se leian."""
    if not zonas: return fr
    import numpy as np, cv2
    fr = np.ascontiguousarray(fr).copy(); hh, ww = fr.shape[:2]
    for x, y, w, h in zonas:
        x0, y0, x1, y1 = max(0, x - 60), max(0, y - 60), min(ww, x + w + 60), min(hh, y + h + 60)
        if x1 <= x0 or y1 <= y0: continue
        reg = fr[y0:y1, x0:x1].astype(np.float32)
        m = np.zeros(reg.shape[:2], np.float32); m[max(0, y - y0):max(0, y + h - y0), max(0, x - x0):max(0, x + w - x0)] = 1
        m = cv2.GaussianBlur(m, (0, 0), 18)[..., None]
        fr[y0:y1, x0:x1] = (reg * (1 - m) + cv2.GaussianBlur(reg, (0, 0), 40) * m).astype(np.uint8)
    return fr


G65._desenfocar = _desenfocar_fuerte          # lo usan ClipZ y ClipPanel de graficos65 (sin tocar graficos65.py)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados (sobre la linea que divide en DIV/ARR)

AD, GEN, GEN2, LIM = 'ads', 'gen', 'gen2', 'limpio'
NUE, NAD, NUE2 = 'c1215/cand', 'c1215/ads', 'c1215/cand2'      # material nuevo de esta correccion
ALEX_ENTREGA = '1583407523547137'       # anuncio "In-Person Delivery by Our Founder" (Alex Neist): SOLO en el gancho
ALEX_CABEZAS = '4741773516143772'       # anuncio de Alex con las cabezas de maniqui (una vez: "Segun el")
ALEX_CINTA = '1228448053175439'         # anuncio del truco loco de las curitas
ALEX_HISTORIA = '1000633353128149'      # anuncio de Alex contando por que creo Hostage Tape (gorra y anteojos) · nota 49,9
ALEX_TIRA = '3005260353140240'          # anuncio de Alex mostrando la tira y poniendosela

S.clear()
# ---------------------------------------------------------------- 1 · gancho
toma('01', 0.00, 0.60, vc(LIM, 'alex_serio', 0.0, 'portada: Alex Neist serio a camara (anuncio 1583407523547137 s16, limpio)'), None)
toma('02', 0.60, 1.14, vc(GEN, '1175410297771509', 10.7, 'generico:1175410297771509 s11 (ronca con la boca abierta, ella al lado)',
                          zonas=[(0, 1250, W, 330)]), None)
# nota 2,4: "Esta imagen no se refleja nada con lo que estoy diciendo" -> el matrimonio: novios reales en su boda
toma('03', 1.14, 2.20, vc(NUE, '1426693456157180', 9.25, 'boda:1426693456157180 s9 (los novios cortando la torta)',
                          zonas=[(0, 1430, W, 140)]), 'CD')
toma('04', 2.20, 4.04, vc(AD, ALEX_ENTREGA, 0.0, 'alex:1583407523547137 s0 (Alex sonriendo)', recorte=(600, 840, 60, 0)), None)
# ---------------------------------------------------------------- 2 · quien es
toma('05', 4.04, 5.00, vp(AD, ALEX_ENTREGA, 22.45, 'alex:1583407523547137 s22 (Alex en el aeropuerto)', av=0.92), 'DIV')
# nota 6,3: quarterback -> no hay video de el jugando (ni en la Biblioteca ni en Commons): un partido real de futbol americano
toma('06', 5.00, 6.40, vc(NUE, '2598200990596208', 0.0, 'futbol:2598200990596208 s0 (estadio lleno, partido de futbol americano)',
                          vel=0.62, zonas=[(0, 255, W, 110)]), 'C')
toma('07', 6.40, 7.58, vc(GEN2, '3647775295379447', 6.0, 'generico:3647775295379447 s6 (hombre barbudo roncando)'), None)
toma('08', 7.58, 8.34, vc(GEN, '1358226399419139', 6.2, 'generico:1358226399419139 s6 (motosierra cortando un tronco)'), None)
# ---------------------------------------------------------------- 3 · el matrimonio
toma('09', 8.34, 9.36, vc(GEN, '1823747412164797', 19.5, 'generico:1823747412164797 s20 (ella, despierta y furiosa: le pone la almohada encima para no oirlo roncar)',
                          zonas=[(0, 1270, W, 110)]), 'CI')     # su leyenda en ingles, desenfocada
toma('10', 9.36, 10.50, vc(GEN, '1823747412164797', 6.3, 'generico:1823747412164797 s6 (duerme solo en el sillon)',
                           zonas=[(0, 1270, W, 110)]), 'CI')
toma('11', 10.50, 11.56, vc(AD, '1988300825479755', 54.5, 'anuncio:1988300825479755 s55 (el pasillo y la puerta cerrada)',
                            zonas=[(0, 1100, W, 420)]), None)
toma('12', 11.56, 12.38, vp(GEN, '2518320895246010', 0.6, 'generico:2518320895246010 s1 (la pareja en la cama, de noche)', av=0.4), 'ARR')
toma('13', 12.38, 13.32, vp(GEN, '2518320895246010', 9.3, 'generico:2518320895246010 s9 (la pelea: el y despues ella)', av=0.15), 'ARR')
# antes: grafico "0,7 años" -> una pareja real discutiendo
toma('14', 13.32, 14.46, vc(GEN2, '2772981663034328', 25.6, 'generico:2772981663034328 s26 (la pareja discutiendo)',
                            zonas=[(0, 1315, W, 110)]), None)
toma('15', 14.46, 15.46, vc(GEN2, '2772981663034328', 10.7, 'generico:2772981663034328 s11 (la pareja, cada uno por su lado)',
                            zonas=[(0, 1260, W, 200)]), 'CD')
toma('16', 15.46, 16.64, vc(GEN2, '2772981663034328', 0.0, 'generico:2772981663034328 s0 (ella se va)',
                            zonas=[(0, 1120, W, 210)]), 'CD')
# ---------------------------------------------------------------- 4 · "un chiste" / probo de todo
toma('17', 16.64, 18.30, Serie([(0.00, vc(GEN, '1426377640551092', 0.2, 'generico:1426377640551092 (ronca con la boca abierta)', recorte=(720, 935, 0, 345))),
                                (0.54, vc(GEN, '1847099973120393', 0.2, 'generico:1847099973120393 (ronca con la boca abierta)', recorte=(720, 860, 0, 420))),
                                (1.08, vc(GEN, '987724930817681', 1.7, 'generico:987724930817681 s2 (su marido ronca y ella lo cuenta tranquila)',
                                          zonas=[(0, 1080, W, 520)]))]), None)
toma('18', 18.30, 19.14, vc(GEN2, '1309960237131674', 15.38, 'generico:1309960237131674 s15 (lo graban roncando con el celular)'), None)
toma('19', 19.14, 19.86, vp(GEN2, '1546531150012960', 4.7, 'generico:1546531150012960 s5 (no aguanta mas)', av=0.22), 'ARR')
toma('20', 19.86, 20.84, vp(GEN2, '1546531150012960', 1.83, 'generico:1546531150012960 s2 (en la cama con la mascara CPAP)', av=0.15), 'ARR')
toma('21', 20.84, 22.10, vc(GEN2, '1254091776834851', 0.2, 'generico:1254091776834851 (el protector bucal en la mano)', zonas=[(0, 1150, W, 400)]), None)
# antes: lista tachada -> un hombre con su CPAP, harto
toma('22', 22.10, 23.00, vp(AD, '1815743769703589', 7.6, 'anuncio:1815743769703589 s8 (con el CPAP puesto, harto)', av=0.36), 'DIV')
# ---------------------------------------------------------------- 5 · la cinta
toma('23', 23.00, 24.96, vp(AD, ALEX_CINTA, 4.40, 'anuncio:1228448053175439 s4 (el truco loco: curitas y pajitas en la boca)', av=0.76), 'DIV')
toma('24', 24.96, 26.76, vp(AD, ALEX_CINTA, 11.25, 'anuncio:1228448053175439 s11 (se tapa la boca con la cinta)', av=0.76), 'DIV')
toma('25', 26.76, 27.82, vp(AD, '1486015970410601', 0.2, 'anuncio:1486015970410601 s0 (duerme con la cinta)', av=0.88), 'DIV')
toma('25b', 27.82, 28.62, vc(AD, '1486015970410601', 7.6, 'anuncio:1486015970410601 s8 (a la mañana se saca la cinta)', zonas=[(0, 370, W, 195)]), None)
# las cintas que encontraba (cintas de otras marcas) y la que no funciona con barba
toma('26', 28.62, 30.04, vc(NUE, '998073189488658', 16.35, 'cintas:998073189488658 s16 (paquetes de cinta para la boca de otra marca)'), 'CI')
# (recortado desde la fila 690 de la fuente: su leyenda en ingles "doesn't work with facial hair" va en 600-670 y al borde
#  del panel el desenfoque no alcanzaba a taparla; desde 14,41, cuando ya entro el recuadro del barbudo, y a 0,95 para
#  terminar antes del barrido de 15,5)
toma('27', 30.04, 31.14, vp(NUE, '26434899172763182', 14.41, 'cintas:26434899172763182 s14 (con barba no funciona: la tachan)',
                            recorte=(720, 590, 0, 690), vel=0.95), 'DIV')
toma('28', 31.14, 34.06, vc(AD, '1653726589044323', 4.65, 'anuncio:1653726589044323 s5 (se pone la cinta en la barba)', recorte=(576, 1024, 72, 128)), None)
# ---------------------------------------------------------------- 6 · la marca
# la tira de Hostage Tape con su nombre, a contraluz en una ventana. A pantalla completa la tira cae en la franja de los
# subtitulos: `_libre_tira` no dibuja nada, solo marca la tira como obstaculo (caja_titulo) para que la pasada de caras
# suba esas tarjetas arriba, sobre el cielo, y no queden pegadas al "HOSTAGE TAPE" de la tira.
def _libre_tira(pil, tl, T): return None
_libre_tira.caja_titulo = (40, 970, 1040, 1230)
toma('30', 34.06, 36.36, vc(NAD, '1034319589722841', 17.32, 'marca:1034319589722841 s17 (la tira de Hostage Tape a contraluz)',
                            vel=0.72, zonas=[(0, 1720, W, 200)]), 'CD', texto=_libre_tira)
# nota 36,6: "cinta de secuestro" -> un secuestro (anuncio de AccuFix que actua el secuestro de su fundador)
toma('31', 36.36, 37.34, vc(NUE, '1124167496663161', 15.3, 'secuestro:1124167496663161 s15 (encapuchados meten a alguien en un auto)'), 'CD')
# ---------------------------------------------------------------- 7 · las ventas (nota 40,3: fuera el "15X")
toma('32', 37.34, 37.94, vp(AD, ALEX_CABEZAS, 0.2, 'alex:4741773516143772 s0 (Alex en su oficina)', recorte=(720, 480, 0, 30), ax=0.3), 'DIV')
# el anuncio de Shopify (cuadrado) entero a lo ancho: pantalla verde completa
toma('33', 37.94, 39.66, vc(NUE2, '2235208660754431', 4.95, 'ventas:2235208660754431 s5 (entran pedidos: 1, 2, 3)', vel=0.99, recorte=(405, 720, 300, 0)), 'C')
toma('33b', 39.66, 40.58, vc(NUE2, '2235208660754431', 7.45, 'ventas:2235208660754431 s7 (se apilan las notificaciones de ventas)'), 'C')
# ---------------------------------------------------------------- 8 · la relacion
toma('34', 40.58, 42.38, vc(GEN, '1304560228541008', 0.3, 'generico:1304560228541008 (pareja riendose en la cocina)',
                            zonas=[(0, 350, W, 260)]), 'CI')
toma('35', 42.38, 44.00, vc(GEN, '2112192126368267', 4.7, 'generico:2112192126368267 s5 (pareja feliz en el lago)'), 'CI')
# ---------------------------------------------------------------- 9 · la historia comun
toma('36', 44.00, 44.78, vp(AD, '2115375009155324', 10.5, 'anuncio:2115375009155324 s10 (ronca con la boca abierta)',
                            recorte=(720, 640, 0, 0), zonas=[(0, 800, W, 260)]), 'DIV')
toma('37', 44.78, 46.43, vp(AD, '1703489824755406', 0.2, 'anuncio:1703489824755406 s0 (con la cinta en la boca)', av=0.78), 'DIV')
# (antes el hombre de azul con la caja: la cara impresa en la caja quedaba bajo el subtitulo)
toma('38', 46.43, 47.64, vp(GEN, '1794803038420743', 0.0, 'generico:1794803038420743 s0 (una mujer que ronca con la boca abierta)', av=0.65), 'DIV')
# ---------------------------------------------------------------- 10 · el fundador (nota 49,9: otro video de el)
toma('39', 47.64, 51.00, vp(NAD, ALEX_HISTORIA, 4.0, 'alex:1000633353128149 s4 ("I did. My name is Alex, I\'m the founder")', av=0.42,
                            zonas=[(0, 860, W, 140)]), 'DIV')
toma('40', 51.00, 53.08, vc(NAD, ALEX_HISTORIA, 17.0, 'alex:1000633353128149 s17 ("and I wanted to find a way to solve that problem")',
                            zonas=[(0, 1280, W, 110)]), None)
toma('41', 53.08, 54.26, vp(AD, '1194521736251219', 19.7, 'anuncio:1194521736251219 s20 (sentado al borde de la cama)', av=0.18), 'ARR')
toma('42', 54.26, 55.26, vc(AD, '2118426682140342', 5.06, 'anuncio:2118426682140342 s5 (ella con los ojos abiertos en la cama)', zonas=[(0, 1280, W, 200)]), None)
# ---------------------------------------------------------------- 11 · no existia en el mercado
toma('43', 55.26, 56.58, vp(GEN2, '1644422620716462', 276.45, 'generico:1644422620716462 s276 (un protector bucal mas, en las manos)',
                            recorte=(720, 620, 0, 0)), 'DIV')
# nota 57,6: "otras cintas que se despegan por culpa de la barba" -> la cinta de farmacia que se le despega de la barba
toma('44', 56.58, 58.40, vp(AD, '1481187014152262', 14.6, 'anuncio:1481187014152262 s15 (la cinta de farmacia se le despega de la barba)',
                            av=0.2, zonas=[(0, 840, W, 120)]), 'DIV')
# ---------------------------------------------------------------- 12 · la idea brillante
toma('45', 58.40, 59.86, vc(GEN, '1020701783946791', 6.5, 'generico:1020701783946791 s6 (trabaja en su escritorio)', zonas=[(0, 832, W, 328)]), None)
# antes: bombillo dibujado -> alguien prende la luz y a ella se le ilumina la cara
toma('46', 59.86, 61.06, Serie([(0.00, vp(NUE2, '1486537346675231', 1.02, 'idea:1486537346675231 s1 (aprieta el interruptor y se prende la luz)', av=0.5)),
                                (0.58, vp(NUE2, '1486537346675231', 9.62, 'idea:1486537346675231 s10 (se le ilumina la cara)', av=0.35))]), 'DIV')
toma('47', 61.06, 62.26, vc(AD, '4506090456295742', 1.13, 'anuncio:4506090456295742 s1 (con la cinta en la mano)', recorte=(720, 1130, 0, 150), zonas=[(0, 1095, W, 160)]), 'CD')
# nota 62,9: "no entiendo el b-roll" -> un problema que el mismo vive: se despierta agotado
toma('48', 62.26, 64.14, vc(NAD, '2226421974958156', 0.5, 'problema:2226421974958156 s1 (se queja de despertarse agotado)',
                            zonas=[(0, 320, W, 210), (0, 1340, W, 170)]), 'CD')
# ---------------------------------------------------------------- 13 · cierre
# nota 65,6: en vez de "jajaja" -> gente burlandose de alguien
toma('49', 64.14, 65.62, vc(NUE, '2349378852493315', 0.6, 'burla:2349378852493315 s1 (se rien de ella y de su sombrero)',
                            zonas=[(0, 1385, W, 100)]), None)
# el negocio de su vida: Alex mostrando su tira (su leyenda en ingles va desenfocada)
toma('50', 65.62, 66.92, vc(NAD, ALEX_TIRA, 0.0, 'alex:3005260353140240 s0 (Alex muestra su tira de Hostage Tape)', recorte=(720, 1130, 0, 150), zonas=[(0, 1040, W, 360)]), 'CI')
toma('51', 66.92, 68.06, vc(AD, '2959798657728140', 3.2, 'anuncio:2959798657728140 s3 (esperar)', zonas=[(0, 1280, W, 240)]), None)
toma('52', 68.06, 69.38, vp(AD, '1203543585348545', 26.0, 'anuncio:1203543585348545 s26 (todo lo que paso)', av=0.3), 'ARR')
toma('53', 69.38, 70.66, vc(AD, '1019276101249895', 12.08, 'marca:1019276101249895 s12 (una clienta saca la cinta para usarla)', vel=0.9), None)
# cierre: Alex durmiendo con su cinta (alguien usando el producto); Gabriel arriba para el llamado a comentar
toma('54', 70.66, DUR, vp(NAD, ALEX_TIRA, 8.0, 'alex:3005260353140240 s8 (Alex con su cinta puesta)', av=0.0), 'ARR')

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
_bordes = sorted({c['t0'] for c in SUBS})          # valor exacto (n/30)
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.07: _a['t1'] = _b['t0'] = _c
for _sh in S:
    if _sh['gab'] == 'ARR': _sh['cy0'] = CY_ARR
SHOTS = S
REPETICION_PERMITIDA = {}   # la portada no se repite (ni a mitad ni en el cierre)
