"""Video 71 · "No eres tú, es enero" (Equinox no vendió membresías el 1 de enero) · v01
Lo que manda (guía de Gabriel, # VIDEO 71, + sus correcciones acumuladas):
- La imagen central es EL AVISO real de la web ("It's not you, it's January", archivo de equinox.com ampliado con ESRGAN). Aparece
  recién cuando él dice "aviso" (11,1-13,2) y vuelve en "se lo dijeron de frente" y entre los carteles iguales. Hasta 36,24 no se ve el nombre ni el
  logo de la marca: en las notas y tuits va tapado, y el aviso se corta antes del párrafo que la nombra.
- Los primeros 11 s no adelantan qué hizo el gimnasio: gimnasio lindo (video oficial sin logo) con un cartel "1 DE ENERO" colgado
  del techo desde el primer cuadro, gente que llega, tarjeta en el datáfono y el taco de calendario en 3D. El botón apagado y el
  candado van recién en 13,22.
- Primero video real que muestre la frase exacta; captura real donde hay una cita; 3D (estudio propio S/g3d) solo donde no hay
  video que lo muestre. Nunca más de ~4 s de gráficos seguidos ni dos capturas seguidas.
- El número va una sola vez: "+30 %" y "200 USD" están en el objeto 3D y se callan en el subtítulo; "1 de enero", "Ir al gimnasio",
  "Black Friday" y "11 de enero" también los dice la imagen.
- Celulares: la pantalla de croma del banco lleva la página del gimnasio (la foto es de uno de sus clubes) y el aviso real.
- La herramienta (55,82-60,20): el b-roll de Gabriel (Drive, 1PnlyK0...): la página que se escanea (cuadros 0-21) y sus cinco
  ofertas (cuadro 86) recortadas sobre un fondo limpio, porque el original tiene pinos y nieve y el video es de enero.
- Termina con su voz (DUR = crudo).
Banco (Mixkit) usado: ver las tomas. Los clips x_*.mp4 salen de S/v71/eqx/pre.py, pre2.py y pre4.py y de S/v71/herr/arma.py; los 3D, de
S/g3d/escenas/*71.js. Tiempos de la transcripción del crudo (61,70 s).
"""
import os, sys, json, functools, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
import render_verde as RV
import verde_ayudas as VA
RV.CARA_MIN = 90                         # la gente chica del fondo no mueve los subtitulos

SP = os.environ.get('GAB_SP', '/tmp/claude-0/s/362676770452/scratchpad')
A = os.environ.get('GAB_ASSETS', f'{SP}/v71')
RAW = f'{SP}/crudos/crudo71.mp4'
DUR = 61.70
CABEZA, CENTRO = 742, 538
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A, logo=None)
import hombros
hombros.activar(RV, CABEZA)              # el costado del cuerpo termina redondeado y no en la linea recta del borde del crudo
ST, EQ = f'{SP}/stock', f'{A}/eqx'


@functools.lru_cache(None)
def _dim(p): return tuple(int(v) for v in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip().split(',')[:2])
def rec9(p, ax, z=1.0, ay=.5):
    """recorte 9:16 del original: ax = donde cae de izquierda (0) a derecha (1), z = zoom, ay = de arriba (0) a abajo (1)."""
    w, h = _dim(p); ch = h / z; cw = ch * 9 / 16; return (int(cw / 2) * 2, int(ch / 2) * 2, int((w - cw) * ax), int((h - ch) * ay))
class Pie(Clip):
    """Clip subido: el relleno de abajo (el reflejo) entra desenfocado de a poco en las dos direcciones y se oscurece, asi no se ve la costura."""
    def _subido(self, fr):
        if not self.subir: return fr
        g = cv2.copyMakeBorder(fr, 0, self.subir, 0, 0, cv2.BORDER_REFLECT)[self.subir:self.subir + H]; y = H - self.subir; a = y - 330; z = g[a:].astype(np.float32); h = len(z)
        ch = cv2.resize(z, (W // 4, h // 4), interpolation=cv2.INTER_AREA); b1, b2 = [cv2.resize(cv2.GaussianBlur(ch, (0, 0), q), (W, h), interpolation=cv2.INTER_LINEAR) for q in (3.5, 14)]; yy = np.arange(h, dtype=np.float32)
        u = lambda p, q: (lambda v: v * v * (3 - 2 * v))(np.clip((yy - p) / (q - p), 0, 1))[:, None, None]
        o = z + (b1 - z) * u(90, 270); o = o + (b2 - o) * u(200, 345); g = g.copy(); g[a:] = np.clip(o * (1 - .30 * u(140, h)), 0, 255).astype(np.uint8); return np.ascontiguousarray(g)


def st(i, ss, nota, ax=None, z=1.0, ay=.5, **k):
    p = f'{ST}/{i}.mp4'; usar(f'mixkit:{i} s{ss:.2f} ({nota})'); return (Pie if k.get('subir') else Clip)(p, ss, **(k | (dict(recorte=rec9(p, ax, z, ay)) if ax is not None else {})))
CLUB = {k: f'v_Club-{v}_Module-01_Hero_Mobile' for k, v in dict(flatiron='Flatiron', hudson_sq='Hudson_Square', hudson_y='Hudson_Yards', east63='East_63rd_Street', williamsburg='Williamsburg', nomad='Nomad').items()} | dict(ronda='v_Module-01_Hero_Mobile__1_', calle61='v_61st_Street_CC')
def eq(n, ss, nota, **k): usar(f'equinox:{n} s{ss:.2f} ({nota})'); return Clip(f'{EQ}/{CLUB[n]}.mp4', ss, **k)
def d3(n, nota, ss=0.0): usar(f'3d:{n} ({nota})'); return Clip(f'{A}/3d/{n}.mp4', ss)
def xc(n, nota, ss=0.0, **k): usar(f'clip:{n} ({nota})'); return Clip(f'{A}/ads/x_{n}.mp4', ss, **k)
def im_(p): return Image.open(p).convert('RGB')


class Foco(Lienzo):
    """Lienzo que entra a una linea del texto: la camara se acerca y el resto se apaga, para que se lea sola. deja = (y0, y1, x0, x1) del lienzo."""
    def __init__(self, img, v0, v1, marcas, deja, t0=.12, dur=.42, queda=.30):
        super().__init__(img, v0, v1, marcas); self.t0, self.dur = t0, dur; y0, y1, x0, x1 = deja; self.cy = (y0 + y1) / 2
        m = np.full(self.im.shape[:2], queda, np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 5); self.ap = (self.im.astype(np.float32) * m[..., None]).astype(np.uint8)
    def frame(self, tl, T):
        p = ease((tl - self.t0) / self.dur) if tl > self.t0 else 0.0; z = 1 - .022 * max(0.0, tl - self.t0 - self.dur * .6)      # sigue acercandose despacito
        vx, vy, vw = [lerp(a, b, p) for a, b in zip(self.v0, self.v1)]; cx, ky = vx + vw / 2, (self.cy - vy) / vw; vw *= z; vx, vy = cx - vw / 2, self.cy - vw * ky; s = W / vw
        im = self.im if p <= 0 else self.ap if p >= 1 else cv2.addWeighted(self.im, 1 - p, self.ap, p, 0); q = 2 if s < .8 else 1
        o = cv2.warpAffine(im, np.float32([[s * q, 0, -vx * s * q], [0, s * q, -vy * s * q]]), (W * q, H * q), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return (cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA) if q > 1 else o), (vx, vy, s)


class Hoja(Lienzo):
    """Captura de fondo blanco: se oscurece apenas hacia abajo para que la remera blanca se despegue."""
    G = np.interp(np.arange(H), (1080, 1720), (1.0, .84)).astype(np.float32)[:, None, None]
    def frame(self, tl, T):
        o, v = super().frame(tl, T); return (o.astype(np.float32) * self.G).astype(np.uint8), v


def mensaje(t0, cy):
    """el mensaje que llega al celular cuando dice "y te la envio": la miniatura es la pagina que escanea la herramienta."""
    Wc, Hc, R = 900, 184, 46; mini = Image.open(f'{A}/mini_herr.png').convert('RGB').resize((136, 136), Image.LANCZOS); mk = Image.new('L', (136, 136), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 135, 135), 32, fill=255)
    def f(pil, tl, T):
        t = tl - t0
        if t < 0: return
        a = min(1.0, t / .16); dy = int(60 * (1 - ease(t / .26))); capa = Image.new('RGBA', (Wc + 60, Hc + 60), (0, 0, 0, 0)); sh = Image.new('RGBA', capa.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((30, 38, 30 + Wc, 38 + Hc), R, fill=(0, 0, 0, 120)); capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(capa)
        d.rounded_rectangle((30, 30, 30 + Wc, 30 + Hc), R, fill=(255, 255, 255, 252)); capa.paste(mini, (54, 54), mk)
        d.text((220, 96), 'Mensaje nuevo', font=font(46), fill=TINTA, anchor='lm'); d.text((220, 154), 'Ofertas según la temporada', font=font(38, 'Medium'), fill=(98, 102, 110), anchor='lm'); d.text((30 + Wc - 34, 92), 'ahora', font=font(32, 'Medium'), fill=(150, 153, 160), anchor='rm')
        if a < 1: capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        pil.paste(capa, ((W - capa.width) // 2, int(cy - capa.height / 2 + dy)), capa)
    f.caja_titulo = ((W - Wc) / 2, cy - Hc / 2, (W + Wc) / 2, cy + Hc / 2); return f


# ============================================================ TOMAS
# 1 · lo que hizo este gimnasio con la gente que llegó a pagarle el 1 de enero
toma('01', 0.00, 1.16, xc('portada', 'equinox Flatiron: el gimnasio de dos pisos con el cartel "1 DE ENERO" colgado del techo'), 'CD')
toma('02', 1.16, 1.84, xc('llega', 'mixkit 21670: la clienta llega a la recepción y la reciben'), 'CI')
toma('03', 1.84, 2.50, xc('tarjeta', 'mixkit 15914: apoya la tarjeta en el datáfono'), 'CI')
toma('04', 2.50, 3.32, d3('cal_uno', 'se arranca el 31 de diciembre y queda 1 ENERO'), 'C')
# 2 · la promesa del 31
toma('05', 3.32, 4.12, st('4157', 9.0, 'fuegos artificiales'), 'CD')
toma('06', 4.12, 4.97, st('51531', 5.45, 'brindis de fin de año bajo los globos dorados', ax=.62, subir=200), 'CD')
toma('07', 4.97, 5.72, st('49426', 1.30, 'pide un deseo: ojos cerrados y dedos cruzados', ax=.86, subir=370), 'CI')
toma('08', 5.72, 7.40, d3('lista', 'la lapicera escribe "Ir al gimnasio"'), 'C')
# 3 · entras el 1 de enero a la página y te encuentras con el aviso
toma('09', 7.40, 8.90, xc('cama', 'mixkit 39789: en la cama con el celular'), 'CD')
toma('10', 8.90, 9.8333, xc('pagina', 'mixkit 8824: carga la página del gimnasio'), 'CI')
toma('10b', 9.8333, 11.64, xc('subeaviso', 'mixkit 8824: toca Inscribirme y sube el aviso real'), 'CI')
usar('captura:aviso real de equinox.com')
toma('11', 11.64, 13.22, Foco(im_(f'{A}/aviso_n1.png'), (296, 75, 1960), (299, 608, 1080), [('caja', (381, 1000, 916, 76), 0.40)], (984, 1092, 360, 1320)), 'C')
# 4 · cerró sus inscripciones justo el día que todos llegan listos para pagar
toma('12', 13.22, 14.40, d3('boton', 'el botón Inscribirme se apaga y le cae un candado'), 'C')
toma('13', 14.40, 15.66, st('4437', 22.8, 'la calle llena: todos caminan para el mismo lado, con sus mochilas', ax=.50), 'CD')
toma('14', 15.66, 16.84, st('47011', 1.0, 'la billetera llena de billetes', ax=.40), 'CD')
# 5 · la estrategia más estúpida / le dirías que no
toma('15', 16.84, 18.72, xc('pareja', 'mixkit 9228: los dos frente a la computadora, incrédulos'), 'CI')
toma('16', 18.72, 19.66, xc('no', 'mixkit 12848: le ofrecen algo y dice que no con la mano'), 'C')
toma('17', 19.66, 20.90, xc('billetes', 'mixkit 23523: le tienden los billetes'), 'C')
# 6 · la tienda en pleno Black Friday
toma('18', 20.90, 21.68, st('31086', 6.5, 'el centro comercial repleto'), 'CD')
toma('19', 21.68, 22.48, xc('luz', 'mixkit 47926: se enciende el cartel BLACK FRIDAY'), 'CD')
toma('20', 22.48, 24.00, xc('letrero', 'mixkit 21814: la mano da vuelta el cartel: OPEN -> CLOSED'), 'CI')
# 7 · les cayeron encima
toma('21', 24.00, 25.56, d3('lluvia', 'titulares y tuits reales tapan el aviso'), 'C')
toma('21b', 25.56, 26.68, xc('redes', 'mixkit 45492: pulgar abajo y los tuits reales'), 'CD')
usar('foto:el jefe de la otra cadena (Fox Business)')
toma('22', 26.68, 27.44, Lienzo(im_(f'{A}/ceo/jefe.png'), (101, 0, 1118), (125, 20, 1070), dur_mov=0.8), 'CI')
usar('captura:Fox Business "it\'s just nonsense"')
toma('23', 27.44, 28.92, Hoja(im_(f'{A}/cap/fox_p.png'), (-70, 190, 1610), (-30, 250, 1490), [('caja', (461, 962, 729, 115), 0.36)], dur_mov=0.5), 'CI')
# 8 · no se queda ahí: más visitas que nunca y +30 %
toma('24', 28.92, 29.64, xc('nosequeda', 'mixkit 47880: baja por el aviso en el celular'), 'CD')
usar('captura:Fortune "a new record for the most visits in seven days"')
toma('25', 29.64, 30.74, Hoja(im_(f'{A}/cap/fort_p.png'), (-40, 240, 1700), (15, 300, 1580), [('caja', (80, 868, 1409, 110), 0.32)], dur_mov=0.5), 'CD')
toma('26', 30.74, 32.52, d3('visitas', 'una avalancha de cursores tapa la página'), 'C')
toma('27', 32.52, 33.52, d3('cal_once', 'vuelan las hojas del 1 al 11 de enero'), 'C')
toma('28', 33.52, 34.40, xc('mostrador', 'mixkit 6093: en el mostrador le dan el comprobante, con el datáfono al lado'), 'CI')
toma('29', 34.40, 36.24, d3('discos', 'dos pilas de discos: 10 contra 13'), 'C')
# 9 · la marca, por fin: Equinox, y no es barata
toma('30', 36.24, 37.08, xc('recepcion', 'equinox Hudson Square: la recepción con el nombre'), 'CD')
toma('31', 37.08, 37.52, xc('letras', 'equinox West Georgia: el nombre en letras de verdad, en el lugar de la palabra clave'), 'CD')
toma('32', 37.52, 38.28, eq('nomad', 2.42, 'el living de un club'), 'CI')
toma('32b', 38.28, 38.98, eq('hudson_y', 21.2, 'la terraza al atardecer'), 'CI')
toma('33', 38.98, 41.16, d3('precio', 'la etiqueta de cartón colgada de la mancuerna se da vuelta'), 'C')
# 10 · por qué funcionó
toma('34', 41.16, 42.18, xc('pizarra', 'mixkit 45710: la mano dibuja el signo de pregunta en la pizarra'), 'CD')
toma('35', 42.18, 43.36, eq('ronda', 9.5, 'todos en ronda con mancuernas', vel=.72), 'CI')
toma('36', 43.36, 44.22, st('36715', 2.0, 'feliz en la elíptica', ax=.52), 'CD')
toma('36b', 44.22, 44.9333, st('49466', 10.36, 'se ríe de la emoción', ax=.64, z=1.12, ay=0, subir=300), 'CD')
toma('37', 44.9333, 45.98, eq('williamsburg', 15.04, 'las caminadoras vacías', vel=.70), 'CI')
usar('captura:aviso real ("giving up just a few weeks later")')
toma('38', 45.98, 47.40, Foco(im_(f'{A}/aviso_n2.png'), (196, 189, 2160), (630, 881, 1402), [('sub', (708, 1490, 1246, 79), 0.46)], (1474, 1594, 690, 1980), t0=.16), 'C')
# 11 · todos con la misma promoción, ellos no
toma('39', 47.40, 48.2667, st('21326', 3.15, 'carteles de SALE', ax=.20, subir=200), 'CD')
toma('40', 48.2667, 49.74, d3('todos', 'la pared se empapela de carteles iguales'), 'C')
toma('41', 49.74, 51.96, d3('uno', 'el aviso negro entre los carteles'), 'C')
toma('42', 51.96, 53.10, st('5339', 3.1, 'la reina voltea al rey', ax=.55, vel=.92), 'CI')
# 12 · el resto del año sí necesitas oferta
toma('43', 53.10, 54.10, d3('anio', 'el año entero con las fechas en rojo'), 'C')
toma('44', 54.10, 54.8333, st('23845', 6.70, 'entran a la tienda', ax=.72), 'CD')
toma('44b', 54.8333, 55.82, st('21325', 7.75, 'la vendedora entrega la bolsa', ax=.72), 'CD')
# 13 · la herramienta
toma('45', 55.82, 58.10, xc('escaneo', 'b-roll de Gabriel 1PnlyK0: escanea la página'), 'PR')
toma('46', 58.10, 60.20, xc('ofertas', 'b-roll de Gabriel 1PnlyK0: las cinco ofertas'), 'PR')
# 14 · el llamado
toma('47', 60.20, DUR, st('41174', 0.4, 'contento con el celular'), 'CI', mensaje(0.7333, 1165))
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS      # a cuadros enteros, igual que las tarjetas
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira lo que hizo este *gimnasio', 'con la gente que llegó a *pagarle', '~ ~ ~ ~',
 'El 31 de *diciembre', 'por lo general *siempre', 'haces esa *promesa', 'que no puede *faltar', '~ ~ ~',
 'Pero imagina que *entras', 'el 1 de *enero', 'a la página de este *gimnasio', 'y te *encuentras', 'con el siguiente *aviso.',
 'No eres *tú,', 'es *enero.', 'El gimnasio cerró sus *inscripciones', 'justo el día que todo el *mundo', 'llega listo para *pagar.',
 'Suena a_la *estrategia', 'más *estúpida.', '¿Por qué le dirías que *no', 'a alguien que te quiere *pagar?',
 'Es como si una *tienda', 'en pleno ~ ~', 'te dijera que *no', 'le puedes *comprar.', 'Y claro,', 'les cayeron *encima.', 'En redes los *criticaron,',
 'el jefe de otra *cadena', 'incluso dijo que eso', 'era una *tontería.', 'Pero no se queda *ahí.', 'Según *ellos,', 'esa semana su *página',
 'tuvo más visitas que *nunca.', '~ ~ ~ ~ ~ ~ ~', 'iban *vendiendo', '~ ~ ~', 'más que en su mejor *enero.',
 'Los gimnasios se llaman ~', 'y no son para nada *baratos.', 'La *mensualidad', '~ ~ ~ ~ ~ ~ ~',
 '¿Pero por qué les *funcionó?', 'Hay algo que todos *sabemos.', 'El que se inscribe en *enero', 'por la *emoción', 'en febrero ya no *vuelve.',
 'Y ellos se lo dijeron de *frente.', 'Aparte, en *enero', 'todos salen con la misma *promoción.', 'Y en este *caso', 'no tener una *oferta', 'o decir que *no',
 'fue una gran *estrategia.', 'Pero para el resto del *año', 'sí *necesitas', 'una muy buena *oferta.', 'Para eso creamos una *herramienta',
 'que escanea tu página *web', 'y te arma *5', 'para la temporada ~ que *viene.', 'Comenta *ENERO', 'y te la envío.',
]
PAL = json.load(open(f'{A}/pal71.json'))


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


SUBS = armar(PAL, GUION, {'La *mensualidad': 0.32, 'con la gente que llegó a *pagarle': -0.12, 'tuvo más visitas que *nunca.': -0.04})


class Fija(dict):
    """Tarjeta con lugar propio: la pasada de caras no la mueve."""
    def __setitem__(self, k, v):
        if k not in ('y_sola', 'y_clave'): super().__setitem__(k, v)


# La tarjeta cambia en el mismo cuadro que la imagen: {principio de la tarjeta: arranque}. Ninguna baja de 0,7 s.
_arranca = {
 'que no puede': 5.72, 'el 1 de': 8.15, 'a la página de este': 8.90, 'El gimnasio cerró sus': 13.22, 'Es como si una': 20.90, 'en pleno': 21.68, 'te dijera que': 22.48,
 'le puedes': 23.20, 'Y claro,': 24.00, 'les cayeron': 24.70, 'el jefe de otra': 26.68, 'incluso dijo que eso': 27.44, 'era una': 28.1667, 'Pero no se queda': 28.92, 'Según': 29.64,
 'esa semana su': 30.40, 'tuvo más visitas que': 31.20, 'y no son para nada': 37.52, 'El que se inscribe en': 43.36, 'por la': 44.2333, 'en febrero ya no': 44.9333, 'Aparte, en': 47.40,
 'todos salen con la misma': 48.2667, 'Y en este': 49.74, 'no tener una': 50.4667, 'o decir que': 51.1667, 'sí': 54.10, 'una muy buena': 54.8333, 'Comenta': 60.20, 'y te la envío.': 60.9333}
for _i, _c in enumerate(SUBS):
    if _c['simples'] in _arranca:
        _t = round(_arranca.pop(_c['simples']) * FPS) / FPS
        if abs(SUBS[_i - 1]['t1'] - _c['t0']) < 1e-3: SUBS[_i - 1]['t1'] = _t
        _c['t0'] = _t
    if _c['simples'] == 'iban': _c['t1'] = 34.40
    if _c['simples'] == 'La': _c['t1'] = 39.80                       # la etiqueta se da vuelta y el precio aparece en ese mismo lugar
    if _c['simples'].startswith('a alguien que te quiere'): SUBS[_i] = Fija(_c)          # la "cara" que encuentra la pasada es la de Franklin en el billete
    if _c['simples'].startswith('Los gimnasios se llaman'): SUBS[_i] = Fija(_c, y_sola=776)          # justo encima del nombre real de la pared: esa es la palabra clave
assert not _arranca, _arranca
_cortas = [(c['simples'], c['clave'], round(c['t1'] - c['t0'], 2)) for c in SUBS if c['t1'] - c['t0'] < 0.7 - 1e-3]
assert not _cortas, _cortas
