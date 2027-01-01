---
name: "nxt-reel-gabriel"
description: "Edita reels de NXT Media para Gabriel Monsalve (@gabriel.growthp, G Growth) con su estilo aprobado: pantalla verde estilo Chase Chappell (Gabriel recortado abajo sobre anuncios, capturas y gráficos de la marca, flecha y recuadro rojo) y subtítulos de línea blanca chica + palabra clave grande verde. Usala siempre que Agus hable de Gabriel, la sesión de Gabriel, su guía de edición, un video numerado de Gabriel (32, 33…), pantalla verde, mini charla con tele o correcciones de Gabriel, aunque no nombre la skill."
---

# Reels de Gabriel Monsalve (NXT Media · Agus)

**Estilo aprobado por Gabriel el 2026-11-20** sobre el video 32 (IM8): "de resto está brutal". Es la base de todos sus próximos reels. Agus edita y corrige; hablarle en español, corto y directo.

## Reglas fijas

- **Cada vez que termines (una versión entregada o una tanda de correcciones), actualizá esta skill** sin esperar a que lo pida: anotá lo nuevo en `historial.md`, pasá a este archivo y a `referencias/gabriel.md` cualquier regla o error nuevo, copiá el motor y la lista de tomas vigentes a `kit/`, empaquetá (`python -m scripts.package_skill <carpeta>` desde la skill skill-creator) y mandale el `.skill` a Agus con `SendUserFile` para que lo guarde. La carpeta instalada es de solo lectura: se trabaja sobre la copia del repo (`gabriel/_skill/nxt-reel-gabriel/`).
- Preguntar solo lo necesario y avanzar con lo que hay. Cada decisión de edición tiene un motivo (Agus descartó una edición "sin criterio").
- Cuando Gabriel manda correcciones y dice que el resto está bien, se toca **solo** lo pedido. Lo único que se suma es lo que exige el control de abajo.
- Entrega: `GABRIEL_<n>_vNN.mp4`, 1080×1920, por `SendUserFile`. Nunca pisar versiones. No subir nada a la carpeta de Drive del cliente ni publicar si Agus no lo pide.
- **Sonidos: solo los del paquete de Naza** (o los que ya trae esta skill). Nunca sonidos sintetizados ni "predeterminados": Agus lo pidió expreso. Ver la sección Sonido.
- Música: la pone Gabriel desde Instagram; no se baja de YouTube.
- Si un número en pantalla ya no coincide con lo que dice Gabriel, avisar antes de exportar (lo pide su guía).
- Si la guía pide material que no existe (un video de la persona, una foto de su socio, un anuncio puntual, b-roll de una herramienta), Gabriel no tiene más (2026-12-14: "busca los que veas que se medio adapten"): va lo más cercano que sea real, o un gráfico propio, y se avisa en la entrega.
- **B-roll que sube Gabriel** (carpetas "B-roll …" junto a "Video NN" en Drive): cuando llega, reemplaza al gráfico provisorio en una versión nueva del video, aunque ya esté entregado. Sus clips suelen ser cortos y chicos (62/67: 3 s, 576×1024). Se suben antes a 1080×1920 con lanczos (el motor escala con bicubic). Si el clip es más corto que la frase, va UN clip seguido en varias tomas: mismo archivo, `ss` encadenado, `vel` entre 0,75 y 0,9, y un `usar()` por tramo. Cada frase cae en la parte del clip que la muestra. Si el final del clip queda quieto, va un acercamiento lento (`ClipAcerca`, hasta 1,06–1,08). Ejemplo: `kit/ejemplos/gabriel62_v02.py` (`_herr`, `ClipAcerca`).

## Las 6 reglas de Gabriel (2026-11-20) · valen para todos sus videos

1. **El título nunca tapa la cara de la persona de la portada.** El primer cuadro es la portada: la persona se ve entera y el título va arriba, por encima de ella, fijo desde el cuadro 0.
2. **No repetir el mismo logo o marca dos veces en un cuadro.** En gráficos propios el logo va una vez, arriba; si el gráfico ya muestra la marca, va sin logo (`G(fn, logo=False)`). El título no lleva logo si ya nombra la marca.
3. **Cada visual representa la frase que suena en ese momento.** Un gráfico genérico "no dice mucho": mejor un anuncio o video real de la marca que muestre eso mismo.
4. **No usar el mismo B-roll o captura más de una vez por video.** Tampoco dos tramos del mismo clip en momentos separados. Única excepción: el cierre vuelve a la imagen de la portada (regla 10 de su guía).
5. **El cierre también lleva apoyo visual**: imágenes o videos reales que representen lo que se ofrece, no capturas de texto.
6. **Subtítulos con tiempo de lectura**: ninguna tarjeta menos de 0,7 s; la palabra clave grande, al menos 0,8 s visible. Si no alcanza, se unen tarjetas; nunca se acorta el tiempo.

Las frases textuales de Gabriel y cómo se resolvió cada una están en `referencias/gabriel.md`, sección 0.k.

## Zona segura de Instagram (Agus, 2026-12-31) · regla dura, en todos los videos

Agus, al ver los v02: «al hacer las capas, el coso de seguirlo o el final del CTA, esa animación va a topar con la zona segura, corregí eso… también tené cuidado la zona segura». Instagram pone sus botones arriba, abajo y a los costados, y tapa lo que haya ahí.
- **Nada nuestro con texto arriba de y 276**: carteles, placas, logos, sellos, globos, tarjetas del llamado, rótulos de las escenas 3D, títulos de las notas. **Costados: 65 px** (x 65 a 1015). **Abajo (último 20 %): solo Gabriel.** Fotos, videos y objetos sin texto sí llegan al borde. Esto reemplaza los «y 150» y «y 170» que quedaban en reglas viejas.
- **Tarjeta «Seguir» / «Compartir»: `cy=1180, esc=.89`**, entre el subtítulo y la cabeza de Gabriel. `tarjeta_seguir`, `tarjeta_compartir`, `tarjeta_agenda` y `cartel` ya no dejan subir de ahí.
- **Dos lugares libres**: y 276–720 (arriba del subtítulo) y **y 1080–1280** (entre el subtítulo y su cabeza): fecha chica, precio, tilde, palabra del gancho.
- **Bajar algo sin rehacerlo**, en el `Clip`: `subir` negativo (baja la imagen), `correr=±px` (de costado), `achicar=(escala, y)` (la escena entera más chica desde y; para fondos lisos: 3D y capturas. Dónde cae: y nueva = y + y vieja × escala; x nueva = 540 + (x vieja − 540) × escala).
- **Se controla en el mp4 FINAL, no en la hoja de prueba**: `kit/material/correcciones/todo.py` saca un cuadro entero por toma con la línea de y 270 y los márgenes dibujados. En esta tanda, arreglar solo las tarjetas no alcanzó: esa hoja mostró unos 20 carteles más, demasiado altos o pegados al costado.

## Correcciones de Gabriel en la web sobre 72–79 (2026-12-31) · valen para todos

86 notas sobre los seis v01 (ninguno aprobado). Lo mismo repetido en los seis, y es lo primero que hay que mirar en un video nuevo:
- **Cortes**: «idealmente cada segundo y medio, máximo 2, para hacerlo más dopamínico», y «cuando estamos hablando de cosas aburridas especialmente toca hacerlo dopamínico con las imágenes». Los v02 quedaron en 73 a 93 tomas, promedio 0,7–0,95 s, ninguna de más de 1,65. `revisar_edit.py config.py` lo dice antes de exportar.
- **La marca se ve TODO el video.** Antes de nombrarla, sus propios videos «poniendo borroso el nombre de la marca» («eso me gustaba mucho»): se tapa SOLO el logo (`zf=[(x, y, w, h)]` en `B(...)`, zonas en fracción del original, con movimiento si hace falta). Desde que la nombra, «muchos videos de ella» y no «reels genéricos, porque si no se llena de reels que no tienen nada que ver con salud». **El cierre, desde el llamado, es todo de la marca** y termina en «el producto del que estamos hablando».
- **«Este señor», «este abogado», «este hombre» = la foto o el video REAL de esa persona**, cada vez que lo dice, y distinta cada vez. Nunca un actor de banco.
- **Marca mundial o famoso que se nombra → se muestra**: Gatorade, Coca-Cola, Netflix, la empresa de agua que vendió («no hay problema, porque no es de la que vamos a hablar»), Kobe («para que aprovechemos su fama»). Su comercial, su producto, su logo; no una metáfora del rival.
- **Cero metáforas**: león, faro, binoculares, montaña rusa, hielo, árboles, guitarras, medias, portón cerrado, gente escalando, arranque de un auto. «No representa nada.» Prueba rápida: con el sonido apagado, ¿se entiende la frase?
- **Cero gráficos simples**: «no me convence, está simple». Si va uno, con algo real adentro y UNA vez: los tres pasos con un video de la marca sobre cada escalón, y después directo a la marca haciendo ese paso («no hace falta volver a poner la escalera»).
- **Todo dentro del mismo mundo** (salud, bienestar o la marca): «estamos hablando de salud y de la cama, usemos videos de eso, no de un restaurante»; «no cambiemos el contexto así de brusco».
- **La plata**: el contador ENCIMA de 2 o 3 videos de la marca que alternan (`cartel`), no una máquina contando billetes. «Recaudó» = una persona mirando cuánto juntó.
- **La prueba real antes que un video genérico**: la nota de quien hizo el reto (73), lo que dijo el fundador en TIME (75).
- **Escenas que pidió**: gente burlándose de alguien, rechazando la muestra gratis, despedida del trabajo; billetera vacía; pandemia y después el gimnasio lleno; un fundador que promociona y lo ignoran; el cliente que compra y prueba el producto.
- **«Variaciones» = contenidos distintos de la marca que no se parezcan** (72: mosaico de nueve reels suyos), no una cámara.
- **Ni la misma imagen ni la misma idea dos veces** (el mueble, la mina de oro, la escalera).
- No se pierde lo de antes: el nombre tapado hasta que lo dice, sin promesas de salud ni antes y después, cifras correctas, sin «Fuente:», sin emojis, sin cajas negras.

**De dónde salen los videos de la marca**: sus anuncios en la Biblioteca de Meta (`kit/web/biblioteca_cosechar*.js`, de a una marca; `planos.py` los parte en planos y `tira.py` / `rejilla.py` los muestran), su web y sus comunicados de prensa. Si Meta contesta «temporarily blocked», se para y no se insiste. Un sitio que no deja entrar no se esquiva. Las frases groseras de un reel propio de la marca se dejan afuera del recorte.

**Orden para aplicar una tanda de notas** (herramientas en `kit/material/correcciones/`):
1. Leer las notas del Apps Script y armar la tabla nota → toma; lo general («más dopamínico») se aplica a todo el video.
2. Config `gabrielNN_v02.py` con el resumen de las notas arriba; `hojas.sh NN v02 <ruta ABSOLUTA> t1,t2,…` para mirar; `revisar_edit.py` y `probar_fuentes.py` antes de exportar.
3. `entregar2.sh NN v02 DUR` (máximo dos cosas pesadas a la vez). Después `todo.py` sobre el mp4 final y las notas al lado, una por una; `lineas.py` busca rayas donde termina una imagen.
4. Para cambiar 4 a 10 tomas de un video ya exportado: **`parche.py config.py mudo.mp4 final.mp4 salida.mp4 id1,id2`** rehace solo esas y cose el resto sin recomprimir (2 minutos en vez de 10; el sonido no cambia).
5. Si pesa más de 100 MB, `achicar.sh NN v02 97` (SSIM 0,99: se ve igual) para que entre al repo privado.

## Videos SIEMPRE a pantalla completa (Gabriel, feedback del 41, 2026-11-24)

"No me gusta solo arriba y resto borroso, los videos que acompañan tienen que ser pantalla completa"; "no entiendo por qué todos los videos salen arriba y el resto de la pantalla se pone borrosa"; "aquí quedó todo el video borroso y no se ve nada".
- Ningún video ni foto va en un recuadro arriba sobre su versión desenfocada (`Clip(..., entero=…)`, `encaje=…`, `panel(…)` quedan prohibidos para material de apoyo). Todo a pantalla completa (cover).
- Video apaisado (corporativo, YouTube de la marca): recortarlo a una franja 9:16 donde está la acción, escena por escena, con `recorte=(w, h, x, y)` (en el 41, `dan_x.json`: franja de 340×605 elegida por densidad de bordes y revisada a ojo), sin las franjas negras ni los subtítulos quemados. Si se ve muy blando, buscar antes anuncios verticales de la marca en la Biblioteca (en el 41: Activia 1472105633000943, Danone 137530892945545).
- Para no revelar una marca antes de tiempo: nunca desenfocar el video entero. Elegir tramos donde no se lea, o desenfocar SOLO la zona del logo o del rótulo (`ClipZonas`, en `41/gabriel41_v02.py`).
- Las tarjetas de prensa van sobre un fondo real NÍTIDO (oscurecido), no desenfocado.
- Lo que se ve tiene que ser lo que dice: "comer menos" → alguien con un plato chico; "Danone, la de los yogures" → el logo de Danone grande y después yogur (no Activia con Danone en una esquina).

## Pocos extractos de texto, personas reales cuando se las nombra (Gabriel, feedback del 44, 2026-11-24)

- "No abusemos tanto de los extractos de texto, porque se torna aburrido el video; usémoslo cuando sea realmente relevante, pero no para poner frases exactas": una nota de prensa solo para probar un dato fuerte (una cifra, una compra). Nunca para repetir la frase que ya dicen los subtítulos ("otra vez aquí otro extracto con lo mismo que dicen los subtítulos, no hace sentido"). En su lugar: el fundador hablando (rueda de prensa, entrevista, su video) o videos de la marca.
- Cuando nombra a una persona (embajadora, famosa, fundador): una foto o un video de ELLA (Wikimedia Commons suele tener a las famosas: Florencia Raggi, Pía Slapka), con su nombre en un rótulo corto. No el texto de una nota con su nombre.
- La imagen tiene que reflejar la frase ("aquí la imagen no refleja lo que se está diciendo"): "no quisieran ser más reconocidos" → seguidores que suben, no la nota de prensa.
- Un mismo video no vuelve ("este video ya se había usado al inicio"; "este también está muy igual que el otro"): ojo con anuncios distintos que son la MISMA pieza (en el 44 tres ids eran la misma "10% OFF"), y con dos momentos casi iguales del mismo clip.
- Imágenes de baja calidad (un logo chico agrandado) → un video llamativo de la marca.

## Más videos que gráficos, hook dopamínico (Gabriel, feedback del 38, 39 y 40, 2026-11-23)

- **Hook (0–6 s): ráfaga de videos** de las marcas que se van a nombrar, ~1,5 s cada uno ("o si no alcanzan todas, las que alcancen"), con el título encima: "necesitamos que el hook sea lo más dopamínico posible siempre". No una imagen fija ni una cuadrícula.
- **No abusar del gráfico**: "del segundo 52 hasta casi el 1:10 solo se usa gráfico, no podemos abusar tanto… tenemos que irlo turnando con videos para que no perdamos la atención; tanto tiempo viendo solo letras la va a aburrir". Nunca más de ~4 s de gráfico seguido: intercalar con anuncios de la marca (Biblioteca de Anuncios) o videos de su web. Si una idea se puede contar con videos (estilo de vida, uso del producto), van videos con una etiqueta corta encima (`T_`), no un gráfico.
- **Al hablar de la marca, su publicidad**: "en especial cuando ya empezamos a hablar de la marca, meter vídeos de la publicidad de ellos".
- **Gráficos más visuales**: "que no quede simplemente tachar la palabra sino algo visualmente más llamativo o con figuras" (figuras, objetos que se transforman, personas, íconos), y "efecto de dinero" cuando hay plata en juego (`lluvia_billetes` en el 39 v02, `contador` en verde_ayudas).
- **Lo que se ve tiene que ser lo que se dice**: "esta representación no está alineada con lo que se dice" (40: "suplementos deportivos" → gente entrenando, no tarros grises; "dejar de inventar sabores" → video del trabajo detrás de un sabor, no vainilla/chocolate tachados). Para un oficio o una persona que se nombra (fisicoculturista, instructor de vuelo): una foto real (Wikimedia Commons sirve; no stock pago).
- **Gráficos grandes, sin huecos** (revisión del 41 y el 44): cada gráfico propio llena de arriba hasta y≈730 (sus textos, desde y 276) con elementos grandes (figuras e íconos ≥ 200 px, textos ≥ 60 px), entrando por partes. Nunca pastillitas arriba con todo el blanco vacío debajo.
- **Notas de prensa y páginas como tarjeta** (fondo nítido, ver "Videos SIEMPRE a pantalla completa"), nunca la página entera en letra chica ni una franja fina sobre blanco: zoom hasta que la frase marcada sea grande (alto de mayúscula ≥ ~45 px) y entre completa con margen (nunca cortada por un borde), dentro de una tarjeta (medio + titular arriba, el párrafo con la frase abajo) que llena y≈276–730 sobre un fondo real desenfocado (producto o anuncio de la marca).
- **Cada video o anuncio una sola vez**: si se reusa un clip, ponerle su nombre real de fuente para que `--control` lo detecte.
- Si la marca no tiene ningún video (Bio.me: sin anuncios activos ni videos en su sitio), se avisa en la entrega.

## Cierre según el llamado (feedback de Gabriel en la web, 2026-11-30, videos 47–56)

- **Solo si el llamado es "sígueme"** va la tarjeta `tarjeta_seguir(t0=0.1, cy=470, toque=1.2)` (`_kit/verde_ayudas.py`): píldora blanca, su **foto real de Instagram** (`_kit/avatar_gabriel_ig.png`, la de la Torre Eiffel; "tenemos que ponerle la foto real de mi perfil de instagram"), "Gabriel Monsalve" + verificado, `@gabriel.growthp`, "Seguir" → toque → "✓ Siguiendo". Sonidos: `bop` al entrar y `clic(…, CUR, …)` en el toque.
- **Si el llamado es compartir** ("compártelo", "envíale este video", "mándaselo"): NO va su perfil ("el perfil se muestra cuando el CTA es sígueme"). Va `tarjeta_compartir(t0=0.1, cy=…, toque=1.2)` (`_kit/verde_ayudas.py`): píldora blanca con el avión de Enviar, "Compártelo", botón azul "Enviar" → toque → "✓ Enviado", sin foto ni @. Plantilla: `49/gabriel49_v05.py`.
- **Si no hay llamado**: nada ("tiene que estar alineado cuando hay CTA y cuando no").
- Gabriel es la excepción en el 47: pidió dejar la tarjeta y solo cambiar la foto.

## Numeración de la web (Agus, 2026-11-30)

En la web de revisión quedaron cruzados: el lugar "Video 47" (n 17) tiene el Cymbiotika (carpeta 50) y "Video 50" (n 20) tiene el David Protein (carpeta 47); "Video 53" (n 23) tiene Whoop (carpeta 54) y "Video 54" (n 24) tiene Fatty15 (carpeta 53). Agus: "déjalo así tal cual… y para lo próximo, si ves que estoy cruzando algo, avísamelo". Las correcciones se aplican por contenido y la versión corregida vuelve al mismo lugar de la web donde está hoy. Antes de entregar, comparar lo que hay en cada lugar de la web con lo que se entrega y avisar si algo se cruza.

Correcciones: se entregan con el número del LUGAR de la web, `GABRIEL_NN_correccion.mp4` (carpeta de Drive de correcciones `1jVPWyH5btcyEL-wdSOQWjR8lLhrB8YdN`). Ese Drive tampoco acepta desde la nube archivos de más de ~7 MB (ver abajo): se intenta, y si lo rechaza se mandan por el chat con ese nombre, uno por archivo, para que Agus los arrastre a la carpeta.

## Otras reglas del feedback 47–56 (2026-11-30)

- **Ningún b-roll / creador repetido** en el mismo video ("tenemos que usar variedad"): ni el mismo clip ni la misma persona de otro anuncio en varias escenas.
- **Las etiquetas nunca tapan la cara** de la persona que se quiere mostrar.
- **Cuando nombra personas, mejor video que foto** (los famosos del 54), y fotos distintas cada vez (no repetir la misma foto del fundador).
- **Nada de imágenes que no dicen nada** (un signo de pregunta solo, un boceto raro, un emoji que no va): un anuncio llamativo de la marca con el producto.
- **No adelantar el producto en el gancho** si la historia arranca por otra cosa (54: empezar por los famosos, no por la pulsera).
- **Las metáforas, en imagen literal**: "receta de Coca-Cola" → una Coca-Cola entrando a una caja fuerte; "se fracturó una costilla" → alguien tosiendo + radiografía de costilla rota; delfín que envejece mejor/peor → uno sano y otro con bastón; "solo se cuida cuando ya está enferma" → gente esperando en el hospital, no un texto.
- **Fotos de los fundadores con su familia** cuando la historia habla de la familia, antes que gráficos.

## Estilo dinámico "dopamínico" (video 57, crudos hablados sin pantalla verde)

Agus, 2026-12-09, con un reel de referencia: "más impactos y cortes más rápidos… dinamismo más dopamínico full". Algo nuevo en pantalla cada ≤ 1,7 s (promedio ~0,7 s): golpe de zoom, cambio de vista, apoyo nuevo, X roja, sonido. Vistas en `sh['gab']`: `'GABZ'` (Gabriel a pantalla completa, alterna 1,15× normal / 1,45× cerrado, la cara arriba de los subtítulos), `'DIV'` (apoyo arriba, Gabriel abajo), `'BUR'` (apoyo a pantalla completa, Gabriel en burbuja redonda) y `None` (apoyo solo). Sin cifras: solo imágenes que muestran lo que dice. Desenfoques siempre chicos (≤ ~7 % del cuadro). Llamado "agenda/reserva" → `tarjeta_agenda`. Plantilla: `57/gabriel57_v02.py`.

## Tiempo: 30 minutos por video (Agus, 2026-12-09)

"Necesito que tardes 30 minutos por video, estás yéndote por las nubes". Presupuesto fijo: ~10 min material (Biblioteca de Anuncios + lo que ya está bajado en `scratchpad/v*/ads`; nada de búsquedas largas en prensa ni pedidos de red), ~10 min config, un render, una hoja a 2 fps, entregar. Si algo no se consigue rápido, va un gráfico simple o el mejor anuncio disponible y se avisa en una línea. Correcciones: solo lo que pidió, un render.

## Feedback de Agus sobre el 57 (2026-12-09): "que no vuelva a pasar"

"Las palabras en negro con el fondo sacarlo, hay partes que en la burbuja sale mal y los subtítulos tapan la cara del chico… que no vuelva a pasar… y agregar overlays film".
- **Nada de palabras sobre caja negra** (las etiquetas `T_` y las pastillas oscuras de los gráficos). Los subtítulos ya dicen la palabra. Si hace falta nombrar a alguien, texto sin caja.
- **Los subtítulos nunca tapan una cara** (ni la de Gabriel ni la de la gente del b-roll). El motor los ubica solo, tarjeta por tarjeta, lejos de las caras detectadas; mirar `salida/caras.log` antes de entregar.
- **La burbuja** siempre con la cara de Gabriel centrada y entera, mismo tamaño en todo el video, en una esquina que no tape otra cara ni el subtítulo.
- **Cómo lo hace el motor** (desde el 57 v03): `_kit/caras.py` (detector de caras sin internet, modelo `_kit/modelos/centerface.onnx`, MIT). Antes de renderizar, `render_verde.py` acomoda los zooms de Gabriel, la burbuja y el lugar de cada tarjeta de subtítulos; deja el detalle en `salida/caras.log` y `--control` falla si una tarjeta tapa una cara. Film burns con la lista `FILM` del config y `quemado()` en el sonido.
- **Film overlays** (film burns reales de Agus) en los cambios de sección, variados, cortos, con el pico de luz en el corte y debajo de los subtítulos. IDs de Drive: 16mm_Film_Burn_1/4/11/14, Film_Burn_No_Sprocket_4/5/7, Film_Burn_7_h, Film_Burn_8_h (ver historial del 57).

## 57, 58, 59…: el mismo anuncio desde distintos ángulos (Agus, 2026-12-09)

"Sí, es el mismo video pero desde distintos ángulos, es esa línea que quiere". Las carpetas traen un gancho nuevo (Hook1, a veces Video2) y el mismo cuerpo que el 57. Es a propósito: no hace falta buscar b-roll nuevo para el cuerpo. Cada versión cambia el formato según la referencia que manda Agus (57: reel con cafeteras; 58: entrevistas en la calle con tarjetas; 59: anuncio de la Biblioteca 885282951248557), siempre con el dinamismo de Gabriel.

## Tomas propias de Gabriel y animación del llamado (Agus, 2026-12-09)

- "Un b-roll que está mal puesto": Gabriel en el gimnasio con las manos en la boca NO va en "miedo de que se caiga" (el anuncio). Sus tomas tienen que mostrar lo que dice (preocupado mirando la laptop/el celular). Sus b-rolls propios tampoco se repiten entre variantes (57, 58, 59 usan tomas distintas de él).
- El llamado final ("hacé click", "agendá"): animación estilo After Effects 3D, premium, "no tan Claude": botón/tarjeta con volumen que entra en perspectiva, luz que la recorre, cursor realista que la presiona en profundidad, destello y cambio a "✓ Agendado". Va en `_kit/cta3d.py` (`cta3d`), en lugar de la `tarjeta_agenda` plana.

## Correcciones de Gabriel en la web sobre 57–61 (2026-12-10) · valen para todos

- **Colores originales, siempre.** "El video original no tiene esos colores". Sus tomas de iPhone son HDR (HLG, bt2020, 10 bits): el motor las convierte solo (`hdr_a_sdr` en `render_verde.py`, tonemap después del escalado). Nunca `eq`/`colorbalance`/igualar tono a sus tomas: si una toma no pega con el resto, se cambia la toma, no el color.
- **En los anuncios (57–60 y cualquier "agenda/click") nada de b-rolls de su vida personal** (París, torre Eiffel, aeropuerto, balcón, gimnasio, viajes): "no hace sentido". Sus tomas de trabajo (videollamada, consultoría, compu) solo si muestran lo que dice.
- **Nunca 3 b-rolls en 1 segundo** (cada uno ≥ ~0,5 s). Tampoco el mismo b-roll dos veces seguidas con otro zoom (61: aeropuerto ×3).
- **Sin rótulos "ILUSTRATIVO"** en ningún gráfico.
- **Los subtítulos quemados de un b-roll no se cruzan con los nuestros** ("This is…" debajo de nuestra línea confunde): mientras está nuestro subtítulo no puede verse ningún texto ajeno (captions del anuncio, "ONE SACHET A DAY", "nut-free."…). Se elige otro momento del clip sin texto, se corre o recorta para dejarlo afuera, o se cambia el clip. Desenfocar solo sirve si no queda mancha visible (una mancha amarilla debajo de nuestra línea también se nota). Lo mismo con el texto chico de nuestros propios gráficos: nunca debajo de un subtítulo (58: el último nivel del embudo y "Por dentro, no."). Revisar a 2 fps buscando justamente esto antes de entregar.
- **Texto quemado que no se puede evitar: se BORRA, no se desenfoca.** Debajo del desenfoque se sigue leyendo (57/58: "sk!nny f@t again" de las gomitas de TONE) y queda una mancha. Si las letras están sobre algo liso (remera, piel, pared), se rellenan con lo de alrededor: `57/tone_sin_texto.py` (máscara de las letras y su sombra dentro de una CAJA, `cv2.inpaint`, clip limpio aparte en `v48/ads/<id>_sintexto.mp4`; se mira la hoja `--hoja` antes de usarlo). Si no, se recorta o se cambia el clip. Los anuncios de TONE/Arrae traen subtítulo en casi todo el clip: no hay "momento limpio".
- **El texto impreso de los envases** (Fatty, Goli, cajas de David, sobres de Liquid I.V.) debajo de nuestro subtítulo se tolera: Gabriel pidió que no se crucen los *subtítulos* de los videos. Igual, si se puede elegir, mejor el subtítulo sobre una zona lisa.
- **Captions con mensajes sobre el cuerpo** ("skinny fat", "Goodbye Creatine Belly, Hello Sculpted Booty"): afuera aunque no se crucen. Meta no acepta anuncios que hagan sentir mal con el propio cuerpo.
- **Nada de fotos de antes y después de cuerpos** (bikini, bajar de peso): Meta no las acepta en anuncios y no transmiten confianza para una agencia.
- **El b-roll tiene que mostrar exactamente lo que dice**: confianza = comunidad, evento de marca, clientes reales, regalar producto; comprar = alguien comprando de verdad; margen = margen (no una sartén); nicho saturado = feria/góndola llena de marcas; plan de acción = su imagen "El plan de 6 meses" (`scratchpad/feedback/adjuntos_1210/57_plan_a/archivo`), legible.
- **En el gancho se lo tiene que ver a él** (59: nada de b-rolls antes del segundo 2).
- **La última palabra entera**: mirar la forma de onda del final de cada parte del crudo; si el archivo corta en medio de la palabra (61: "productos"), se completa la cola (`armar61.py`, SUF=_v05).
- **Links de Instagram**: Instagram está bloqueado en la sesión; no se baja por otro lado. Se pide el archivo y mientras va un reemplazo con su propio material (61: zoom a su reel de Celsius en la grilla del perfil).
- **"Ya lo tienes"**: si Gabriel dice eso de un reel suyo, es uno de los videos que ya le editamos (61: "el reel de Instagram toma alguna parte de este video" = el 47 de David Protein). Se busca la frase en los configs (`grep -ril "150 calor" */`) y se renderiza ese tramo **sin los subtítulos** del video viejo (config envoltorio con `SUBS = []` y DUR corto, `61/c47_sin_subs.py`), para que no se crucen con los nuevos. Si solo cambia una toma, se empalman sus cuadros sobre el render anterior en vez de renderizar todo: `python3 _kit/empalme.py <config> <mudo_in> <mudo_out> <id>[,<id>]` (tomas de b-roll None/DIV; reusa la pasada de caras guardada; después va el sonido sobre el mudo nuevo). Ojo: si alguien corre `--control` o un render entero con el config cambiado, la pasada de caras se rehace y puede mover subtítulos (57: "anuncio." quedó encima de nuestra X): mirar el tramo después.
- **TikTok también está bloqueado** en la sesión (403 del proxy). Si Gabriel pide algo "de TikTok" (61/59: "el de prueba social sácalo de TikTok de un evento fitness"), se le pide a Agus que lo baje del celular y lo deje en el Drive: uno distinto por anuncio, sin textos encima, vertical.
- **Lo que manda Gabriel va en el formato en que viene**: los videos de prueba social (pared de auditorías, 576x1024) no existen en 1080x1920; "dejalos en el formato en el que estén". No se espera una versión mejor.
- **Prueba social** (carpeta del Drive "B-roll prueba social auditorias", `10CMzMQAbfG5_43bXCOt3ozfKSv6Q8pZW`): un video por anuncio (57, 58, y uno para 59-60) a pantalla completa en "Después de auditar más de 120 marcas…", reemplazando lo que hubiera ahí.
- **Si falta material, avisarle a Agus con un mensaje listo para mandarle a Gabriel** (qué falta, para qué video y segundo, y qué va mientras tanto).

## Correcciones de Gabriel en la web sobre 62–68 (2026-12-15) · valen para todos

71 notas sobre la tanda 4 (el mismo día aprobó 57, 58, 59 y 60). Agus: "aplicalas tal cual él quiere". Lo que dejan:
- **Su silueta se mueve con cada idea nueva**: "recuerda que el objetivo es que mi silueta se vaya moviendo, a la esquina derecha, izquierda y centro, cuando estoy en el centro que sea por lo general cuando es una representación gráfica" · "Mi silueta va cambiando de posición a medida que vamos mencionando una idea nueva" · "la idea es irme moviendo por diferentes partes de la pantalla para que haya más dinamismo y no siempre me estén buscando abajo". `'CI'` / `'C'` / `'CD'` (mismo tamaño) por bloque de idea, no en cada corte; `'C'` con gráficos propios, `'CI'`/`'CD'` con video o foto, del lado que no tapa lo importante. Ningún video entero fijo en `'C'` (la tanda 4 lo hizo y lo corrigió en 62, 67 y 68). Si pide "un ladito de la pantalla abajo", `'PL'`/`'PR'`.
- **Pantalla dividida: combinación de los dos formatos**: "No quiero salir con el fondo borroso cada vez que salgo en el vídeo, quiero que también hayan partes en las que estoy pantalla completa verde y el fondo completo" · "una combinación de los dos formatos para darle dinamismo". Más o menos la mitad del tiempo `'DIV'`/`'ARR'` y la otra mitad el fondo a pantalla completa con él recortado abajo moviéndose (`'CI'`/`'C'`/`'CD'`, con `CABEZA` medida en el crudo). `'DIV'` queda para lo que tiene que verse entero (capturas, anuncios con texto).
- **Nada de gráficos de palabras**: "este tipo de gráficos no me gusta para nada en ninguna parte en ningún video, una animación no puede ser la misma palabra saliendo por toda la pantalla, tiene que ser algo visual, relevante a lo que venimos diciendo". Ni "jaja" por toda la pantalla (→ gente burlándose), ni "15X" (dice "15 veces"), ni un "0" solo (→ "0 % pureza" como resultado de un análisis), ni la frase del subtítulo escrita ("la decisión más controversial" → el análisis que les van a hacer).
- **Lo que dice el subtítulo no se repite en el visual**: "si sale en los subtítulos, en la representación tiene que salir otra cosa" (64: el 39 tres veces; el 140 % dos veces).
- **Sin textos "Fuente: …"** en pantalla ("abajo dice algo de fuente, eso quitémoslo").
- **Cuando pide una animación, es un objeto o una pantalla reconocible que se mueve**: la bandeja de DMs de Instagram con mensajes que llegan uno tras otro ("me interesa", "cuánto valen") y fotos de mujeres; 3 puertas que se cierran una tras otra con influencers adentro; un carnet negro "TOP SECRET"; una carta de invitación a "unirse al culto"; un anuncio de ellos que diga "somos los mejores" y parezca anuncio. Sin emojis ni cucharas.
- **La persona que se nombra se ve, siempre, y sin repetir**: "Cuando decimos a este hombre, tenemos que mostrar el hombre siempre" · "mostrar un video y una foto de él en cada uno de los momentos" · "estamos hablando de alguien en específico y hasta este punto no lo hemos mostrado". El video del fundador del inicio no vuelve más adelante (63, 65): otro distinto. Un ex deportista → video de cuando jugaba.
- **Representaciones literales con b-roll real**: buñuelos de verdad o gente comiéndolos (no "otra cosa partiéndose"); novenas vs posadas → pantalla partida con una imagen de cada una; dos países → sus banderas; "monto una secta" → entrar a un lugar oscuro y misterioso, gente con túnicas en un ritual de iniciación (sin revelar todavía el producto); "mezclando frascos" → polvos o yogur mezclándose; "probando un producto nuevo" → varias personas probándolo; "se mete debajo de la mesa" → alguien metiéndose debajo de la mesa; Strava → su logo o la app; "la gente abandona" → gente que abandona; vitaminas para niños → niños tomándolas, un niño que no quiere, un papá comprando al lado de sus hijos; Disney → video de Disney, las princesas, una foto de Moana (no letras ni stickers genéricos). Tres marcas sin revelar → 3 recuadros con un video de cada una, sin nombres.
- **B-roll de la marca cuando habla de la marca** ("tenemos que poner otro b-roll de la marca, no un b-roll cualquiera").
- **Los cortes con el ritmo de sus oraciones**: "debería ir justo después de la palabra vergüenza para que el cambio de imagen quede alineado con el ritmo de mis oraciones".
- **Tachar en vez de poner "nada"**: lo que no cumple se tacha, con efecto de sonido (`Fast Glitch 1`).
- **La última palabra entera** (62: "El video quedó cortado al final, no se escucha la palabra envío completa"): el crudo cortaba 50 ms después de la palabra y el fundido de 0,12 s se la comía. Ver "Final con la voz".
- **Su b-roll de la herramienta NXT** (ofertas por temporada, Rayos X): llega como adjunto de la nota (Drive, 576×1024, 3 s). Va a pantalla completa en el segundo que dice (agrandado con lanczos, estirado con `vel` si hace falta), él a un costado sin tapar la interfaz, y la foto del cierre sale del mismo b-roll ("cambiemos la foto para que esté alineada con el b-roll nuevo de la herramienta").
- **Niños**: cuando él los pide (66), van escenas de anuncios reales publicados.

## Historia con producto / sin producto (Agus, 2026-12-16) · vale para todos

"Cuando estamos hablando de la historia, que no se vea el producto; si la imagen sale cuando ya se habla de él como parte de la marca, que se vea el producto." Antes de la revelación: fotos recortadas, logo y nombre tapados. Desde la revelación: el producto real en pantalla, y vuelve en el tramo de los resultados (en el 69, el frasco real parado al lado de Gabriel mientras se lee el correo de ventas).
- Si de la persona que se nombra no aparece material, se le pide una foto a Agus **antes** de entregar.

## Escenas 3D propias + material real (tanda 69–71, 2026-12-29)

Agus: "seguir por esta línea, ir a fondo con lo que quiere él y cada vez mejor… que todo vaya con todo". Las guías 69, 70 y 71 piden lo mismo: **una imagen central que vuelve** (la carta "Perdón" / la pila de cajas "EL PEDIDO" / el cartel "It's not you, it's January"), **los primeros 15 s más trabajados que el resto**, **la marca escondida** hasta el segundo en que la nombra, y pruebas REALES (el cartel, la petición, los tuits, la nota, el correo).

**Qué va en 3D y qué no.** El 3D es para la imagen central, los pocos objetos literales que se mueven y para agrandar una foto real chica. Todo lo demás, video real. Nunca más de ~4 s seguidos de gráfico.
- **Foto real chica o borrosa → textura de un lugar real.** El cartel de 900 px pegado en un muro, un pasillo o una valla 3D del metro se ve enorme, nítido y en contexto (69: la portada, el pasillo entero lleno del mismo cartel en "llenó el metro de Londres", el metro de Nueva York).
- **Foto cortada**: se completa con los propios píxeles de la foto (`69/material/completar_cartel.py`: a la portada le faltaba media letra por renglón; se copiaron la A, la B y la R del mismo cartel). No se inventa contenido.
- **El objeto dice la palabra → el subtítulo la calla** (`~`): "Perdón" se lee en la carta, los mensajes se leen en las burbujas del chat.
- **Lo mismo con las cifras.** Agus pide el contador cuando hay plata y Gabriel no quiere el número dos veces: el gráfico muestra la cifra y el subtítulo calla esas palabras (`~ ~ ~`) y sigue con el resto. 70: "unos 60 millones de dólares" lo dice el contador; 71: "un 30 %" lo dicen las pilas de discos y "los 200 dólares o más" la etiqueta. Si la imagen NO lleva el número (el mapa que se llena de puntos), la cifra va en el subtítulo ("83 mil").
- **Un video que no llega hasta abajo no puede mostrar dónde termina**: lo que se completa con su propio borde se funde en ~120 px (70, el apretón de manos: se veía una línea horizontal justo encima de la cabeza de Gabriel).
- **Un mapa o un objeto suelto sobre blanco tiene que llenar el cuadro hasta su cabeza** (70: el mapa de Brasil de la primera prueba dejaba media pantalla en blanco; agrandado 1,3× con la punta sur a y ~1340). Lo mismo una foto clavada arriba con pared vacía abajo: se convierte en un lugar con cosas (70: un tablero de corcho donde la orden de compra se desenrolla y pasa el borde de abajo, con las fotos del local al lado; `tablero70.js`).
  - **Lo que cae o se pega sigue por debajo del subtítulo** (71): los titulares caen cuatro arriba y cuatro abajo, a los costados de Gabriel (`lluvia71.js`); los carteles iguales empapelan toda la pared (`carteles71.js`); la etiqueta del precio baja hasta y ~1080 (`precio71.js`) y el planificador del año hasta y ~1290, con los números apagados al 15 % en la franja del subtítulo (`anio71.js`).
  - **Una nota de prensa no termina en el subtítulo**: el párrafo siguiente sigue abajo en gris (~35 %), así se lee como una página de verdad y no como un recorte con medio cuadro en blanco (71, `sigue_nota.py`).
  - **Un clip de banco apaisado (16:9)** se amplía ×1,5–2,2 y se baja hasta que la imagen real llegue a y ≥ 1050; lo que falta se funde con su propio reflejo muy desenfocado (`caer()` en `kit/material/clips71/pre4.py`). Nunca una línea donde termina.
- **Pruebas de prensa o tuits**: recorte de papel roto pegado en la pared (`cita.js` captura la frase y tapa marca, nombre, usuario y foto), con el recuadro rojo medido en píxeles de la captura.
- **Producto real en 3D**: la foto oficial proyectada sobre su propio volumen de revolución (contorno medido), no un frasco inventado.
- **"Una sola persona" / "nadie"**: la multitud real se apaga y queda una persona encendida con el recuadro rojo.
- **El nombre de la marca lo dicen sus letras de verdad** (71): "Los gimnasios se llaman" y, en el lugar exacto de la palabra clave, el EQUINOX de la pared de uno de sus clubes. El subtítulo calla el nombre.
- **El texto de la portada es un objeto del lugar** (71): un cartel luminoso "1 DE ENERO" colgado de la viga del gimnasio, atado al movimiento de cámara. No es una caja encima.
- **Un celular de croma del banco lleva la página real**: se calza la captura en la pantalla y se rehace el borde de los dedos sin el derrame verde (`componer2()` en `pre4.py`). Con eso se ve a la persona entrar a la página, tocar el botón y encontrarse con el aviso.
- **Una frase larga en una captura**: la cámara entra a la línea que él dice y el resto se apaga (`Foco` en `gabriel71_v01.py`), en vez de un recuadro perdido entre renglones.
- La imagen central se ve distinta en cada vuelta (tachada → tachada otra vez → sin tachar): es la misma cosa, nunca la misma toma.

**Herramientas** (`kit/estudio3d/`, `kit/material/`):
- `cd kit/estudio3d && npm i` (three, gsap, fuentes) y poner las escenas en `escenas/`. Vista previa: `node r3d.js <escena> --op x --n 1 --prev 0,0.5,1 --ancho 400 --out hoja.jpg` (20–40 s). Final: `node r3d.js <escena> --op x --n 4 --out clip.mp4` (30 fps; 2–3 s por cuadro con la máquina cargada: en segundo plano). 1 unidad = 100 px en z = 0; `X(px)`, `Y(px)` pasan de píxeles a la escena. Las escenas del 69, 70 y 71 son las plantillas.
- `mixkit.py <hoja.jpg> tema…` y `bajar.py id…`: banco libre, **solo si la guía lo permite** ("Pexels u otro banco, que se vean reales"). La miniatura miente: mirar siempre cuadros con `hoja_banco.sh` / `hoja_banco16.sh` (trae la grilla para calcular `recorte`). Lo mejor: toma a contraluz o de espaldas, sin cara de publicidad ni texto propio.
- `prev_rapida.py config.py t1,t2,… hoja.jpg 4 400`: toma + Gabriel + subtítulo sin la pasada de caras (menos de 1 min; la pasada tarda ~7). Sirve para revisar TODAS las tomas antes del `--control`.
- `RV.CARA_MIN = 90` en el config: la gente chica del fondo (una multitud, un andén) no mueve los subtítulos. Una cara grande sí: se reencuadra con `recorte=(w, h, x, y)` hasta que la boca quede arriba de y 735.
- La pasada de caras se rehace si cambia el config o el motor: primero todos los cambios, después el control.
- **`recorte_fino.py` (revisar en cada crudo nuevo)**: los crudos ya vienen recortados por la app de Gabriel sobre un verde plano, y la app falla cuando mueve las manos: deja manchas verdes adentro de la mano y pegado al hombro lo que hay atrás (69: un almohadón a rayas en ~40 momentos). `python3 kit/material/restos_verde.py crudo.mp4 CABEZA CENTRO hoja.jpg` y `manos_verdes.py` (mismos argumentos) muestran los peores cuadros; si hay, en el config: `import recorte_fino; recorte_fino.activar(RV, CABEZA, CENTRO, tela=True)`. Solo con camiseta OSCURA (con la blanca del 71 le tiñe la tela).
- **`hombros.py` (siempre, en todos los videos)**: el crudo corta los hombros en línea recta y ese borde vertical se ve, sobre todo con la camiseta blanca o sobre un gráfico claro. En el config, después de CABEZA, CENTRO y de `recorte_fino`: `import hombros; hombros.activar(RV, CABEZA)`. El hombro cae redondo como un brazo, y si pasa una mano por ese costado la curva se abre para no cortarla. Probado en los crudos 70 y 71 enteros. No cambia encuadres (alcanza con `clave_ok.py`).
- **Pedazos de la silla o del fondo entre los dedos** (69 v02, 45,2–46,1 s): si la app dejó algo entre los dedos en un momento puntual, se reconocen esos cuadros del crudo por su firma y se vuelve transparente todo lo que no sea piel por encima de la línea del hombro (`_dedos` en `kit/ejemplos/gabriel69_v02.py`). Mirarlo sobre fondo blanco antes de renderizar.
- **Tarjeta con lugar propio**: la pasada de caras manda el subtítulo arriba si detecta una cara en la franja, y a veces arriba es peor (70, cierre: le pisaba la cara al hombre). `class Fija(dict)` en el config (ver `kit/ejemplos/gabriel70_v01.py`) deja esa tarjeta quieta en el lugar de siempre. Mirar siempre los cuadros de las tarjetas que `caras.log` marca "SIN LUGAR".
- `clave_ok.py config.py`: si el cambio no mueve tomas, encuadres ni subtítulos (color, recorte, textos de una nota), pasa la pasada de caras ya hecha a la clave nueva y se ahorran los ~7 min.
- El mejorador neuronal (`sr.py`) sirve para fotos sueltas; con la máquina cargada no termina un cuadro de video en 50 s → lanczos + enfoque suave.

## Material listo ANTES de los crudos (tanda 72–79, 2026-12-30)

Cuando hay guías escritas y los crudos todavía no llegaron, no se espera: se deja todo elegido para que cada video salga más rápido. Agus: "dale genial hacé eso / juntá lo mejor". Todo vive en `kit/material/banco/` (elegir y armar) y `kit/estudio3d/` (imágenes propias).

**Orden de trabajo**
1. Bajar las guías (una por video, `guias/NN_marca.txt`) y anotar primero los límites de cada marca: qué no se muestra, qué no se escribe, en qué toma aparece la marca, dónde va la imagen central.
2. `preparar_banco.sh` arma el índice del banco libre (46.000 videos, búsqueda en inglés). Un video por ayudante, con `ENCARGO.md` como encargo. Cada toma se busca, se mira cuadro por cuadro y se elige con `buscar.py` → `cuadros.py` → `vista.py` → `elegir.py`; lo que hay que dibujar se anota con `grafico.py`. Queda todo en `material.json` (clip, segundo exacto, encuadre, lugar de Gabriel, alternativa, nota).
3. Material de la marca y de prensa: solo de su web oficial y de notas que abren sin vueltas. Si un sitio rechaza, se anota y se sigue con un reemplazo real; la captura se le pide a Agus.
4. Imágenes propias: `3d.json` dice qué escena va en cada toma y `render3d.py` las deja renderizadas (`3d/<toma>_*.mp4`, con 0,6 s de cola y una tira de 5 cuadros). `hoja_3d.py NN` las junta para mirarlas. La cuarta marca de cada toma dice cuánto manda el 3D: 0 = solo alternativa del video real, 1 = manda, 2 = golpe 3D al principio y sigue el video, 3 = video y golpe 3D al final.
5. Control: `hoja_material.py NN` (todas las tomas como quedan en el reel), `adelanto.py NN` (el video entero MUDO, con la silueta de Gabriel y las frases: se ve el ritmo y saltan los clips cortos) `revisar_todo.py` (faltantes, clips cortos o blandos, repetidos entre TODOS los videos) y `parecidos.py` (la misma escena aunque esté recortada distinto, con otro número en el banco o en otro segundo). Ensayo general: `simular.py NN crudo_viejo.mp4 carpeta` inventa la transcripción con las frases de la guía y corre el armado completo sobre un crudo viejo; después `render_verde.py gabrielNN_prueba.py --control`. En esta tanda encontró dos fallas antes de tener los crudos (un hueco entre tomas y tiempos de prueba que los renders tomaban como reales). Lo que sale es solo una prueba: nunca se entrega.
6. Cuando llega el crudo: `transcribir.py`, y `armar_base.py NN crudo.mp4 pal.json gabrielNN_v01.py --guia NN.txt` escribe la primera versión: ubica cada toma en el segundo en que dice la frase aunque haya cambiado palabras, parte los subtítulos, pone los clips, los 3D y un borrador de sonidos, y avisa qué frases no dijo o dijo distinto. De ahí se afina a mano. `rearmar.py` vuelve a bajar los clips del banco desde la lista si el contenedor es nuevo.

**Lo que funcionó y queda como regla**
- **Pieza propia SOBRE video real** (`fondo.js` → `fondoVideo`): el objeto 3D (placa "Deudas: R$ 0", sello "Rechazado", calendario, contador, globo de mensaje, logo del medio, candado, almanaque) cae con sombra y golpe delante del video. Es más video que gráfico y se entiende sin sonido. Antes de ubicarlo, mirar dónde está la cara: nunca encima (se corre a un costado o arriba).
- **La imagen central, si se puede, es un objeto REAL**: la caja de seguridad con los rótulos PLAN A / PLAN B seguidos sobre el mueble, el celular real con "R$ 0,82" en pantalla. El 3D queda para lo que no se puede filmar.
- **Silueta = gente real a contraluz o de espaldas** antes que un dibujo. Un clip con cara se puede pasar a silueta bajando solo la luz; la cara no se retoca.
- **Personas NUNCA en 3D** (2026-12-30): los muñecos del estudio 3D se ven baratos al lado del video y se sacaron todos (BodyArmor 1, 12 y 13; Liquid Death 2, 8, 21 y 33). Si la guía pide siluetas que hacen algo juntas (cruzarse de brazos, darse vuelta, aplaudir), se arman con **actores de fondo verde del banco pasados a contraluz**: `material/banco/gente_real.py` (saca el verde, los oscurece, les pone borde de luz y humo; `cruzados` y `aplauden` son los dos ejemplos). Buscar en el banco `"green screen" AND (arms OR clapping OR waiting …)`. El 3D queda para objetos.
- **La misma gente antes y después**: mismas personas y mismo lugar, primero con luz fría y brazos cruzados, después la luz se prende dorada y aplauden. Cuenta el giro de la historia sin una palabra.
- **Nombre de marca que no se puede ver**: se tapa con una barra redondeada gris clara (`#D5D9DF`, como un texto que está cargando), nunca con una franja negra.
- **Que la misma persona vuelva** en el gancho y en el cierre arma una historia; que vuelva el mismo clip, no.
- **La alegría y la bronca en serio**: las malas caras del 74 son cinco personas distintas en cinco lugares. Se revisan cientos de clips; la primera que aparece casi siempre es la de catálogo.
- **Muchos clips del banco existen solo en 720p**: sirven a pantalla completa pero no se acercan más. Para una toma larga o de cerca, buscar primero 4K.
- Lo que un gráfico ya dice (cifra, palabra, frase) el subtítulo lo calla con `~`.

**De la lista al video terminado (72–75, 78 y 79 v01, 2026-12-30)** · orden que funcionó, de punta a punta en el día:
1. `transcribir.py` **de a un crudo por vez** (dos Whisper juntos se traban) → `arreglar_pal.py` (une cifras partidas, corrige nombres) → `armar_base.py` → tiempos reales a `tiempos.json` → `render3d.py NN --solo a,b` (los 3D se rehacen con la duración exacta de cada frase).
2. Config con la estructura de `gabriel/75/gabriel75_v01.py`; hojas con `hoja_todas.py` (todas las tomas en tres momentos) y `grande.py` (cuadros grandes); `ver_subs.py` lista cada tarjeta con su duración; `--control`; sonido; `entregar.sh`; `hoja_final.sh` y mirar un cuadro por segundo del mp4 final.
3. **El subtítulo no se mueve nunca** (`SUB_LUGARES = [None]`): si una cara queda debajo, se sube la imagen (`M('11', subir=125)`) o se recompone con `componer.py`. Después del control se lee `salida/caras.log` y se miran esos cuadros.
4. **Fondos de los 3D en tono medio, nunca casi blancos**: el subtítulo blanco se pierde. Lo mismo con capturas de papel blanco: van como recorte de prensa (`prensa`) sobre un video, no a pantalla llena.
5. **Un fondo de video nunca se estira**: se recorta para llenar 9:16 (`fondo.js` ya lo hace).
6. **La fecha o la fuente obligatoria de una cifra va DENTRO del cartel**, chica, arriba del número (`cifra` con `^enero_de_2021`), no suelta por la pantalla.
7. Primera tarjeta visible después de un tramo callado: no arranca en 0. Las tarjetas de menos de 0,7 s piden prestado hasta 0,3 s a la vecina; si no alcanza, se juntan o se le saca la palabra clave.
8. `cannot reshape array of size 0` = el clip no existe o es más corto que la toma: revisar que cada `elegido.archivo` esté en `clips/`.
9. El audio arranca con un fundido de 12 ms (el 73 tenía un pico en el primer milisegundo). Camiseta negra: `hombros.activar(RV, CABEZA, romo=64)`.
10. **Manos cortadas por el borde del crudo**: `manos.py crudo.mp4 CABEZA` lista cuándo entra una mano por el costado. Si es un gesto entero se deja; si queda un dedo suelto (79, comillas con los dedos sobre un fondo lleno de cosas) se cierra ese costado solo en ese tramo: `hombros.activar(RV, CABEZA, motas=9000, raw=RAW, sin_mano=[(60.55, 61.47, 'I')])`. `motas` además borra los pedacitos sueltos que deja la pantalla verde de la app: va siempre.
11. **Que se vea entero lo que cuenta la frase** antes que un primer plano: con `componer.py video desde cuadros salida.mp4 --alto H --y Y --cx X` entra más ancho del original y abajo se continúa solo el fondo (79: el perrito mimado y el perro enorme en el mismo cuadro; el deportista agotado con la cara arriba del subtítulo).
12. **Fondo quemado** (heladeras, vidrieras): el subtítulo blanco se pierde. Bajar solo las luces con `curves=all='0/0 0.35/0.24 0.7/0.46 1/0.68'` en el clip, nunca oscurecer a Gabriel.
13. **Dos palabras clave no entran en 1,5 s**: la segunda tarjeta va sin clave. `ver_subs.py` lo muestra antes del control (clave de menos de 0,8 s).
14. Si `desfase.py config.py pal.json` avisa una palabra, el guion y la transcripción se separan ahí (casi siempre una cifra: "4.100 millones de dólares" son cinco `~`).
15. En las hojas de cuadros salteados puede verse una cuña oscura en la mandíbula de Gabriel: es de la hoja, no del video. Se confirma en el mp4 final antes de tocar nada.
16. Un clip rehecho a otra resolución tiene que quedar con el mismo tamaño en `material.json` (`ancho`, `alto`): si el recorte es más grande que el archivo, da el mismo error del punto 8.

**Portadas de esta tanda** (el texto es un objeto del lugar, la persona siempre delante): "SABÍA MAL" en letras azules detrás de la cara de asco (74, `portada74.py`), "BUENA RACHA" escrito en la pantalla gigante del lugar mientras el hombre festeja (75, `pantalla75.py`), "NADIE LE CREE" detrás del hombre a contraluz del sol, con la máscara sacada de la luz del propio video (78, `portada78.py`).

**Objetos que cuentan sin palabras sueltas**: el cartel de la puerta que se da vuelta de CERRADO a ABIERTO (`mas75`), la claqueta con el nombre del cliente escrito a marcador (`mas78`; sirve para nombrar una marca sin usar su logo), la lata real a oscuras que se prende cuando la nombra (`lata24.py`), el contador que abraza en rojo solo la cifra ("1.500 de 150.000", `cifra` con el parámetro 14).

**Si el banco no tiene el lugar** (un sauna, una bodega vacía), se arma en 3D sin personas.

**3D más rápido**: `node r3d.js <escena> --op x,<segundos> --n 1 --m 1 --out clip.mp4`. Con `--m 1` los bordes salen suaves por hardware y se ve igual que `--n 4` en la mitad del tiempo; las partes rápidas se borronean solas (`rapido: [[0, .25]]`). Todas las escenas aceptan la duración como segundo dato, así la animación termina con la frase.

## Íconos 3D pegados al subtítulo (Agus, 2026-12-09)

"Los emojis que aplicaste están muy bien… que estén abajo del texto, la clave… en un costadito a la derecha, entre medio de priorizas y vender… en conjunto al texto, que no quede en el aire". Cada ícono 3D va pegado al bloque del subtítulo: a la derecha de la línea más ancha, a la altura del espacio entre la línea chica y la palabra clave verde, del tamaño de la clave. Si no entra a la derecha, a la izquierda. Nunca flotando en otro lugar de la pantalla. Lo hace `_kit/icono_sub.py` (usa la tarjeta de subtítulo que se ve en ese momento, ya acomodada por las caras; tamaño 0,9× la palabra clave; entra girando con la palabra verde y se va con el subtítulo).

## Video personal (orgánico, b-roll con voz en off): el 61 (2026-12-09)

Gabriel manda una guía propia por video personal (`00 - GUÍA DE EDICIÓN` en la carpeta, archivos numerados por toma) y la voz en off aparte (`VOZ EN OFF.MP4`). Lo que pide la guía manda sobre el estilo de siempre:
- Él a cámara solo al principio y al final (tomas "HABLADO", con su audio); el medio es voz en off sobre b-roll a pantalla completa, nunca él hablando (si el clip asignado lo muestra hablando, usar el tramo en que sonríe o calla).
- Imagen nueva cada 1,5 s como máximo: el segundo momento de una toma tiene que verse distinto (otro encuadre ~1,35× u otro instante), no el mismo plano cortado. Collages con composición nueva cada 2 s, fotos que entran de a una.
- ~~Corte seco; subtítulos de máximo 3 palabras~~ → **cambiado por Agus en la v04** (2026-12-09): "sale todo muy rápido. Las palabras en el medio, después abajo, después arriba, no queda bien. Hacelo tipo más film overlays… me refiero a las transiciones… mismo subtítulo… pero en las palabras claves esa como iluminación… este mismo color, pero que tenga ese brillo (como con Antonio y otros clientes)". En los videos personales:
  - **Subtítulos SIEMPRE en el mismo lugar** (abajo, `SUB.update(y_sola=1390, y_clave=1415)` y `SUB_LUGARES = [None]`): si una tarjeta toca una cara se reencuadra el b-roll, nunca se mueve el texto. La franja ocupada va de y 1257 a 1499 (con el margen, las caras tienen que terminar antes de 1227). Cómo se resolvió en el 61 (18 choques → 0):
    - Clips 4K de él (2160x3840): `recorte=(1800, 3200, 180, 640)` o `(1500, 2667, 330, 1173)` (zoom 1,2–1,45x con la ventana más abajo: la cara sube).
    - Collages: las fotos arriba (`ARRIBA_I/ARRIBA_D` ~y 400–470, la tercera al medio ~y 930), la franja de abajo queda sobre el fondo desenfocado.
    - Cuadrícula de 4 videos: celdas de 540x640 en y 0–1280 (cada video recortado desde su y0) y abajo fondo oscuro con los subtítulos.
    - Grabaciones de pantalla (perfil de IG): `encaje=(0.6, 90)`, la pantalla flotando sobre su versión desenfocada.
    - Un título grande que chocaba ("9 MARCAS" sobre los mentores) pasa a ser la clave del subtítulo (`'a ~ *9_marcas.'`).
    - Chequeo rápido sin la pasada completa: `python3 _kit/chequeo_caras.py <config> <t1,t2,...> <hoja.jpg>` (caras vs. subtítulos en esos instantes + hoja).
  - **Tarjetas normales de Gabriel** (línea blanca + clave al final, 4–6 palabras), mínimo 0,7 s y la clave 0,8 s.
  - **Brillo en las claves**: `SUB['brillo'] = 0.85` (resplandor del mismo VERDE en mezcla 'screen', la letra encima con el color exacto, late al entrar). También `detras(..., brillo=0.9)` y `texto_con_brillo()` para los textos grandes verdes. Con 1,2 la letra se ve borrosa en fondos claros.
  - **Film burns en cada cambio de sección** (14 en 75 s, `FILM`), con un whoosh suave en cada uno.
  - La tarjeta de seguir va arriba de los subtítulos (cy 1110), no abajo.
- Anuncios solo en partes de producto: sin precios, descuentos, "GLP-1" ni promesas de salud; los subtítulos o zócalos quemados de otros videos (Jaime, Hotmart) se desenfocan para que no choquen con los nuestros.
- Armado: `61/armar61.py` junta gancho + voz en off + cierre en un crudo sintético (negro + audio, cada parte a −16 LUFS) y el config usa GAB/GABZ para las tomas habladas y `None` para el b-roll. Ejemplo completo: `61/gabriel61_v04.py` (+ `sonido61_v02.py`).

## Estilo del 60 (referencia de Agus, 2026-12-09)

Mismo anuncio que 57–59 desde otro ángulo (Hook1 nuevo "Vender suplementos es de los negocios más rentables…", Video2–13 = archivos del 57; orden de la carpeta del 60: señal 1 ingresos y margen, señal 2 la más común, señal 3 la más engañosa).
- **Palabras grandes DETRÁS de Gabriel** (`_kit/detras.py`, recorte de persona con `_kit/modelos/selfie_segmenter.tflite`, Apache 2.0): "3 SEÑALES", "SEÑAL 1/2/3" como capítulos, "20 MINUTOS" en la oferta. En esas tomas el plano se abre para que la cabeza no tape las letras y los subtítulos bajan.
- **Gráficos 3D propios** sobre fondo noche: pilares que crecen y se hunden en rojo (margen), grilla de frascos donde se encienden las 10 marcas del mes, esfera que escanea el embudo (Anuncio → Página → Compra → Recompra).
- Tomas propias de Gabriel y anuncios que NO usan 57, 58 ni 59; marca desenfocada en las ofertas agresivas; film burns solo en los 4 cambios de sección; cierre `cta3d`.
- Sonidos: receta 3 con 20 eventos (ver Sonido).
- Para renderizar: `pip install mediapipe` y `apt-get install -y libegl1 libgles2` (el recorte de persona).

## Estilo del 59 v03 (referencia de Agus: anuncio de Felipe Vergara, 2026-12-09)

"Para el 59 quiere esta onda pero con nuestros subtítulos y el mismo dinamismo". La referencia: cabeza parlante como base; íconos/logos 3D que aparecen y flotan delante de él cuando los nombra; grabaciones de pantalla que se desplazan (paneles, páginas, artículos) a pantalla completa; una tarjeta de gráfico "tech" con una palabra grande (hexágono brillante); b-roll de manos con el celular para "comunidad"; cortes cada ~1,5–2,5 s; llamado con una mano/cursor animado que toca. En Gabriel: `GABZ` de base, íconos 3D propios (sin logos ajenos inventados), capturas reales desplazándose, nuestros subtítulos y `cta3d`.

## Variantes del mismo anuncio: que NO se vean repetidas (Agus, 2026-12-09, sobre el 59)

"El hook está atrasado y quiero que sea más variado que los otros, siento que quedan repetitivos". En cada variante (57, 58, 59…):
- **Ningún clip ni gráfico de las variantes anteriores**: antes de armar, listar lo usado en los configs anteriores y elegir otros anuncios/personas; gráficos rediseñados (otra composición y colores), film burns distintos.
- **El gancho en sincronía**: cortar audio y video con el mismo tiempo exacto, ajustar los inicios de palabra con la energía del audio (whisper puede correrse) y cortar apenas ANTES de la palabra; que hable desde el primer cuadro.
- **Gancho limpio**: nada de textos quemados del anuncio peleando con los subtítulos.

## Estilo del 58 (segunda referencia de Agus, 2026-12-09)

Gabriel: "impactos así seguidos, pero sin pantalla dividida, más impactos visuales y b-rolls, los subtítulos como venimos haciendo, ese dinamismo". Solo dos vistas: Gabriel a pantalla completa con golpes de zoom (`GABZ`) y b-roll a pantalla completa, más una "tarjeta" para marcas y productos (el b-roll dentro de una tarjeta redondeada sobre una copia desenfocada y oscura del mismo clip, con el logo arriba). Ráfagas de 3–5 cortes de 0,4–0,7 s en las enumeraciones; algo nuevo cada ≤ 1,5 s. Nada de `DIV` ni `BUR`. Llamado con botón y cursor que lo toca (`tarjeta_agenda` si es "agenda").
- El 58 es una variante del 57: Hook1 y Video2 son nuevos y Video3–13 son los mismos archivos que el 57 (otro gancho, mismo cuerpo). Se avisa a Agus cuando una carpeta repite tomas de otra.

## Pantalla dividida (crudos SIN pantalla verde: 55 y 56)

Gabriel, 2026-11-29: "55 y 56 son pantalla dividida". Esos crudos no tienen verde: Gabriel está en su cuarto con la tele detrás. En `sh['gab']`: `'DIV'` = una mitad con el video de la marca y la otra con Gabriel tal cual (línea blanca fina en y 960, subtítulos sobre la línea con `SUB.update(...)`); `'GAB'` = Gabriel a pantalla completa; `None` = el video a pantalla completa (revelación, momentos fuertes). `DIV_CRUDO_Y` elige qué filas del crudo se ven abajo (55: el valor por defecto; 56: 430). Se turnan video arriba / Gabriel arriba / pantalla completa. No se usa la rotación CI/CD/C. Plantillas: `55/gabriel55_v01.py`, `56/gabriel56_v01.py`.

## Pantalla dividida con el crudo de pantalla verde (tanda 62–68, 2026-12-14)

Cuando la guía marca la vista de cada toma (YO ABAJO / YO ARRIBA / COMPLETA, o AB / AR / C), el crudo verde va en su mitad: `CRUDO_VERDE = True` en el config y, por toma, `'DIV'` (video arriba, Gabriel abajo), `'ARR'` (Gabriel arriba, video abajo) o `None` (video a pantalla completa, solo su voz). En su mitad Gabriel va recortado sobre la imagen de la otra mitad, desenfocada y oscura. Si la guía de un video no marca vistas, pantalla verde con Gabriel moviéndose `'CI'`/`'C'`/`'CD'` (62, 67 y 68). Aunque la guía marque las vistas, más o menos la mitad del tiempo en que se lo ve va en pantalla verde completa (Gabriel, 2026-12-15: "una combinación de los dos formatos"). Plantilla: `kit/ejemplos/gabriel66_v01.py` (+ `graficos66.py`, `sonido66_v01.py`, `entregar66.sh`).
- Nunca de `'DIV'` a `'ARR'` (ni al revés) sin una toma `None` en el medio: Gabriel saltando de una mitad a la otra parece un error.
- Subtítulos centrados sobre la línea que divide: `SUB.update(y_sola=960, y_clave=975)`. La clave cae sobre el borde de arriba de la mitad de abajo, así que en las tomas `'ARR'` lo que el anuncio tenga en sus primeras ~150 px (títulos, logos, etiquetas) queda pegado a la clave (66: "Supplement Facts" detrás de "azúcar" → esa toma pasó a pantalla completa). Mirar en la hoja cada clave que cae en una toma `'ARR'`.
- Lo demás no cambia: nada repetido, la marca recién en la revelación, caras de chicos nunca de frente, termina con su voz.

## Base para los próximos videos (Agus, 2026-11-23: "top, seguir así, el cliente va a renovar 30 videos más… quiero que sea una base")

El enfoque del 38, 39 y 40 es la base: todo lo de esta skill se aplica igual en cada video nuevo, y se va mejorando de a poco.

**Contador de dinero cuando dice una cifra de plata** ("cuando diga millones haya animaciones de contador de dinero"): cada vez que Gabriel dice millones, miles de dólares, ventas, facturación o una valuación, la cifra aparece como contador que sube de 0 al número y frena al llegar (con un rebote chico), sincronizado: arranca cuando empieza a decir la cifra y llega al número cuando termina de decirla.
- Dentro de un gráfico propio: `c = contador(400, t0, dur=0.9, sufijo=' M')` y en el gráfico `c(im, tl, 540, 430)`.
- Encima de una captura o un anuncio: `toma(..., texto=contador_toma(990, t0, cy=420, sufijo=' millones'))` (caja oscura detrás, número en verde).
- Formato latino (1.000.000; decimales con coma, `dec=1`). Prefijo `US$` por defecto; para pesos u otra moneda, `prefijo='$'` o `'€'`.
- Sonido: `bop(t0, CUENTA, ...)` al arrancar y `bop(t_fin, MONEDA, ...)` al llegar (del paquete de Naza).
- La cifra es la que dice Gabriel; si la fuente dice otra (estimado, "casi"), va en un texto chico debajo ("estimado"). Sin "Fuente: …" (Gabriel, 2026-12-15: "abajo dice algo de fuente, eso quitémoslo"). Y si la cifra ya está en el subtítulo, el visual muestra otra cosa (ver correcciones del 2026-12-15).

## Antes de mandarle CUALQUIER video a Gabriel: lo que él siempre corrige

Agus (2026-11-21): "el cliente suele pedir muchos detalles, así que cada vez que mandamos un video acordate que va a mandar una corrección". Cada entrega vuelve con algo. Antes de enviar, mirar el video como lo mira él y pasar esta lista (sale de sus correcciones reales); lo que no cumpla se arregla antes, no después:

0. **Lo que corrigió en los seis de la última tanda**: cortes de más de 1,5 s, poca marca, metáforas, «este señor» sin la persona real, y textos nuestros en la zona de Instagram. Si aparece uno solo de esos, no se manda.
1. **Primer cuadro / portada**: grande y llamativa. La imagen principal llena desde el título hasta la cabeza de Gabriel; nada chico "apretado arriba" con un hueco desenfocado debajo ("queda un espacio gigante aquí… se está perdiendo lo llamativo de la primera imagen"). Se ve la cara de la persona; el título no la tapa. En un VS con fundadores conocidos, van ellos (con el logo de su marca), no los productos.
2. **Ningún hueco grande** en ninguna toma: si entre el subtítulo y Gabriel queda una franja vacía o desenfocada de más de ~250 px, agrandar o bajar el visual.
3. **Nada repetido**: ninguna imagen dos veces, y la del inicio no vuelve ni a mitad ni al final.
4. **Video antes que imagen fija**: dos capturas seguidas no; grilla de la Biblioteca como fondo no, si existe el video. En los momentos fuertes y en el cierre, video.
5. **Cierre**: personas usando o tomando el producto, no el producto solo ni la portada. **Termina cuando termina su voz** (Gabriel, 2026-11-23: "está más largo el video que mi voz, porque se sigue moviendo cuando yo dejé de hablar"): sin cola, `DUR` = duración del crudo.
6. **Cada recuadro, flecha o subrayado** está sobre las palabras exactas que prueban la frase que suena (Agus, 2026-11-23: "cuando marcas algo en rojo, que sea lo que dice… hay veces que marcas las cosas erróneas… que no vuelva a pasar"). Reglas fijas:
   - **Nunca ubicar una marca a ojo.** Cada rectángulo sale medido del texto en la página: `frase.js` (notas), `pagina_entera.js` con `FRASES='[...]'` (páginas), `biblioteca_capturas*.js` con `{"id": ["frase 1", "frase 2"]}` (tarjetas de la Biblioteca → `cards[id].frases[frase]`). En el config se usan esos rectángulos directo, sin sumar ni estimar.
   - Para el nombre de un producto o un precio: recuadro, no subrayado (el subrayado cae sobre la línea de abajo).
   - **El rectángulo medido puede no coincidir con la captura** (39: en bio.me la página cambió de letra después de medir y el recuadro de "fiber supplements" cayó sobre "wellness"). Por eso la hoja de `revisar_marcas.py` se mira siempre. Si no coincide, se vuelve a capturar o se mide sobre la misma imagen por píxeles (columnas y filas de texto oscuro en la banda de la frase) y se anota en el config cómo se midió.
   - Imágenes sin texto medible por la página (fichas de producto en .webp, tablas en una foto): medir por píxeles la columna o la fila que se marca. Si la marca baja hasta la franja de subtítulos (y 735–1060), marcar solo la parte que entra (39: las 6 primeras dosis de la ficha de Blueprint), no achicar todo hasta que no se lea.
   - En videos de anuncios no va marca: el texto del video no se puede medir.
   - **Antes de renderizar: `python3 kit/revisar_marcas.py config.py hoja.jpg`.** Recorta cada marca en su segundo, con lo que dice el subtitulo debajo, y avisa si queda fuera de pantalla, bajo el título, en la franja de subtítulos o detrás de Gabriel. Mirar la hoja entera y leer cada recorte: tiene que decir lo mismo que el subtítulo. Cero avisos antes de renderizar.
7. **Cada visual** muestra lo que se está diciendo en ese segundo (si habla de podcasts, de lives, de TikTok: eso mismo, o lo más cercano que exista y avisar).
8. **Texto propio de los anuncios** fuera de la franja de subtítulos y no detrás de la cabeza de Gabriel.
9. **Logos**: uno solo por cuadro.
10. **Sonido**: sin el "angelical" (Botanical / Deep), efectos bajos que acompañan.

Y al entregar: decir en dos líneas qué se hizo con cada cosa que pidió, y avisar lo que no se pudo conseguir. Gabriel numera los videos distinto que las carpetas: identificar el video por lo que se ve en su captura.

## Web de revisión (estado al 2026-12-30)

Gabriel ve sus videos y deja el feedback por segundo en su propio link de NXT: **https://nxt-revision.pages.dev/gabriel**

### Qué va a dónde (Agus, 2026-12-30)

- **Video nuevo → la web de Gabriel.** Cuando está publicado se le avisa a Agus con el link: él le escribe a Gabriel. No va al Drive hasta que Gabriel lo apruebe.
- **Corregido → donde diga Agus.** El 31/12 pidió los v02 «directo al drive», sin volver a la web: se hizo el chequeo completo antes, porque ya no lo mira nadie más.
- **Aprobado por Gabriel → su carpeta de Drive** "tanda 3 (41 en adelante)" (id `1jVPWyH5btcyEL-wdSOQWjR8lLhrB8YdN`), el COMPLETO ("no me sirve la versión liviana"), con el nombre `GABRIEL_NN_vNN.mp4`.
- **A Agus por el chat**: los completos (`SendUserFile`), todos juntos cuando están todos ("cuando termines todos pásame todos juntos").

### Cómo funciona

- Es **Cloudflare Pages** (proyecto `nxt-revision`) y se publica **desde la Mac de Agus** con `publicar.py`, que además genera la portada, la tira y la miniatura. Netlify (`nxt-revision.netlify.app`) quedó vieja y bloqueada: no usarla. No hay token en la nube y no se le pide a Agus ("no quiero que me des claves ni eso").
- **Regla de oro**: la página nunca queda vacía ni pierde videos. El nuevo se SUMA al final; una corrección reemplaza solo ese video y conserva su lugar. El campo `n` NO se renumera nunca: los comentarios quedan atados a ese número.
- **La lista en vivo se lee desde la nube**: `curl -s "https://nxt-revision.pages.dev/entregas/gabriel.json"`. De ahí sale el `n` de cada video; no calcularlo (no siempre es número − 30). Al 2026-12-30: 43→13, 44→14, 45→15, 46→16, 50→17, 48→18, 49→19, 47→20, 51→21, 52→22, 54→23, 53→24, 55→25, 56→26, 57→27 … 61→31, 62→32, 63→33, 64→34, 65→35, 67→36, 68→37, 66→38, 69→39, 70→40, 71→41, 72→42, 73→43, 74→44, 75→45, 78→46, 79→47 (35 videos; el 76 y el 77, cuando estén los crudos, siguen en 48 y 49).

### Cómo se entrega desde la nube (el camino que funciona, tandas 62–79)

1. **Copia web**: `entregar.sh NN vNN DUR` la deja lista (`video-NN-vNN.mp4`: H.264 1080×1920, ~1,15 Mbps, AAC 128k, faststart; 8–14 MB).
2. **Repo privado `agusvazquezcm22-cloud/nxt-entregas`** (rama `main`), carpeta `gabriel_<tanda>/`: la copia web, y en `completos/` el entregado (50–95 MB, un commit por archivo).
   - GitHub no acepta archivos de más de 100 MB: el 79 pesaba 106 y se rehízo en dos pasadas a 9.600k con el mismo audio (SSIM 0,997). Mirar el peso ANTES de entregarlo, así es un solo archivo en todos lados.
   - Clonar con `git clone --depth 1`. Si el push da HTTP 413: `git fetch --unshallow origin main` y de nuevo. Si lo rechaza porque otra sesión subió algo (pasa con Amy): `git fetch origin main && git merge --no-edit FETCH_HEAD` y push. Nunca forzar.
3. **Publicar: se le abre un chat a Agus y él solo toca Permitir.** Es la skill `nxt-publicar-web` (sirve para todos los clientes; copia en `nxt-entregas/_skill/nxt-publicar-web/`). Agus, 30/12: «nada de abrir la app quiero que lo haga spor aca» y «busco eso con todos los demas clientes que vayas abriendo en su chat».
   - `pedido.py --cliente gabriel …` lee la lista en vivo, controla los archivos y arma `PUBLICAR.md`, `publicar.json` y el texto del chat. Un video nuevo va al final; una corrección conserva su `n`.
   - `create_session` con ese texto («Publicar Gabriel … en su web») y avisarle a Agus, de entrada, todo lo que va a tocar: Permitir en los 2 o 3 carteles del chat (el último dice «Send message») y después **sí** a la pregunta que le hace la Mac en «Videos de Gabriel en revisión web». Ese sí lo tiene que escribir él; desde la nube no se puede dar.
   - No se le pide que abra la sesión de la Mac ni que pegue textos. Desde una conversación larga el permiso no se registra: por eso el chat es siempre nuevo.
   - Lo que va al Drive (si Agus lo pide) se pasa en el mismo pedido con `--drive`: son los de `completos/`. **Si va SOLO al Drive**: copiar `gabriel_72-79/subir_al_drive.sh` + `.txt` + `SUBIR_AL_DRIVE.md` del repo de entregas (baja, controla la suma y copia a la carpeta sincronizada sin pisar nada; probado) y abrir el chat «Subir Gabriel … a su Drive». Si la sesión de la Mac figura archivada, el chat la desarchiva después del Permitir.
4. **Verificar en vivo** con `verificar.py …/publicar.json` (están todos, cargan y pesan lo mismo que los entregados), y recién ahí decirle a Agus que ya puede avisarle a Gabriel.

**Drive desde la nube**: `create_file` acepta hasta ~7 MB por archivo (`base64Content: "sha256:<hash>:<ruta>"`, `disableConversionToGoogleType: true`). Un completo no entra: `liviano.sh` hace una copia de menos de 7 MB para que haya algo en la carpeta el mismo día, y la Mac la reemplaza por el completo. La carpeta "Editados del 31 en adelante tanda 2" (id `1toMHRLqVumD2bVAaA_KiHuoto_8ojjfw`) es la del Drive de Agus.

### Feedback del cliente

Leerlo directo del Apps Script (JSON con video, segundo, versión, nombre, texto y tipo "nota" o "aprobado"; clave `comentarios`):
`curl -sL "https://script.google.com/macros/s/AKfycbxy3y2s_HGwFCr2RdDcZnq3SPUQ2V1h5dhdoRyP3d3L686rPyvlN0GGX-1nIecDlDftEg/exec?entrega=gabriel"`
"video" es el `n` de la lista en vivo. También queda en la planilla "Feedback NXT" (hoja "Feedback"). Cuando Agus pregunte "¿qué dijo Gabriel?", leerlo y corregir con el segundo exacto.

## Correcciones de Gabriel del 2026-11-21 (AG1 y Lemme vs IM8) · valen para todos

Dijo "de resto está brutal". Lo que pidió, textual, y la regla que deja:

- "En vez de poner dos seguidas del administrador, pondría la anterior que es un pantallazo de administrador y **el video de esa creadora, como tal el anuncio y no el pantallazo**, para que el corte sea más dopamínico." → nunca dos capturas de la Biblioteca seguidas: después de una captura va el anuncio real en video.
- "Aquí en vez de eso, pondría **contenido en video** que tienen en TikTok de fondo." / "Aquí se repite la imagen del comienzo, usaría mejor **videos de las dos marcas**." / "Y aquí al final nuevamente la misma imagen. También cambiarlo por algo de video." → **la portada no se repite** ni a mitad ni en el cierre (reemplaza la regla 10 de su guía): ahí van videos de la marca (en un VS, `Mitades` con un video de cada una). Siempre que haya video real, va video antes que grilla o captura.
- "En la foto de la comparación me gustaría que se vieran **los fundadores**." → en un VS de marcas con cara conocida, la portada son las dos personas (con el logo de su marca), no los productos.
- "Creo que no está alineado con lo que se viene hablando o se puso el cuadrado en un punto que no es." → el recuadro va exactamente sobre las palabras que prueban la frase (se dijo "ya no es de un mes, sino de 3" → recuadro en "Quarterly subscription"); ampliar y leer cada recuadro antes de renderizar.
- "Cuando hablamos de los podcast si podemos mostrar un cortico de algún podcast estaría top, solo si lo encuentran." → opcional; no se baja de YouTube.
- Sobre el 35 (Liquid I.V. vs Electrolit): "solo la última toma no me gusta porque es la misma del inicio, pondría algo más visual y **no solo el producto, alguien tomándolos**". → en el cierre van personas usando o tomando el producto. En `Mitades`, los clips se recortan en cuadrado sin su texto propio (`clip(id, ss, recorte=(720, 720, 0, y), entero=150)`) para que las dos mitades queden parejas y nada pise el subtítulo. Ejemplo: `kit/ejemplos/gabriel35_v02.py`.
- Dónde hay video de una marca además de la Biblioteca: su propio sitio. `node kit/web/imagenes_y_videos.js <url>` lista las imágenes grandes y los videos que carga cada página (en lemmelive.com: la portada y /pages/ambassador).
- Ojo con los números: Gabriel llamó "35" al de AG1 (el 33) y "38" al de Lemme vs IM8 (el 37). Identificar el video por lo que se ve en su captura, no por el número.

## Dónde está todo

- **Guía de edición de Gabriel** (Drive, Google Doc "Copy of Guia edición ", id `1Z2lnrdt8l47JapJRDTL_IfXKpdcrakfHOdmBtGiphEs`): una sección por video ("VIDEO 32", "VIDEO 33"…) con cómo quiere la edición, reglas, lista de tomas con tiempos y links. Es larga: leerla por sección.
- **Crudos**: carpeta de Drive con subcarpetas "32.", "33."… (id `1nqxxjwGmT2lTle6kBlNHOsp_jxVRtt22`), un mp4 por carpeta, compartidos por link. El conector de Drive no baja más de 10 MB: `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
- **Estilo completo e historial de decisiones**: `referencias/gabriel.md` (copia en Drive junto a `gabriel_correcciones_IM8_2026-11-20.md`, carpeta `1Rsl2h2WprK5h64FkiY1nY-EHcqsYbE9D`; la versión anterior queda al lado como `gabriel_anterior_<fecha>.md`). El conector de Drive no edita el contenido de un archivo existente: se sube la versión nueva y se renombra la anterior.
- **Videos de podcasts u otro material de YouTube**: no se bajan. Se resuelve con la nota que da la cifra o con un gráfico, y se avisa.
- **Motor del formato mini charla (video 31)**: `render_gabriel.py` y `nxt_sonido.py` en Drive, carpeta `_kit` (id `1zEpDIFxFavnFl1AGCkzOQQ_pT-FTkl1O`).
- **Repo**: `agusvazquezcm22-cloud/-`, carpeta `gabriel/` (`_kit/`, `32/`, `_skill/`).
- **Entorno en la nube "gabriel-edicion"**: ya permite Drive, im8health.com, StockTitan, Meta (Biblioteca de Anuncios y sus servidores de imágenes) y el modelo de transcripción. Para otra marca hay que pedir sus hosts con `update_environment` cuando el proxy los rechace.

## Qué formato toca

- **Pantalla verde** (crudo con fondo verde; la guía dice que copia a Chase Chappell): todo lo de abajo. Es el formato de los videos 32 en adelante.
- **Mini charla con tele** (video 31): reglas en `referencias/gabriel.md`, secciones 0.a a 0.i. Comparte el juego de subtítulos.
- **Recorrido de un test** (video 36, Aluné): las pantallas del test se capturan una por una con `kit/web/test_por_pasos.js` (viewport 430×764, que ya es 9:16; guarda la captura y el rectángulo de cada texto). En el config, `pant(prefijo, n, marcas, foco='texto')` muestra la pantalla a todo el ancho y corre la vista para que el dato quede arriba de los subtítulos; `r_(prefijo, n, 'texto')` da el rectángulo para el recuadro. Plantilla: `kit/ejemplos/gabriel36_v02.py`.
- **VS** (video 35, "Liquid I.V. vs Electrolit"): es el formato pantalla verde con dos marcas frente a frente. La primera marca del título va SIEMPRE a la izquierda y la otra a la derecha. Pantalla dividida solo para comparar las dos a la vez (portada, un momento a mitad y el cierre): `Mitades(fuente_izq, fuente_der)` para dos clips, o una imagen armada para la portada (los dos productos y un "VS"). El resto, una imagen a la vez, con la misma prueba para las dos (la misma vista de la Biblioteca). En los gráficos propios va arriba el logo de la marca de la que se habla (`G2(fn, CHIP_x)`), recortado de un anuncio suyo. Plantilla: `kit/ejemplos/gabriel35_v02.py` (y `gabriel37_v05.py`, hecho sin guía).

## Pantalla verde: cómo es

- **Gabriel** recortado del verde, pegado al borde de abajo, siempre sobre imagen, video o gráfico a pantalla completa. Nunca sobre fondo vacío. Lugar: `CI`, `C` o `CD` según la idea (regla siguiente y correcciones del 2026-12-15). `PL`/`PR` (chico en una esquina) solo si él lo pide ("yo puedo aparecer en un ladito de la pantalla abajo"). `R`, `G` y `ML`/`MR` quedan en el motor por los videos viejos y no se usan.
- **Gabriel cambia de lugar a lo largo del video** (Gabriel, feedback del 38, 39 y 40, 2026-11-23: "me quedo solo en el medio, recuerda que tengo que ir moviéndome por la pantalla, en algunas tomas a la derecha, en otras a la izquierda, en otras en el medio"; "cambiar la ubicación de mi silueta a lo largo del vídeo para darle más dinamismo"). Mismo tamaño y altura de siempre (escala 0,74, tope de la cabeza en y 1300), pero el lugar cambia con cada idea nueva (Gabriel, 2026-12-15: "a medida que vamos mencionando una idea nueva"), no en cada corte: `CI` (cabeza en x 290), `CD` (x 790) y `C` (centro, x 540, sobre todo con gráficos propios). En el config se elige a mano por bloque de idea, del lado que no tapa lo importante del fondo; los tres se ven a lo largo del video y ninguno más de 2 ideas seguidas. Esto reemplaza la regla anterior de "fijo al centro" (Agus, 2026-11-20). `revisar_marcas.py` ya mira dónde está Gabriel en cada toma. En cada crudo medir `CABEZA` (fila del tope de su cabeza) y ponerla en el config.
- **Lo que se señala va arriba de la franja de subtítulos**: los subtítulos ocupan y 735–1060 (la línea blanca sube a 735 cuando hay palabra clave) y Gabriel ocupa abajo al centro (cabeza x 390–690 desde y 1300, hombros de lado a lado desde y 1600). El precio, la frase o el recuadro que se está nombrando tiene que quedar entre y 276 y 720 (zona segura); o algo chico entre y 1080 y 1280 o a los costados de su cabeza; si cae en la franja, se reencuadra la captura (en el 34 los subtítulos tapaban los precios de los paquetes).
- **Texto propio de los anuncios**: casi todos traen subtítulos quemados a media altura. Elegir el tramo del anuncio donde su texto no cae en la franja 800–1060 (o es una sola palabra chica), y nunca dejar un titular del anuncio justo detrás de nuestra línea. Si el anuncio es una imagen con mucho texto, va entera y más chica arriba: `anuncio(id, encaje=(0.62, 40))`.
- **Ritmo**: corte seco siempre, sin transiciones ni efectos. Imagen nueva cada segundo y medio como máximo (2 s es el tope absoluto); ráfagas de 0,5–1 s al enumerar. Lo que Gabriel nombra se ve en ese mismo segundo. El crudo ya viene sin pausas.
- **Material**: real de la marca y en la mejor calidad. Anuncios de la Biblioteca de Anuncios de Meta con su texto original; capturas de su página; la fuente de cada cifra (comunicado, nota) con el dato marcado. Banco libre solo para lo que la marca no tiene, y siempre del mundo de la salud.
- **Marcas rojas**: flecha + recuadro sobre la cifra o frase; subrayado en frases cortas; zoom leve hacia el dato. Sobre fondo rojo el recuadro va blanco (`caja_b`). Nunca círculos, resaltador amarillo, stickers ni emojis animados.
- **Gráficos propios**: fondo claro punteado, logo de la marca arriba una sola vez, elementos simples que entran por partes, en la mitad de arriba (abajo está Gabriel y en el medio el subtítulo). Con Gabriel en `C` van más grandes que antes (`G(fn, k=0.76…0.92)`): el `k` más alto con el que el dibujo termina arriba de y 720.
- **Subtítulos** (juego aprobado): línea blanca Inter Display SemiBold 86 px; palabra clave Inter Display ExtraBold 180 px en verde menta `#4DCB84`, debajo de la blanca y tocándola, siempre dibujada encima. La clave entra cuando se dice (fundido 0,07 s, escala 88 → 100 % en 0,11 s); las blancas por corte seco. Lugar fijo en todo el video: línea sola en y 850, clave en y 880. Una clave por frase como máximo; no terminar una tarjeta en conector ni cruzar una coma. Todo lo dicho aparece.
- **Portada**: foto oficial de la persona o marca, entera, con la cara entre el título y la franja de subtítulos. Título en caja oscura, Inter Display ExtraBold, con la cifra en verde. Si la portada es un anuncio con su propio titular arriba, va entero y más chico sobre su versión desenfocada (`clip(..., encaje=(0.68, 330))`) para que el título no lo pise.
- **Qué no se muestra**: cada guía trae su lista (en IM8: anuncios de peso o GLP-1, porcentajes de resultados del estudio clínico, antes y después, testimonios con nombre, avisos de Black Friday, precios resaltados). Se tapa en la captura (ocultar el elemento antes de capturar) o se elige otro material.
- **Final con la voz** (reemplaza el "cierre con cola" del 36): Gabriel pidió que el video no siga cuando él dejó de hablar. `DUR` = duración del crudo (el crudo ya termina con la última palabra), sin sonido de cierre después de la voz y con un fundido corto del audio (`montar(..., fundido=0.12)`). El último subtítulo queda hasta el final (`armar_tarjetas(..., dur=DUR)`). **El fundido nunca cae sobre la última palabra** (62 v02: "envío" terminaba 50 ms antes del final del crudo y el fundido de 0,12 s se la comió; Gabriel: "no se escucha la palabra envío completa"): medir la forma de onda del final; si la palabra termina a menos de 0,15 s del final, fundido de 0,03 s, y si el crudo la corta, `DUR` hasta +0,25 s con el último cuadro quieto.
- **Audio**: voz a −14 LUFS, pico −1,5 dBFS.

## Sonido

Agus: "los sonidos, clave". Van siempre, con el estilo del video 31.

- **De dónde salen**: carpeta de Drive "sonidos" de Naza (id `1J3lIkZN-0oNCYm2UVprYrfAQUsbiLDVS`, dentro de "recursos"), 33 archivos (20 bajados al principio + `Granular Combo (10)` y `(13)`, `approach_2`, `Fast B.Music Transition (1)` y `Enter & Back`, bajados el 2026-11-21). Es el mismo paquete del 31. Se bajan con `download_file_content` del conector de Drive, que deja el archivo en disco (hasta 10 MB cada uno). La carpeta es privada: no sirve `curl`.
- **Motor**: `kit/nxt_sonido.py`, el mismo del 31, sin cambios. Ejemplo completo: `kit/ejemplos/sonido32_v04.py` y su informe `GABRIEL_32_v04_sonidos.txt`. La pista de efectos se mezcla con la voz y se monta sobre el video ya renderizado sin volver a renderizar la imagen.
- **Receta 2** (pedido de Agus sobre el 37, 2026-11-21: "el sonido que se escucha como angelical, de fondo, sacalo, reemplazalo por otro mejor, y que los sonidos se escuchen un poco más bajitos, que acompañen"):
  - **No se usan más `Botanical Whoosh (1)` ni `Deep, Mini, Whoosh (11)`**: los dos tienen un tono sostenido de 624 Hz (el "angelical") y sonaban en cada transición y en cada entrada. Tampoco `approach_2` (tono de 1 kHz).
  - La capa de aire de las transiciones y las entradas es un tramo corto (0,35–0,55 s) de `Granular Combo (13)` con pasa-bajos: textura sin tono. Los graves (`Momo WOOSH 3`, `slow woosh`, `Hit Impact`) siguen yendo con esa capa, porque solos no se oyen en el celular.
  - **Todo 3 dB más bajo** que la receta del 31: cada efecto queda entre 19 y 23 dB por debajo del pico de la voz (`BAJAR = 3.0` en `sonido_verde.py`; `montar(..., bajar=0)` reproduce lo anterior).
  - Nunca pitidos; nunca el mismo sonido muchas veces seguidas; sin risers.
  - Para elegir un sonido nuevo del paquete, medirlo antes: si tiene un tono sostenido (planitud espectral ≈ 0 y más de 1 s), no va de fondo.
- **Receta 3** (desde el 60, Agus 2026-12-09: "variar los sonidos y hacerlos un poco más bajos… corregir también los sonidos, que no sean tan invasivos"). La aplica `montar` sola:
  - **7 dB más bajo** que la receta del 31 (`BAJAR = 7.0`): cada efecto queda 23–27 dB bajo el pico de la voz.
  - **Nunca dos efectos a menos de 0,9 s** (`SEPARAR`, `_aliviar`): queda el más fuerte (golpe > transición > el resto). Una ráfaga de tomas suena una sola vez. El 57 pasó de 86 efectos a 41, el 58 de 90 a 43, el 59 de 99 a 40.
  - **Nunca el mismo archivo en dos efectos seguidos** (`_variar`): clics, bops, whooshes de plano, transiciones y fotos rotan dentro de su familia y se reparten. Los whooshes de plano suman `Granular Combo (10)` y `Fast B.Music Transition (1)` (0–0,8 s) a los tramos de `Granular Combo (13)`. Dos golpes seguidos: el segundo pasa a whoosh de plano.
  - Video nuevo: pocos eventos desde el guion (el 60 tiene 20: cambios de sección, palabras grandes, gráficos 3D y el llamado). Sin golpe por cada corte, sin glitch salvo que haya un tachado.
  - `montar(..., separar=0, variar=False)` deja una lista ya curada a mano como está (así queda el 60).
- **Qué va dónde** (como quedó en el 32):
  - Cambio de capítulo → transición: `Momo WOOSH 3` o `slow woosh` + capa de aire (`Granular Combo (13)`), alternando las cuatro combinaciones.
  - Entrada de un gráfico, una tarjeta o un clip → textura corta sola (`Granular Combo (13)`, cinco tramos que rotan), no en todos los cortes.
  - Recuadro rojo sobre una cifra → clic (`Magnetic, Button` 7, 10, 13; `Granular, Button, Select`; `Button, Cursor, Select`), rotando archivos.
  - Enumeraciones (lista de anuncios, partes de la oferta) → un `Mini list` distinto por ítem.
  - Dos golpes clave por video, en las dos frases más fuertes → `Hit Impact` + `Magnetic, Button`.
  - Tachado o negación → `Fast Glitch 1`. Ráfaga de anuncios → `camera shutter sfx`. Monedas → `Coin Flip`. Calendario → `Countdown, List, Numbers`.
- **Control**: el informe lista cada sonido con su tiempo y nivel, cuántas veces se usa cada archivo, el pico de la pista y si hay tonos sostenidos. Mezcla final a −14 LUFS, pico −1,5 dBFS.
- En el 31 la versión final llevó además la canción que pidió Gabriel, 19 dB bajo la voz. En el 32 no se pidió.

## Flujo

1. Leer la sección del video en la guía y, si hay, las correcciones pendientes. Elegir el entorno "gabriel-edicion".
2. Bajar el crudo. Transcribir: `python3 kit/transcribir.py crudo.mp4 pal.json "Marca, nombres"`. Revisar nombres propios (escribió "IMA" por IM8).
3. Juntar material:
   - Anuncios: `node kit/web/biblioteca_cosechar.js <id_pagina> bodies.txt palabra1,palabra2` y enseguida `python3 kit/bajar_anuncios.py bodies.txt ads/` (los enlaces vencen). Mirar `hoja_jpg.jpg` y `hoja_mp4.jpg` para elegir; para cada video sacar una hoja de contacto de un cuadro por segundo (`ffmpeg -i ad.mp4 -vf "fps=1,scale=180:320,tile=12x2" -frames:v 1 hoja.jpg`) y elegir el segundo exacto: sin texto del anuncio en la franja de subtítulos y que muestre lo que dice la frase.
   - Grilla y tarjetas de la Biblioteca: `node kit/web/biblioteca_capturas.js <id_pagina> cap '{"<library id>":"frase a subrayar"}'`.
   - Frase con cifra en una nota o comunicado: `node kit/web/frase.js <url> cap st '{"clave":"frase exacta"}'`.
   - Página larga entera (un artículo, para recorrerla): `node kit/web/pagina_larga.js <url> cap art` saca tramos solapados y se unen descartando la franja de arriba de cada tramo (ahí se repite el encabezado fijo).
   - Página de la marca: adaptar `kit/web/ejemplo_pagina_im8.js` y `ejemplo_faq_im8.js` (ocultan banners y lo prohibido antes de capturar, 3 px por px CSS).
4. Escribir la lista de tomas copiando `kit/ejemplos/gabriel34_v03.py` (y cambiando el lugar de Gabriel por idea: `'CI'`/`'C'`/`'CD'`) (usa `kit/verde_ayudas.py`, que ya trae anuncios, tarjetas, capturas con recuadro, gráficos y el registro de fuentes): cada `toma(id, t0, t1, fondo, lugar_de_Gabriel)` con los tiempos de la transcripción, y el `GUION` de subtítulos (una palabra del guion por cada palabra transcrita; `*` marca la clave; `~` oculta una palabra). El del 32 (`gabriel32_v03.py`) es anterior y trae sus ayudas adentro.
5. Hoja de cuadros: `python3 kit/render_verde.py config.py --prev t1,t2,… --cols 4 --ancho 540 --out hoja.jpg` (8 cuadros por hoja, grandes). Mirar todas las tomas, con el subtítulo puesto, antes de renderizar: en el 34 la primera pasada tenía seis choques de texto que el control no ve.
6. Control (abajo). Render: `python3 kit/render_verde.py config.py --out GABRIEL_<n>_vNN.mp4` (unos 8 minutos por 76 s; correrlo en segundo plano).
7. Sonidos: copiar `kit/ejemplos/sonido34_v01.py` (usa `kit/sonido_verde.py`: `tr`, `plano`, `clic`, `bop`, `foto`, `foco`, `glitch`, `golpe` y `montar`), poner cada evento en el tiempo del corte o de la marca, y correrlo sobre el mp4 renderizado.
8. Verificar el archivo (duración, LUFS, cuadros negros o congelados) y mirar una hoja de cuadros del mp4 final. Entregar y actualizar esta skill.

## Control antes de entregar

`python3 kit/render_verde.py config.py --control` revisa primero que **cada clip exista y alcance** para el tramo pedido (39 v01: un id de anuncio mal tipeado cortó el render a los 47 s y el video salió congelado desde ahí), y después informa la tarjeta más corta, cuánto se ve la clave que menos se ve, las líneas achicadas y los visuales repetidos; falla si hay alguno repetido que no esté declarado en `REPETICION_PERMITIDA`. Además, a ojo:

- **Portada**: sacar el cuadro 0 y mirarlo a tamaño completo. Cara visible, título arriba, sin logo repetido.
- **Logos duplicados**: revisar cada gráfico propio y el título.
- **Recuadros**: ampliar cada captura marcada y leer qué quedó adentro del recuadro.
- **Cada clip**: que lo que se ve sea lo que dice la frase y no tenga nada de la lista prohibida.
- Lo que el control no ve: dos fuentes distintas que se parecen (dos zonas de la misma página, dos tramos del mismo anuncio).

### Pasada final (antes de decir "listo para entregar")

Sacar una hoja con **un cuadro por segundo del mp4 final** (`ffmpeg -ss N -t 24 -i video.mp4 -vf "fps=1,scale=270:480,tile=8x3" -frames:v 1 hoja.jpg`, de a 24 s) y mirarla entera. Lo que apareció en la pasada final del 37 y el control no ve:

- **Pantalla dividida (`Mitades`)**: cada mitad ocupa y 170–1130, así que el texto propio de un anuncio (que suele ir al 60–70 % de su alto) cae justo en la franja de subtítulos. Para las mitades elegir videos sin texto en esa zona (tomas de producto) o revisar cuadro por cuadro.
- **Primer cuadro de cada clip**: si el `ss` cae 0,1 s antes de un corte interno del anuncio, entra un destello de otra escena. Ubicar el corte exacto (color medio cuadro a cuadro) y arrancar después.
- **Frases cortadas en una captura**: si la frase que prueba lo que se dice queda cortada por el borde, reencuadrar hasta que se lea entera.
- **Texto del anuncio detrás de la cabeza de Gabriel** (x 390–690, de y 1300 para abajo): subir el video (`entero=30`) o elegir otro tramo.
- **Hojas a 2 fps**: el filtro `fps` se queda con el último cuadro de cada medio segundo, así que cada cuadro es ~0,23 s POSTERIOR a la hora que dice la etiqueta. Para ubicar algo exacto, sacar el cuadro suelto con `-ss`.
- **Toda zona desenfocada o rellenada, de cerca** (cuadro suelto a 540x960): que no se lea nada debajo y que no quede mancha.
- **Bordes de cada toma**: `python3 kit/bordes.py config.py video.mp4 hoja.jpg` saca la franja de arriba y la de abajo de todas las tomas y avisa si la imagen no llegó hasta abajo y quedó estirada en rayas (71: la foto del jefe, última franja de ~180 px, al lado de Gabriel; en la hoja de un cuadro por segundo casi no se ve). Se arregla achicando la ventana del `Lienzo` hasta que entre entera en la foto (alto = ancho × 1,78). Los marcos de un celular o de una puerta también avisan: se mira la hoja.
- **Agentes en paralelo**: un agente que llegó a su límite de pasos puede reanudarse solo cuando termina su render y seguir tocando el mismo config. Antes de editar un config ajeno: `ps` y la hora de modificación de sus archivos; si está vivo, mandarle lo que se cambió (SendMessage) en vez de pisarlo.
- **Reparto**: con un ayudante por video, los tres se quedaron sin pasos (200) cerca del final. Pedirles el montaje y las escenas; las correcciones, el sonido, el render y el control final los hace la sesión principal.

## Errores que ya pasaron

- **"La carpeta de b-roll está vacía"** (2026-12-15, y no lo estaba). En Drive, subir archivos a una carpeta NO cambia la fecha de la carpeta. Para saber si Gabriel subió algo, listar el contenido de cada carpeta (`parentId = '<id>'`, `orderBy: modifiedTime desc`) y mirar el `createdTime` de los archivos. La fecha de la carpeta no sirve.
- **Render cortado sin aviso** (39 v01): el error quedó escondido detrás de `| tail` y la mezcla de sonido rellenó el resto con el último cuadro. Renderizar siempre con `set -o pipefail`, el log completo a un archivo (`> salida/render.log 2>&1 || { tail -20 salida/render.log; exit 1; }`) y comprobar con `ffprobe` que la pista de video dure `DUR` antes de mezclar.
- Un producto que la marca ya no vende (Ghost × Sour Patch Kids / Oreo, 40) no está en su tienda ni en su `products.json`: las fotos oficiales siguen en las notas de Stack3d (`https://www.stack3d.com/post-sitemap.xml` … `post-sitemap5.xml`, filtrar por marca y sabor; la imagen es el `og:image` de cada nota) y en el blog de la marca (`sitemap_articles_1.xml`). Amazon responde 503 a los bots y el archivo web (web.archive.org) no se pudo habilitar.
- En una página con beneficios al lado del producto (Bio.me, Grüns, Blueprint), la captura entera muestra promesas de salud prohibidas por la guía: armar un panel (foto + título + precio, el resto tapado en blanco) o una ficha solo con las columnas que se necesitan, y revisar el texto chico.
- El recuadro rojo cayó sobre otra frase: la página repetía el texto en un bloque oculto. `frase.js` ya exige que esté visible, pero igual se amplía y se lee.
- Un clip elegido por la miniatura resultó ser un primer plano que no tenía nada que ver. Siempre sacar cuadros del tramo exacto.
- La barra de búsqueda de la Biblioteca es fija y se repite en las capturas 2 a 4; la grilla real termina antes de lo que parece.
- La Biblioteca a veces responde "No ads match" aunque haya anuncios (en AG1 la vista general falló todo el día y solo cargaron el filtro de video y la búsqueda por texto). `biblioteca_capturas.js` reintenta solo; si sigue vacía, usar otro filtro y avisar que ese número no se pudo capturar.
- Sitios con verificación anti-bots (drinkag1.com): no se intenta saltarla. Se pide la captura a Agus o se dibuja un gráfico propio.
- Una nota con muro de pago (Glossy) no muestra la cifra: buscar la misma cifra en otra fuente de la guía.
- Las ayudas usan `fondo_grafico()` para dibujar gráficos; `BASE` importado con `*` queda vacío.
- Recuadro rojo sobre fondo rojo: no se ve.
- El texto propio de un anuncio quedó detrás de Gabriel: usar `Clip(..., subir=px)` o cambiar el lugar de Gabriel.
- Una pregunta sobre Black Friday quedó visible en una lista de preguntas frecuentes: revisar también el texto chico de las capturas.
- El conector de Drive no baja archivos de más de 10 MB ni edita el contenido de archivos existentes. Los de hasta 10 MB los guarda en disco.
- Se interpretó la referencia de Agus al pie de la letra (persona abajo a la izquierda) y él quería a Gabriel al centro como ya estaba en el 34 v01: ante un cambio de encuadre, mandar un cuadro de muestra antes de renderizar todo.
- Al cambiar a Gabriel de lugar, lo que estaba pensado para ese rincón quedó detrás de él (una etiqueta, el cuarto ítem de una lista): revisar todas las tomas después de cambiar el lugar, y si una lista no entra, que la captura baje por ella.
- El 36 v01 terminaba 0,2 s antes de que acabara la última palabra (se puso `DUR` en el final de la transcripción): el final se mide en el crudo, no en la transcripción, y lleva cola.
- La Biblioteca de Anuncios a veces responde "No ads match" para todos los países y sí muestra todo con el país de la marca: `PAIS=CO node kit/web/biblioteca_cosechar_pais.js <id> bodies.txt` y `PAIS=CO node kit/web/biblioteca_capturas_pais.js …` (pasó con Mumu).
- Una página con un producto prohibido en la grilla o fotos de antes y después: `kit/web/pagina_entera.js <url> salida.png "palabra prohibida"` saca la tarjeta que la contiene, `OCULTAR_IMG="y0-y1"` esconde las imágenes de esa banda y `FRASES='[...]'` devuelve el rectángulo exacto de cada frase.
- Si la guía no trae el video (pasó con el 37), se hace igual con el formato que corresponde y se avisa arriba de todo en la entrega; antes se vuelve a leer el documento por si lo completaron.
- Un anuncio elegido por la miniatura ("The Ultimate Test") hablaba de otra cosa (Fórmula 1, no estudios clínicos): leer el texto del anuncio en grande antes de usarlo.
- Un sitio reparte variantes distintas de la misma página (el test de Aluné tiene dos portadas y dos páginas de oferta): reintentar con contexto nuevo hasta que salga la que describe la guía, y capturar todo el recorrido en una misma corrida.
- Cuando un script de exploración imprime cada pantalla, limitar la salida (pocos caracteres por paso): una corrida larga llenó la conversación.
- Los recuadros de una página cayeron 30–40 px corridos: se midieron los elementos y después se hizo scroll y la página se acomodó. Medir en el mismo momento de la captura (`kit/web/ejemplo_pasos_liquid.js`).
- Videos de anuncios que no son 9:16 (cuadrados, 4:5, apaisados): al llenarlos a pantalla se les corta el texto de los costados. Van enteros con `clip(id, ss, entero=150)`; si traen franjas negras o interesa una zona, `recorte=(w, h, x, y)`.
- Un sitio con verificación anti-bots (bevnet.com) no dejó capturar la cifra: va un gráfico propio con la cifra de la guía (sin "Fuente", desde el 2026-12-15), y se avisa.
- Una palabra que la transcripción no entiende ("De las que Electrolit…"): no se inventa; se oculta con `~` y se avisa.
- La v03 del 32 se entregó sin sonidos y Agus los tuvo que pedir: los sonidos van desde la primera versión.
- La columna de compra de una tienda (Shopify) es `position: sticky`: si la captura oculta todo lo fijo y lo pegajoso, desaparece. En esa página ocultar solo lo `fixed`.
- Una flecha quedó cortada contra el borde porque el recuadro ocupaba todo el ancho: sin margen, va el recuadro solo o se abre el encuadre.
- Dos anuncios con el mismo id pueden ser piezas distintas (un video y una imagen del mismo anuncio): mirar las dos antes de descartar una por repetida.
- Tanda 62–68, lo que apareció en la revisión antes de entregar (que no vuelva a pasar):
  - El logo de un anuncio quedó debajo de la clave y se leía junto ("Poppi,i", 62): el texto propio del anuncio fuera de y 700–1080 en todos los cuadros de la toma.
  - Cifras que Gabriel no dice: un año deducido ("2025" → "2.º año", 62) o un contador inventado ("+1.000" → "Miles", 63). Las fechas que trae el material también: las coronas de Año Nuevo con "2026" se desenfocaron (67).
  - El mismo video en dos momentos separados (el auto de la gorra roja, 63; varios en el 64 v01). Escenas distintas de un mismo anuncio largo pasan si no se parecen, y se avisa.
  - Otra persona real presentada como el protagonista (comediantes cualquiera por Noah, 64 v01): sin material de la persona, la escena sin caras reconocibles (un show visto desde el público).
  - Una franja desenfocada sobre una cara parece censura (65): otro tramo, un recorte o un gráfico.
  - La línea de producto equivocada en la revelación (NOW Pets en vez de NOW Sports, 68): leer el empaque en grande.
- Descargas: los videos de la Biblioteca en hosts "iad…" de fbcdn dan 403; `kit/bajar_anuncios.py` ya los pide por `video-ord5-1` / `scontent-ord5-1.xx.fbcdn.net` (mismo enlace firmado). La API de Wikimedia Commons da 429: el nombre del archivo sale del HTML del artículo de en.wikipedia.org y se baja de upload.wikimedia.org.
- Varios videos a la vez en la misma máquina: un solo candado (`flock render.lock`) para render + sonido + copia web (`kit/ejemplos/entregar66.sh`) y otro para la transcripción.
- `kit/chequeo_caras.py` falla con tomas 'C' (pasa `crudo=None`): ahí vale la pasada de caras del motor (`--control`).
- `kit/empalme.py` solo rehace las tomas sin Gabriel; para tomas con Gabriel en 'C' ver `kit/ejemplos/empalme_c67.py`.

## Historial y pendientes

Ver `historial.md`: qué se hizo en cada video, qué quedó pendiente con Gabriel y qué videos faltan.
