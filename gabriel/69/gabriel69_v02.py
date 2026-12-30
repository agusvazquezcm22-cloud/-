"""Video 69 · "No pedir perdón" (Protein World) · v02 (2026-12-30): el mismo montaje que la v01 con el recorte de Gabriel más prolijo
(hombros redondeados, y entre los dedos ya no asoman su silla ni el almohadón en 45,2-46,1 s).
Guía de Gabriel (VIDEO 69, "NO PEDIR PERDÓN") + todas las reglas acumuladas hasta las correcciones de 62-68:
- La imagen central es la palabra "Perdón" en una carta: la tacha la raya roja en la toma 2, vuelve tachada en la 11 y aparece SIN
  tachar en la 30. Es siempre la misma carta. Como la palabra está en la imagen, no se repite en el subtítulo ('~').
- Los primeros 15 s: un cartel REAL rayado con marcador (portada), el andén REAL con el cartel y la pregunta con recuadro.
- Historia sin marca: hasta "La marca se llama Protein World" (35,08 s) el logo, el nombre y el producto están tapados en todas las
  fotos (Agus, 2026-12-16). Desde ahí se ve el producto: los tres frascos reales de su foto oficial.
- Los carteles, la valla de Times Square, la petición, TIME, Yahoo, los tuits y el correo del jefe de marketing son REALES. Los que
  eran fotos chicas se montaron en 3D (muro del metro de Londres, metro de Nueva York) para que se vean grandes y nítidos.
- El mensaje de la mujer y la respuesta van dibujados en un chat, en español, sin nombre ni foto (regla 15 de la guía). Las burbujas
  hacen de subtítulo: el subtítulo se apaga en ese tramo.
- El cartel se ve completo o con zoom a la PREGUNTA, nunca al cuerpo. Los comentarios van con nombre, usuario y foto tapados.
- "20 mil clientes nuevos" lleva "según la marca" en chico (regla 17). El director de marketing es una silueta (regla 18).
- Los videos de apoyo (batido, metro, firmas, periodistas, celular, billetes, gente) son de un banco libre (Mixkit), como permite la
  guía ("Pexels u otro banco, que se vean reales"). Ninguno se repite.
- Portada: la foto del cartel venia con la primera letra de cada renglon cortada; se completo con las mismas letras del cartel.
- Mientras se lee el correo de ventas, el frasco real esta parado al lado de Gabriel (ya es la marca).
- Silueta: cambia de lugar con cada idea ('CI' / 'C' / 'CD'). Termina con su voz (DUR = crudo), sin cola.
Tiempos de la transcripción del crudo (57,55 s). Las escenas 3D se hacen con _kit/estudio3d (three.js, cuadro a cuadro).
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
import render_verde as RV

SP = '/tmp/claude-0/s/362676770452/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v69')
D3, TX, ST = f'{A}/3d', f'{A}/tex', f'{SP}/stock'
RAW = f'{SP}/crudos/crudo69.mp4'
DUR = 57.55
CABEZA = 721                 # fila del crudo donde esta el tope de su cabeza (medido)
CENTRO = 532                 # columna del centro de la cabeza (medido)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A, logo=None)
RV.CARA_MIN = 90             # la gente chica del fondo (anden, multitud) no mueve los subtitulos
import recorte_fino
recorte_fino.activar(RV, CABEZA, CENTRO, tela=True)     # saca el almohadon a rayas que su app dejo pegado a los hombros y el verde de las manos movidas

# 45,2-46,1 s: hace un gesto con los dedos y su app dejó adentro del hueco pedazos de la silla y del almohadón. Solo en esos cuadros (se
# reconocen por su firma, no por el tiempo): por encima del hombro, lo que no es piel es fondo.
_FIRMAS = np.load(f'{A}/firmas_dedos.npy').astype(np.int16) if os.path.exists(f'{A}/firmas_dedos.npy') else None
_recorte = RV.recortar


def _dedos(fr):
    out, a = _recorte(fr)
    if _FIRMAS is None or np.abs(_FIRMAS - fr[::96, ::90].astype(np.int16)).mean((1, 2, 3)).min() > 1.2: return out, a
    y0, y1, x0 = 1120, 1500, 770; q = fr[y0:y1, x0:].astype(np.int16); r, g, b = q[..., 0], q[..., 1], q[..., 2]; E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    piel = cv2.morphologyEx(((r - b > 26) & (r - g > 20) & (r > 88)).astype(np.uint8), cv2.MORPH_OPEN, E(5)); piel = cv2.morphologyEx(piel, cv2.MORPH_CLOSE, E(7))
    x = np.arange(q.shape[1])[None, :] + x0; y = np.arange(q.shape[0])[:, None] + y0; hombro = 1336 + (x - 780) * .40           # línea del hombro, medida en los cuadros limpios de al lado
    fuera = ((piel == 0) & (y < hombro)).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(fuera, E(3)).astype(np.float32), (0, 0), 1.1)
    a = a.copy(); z = slice(y0 - RV.Y0, y1 - RV.Y0); a[z, x0:] = a[z, x0:] * (1 - np.clip((m - .2) / .6, 0, 1)); return out, a


RV.recortar = _dedos
import hombros
hombros.activar(RV, CABEZA)                             # el crudo corta los hombros en línea recta: caen redondos, como en el 70 y el 71


def d3(nombre, que, ss=0.0, **k): usar(f'3d:{nombre} ({que})'); return Clip(f'{D3}/{nombre}.mp4', ss, **k)
def st(i, ss, que, **k): usar(f'banco:{i} s{ss} ({que})'); return Clip(f'{ST}/{i}.mp4', ss, **k)
def fo(n, v0, v1, que, **k): return lienzo(img(f'{TX}/{n}'), v0, v1, nombre=f'foto-real:{n} ({que})', **k)


# EL GANCHO: 'CD' (el letrero UNDERGROUND queda abajo a la izquierda)
toma('01', 0.00, 1.12, d3('muro_a2', 'el cartel real rayado con marcador, en el muro del metro'), 'CD')
toma('02', 1.12, 2.34, d3('carta_a', 'la carta "Perdon": la tacha la raya roja'), 'CD')
# LA MARCA Y EL ANUNCIO: 'CI'
toma('03', 2.34, 3.60, st(4589, 2.0, 'una mujer se prepara un batido', recorte=(607, 1080, 656, 0)), 'CI')
toma('04', 3.60, 4.46, d3('tunel', 'el pasillo del metro LLENO del mismo cartel'), 'CI')
toma('05', 4.46, 6.50, fo('anden_v.jpg', (0, 44, 1200), (470, 44, 1200), 'el cartel real en el anden, marca tapada', dur_mov=1.15), 'CI')
# LA PREGUNTA: 'C'
toma('06', 6.50, 8.14, d3('muro_q', 'la pregunta del cartel real, con recuadros'), 'C')
# LAS FIRMAS: 'CD'
toma('07', 8.14, 9.28, st(9585, 5.5, 'un estadio lleno: la escala de 70 mil personas', recorte=(378, 672, 451, 48)), 'CD')
toma('07b', 9.28, 9.92, st(241, 9.0, 'una mano firmando'), 'CD')
toma('08', 9.92, 11.24, d3('firma', 'la peticion real, pegada sobre el cartel'), 'CD')
# LA PRESION: 'CI' -> la carta entre microfonos: 'C'
toma('09', 11.24, 11.94, st(23111, 3.8, 'los periodistas encima'), 'CI')
toma('10', 11.94, 14.52, d3('carta_b', 'la carta entre microfonos y flashes; la vuelve a tachar'), 'C')
# LA GENTE: 'CI'
toma('12', 14.52, 16.54, d3('time', 'TIME: "feel physically inferior..." subrayado'), 'CI')
toma('12b', 16.54, 18.26, d3('espejo', 'banco 36076 s15: se mira al espejo, incomoda (encuadre en la cara)'), 'CI')
# LOS CARTELES DESTRUIDOS: 'CD'
toma('13', 18.26, 19.82, d3('muro_b', 'dos carteles reales destruidos'), 'CD')
# EL MENSAJE: 'CI' -> 'C'
toma('14', 19.82, 21.14, st(31405, 3.0, 'una mujer sola escribe en su celular', recorte=(607, 1080, 600, 0)), 'CI')
toma('14b', 21.14, 23.16, d3('chat_a', 'el mensaje de ella'), 'C')
# LA RESPUESTA: 'CD' -> 'C'
toma('15', 23.16, 24.38, st(1781, 1.6, 'la marca escribe la respuesta', recorte=(607, 1080, 656, 0)), 'CD')
toma('16', 24.38, 26.54, d3('chat_b', 'la respuesta de la marca, con recuadro'), 'C')
# EL GIRO: 'CD' (la valla) -> 'CI' (el metro de Nueva York)
toma('17', 26.54, 27.56, st(9133, 0.6, 'alguien escondido detras de la cortina', recorte=(352, 626, 388, 94)), 'CD')
toma('18', 27.56, 29.00, fo('ts_v.jpg', (0, 80, 1440), (70, 116, 1330), 'la valla real de Times Square, marca tapada', dur_mov=1.6), 'CD')
toma('18b', 29.00, 29.72, st(4442, 3.0, 'Times Square'), 'CD')
toma('19', 29.72, 30.86, d3('muro_ny2', 'el metro de Nueva York lleno de carteles'), 'CI')
toma('19b', 30.86, 31.86, st(4431, 0.0, 'una estacion de Nueva York'), 'CI')
# LA PREGUNTA DE LA PLATA: 'C'
toma('20', 31.86, 33.26, st(45703, 1.5, 'la maquina de contar billetes', recorte=(364, 648, 458, 0)), 'C')
toma('21', 33.26, 35.08, d3('muro_c', 'el cartel tapado de quejas reales'), 'C')
# LA MARCA (ya nombrada): el producto real y las quejas que le llueven: 'CD'; el correo con el frasco al lado: 'CI'
toma('22', 35.08, 38.44, d3('marca3', 'los tres frascos reales; le llueven las quejas; su respuesta real'), 'CD')
toma('24', 38.44, 41.14, d3('mail2', 'el correo real del jefe de marketing: 20,000 / the last 4 days, y el frasco real'), 'CI')
# EL DIRECTOR: silueta 'CD'; lo que dijo: 'C'
toma('25', 41.14, 43.04, st(1038, 0.0, 'la silueta de un ejecutivo'), 'CD')
toma('26', 43.04, 44.44, d3('yahoo', 'su frase real en Yahoo, con recuadro'), 'C')
toma('26b', 44.44, 46.66, d3('ciudades', 'los billetes van de Londres a la valla de Nueva York'), 'C')
# LA LECCION: 'CI', 'CD'
toma('27', 46.66, 47.48, st(44119, 5.0, 'haciendo un anuncio: la foto del producto', recorte=(607, 1080, 459, 0)), 'CI')
toma('27b', 47.48, 49.44, st(45503, 1.6, 'uno que se ofende: "¿yo?"', recorte=(385, 684, 263, 36)), 'CI')
toma('28', 49.44, 51.00, st(5953, 6.0, 'todo el mundo aplaude'), 'CD')
toma('29', 51.00, 52.56, d3('cruce', 'el cruce lleno se apaga y queda una sola persona con recuadro'), 'CD')
# EL REMATE: 'C' -> el cierre: 'CI'
toma('30', 52.56, 54.92, d3('publicar', 'el boton Publicar y encima la carta "Perdon", sin tachar'), 'C')
toma('31', 54.92, 56.43, st(41165, 0.6, 'alguien con el celular en la mano, sin publicar', recorte=(607, 1080, 445, 0)), 'CI',
     tarjeta_compartir(t0=0.1, cy=560, toque=0.9))
toma('31b', 56.43, DUR, st(4805, 0.1, 'duda, serio, mirando el celular', vel=0.8, recorte=(544, 968, 767, 112)), 'CI')

GUION = [
 'Mira hasta dónde es *capaz', 'de llegar alguien para no pedir ~',
 'Esta marca de batidos para *adelgazar', 'llenó el metro de *Londres', 'con una modelo en *bikini', 'y una *pregunta.',
 '¿Ya tienes el *cuerpo', 'listo para la *playa?',
 'Pero más de ~ *70_mil', 'personas *firmaron', 'para que quitaran esos *anuncios.',
 'Con tanta *presión', 'cualquier marca hubiera *salido', 'a pedir ~', 'Pero ellos no lo *hicieron.',
 'La gente decía que esa *publicidad', 'les hacía *sentir', 'que su cuerpo no era *suficiente.',
 'Y empezaron a *destruir', 'los *carteles.',
 'Incluso hasta una mujer les *escribió', '~ ~ ~ ~ ~ ~ ~ ~',
 'Y la marca llegó a *contestar', '~ ~ ~ ~ ~ ~ ~ ~',
 'En vez de *esconderse', 'puso una valla *gigante', 'en ~ *Times_Square', 'y carteles en *todos', 'los metros de ~ *Nueva_York.',
 'Pero ¿por qué gastarse tanta *plata', 'en un cartel que *muchísima', 'gente lo *odiaba?',
 'La marca se llama ~ *Protein_World', 'y mientras recibían', 'todas estas *quejas,',
 'les llegaron ~ *20_mil', 'clientes *nuevos', 'en ~ *4_días.',
 'Y el director de *marketing', 'no se guardó *nada.',
 'Dijo que los manifestantes de *Londres', 'ayudaron a pagar la *campaña', 'en ~ *Estados_Unidos.',
 'Pero no es que tus *anuncios', 'tengan que *ofender', 'a alguien para que *funcionen.',
 'Pero si le quieres', 'caer bien a todo *mundo', 'no le vas a hablar *claro', 'a tu *cliente.',
 'Y vas a terminar pidiendo ~', 'antes de *publicarlo.',
 'Mándaselo a su *amigo', 'que no *publica', 'por miedo a que lo *juzguen.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal69.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
# el corte cae en el mismo cuadro en que cambia la tarjeta (si estan a menos de 0,13 s)
_bordes = sorted({c['t0'] for c in SUBS})
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.13: _a['t1'] = _b['t0'] = _c
SHOTS = S
REPETICION_PERMITIDA = {}
