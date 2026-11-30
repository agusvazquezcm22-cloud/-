"""Video 55 · "El vape saludable" (Climatic) · v01 · PANTALLA DIVIDIDA
Crudo SIN pantalla verde: Gabriel en su cuarto (tele atras). Guia de Gabriel del 29-11 + todo lo que fue corrigiendo.
Formato (guia del 55): se turnan tres vistas y nunca se pasa directo de una mitad a la otra (siempre hay una completa en medio):
  'DIV' = YO ABAJO (el video arriba, Gabriel abajo) · 'ARR' = YO ARRIBA (Gabriel arriba, el video abajo)
  None  = COMPLETA (el video a pantalla completa, solo su voz) · 'GAB' = Gabriel a pantalla completa (golpes cortos).
Cada toma elige que franja del anuncio se ve en su mitad (S[-1]['ancla']): asi quedan afuera los rotulos con promesas de salud
y el creador que algunos anuncios traen pegado abajo.
- Material real: 25 videos de la Biblioteca de Anuncios que hablan de L Max / @climatichealth (busqueda por texto, todos
  los paises, activos e inactivos), los posts publicos de @climatichealth (cuadros de sus reels) y la nota de Glossy
  (Eric Kau, ex COO de Seed; la imagen de su nota con Nueva York tapada de humo). climatichealth.com, refreshmiami.com,
  athletechnews.com, medsider.com y tiktok.com estan bloqueados; Wikimedia responde 429.
- La marca se revela en "La marca se llama Climatic" (50,10 s). Antes no se lee: se desenfoca SOLO la zona del estuche o
  la bolsa que la trae (ClipZonas, borde suave) o se elige la franja del anuncio donde no aparece.
- Sin promesas de salud en pantalla: los rotulos de los anuncios ("mucus clearance", "my lungs feel difference", "HRV +26%")
  quedan fuera de la franja elegida o desenfocados.
- Termina con su voz (DUR = crudo); cierre con la tarjeta "Seguir -> Siguiendo".
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v55')
RAW = f'{A}/dl/crudo55.mp4'
DUR = 72.37                  # termina con la voz (crudo 72,37 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960                  # linea blanca que separa las mitades
DIV_CRUDO_Y = 720            # filas 720-1680 del crudo: su cara queda centrada en su mitad
configurar(A, logo=None)
SUB.update(y_sola=960, y_clave=985)          # subtitulos sobre la linea que separa las mitades (guia: "van sobre la linea")


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla, antes de partir en mitades): el logo antes de la revelacion o un rotulo."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
        return fr, tr


def zclip(i, ss, zonas, nombre, **k):
    usar(nombre); return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas, **k)


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def mitad(path, ancla=(0.5, 0.5)):
    """Foto para una MITAD de la pantalla dividida: cubre 1080x960 y va en la franja central (filas 480-1440) de un lienzo
    1080x1920; la toma usa ancla 0.5. Asi la foto no se recorta a 9:16 (se veria a medias)."""
    im = Image.open(path).convert('RGB'); c = Image.new('RGB', (W, H), (0, 0, 0))
    c.paste(Image.fromarray(cubrir(im, W, 960, ancla)), (0, 480)); return c


def t(i, t0, t1, fondo, vista, texto=None, ancla=None):
    toma(i, t0, t1, fondo, vista, texto)
    if ancla is not None: S[-1]['ancla'] = ancla


VISTA_M = ((0, 0, W), (28, 50, W - 56))
NADA = Grafico(lambda tl, T: Image.new('RGB', (W, H)))              # tomas 'GAB': la imagen es el crudo entero                      # empuje leve sobre las fotos

# ------------------------------------------------------------ anuncios (Biblioteca de Anuncios: "L Max", "@climatichealth")
EVENTO = '26622124514113436'   # evento de corredores: una persona tras otra usando el inhalador; cierra con el logo
PANEL = '979273241450905'      # el director cientifico de Climatic; insertos del estuche, la caja y el cartucho
COCINA = '2159719271461003'    # clienta: la caja llega, abre el estuche, lo usa en la cocina a la manana
GARAJE = '1144817858515633'    # clienta: dibujo de los pulmones, el cartucho en la mano, el estuche y la caja de repuestos
CREADOR = '1433583751727390'   # creador sobre videos de la marca: el inhalador en una mesa, ciclistas, clienta inhalando
HABITO = '1155574627002325'    # creador sobre videos de la marca: "THE NEXT BIG WELLNESS HABIT", clienta con los ojos cerrados
FIESTA = '1407469124686335'    # "Everyone else is vaping / We're L Maxxing": evento y parque
AMARILLO = '1142771288481519'  # clienta contra una pared amarilla
CLUB = '1078860601706350'      # club de corredores probandolo
GYM = '1719885099104962'       # en el gimnasio: le pasan el inhalador, pulgar arriba, las pantallas de HRV
MANANA = '2190802158445246'    # "I forgot to do it this morning"
COCINA2 = '1597913314578526'   # clientas en una cocina blanca, una tras otra
CALLE = '1580832593038944'     # Nueva York: clienta con la bolsa
MAMA = '1757411112044455'      # "my mom's first time"
WHOOP = '2167411160741124'     # numeros de recuperacion arriba, hombre inhalando
TORSO = '28712606855083700'    # hombre inhalando de frente
FERIA = '1648823666980892'     # clienta en una feria
CINTA = '1094193086332793'     # en la cinta, con sus metricas
SUDADERA = '29582817261304884'  # cliente con buzo de Climatic
HRV = '3692935104202777'       # el grafico de HRV de un cliente en la cinta

IG = f'{A}/ig'                 # cuadros de los reels publicos de @climatichealth (pagina de embed)
GL = f'{A}/fotos'              # recortes de la imagen de la nota de Glossy (posts de Climatic con el humo de Nueva York)


# ------------------------------------------------------------ tarjeta de Glossy (fondo real nitido)
GM = json.load(open(f'{A}/capm/glmeta.json'))


def tarjeta_glossy(png, y0, y1, xcss, fondo, ytop=230, ybot=730, x0=36, ancho=1008, pad=26, osc=0.40):
    cap = Image.open(png).convert('RGB'); cuerpo = cap.crop((0, int(y0 * 3), int(xcss * 3), int(y1 * 3)))
    k = (ancho - 2 * pad) / cuerpo.width; cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    tj = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(tj)
    d.text((pad + 4, cab // 2 + 4), 'Glossy', font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    tj.paste(cuerpo, (pad, cab)); c.paste(tj, (x0, yc), m)
    conv = lambda r: (x0 + pad + r[0] * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


def _logo():
    f = np.asarray(frame_ad(EVENTO, 32.5).resize((W, H))); azul = tuple(int(v) for v in f[200, 540])
    ys, xs = np.where(np.abs(f.astype(int) - azul).sum(-1) > 90)                     # el logo blanco sobre el azul
    x0, x1, y0, y1 = xs.min() - 30, xs.max() + 30, ys.min() - 30, ys.max() + 30
    c = Image.new('RGB', (W, H), azul); lg = Image.fromarray(f[y0:y1, x0:x1]); k = 1.25
    lg = lg.resize((int(lg.width * k), int(lg.height * k)), Image.LANCZOS); c.paste(lg, ((W - lg.width) // 2, 560 - lg.height // 2)); return c


LOGO = _logo()
N_SEED, cSEED = tarjeta_glossy(f'{A}/capm/gl_seed.png', 508, 574, 412, frame_ad(EVENTO, 16.0))


# ------------------------------------------------------------ grafico: filtros de aire (ILUSTRATIVO)
def g_filtros(tl, T):
    im = Image.new('RGB', (W, H), (246, 246, 243)); d = ImageDraw.Draw(im)
    p = pop(tl, 0.0, 0.25); cy = 1010
    # casa con las ventanas cerradas
    hx, hy = 250, cy + 60
    d.polygon([(hx - 170, hy - 60), (hx, hy - 210), (hx + 170, hy - 60)], fill=TINTA)
    d.rectangle([hx - 140, hy - 60, hx + 140, hy + 170], fill=(255, 255, 255), outline=TINTA, width=10)
    for wx in (hx - 80, hx + 80):
        d.rectangle([wx - 42, hy - 10, wx + 42, hy + 70], outline=TINTA, width=8); d.line([(wx, hy - 10), (wx, hy + 70)], fill=TINTA, width=6)
    # humo afuera (grises que se mueven)
    for k in range(5):
        x = (80 + k * 190 + tl * 120) % 1180 - 60; y = cy - 250 + (k % 2) * 40
        d.ellipse([x - 90, y - 34, x + 90, y + 34], fill=(196, 170, 140))
    # el purificador
    if tl > 0.35:
        q = pop(tl, 0.35, 0.22); s = 0.85 + 0.15 * q; px, py = 760, cy + 40
        w, h = 210 * s, 360 * s
        d.rounded_rectangle([px - w / 2, py - h / 2, px + w / 2, py + h / 2], radius=40, fill=(255, 255, 255), outline=TINTA, width=10)
        for k in range(6):
            yy = py - h / 2 + 70 * s + k * 38 * s; d.line([(px - w / 2 + 40, yy), (px + w / 2 - 40, yy)], fill=(150, 150, 146), width=7)
        for k in range(3):                                         # aire limpio que sale
            a = (tl * 1.6 + k / 3) % 1; yy = py - h / 2 - 30 - a * 180
            d.arc([px - 70 + k * 10, yy - 20, px + 70 - k * 10, yy + 20], 200, 340, fill=VERDE_OSC, width=8)
    if tl > 0.7:
        pegar(im, pastilla('Filtros de aire', 70), 540, 560, pop(tl, 0.7, 0.2))
    txt(d, (W - 150, 500), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold')
    return im


# ------------------------------------------------------------ tomas
S.clear()
# 1. "Para todos los fans del fitness y wellness" · COMPLETA · rafaga de gente usandolo en un evento
t('01', 0.00, 1.72, Serie([(0.00, clip(EVENTO, 0.3, nombre='anuncio-video:26622124514113436 s0 (corredor inhalando)')),
                           (0.58, clip(EVENTO, 3.0, nombre='anuncio-video:26622124514113436 s3 (corredora con lentes rojos)')),
                           (1.16, clip(EVENTO, 7.0, nombre='anuncio-video:26622124514113436 s7 (corredor sin remera)'))]), None)
# 2. "les presento el vape saludable" · YO ABAJO
t('02', 1.72, 3.66, clip(COCINA, 2.6, nombre='anuncio-video:2159719271461003 s3 (levanta el estuche)'), 'DIV',
  T_(['¿Vape saludable?'], 150, 74, t0=0.1), ancla=0.0)
# 3-4. "No tiene humo / ni nicotina" · YO ABAJO
t('03', 3.66, 4.40, clip(FIESTA, 1.8, nombre='anuncio-video:1407469124686335 s2 (inhala en un evento)'), 'DIV',
  T_(['Sin humo'], 150, 80, t0=0.0), ancla=0.10)
t('04', 4.40, 5.24, zclip(AMARILLO, 0.8, [(0, 930, 1080, 140)], 'anuncio-video:1142771288481519 s1 (clienta contra la pared amarilla; rotulo desenfocado)'), 'DIV',
  T_(['Sin nicotina'], 150, 80, t0=0.0), ancla=0.10)
# 5. "y segun su fundador se agoto el primer lote en tan solo una semana" · COMPLETA
t('05', 5.24, 8.78, Serie([(0.00, zclip(COCINA, 0.2, [(600, 780, 480, 260), (330, 1460, 460, 140)], 'anuncio-video:2159719271461003 s0 (llega la caja; marca desenfocada)')),
                           (1.66, clip(GYM, 0.3, nombre='anuncio-video:1719885099104962 s0 (le pasan el inhalador)'))]), None,
  T_(['Primer lote:', 'agotado en 1 semana'], 230, 70, t0=1.0, clave={'agotado'}))
# 6. "Cualquiera pensaria que es una moda de redes" · YO ARRIBA · rafaga de creadores
t('06', 8.78, 9.30, zclip(TORSO, 2.5, [(430, 760, 240, 220)], 'anuncio-video:28712606855083700 s3 (hombre inhalando; estuche desenfocado)'), 'ARR', ancla=0.15)
t('07', 9.30, 9.82, clip(WHOOP, 1.5, nombre='anuncio-video:2167411160741124 s2 (numeros de recuperacion)'), 'ARR', ancla=0.20)
t('08', 9.82, 10.34, zclip(FERIA, 1.0, [(0, 900, 1080, 520)], 'anuncio-video:1648823666980892 s1 (clienta en una feria; rotulo desenfocado)'), 'ARR', ancla=0.0)
t('09', 10.34, 10.86, clip(MAMA, 0.8, nombre='anuncio-video:1757411112044455 s1 (su mama la prueba)'), 'ARR', ancla=0.12)
# 7. "pero la realidad es que es un inhalador con un polvo de menta y eucalipto" · YO ARRIBA
t('10', 10.86, 12.60, clip(GARAJE, 7.6, nombre='anuncio-video:1144817858515633 s8 (el cartucho en la mano)'), 'ARR',
  T_(['Un inhalador'], 1810, 70, t0=0.3), ancla=0.0)
t('11', 12.60, 13.86, clip(PANEL, 26.3, nombre='anuncio-video:979273241450905 s26 (el cartucho entra al estuche)'), 'ARR',
  T_(['Menta y eucalipto'], 1810, 70, t0=0.1), ancla=0.40)
# 8. "que se usa una vez al dia en la manana" · YO ARRIBA
t('12', 13.86, 15.98, clip(MANANA, 1.8, nombre='anuncio-video:2190802158445246 s2 (lo usa a la manana)'), 'ARR',
  T_(['1 vez al día'], 1810, 70, t0=0.3), ancla=0.05)
# 9. "y cuesta 95 dolares" · COMPLETA
t('13', 15.98, 17.60, clip(PANEL, 36.6, nombre='anuncio-video:979273241450905 s37 (el inhalador en la mano)'), None,
  contador_toma(95, 0.25, cy=330, prefijo='US$', tam=130, dur=0.7))
# 10. "Creo un hombre que antes dirigia a" · Gabriel
t('14', 17.60, 19.24, NADA, 'GAB')
# 11. "Seed, una de las marcas probioticas mas grandes" · COMPLETA · tarjeta de Glossy
t('15', 19.24, 21.98, lienzo(N_SEED, (0, 0, W), (16, 28, W - 32), [('sub', cSEED(r), 0.40) for r in GM['seed']],
                              nombre='glossy.co: Eric Kau, ex COO de Seed'), None)
# 12. "En su familia habia problemas de pulmones" · YO ABAJO
t('16', 21.98, 23.92, clip(GARAJE, 2.4, nombre='anuncio-video:1144817858515633 s2 (dibujo de los pulmones)'), 'DIV', ancla=0.68)
# 13. "y el mismo empezo a ver senales" · Gabriel
t('17', 23.92, 25.44, NADA, 'GAB')
# 14. "Arranco justo cuando Nueva York se lleno de humo por los incendios" · YO ABAJO
t('18', 25.44, 26.92, lienzo(mitad(f'{GL}/ny_skyline.png', (0.5, 0.6)), *VISTA_M, nombre='glossy.co: Nueva York tapada de humo'), 'DIV',
  T_(['Nueva York, 2023'], 150, 70, t0=0.2), ancla=0.5)
t('19', 26.92, 28.26, lienzo(mitad(f'{GL}/ny_parque.png', (0.5, 0.45)), *VISTA_M, nombre='glossy.co: el cielo naranja del humo'), 'DIV', ancla=0.5)
# 15. "y la gente se encerraba a comprar filtros de aire" · YO ABAJO
t('20', 28.26, 30.62, Grafico(g_filtros), 'DIV', ancla=0.5)
# 16. "Pero como le vendes un inhalador a alguien que no tiene asma" · YO ABAJO
t('21', 30.62, 33.26, zclip(CREADOR, 4.5, [(300, 1150, 380, 260)], 'anuncio-video:1433583751727390 s5 (el inhalador en la mesa; marca desenfocada)'), 'DIV',
  T_(['?'], 200, 150, t0=0.5, fondo=ROJO), ancla=0.62)
# 17. "Primero vendieron una idea" · YO ABAJO
t('22', 33.26, 34.64, clip(HABITO, 0.4, nombre='anuncio-video:1155574627002325 s0 (THE NEXT BIG WELLNESS HABIT)'), 'DIV', ancla=0.30)
# 18. "que los pulmones se cuidan todos los dias" · COMPLETA
t('23', 34.64, 36.38, zclip(COCINA2, 6.5, [(0, 1120, 1080, 260)], 'anuncio-video:1597913314578526 s7 (en la cocina; rotulo desenfocado)'), None,
  T_(['Todos los días'], 230, 70, t0=0.3))
# 19. "como el sueno y la hidratacion" · YO ARRIBA
t('24', 36.38, 38.08, clip(HABITO, 18.2, nombre='anuncio-video:1155574627002325 s18 (clienta con los ojos cerrados)'), 'ARR',
  T_(['Como dormir', 'o tomar agua'], 1780, 64, t0=0.2), ancla=0.05)
# 20. "Y afirman que en 10 anos" · COMPLETA
t('25', 38.08, 40.40, Serie([(0.00, zclip(CALLE, 0.8, [(300, 1260, 440, 360)], 'anuncio-video:1580832593038944 s1 (Nueva York; bolsa desenfocada)')),
                           (1.10, zclip(COCINA2, 9.0, [(0, 1120, 1080, 260)], 'anuncio-video:1597913314578526 s9 (otra clienta en la cocina; rotulo desenfocado)'))]), None,
  T_(['En 10 años'], 230, 76, t0=0.6))
# 21. "cuidarse los pulmones va a ser tan normal como lavarse los dientes" · YO ABAJO
t('26', 40.40, 42.48, clip(COCINA, 9.3, nombre='anuncio-video:2159719271461003 s9 (lo usa en la cocina)'), 'DIV',
  T_(['Como lavarse', 'los dientes'], 160, 66, t0=0.9), ancla=0.05)
# 22. "Cuando lo lanzaron lo hicieron de una manera muy inteligente" · YO ABAJO
t('27', 42.48, 44.82, clip(FIESTA, 9.0, nombre='anuncio-video:1407469124686335 s9 (pareja en el parque)'), 'DIV',
  T_(['El lanzamiento'], 150, 70, t0=0.2), ancla=0.08)
# 23. "no se lo contaron a todo el mundo" · YO ABAJO
t('28', 44.82, 46.34, lienzo(mitad(f'{IG}/Det4vHoPLUQ_0.jpg', (0.5, 0.55)), *VISTA_M, nombre='instagram @climatichealth: atletas de HYROX'), 'DIV',
  T_(['No a todo el mundo'], 150, 66, t0=0.2), ancla=0.5)
# 24. "Empezaron por los grupos de corredores" · COMPLETA
t('29', 46.34, 47.96, clip(CLUB, 9.0, nombre='anuncio-video:1078860601706350 s9 (club de corredores)'), None,
  T_(['Clubes de corredores'], 230, 66, t0=0.3))
# 25. "y la gente que se mide en cada entrenamiento" · YO ARRIBA
t('30', 47.96, 50.10, clip(GYM, 5.6, nombre='anuncio-video:1719885099104962 s6 (pantallas de HRV en el gimnasio)'), 'ARR', ancla=0.15)
# 26. "La marca se llama Climatic" · COMPLETA · el logo nitido por primera vez
t('31', 50.10, 51.44, lienzo(LOGO, (0, 0, W), (30, 53, W - 60), nombre='anuncio-video:26622124514113436 s32 (logo de Climatic)'), None)
# 27. "y levanto 10 millones de dolares antes de vender su primer inhalador" · YO ARRIBA
t('32', 51.44, 54.50, lienzo(mitad(f'{IG}/DfJHnw0IUPK_0.jpg', (0.5, 0.35)), *VISTA_M, nombre='instagram @climatichealth: atleta de HYROX con la vincha de Climatic'), 'ARR',
  contador_toma(10, 0.30, cy=1250, prefijo='+US$', sufijo=' millones', tam=96, dur=0.9), ancla=0.5)
# 28. "Cuando tu producto es nuevo y nadie lo esta buscando" · COMPLETA
t('33', 54.50, 56.60, clip(PANEL, 0.5, nombre='anuncio-video:979273241450905 s0 (presentan al director cientifico)'), None)
# 29. "hace mas sentido primero vender el habito" · YO ABAJO
t('34', 56.60, 58.58, clip(COCINA2, 0.8, nombre='anuncio-video:1597913314578526 s1 (clienta en la cocina)'), 'DIV',
  T_(['1º el hábito'], 150, 76, t0=0.8), ancla=0.04)
# 30. "y despues si el producto" · YO ABAJO
t('35', 58.58, 59.96, clip(GARAJE, 18.3, nombre='anuncio-video:1144817858515633 s18 (el estuche y los repuestos)'), 'DIV',
  T_(['2º el producto'], 150, 76, t0=0.1), ancla=0.03)
# 31. "Muchas veces tus clientes no te compran porque todavia no entienden la razon" · YO ABAJO
t('36', 59.96, 62.78, zclip(SUDADERA, 10.0, [(0, 120, 1080, 330)], 'anuncio-video:29582817261304884 s10 (cliente con el buzo; rotulo desenfocado)'), 'DIV', ancla=0.30)
# 32. "por la cual lo necesitan todos los dias" · YO ABAJO
t('37', 62.78, 64.94, zclip(CINTA, 2.6, [(0, 680, 1080, 160)], 'anuncio-video:1094193086332793 s3 (en la cinta con sus metricas; rotulo desenfocado)'), 'DIV', ancla=0.0)
# 33. "Y el trabajo de tu marketing es exactamente ese" · YO ABAJO
t('38', 64.94, 67.36, clip(CREADOR, 26.0, nombre='anuncio-video:1433583751727390 s26 (clienta inhalando)'), 'DIV', ancla=0.05)
# 34. "Mandaselo a ese fundador que lleva meses explicando su producto" · COMPLETA · rafaga con lo clave del video
t('39', 67.36, 69.26, Serie([(0.00, clip(EVENTO, 20.5, nombre='anuncio-video:26622124514113436 s20 (corredora sonriendo)')),
                           (0.38, clip(CLUB, 11.0, nombre='anuncio-video:1078860601706350 s11 (el club de corredores)')),
                           (0.76, clip(GYM, 4.0, nombre='anuncio-video:1719885099104962 s4 (pulgar arriba)')),
                           (1.14, clip(MAMA, 2.0, nombre='anuncio-video:1757411112044455 s2 (su mama)')),
                           (1.52, lienzo(Image.fromarray(cubrir(Image.open(f'{IG}/DfJHnw0IUPK_8.jpg').convert('RGB'), ancla=(0.5, 0.4))), (0, 0, W), nombre='instagram @climatichealth: atleta de HYROX con la pelota'))]), None)
# 35. "y la gente sigue sin entender por que lo necesita" · YO ABAJO + tarjeta Seguir
t('40', 69.26, DUR, clip(FIESTA, 12.3, nombre='anuncio-video:1407469124686335 s12 (amigos en el parque)'), 'DIV',
  tarjeta_compartir(t0=0.1, cy=470, toque=1.2), ancla=0.0)

SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Para todos los fans del *fitness', 'y *wellness', 'les presento', 'el vape *saludable.',
 'No tiene *humo', 'ni *nicotina', 'y según su fundador', 'se agotó el primer *lote', 'en tan solo una *semana.',
 'Cualquiera pensaría', 'que es una moda de *redes,', 'pero la realidad es que es un *inhalador', 'con un polvo de *menta', 'y *eucalipto',
 'que se usa una vez al *día', 'en la *mañana', 'y cuesta 95 *dólares.',
 'Creó un hombre', 'que antes dirigía a *Seed,', 'una de las marcas *probióticas', 'más grandes de Estados *Unidos.',
 'En su familia había', 'problemas de *pulmones', 'y él mismo empezó', 'a ver *señales.',
 'Arrancó justo cuando', 'Nueva *York', 'se llenó de *humo', 'por los *incendios', 'y la gente se *encerraba', 'a comprar filtros de *aire.',
 'Pero ¿cómo le vendes', 'un *inhalador', 'a alguien que no tiene *asma?',
 'Primero vendieron una *idea,', 'que los pulmones se cuidan', 'todos los *días', 'como el *sueño', 'y la *hidratación.',
 'Y afirman que en 10 *años', 'cuidarse los pulmones', 'va a ser tan *normal', 'como lavarse los *dientes.',
 'Cuando lo *lanzaron', 'lo hicieron de una manera', 'muy *inteligente,', 'no se lo contaron', 'a todo el *mundo.',
 'Empezaron por los grupos', 'de *corredores', 'y la gente que se mide', 'en cada *entrenamiento.',
 'La marca se llama', '*Climatic', 'y levantó 10 *millones', 'de *dólares', 'antes de vender', 'su primer *inhalador.',
 'Cuando tu producto es *nuevo', 'y nadie lo está *buscando,', 'hace más sentido', 'primero vender el *hábito', 'y después sí el *producto.',
 'Muchas veces tus clientes', 'no te *compran', 'porque todavía no entienden', 'la *razón', 'por la cual lo necesitan', 'todos los *días.',
 'Y el trabajo', 'de tu *marketing', 'es exactamente *ese.',
 'Mándaselo a ese *fundador', 'que lleva meses explicando', 'su *producto', 'y la gente sigue sin *entender', 'por qué lo *necesita.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal55.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
