# Historial · Gabriel Monsalve

Se actualiza cada vez que se termina una versión o una tanda de correcciones. Lo más nuevo arriba.

## 2026-12-31 · Correcciones de Gabriel en la web, 72–79 → v02 (86 notas)
Agus: "los que hay para hacerle feedback, apliquemos las correcciones tal cual quiere. Y una vez terminen, hacé un chequeo de que todo esté bien, como el chequeo que hago yo, y subilo directo al drive. Quiero confiar en vos en eso". Y sobre el cierre: "el coso de seguirlo o el final del CTA… va a topar con la zona segura, corregí eso".
Ninguno de los seis v01 venía aprobado. La nota general fue la misma en todos: más dopamínico, cortes de 1,5 s, más marca y nada que no tenga que ver.
- **72 v02** (7 notas), 56,57 s, 79 tomas. Los reels oficiales de Eight Sleep en todo el video, con el logo tapado hasta el nombre. Fuera el botón del auto, el humo, el restaurante y la cámara. El mueble PLAN B aparece una sola vez. «Variaciones» = mosaico de nueve reels distintos de la marca (`muro72.py`; a uno se le dejó afuera una frase grosera).
- **73 v02** (9 notas), 64,70 s, 73 tomas. «Este abogado» = foto real del fundador. Los 340 millones, con el contador encima de tres videos de la marca. El reto del periodista: la nota real de Entrepreneur con la frase marcada. Cierre todo de Halo Top (`tarros73.py`).
- **74 v02** (12 notas), 67,47 s, 89 tomas. Gatorade con sus anuncios reales; gente frustrada y una que rechaza la muestra; la oferta se mueve (`pocari74.py`). Desde el nombre, todo video o foto oficial.
- **75 v02** (15 notas), 73,80 s, 92 tomas. Foto real del fundador las tres veces y su frase en TIME. Billetera vacía, despidos, pandemia y gimnasio lleno. Sin faro, binoculares, hielo ni montaña rusa (`bicis75.py`).
- **78 v02** (18 notas), 76,90 s, 82 tomas. Portada nueva con los videos de la marca; Netflix con su logo; la escalera una vez, con algo real en cada escalón; prueba social siempre con la marca.
- **79 v02** (25 notas), 76,67 s, 93 tomas. Foto real del fundador; las aguas que vendió (smartwater, vitaminwater); Gatorade y Coca-Cola con sus videos; Kobe las dos veces que lo nombra; cierre con el producto.
- **Zona segura, en dos pasadas.** La primera bajó las tarjetas del llamado (`cy=1180`). La segunda, mirando un cuadro entero por toma del mp4 final con la línea de y 270, encontró unos 20 carteles más (1 %, CANCELADA, OFERTA, 120 yenes, la claqueta de la colecta, los escalones, la nota de Entrepreneur, las etiquetas de sabores…). Se rehicieron solo esas tomas con `parche.py`.
- **Control final de los seis**: duración exacta, −14,1 / −14,2 LUFS, pico −1,4 / −1,5 dBFS, sin rayas, sin tomas repetidas, ninguna de más de 1,65 s. El 74 y el 75 pasaban de 100 MB y se achicaron a 96 (SSIM 0,991 y 0,993).
- **Entrega**: completos en el repo privado (`gabriel_72-79/completos/GABRIEL_NN_v02.mp4`) y pedido a la Mac por chat nuevo (`subir_al_drive.sh`). **Los seis quedaron en su Drive el 2027-01-01 a las 00:47 UTC**, comprobados uno por uno: mismo peso que los exportados. La web sigue mostrando los v01. Del 76 y el 77 todavía no hay crudos.
- **Lo que no se pudo**: fotos de Fortune y Fox Business, y más anuncios de la Biblioteca de Meta (cortó el acceso y no se insistió). La segunda foto que parecía del fundador de BodyArmor no se pudo confirmar y no se usó.
- **Tomas de banco ya usadas en esta tanda** (no repetir en los próximos): están en los `clipsNN.sh` y en los `reproducibles.txt` del material guardado.

## 2026-12-30 · Tanda 72–79 (v01): 72, 73, 74, 75, 78 y 79
Agus: "terminá todos y me los pasás y vemos si hay que ajustar algo, si no te doy el ok para mandarlos a la web". Gabriel subió los crudos de 72 a 75, 78 y 79; el 76 y el 77 todavía no. El 69 (v02), el 70 y el 71 los aprobó en la web el mismo día, sin una sola nota: ese es el nivel a sostener.
Los seis salieron del material juntado antes de los crudos (entrada de abajo): transcribir → corregir la transcripción → lista de cortes → 3D con los tiempos reales → config → hojas → control → sonido → entrega.
- **72 «Plan B» (Eight Sleep)**, 56,57 s, 45 tomas. El mueble con la caja PLAN B vacía que al final se llena. Dijo "tomaba tan poco" (la guía decía "dos días"): un dedo aprieta un botón y se prende la luz.
- **73 «Terco» (Halo Top)**, 64,70 s, 46 tomas. TERCO con volumen debajo de un panadero real; el golpe de la masa lo hace saltar. El tarro va blanco hasta "La marca se llama Halo Top".
- **74 «Sabía mal» (Pocari Sweat)**, 67,47 s, 46 tomas. Dijo "sabía horrible" y la portada dice SABÍA MAL, como la guía. No grabó la comparación de precio con Coca-Cola: no va. Los carteles inventados no prometen nada de salud ("BIEN FRÍA", nunca "MÁS FUERZA").
- **75 (Peloton)**, 73,80 s, 57 tomas. **Dijo mal una cifra**: "de casi 50 millones a menos de 3 mil". En pantalla van las correctas (≈ 50.000 y menos de 3.000 millones USD) y el subtítulo calla los números. Avisado a Agus.
- **78 «Nadie le creyó» (Liquid Death)**, 76,90 s, 53 tomas. NADIE LE CREE son letras del lugar con el hombre a contraluz adelante. Una lata blanca nuestra que dice MUERTE hasta que se prende la real en "La marca se llama Liquid Death"; el fundador recién ahí.
- **79 «El 1 %» (BodyArmor)**, 76,67 s, 51 tomas. El 1 % se pinta con brocha en una pared; el jugador es una silueta hasta "Estoy hablando de Kobe Bryant" (foto real, sin texto ni fechas). Gatorade siempre con respeto: solo la palabra. La valla dice "Gracias, Gatorade." porque no grabó "De aquí en adelante seguimos nosotros".
- **Lo que se corrigió solo, antes de mandar:** una mujer reconocible en una toma de apoyo (se cambió por una pared 3D sin gente), un time-lapse de oficina donde un hombre cruzaba delante de la cámara (se tomó otro tramo), la cara del billete justo debajo del subtítulo (se recompuso más chico y más arriba), una toma de monedas borrosa, y una valla con dos frases cuando él decía una sola.
- **Últimos cambios del 79 antes de exportar:** la segunda llamada a Coca-Cola pasó de un teléfono a unos prismáticos que nos encuentran (se entiende sin sonido), dos siluetas con sombrero conversan para "a quién le está hablando", medias distintas para "algo diferente", el perrito y el perro enorme en el mismo cuadro, el nadador y el deportista agotado con la cara arriba del subtítulo, la heladera del supermercado más oscura, y se escondió una mano cortada por el borde del crudo (comillas con los dedos).
- **Material guardado** en el repo privado de entregas (`material_72-79/NN`): todo lo que usa cada config (`guardar_material.py --todo`), el material completo del 76 y el 77 (`guardar_carpeta.py`) y las guías, con los pasos en `RESTAURAR.md`. En un contenedor nuevo no hay que volver a elegir ni a bajar nada.
- **Entrega (2026-12-30):** Agus: "los que te pedí subirlos al Drive y los que hiciste nuevos subirlos a la web, así yo le aviso a Gabriel que están subidos los videos, pero a su web correspondiente". Aprobados (69 v02, 70 v01, 71 v01) → Drive de Gabriel; nuevos (72, 73, 74, 75, 78, 79) → nxt-revision.pages.dev/gabriel, en los lugares 42 a 47. El 79 pesaba 106 MB y se rehízo en 93 con el mismo audio, porque GitHub corta en 100.
- **Subida al Drive:** el conector acepta archivos de hasta ~7 MB. 69–71 se subieron como copia HEVC de 6,8 MB, idéntica a la vista; la de calidad completa va a Agus por el chat.
- **Publicado en su web (2026-12-30, 22:14 UTC):** 72→42, 73→43, 74→44, 75→45, 78→46, 79→47, los seis sin aprobar; la página pasó de 29 a 35 videos y lo saluda con "Tenés 6 videos para revisar". Bajados de la web y comparados: idénticos a los entregados. En el mismo pedido, la Mac cambió en el Drive el 69 v02, el 70 v01 y el 71 v01 por los completos (66, 77 y 78 MB).
  - Costó casi una hora por el camino, no por los videos: se le pidió a Agus pegar un texto en una sesión desconectada, y el permiso desde esta conversación no se registró por ser muy larga. Lo que sirvió: un chat nuevo donde él toca Permitir y el sí final en la sesión de la Mac. Quedó como skill para todos los clientes (`nxt-publicar-web`).

## 2026-12-30 · Material de los 8 que vienen (72–79), antes de tener los crudos
Agus: "dale genial hacé eso / juntá lo mejor". Las guías ya estaban escritas y Gabriel todavía no había subido los crudos: se dejó elegida la imagen de cada frase.
- **72 Eight Sleep:** la imagen central es una caja de seguridad real con los rótulos PLAN A y PLAN B puestos sobre el mueble; en el inicio el lugar de B está vacío y en el cierre una mano lo llena y le cae el tilde. Titulares reales de Fortune y PCWorld. Falta: Gabriel en una videollamada propia (36).
- **73 Halo Top:** el podio de helados; el tarro blanco se sube al 1 y recién en "La marca se llama Halo Top" gira y es el real. Carteles, sello, contador y mensaje sobre video. Falta: captura de la nota de GQ y la foto de los dos fundadores (CNBC), las dos con reemplazo real.
- **74 Pocari Sweat:** cinco malas caras de cinco personas distintas y una lata azul sin marca hasta la toma 30. Cierra una persona tomando la bebida real.
- **75 Peloton:** la curva verde sube en una pantalla real y la bici de la web oficial aparece sin logo hasta la 21. Montaña rusa en "pasó de valer".
- **76 Ribena:** las dos chicas siempre de espaldas (eran menores: nunca sus fotos). El mismo vaso y el mismo chorro pasan de vainilla a verde en corte seco.
- **77 Soldiers:** "R$ 0,82" en un celular real; la pareja en silueta real hasta la 27 y la foto de ellos recién en la 28.
- **78 Liquid Death:** la lata se dibuja sola en la pantalla de una computadora real; el comercial se ve en un celular y en una tablet con el contador de vistas.
- **79 BodyArmor:** el "1 %" gigante, la montaña y la foto real de Kobe solo en la 16, con respeto.
- Queda pendiente siempre: los anuncios de las marcas (la Biblioteca de Meta cortó el acceso y no se insistió).

## 2026-12-30 · Tanda 69–71 (v01): historias de marca con escenas 3D propias
Agus (2026-12-29): "agarrá toda la data… agarrá todo lo que te dije… seguir por esta línea, ir a fondo con lo que quiere él y cada vez mejor… que todo vaya con todo". Gabriel subió los crudos del 69, 70 y 71 el 2026-12-29.
- **69 «No pidió perdón» (Protein World)**, 57,55 s, 37 tomas (`kit/ejemplos/gabriel69_v02.py`):
  - Portada: el cartel real intervenido por la gente, en el muro del metro de Londres, con la pregunta que se lee entera. A la foto le faltaba media letra por renglón y se completó con sus propias letras.
  - La carta "Perdón" es la imagen central: tachada en 0:01, vuelve con los micrófonos y se tacha en 0:13, y al final aparece sin tachar sobre el botón "Publicar".
  - "Llenó el metro de Londres" es un pasillo entero con el cartel; "70 mil" es un estadio; la firma es la petición real; el mensaje de la mujer y la respuesta de la marca son un chat que llega burbuja por burbuja (y hacen de subtítulo).
  - La marca aparece recién en "La marca se llama Protein World" con los tres frascos reales; el correo de ventas va con el frasco parado al lado y un "según la marca" chico.
  - Crudo: la app le dejó un almohadón a rayas pegado al hombro en ~40 momentos y manchas verdes en las manos. Se limpió con `recorte_fino.py`. Conviene avisarle que saque el almohadón de atrás.
  - **v02**: mismo montaje, recorte más prolijo. Los hombros caen redondos (`hombros.py`) y se limpió lo que la app dejó entre los dedos en 45,2–46,1 s (`_dedos`). La v01 fue la que vio Agus primero; se entrega la v02.
  - Transcripción: dice "Mándaselo a **su** amigo" (la guía dice "ese"); el subtítulo sigue a la voz.
- **70 «El pedido soñado» (Maxinutri)**, 55,00 s, 33 tomas (`kit/ejemplos/gabriel70_v01.py`):
  - Hilo: EL PEDIDO es un solo objeto (la misma pila de cajas en la bodega real que publicó Exame) contado en cinco momentos: se viene encima, un año entero de pilas en una, se parte en cinco y se llevan la chica, vuelve con moño de regalo, y los billetes se vuelven cajas.
  - "83 mil farmacias" es el mapa de Brasil que se llena de cruces y la cámara baja hasta el localcito de 70 metros, en una sola toma continua.
  - "Al dueño le llegó el pedido": su tablero de corcho con su foto real; la orden de compra se clava, se desenrolla y pasa el borde de abajo (la primera versión dejaba medio cuadro en blanco).
  - Antes de "Se llama Maxinutri" (34,78 s) no se ve ni la marca ni el logo (el polo del fundador va recortado); desde ahí, frascos, fábrica, sede y camiones reales.
  - El fundador: la única foto que hay (Exame), en dos encuadres distintos. Dos frases de la nota subrayadas ("a empresa havia quebrado", "o negócio era bom").
  - La vidriera del localcito llena la mitad de arriba con los tres frascos (en la primera prueba quedaba media pantalla de vereda oscura).
  - Los 60 millones de dólares los dice el contador (con "345 millones de reales, 2025" chico) y el subtítulo calla la cifra.
  - Crudo: en 3 cuadros la mano salió transparente delante del pecho y se rellenó con la camiseta (`_prolijo` en el config).
- **71 «No eres tú, es enero» (Equinox)**, 61,70 s, 52 tomas (`kit/ejemplos/gabriel71_v01.py`, `sonido71_v01.py`):
  - La imagen central es EL AVISO real de la web de Equinox ("It's not you, it's January"), ampliado y con las letras limpias. Aparece recién cuando dice "aviso", en el celular de alguien que toca "Inscribirme"; vuelve en "se lo dijeron de frente" y entre los carteles iguales.
  - Portada: un club suyo (video oficial sin logo) con un cartel luminoso "1 DE ENERO" colgado de la viga, atado a la cámara. Los primeros 11 s no adelantan qué hizo.
  - La marca aparece recién en "se llaman ~": la recepción y las letras EQUINOX de la pared, en el lugar de la palabra clave.
  - El "+30 %" lo dicen dos pilas de discos (10 contra 13) y "≈ 200 USD al mes, o más" una etiqueta que se da vuelta; el subtítulo calla las dos cifras. Los dos datos de la marca van con "según la empresa" chico.
  - "Les cayeron encima": titulares y tuits reales (marca tapada) que caen por toda la pantalla. El jefe de la otra cadena va con su foto real y su frase recuadrada.
  - Clips del banco (Mixkit, permitido por la guía): la billetera, el OPEN que se da vuelta a CLOSED, la reina que voltea al rey, etc. Ninguno repetido con el 69 ni el 70.
  - La herramienta: el b-roll de Gabriel recortado sobre fondo limpio, porque el original tiene pinos y nieve y el video es de enero.
  - Correcciones propias antes de entregar: ocho tomas dejaban hueco debajo del subtítulo y se agrandaron; la pasada de caras tomó por persona a Franklin en el billete (`Fija`).

## 2026-12-16 · Correcciones web 62–68 (71 notas): las siete aprobadas
Gabriel aprobó 62 a 68 en la web el 2026-12-16. Versiones finales y qué cambió (el detalle, nota por nota, está en el docstring de cada config):
- **62 v03**: silueta por idea, novena | posada en pantalla partida con las banderas, un buñuelo real, el b-roll nuevo de la herramienta entero en el cierre, `DUR` = voz + 0,12 s para que "envío" se oiga completa.
- **63 v02**: pantalla dividida combinada con pantalla verde completa, tres puertas que se cierran con influencers, bandeja de DMs de Instagram, otro video de la fundadora. Tarjeta "Compártelo" en `cy=1170` (entre el subtítulo y su cabeza).
- **64 v04**: dos rondas. La v03 seguía sin mostrar a Noah y Gabriel volvió por WhatsApp: "no muestra al fundador en ninguna de las partes que puse". Agus pasó una captura de Google Imágenes y se usaron cuatro fotos suyas distintas. Regla que dejó Agus: **mientras se cuenta la historia NO se ve el producto; cuando ya se habla de la marca, SÍ** (la foto de "la cocina de su mamá" va recortada sin el frasco; la foto con el frasco va recién en "lo que viene en este frasco").
- **65 v02**: fuera todos los gráficos de texto y números; todo video real; ningún corte de la propia fuente al borde de una toma (`cortes.py`).
- **66 v02**: Disney de verdad (On Ice, princesas), niños tomando las vitaminas en tres materiales distintos, carta firmada "Darren + Adam" por la foto que no existe.
- **67 v03**: agüeros reales, Strava con su logo, gimnasio lleno y después vacío, "Salud" tachado (sin "NADA"), tres recuadros con un video por marca.
- **68 v02**: "0 % pureza" como resultado de laboratorio, el ataque, el análisis, la ficha de Amazon, los dos b-rolls de Rayos X a pantalla completa.
- **Lección:** si no aparece material de la persona que se nombra, se le pide una foto a Agus ANTES de entregar; nunca se entrega con tomas genéricas esperando que pase.

## 2026-12-15 · 62 v02 y 67 v02: el b-roll de la herramienta de ofertas
- **Qué subió Gabriel.** El 2026-12-14 a las 20:38 subió a la carpeta "B-roll herramienta de ofertas" (de Drive, junto a "Video 62"… "Video 68") dos clips de 3 s, 576×1024:
  1. `1PnlyK0Adn3tsFlrujzxe1F6ombn044-v`: una tienda en el celular se escanea y se convierte en 5 ofertas de Navidad en estantes (pack, regalo, combo, suscripción, caja).
  2. `1boT_F-X9EZiz8XJ9xnyU_0aXZjlsnL2K`: una máquina con "-20 %" por donde se va la plata mientras salen pedidos.
- **El error.** Se había dado la carpeta por vacía porque su fecha no cambió (ver "Errores que ya pasaron").
- **62 v02 y 67 v02** (`gabriel62_v02.py`, `gabriel67_v02.py`, `sonido62_v02.py`, `sonido67_v02.py`):
  - Las tomas H1–H3 son el clip 1, seguido en las 3 tomas: "Nosotros usamos una/esta herramienta para decidir qué oferta adaptar/lanzar según la temporada".
  - Va a 0,745x en el 62 y a 0,858x en el 67, para cubrir la frase. Cada parte de la frase cae en su parte del clip: el escaneo, salen las ofertas, las ofertas de temporada.
  - En "según la temporada" va un acercamiento lento a las ofertas (`ClipAcerca`, 1,0 → 1,08 en el 62 y → 1,06 en el 67, smoothstep: sin salto con la toma anterior). Es el zoom que pide la guía. Agus: "el enfoque es espectacular… incluso se lo puedes hacer un poco mejor".
  - En el cierre va su último cuadro en chico, porque la guía pide "la captura de la herramienta en pequeño arriba".
  - El clip 2 no se usa: no muestra la herramienta, y en el 67 el "-20 %" sigue siendo el gráfico.
  - En el 67 la animación es navideña: no hay una de Año nuevo.
  - Sonido: los toques del gráfico provisorio pasaron a la estrella del b-roll (y en el 62, a las ofertas listas). El resto, igual a la v01.
- **Entregados:** `GABRIEL_62_v02.mp4` y `GABRIEL_67_v02.mp4`. En la web, `video-62-v02.mp4` y `video-67-v02.mp4` (n 32 y 37: corrección, mismo número).

## 2026-12-14 · Tanda 4: 62–68 (v01) · guía en Drive ("Copy of Guia edición ", secciones VIDEO 62 a 68)
Hechos en paralelo por agentes con un brief común (pasado a SKILL.md) y revisados a 1 cuadro por segundo antes de entregar. Gabriel, por Agus: no tiene más material ("busca los que veas que se medio adapten") y el crudo del 62 se subió 3 veces pero es el mismo. Todos terminan con su voz, −14 LUFS, pico −1,5. Configs en `62/` … `68/`.
- **62 v01** "Nueve noches" (Navidad en Colombia y México: Poppi, Grüns, Growth) · 63,40 s · Gabriel fijo en 'C'. El crudo no trae el bloque de Liquid I.V. (dice "4 iniciativas" y desarrolla 3): va sin ese bloque. La herramienta de ofertas es un gráfico propio. Revisión: "poppi" debajo de "Poppi," (anuncio subido 540 px); "2025" → "2.º año"; cierre sin la portada (fiesta de Las Bailarinas).
- **63 v01** "Lo que nadie se atrevía a decir" (Happy V, Daniella Levy) · 72,97 s · pantalla dividida con el verde. Revisión: la ráfaga de la toma 30 repetía el auto de la gorra roja → entrevista en el sillón y un podcast; "+1.000" → "Miles".
- **64 v02** "De a cucharada" (The Coconut Cult, Noah Simon-Waddell) · 72,67 s · pantalla dividida. La v01 mostraba en la portada y en "comediante" a comediantes reales que no eran Noah, y repetía anuncios. v02 (pedido de Agus): stand-up visto desde el público, escenario con la luna, y cada repetición reemplazada. Gabriel no tiene los TikToks de Noah.
- **65 v01** "Roncar parece un chiste" (Hostage Tape, Alex Neist) · 72,10 s · pantalla dividida. Revisión: franjas desenfocadas sobre caras → tramos limpios o recortes; el hombre con la tira en la nariz (64 s) → gráfico "jajaja"; la oficina de Alex solo en 5 s y 47–51 s. Ventas 900k → 14M con "Fuente: Modern Retail" (Gabriel dice x15).
- **66 v01** "Su princesa favorita" (Hiya, Darren Litt) · 71,13 s · pantalla dividida. No hay video de Darren (dos fotos de prensa), ni foto de su socio (siluetas con los nombres), ni frascos con princesas (stickers de personajes y el logo de Disney+). LA Business Journal, MediaPost y hiya.com bloqueados: cita de Entrepreneur con recuadro en "Disney princesses" y contador "+US$100 millones" con "Fuente: Entrepreneur". Revisión: en 60 s el título de la etiqueta quedaba pegado a "azúcar" → la toma 69 va a pantalla completa, seguida de la 68. A confirmar: "venían" (whisper oyó "tenían").
- **67 v01** "Doce uvas" (Fin de Año en Colombia: Recess, Myprotein, 1st Phorm) · 72,13 s · Gabriel fijo en 'C'. Revisión: coronas con "2026" desenfocadas. "-20 %" ilustrativo; el anuncio de Recess en el NYT y la herramienta son gráficos propios; varias escenas distintas de los mismos anuncios largos (avisado).
- **68 v01** "Sus propias pruebas" (NOW Foods) · 73,67 s · Gabriel fijo en 'C'. Revisión: la revelación mostraba NOW Pets → logo de NOW Sports (anuncio 2149552745998747); "YOUR BODY'S REAL WORK…" pegado al subtítulo en 67,6 s → atleta en una marina sin texto (1793554628588555). Rayos X es un gráfico propio; "30 de 33" (berberina) sale de la guía, sin verificar.
- Copias para la web: `video-NN-vXX.mp4` (H.264 1080×1920, 2 pasadas a 1150k, AAC 128k, faststart, 10–12 MB). Desde la nube no se llega a `NXT_CLIENTES` (la computadora de Agus no comparte esa carpeta con sesiones en la nube): las publica una sesión en la computadora de Agus cuando le llegan los archivos.
- Siguen sin material: 58 v03 "confianza" y 59 v04 (26,5 s), el clip del evento fitness de TikTok.

## 2026-12-10 · Correcciones de Gabriel en la web: 57–61 (45 notas)
- Motor: sus tomas de iPhone son HDR (HLG); se leían sin convertir y salían lavadas ("el video original no tiene esos colores"). `hdr_a_sdr` en `render_verde.py` las pasa a SDR (tonemap hable después del escalado). Arregla 57 (río, trabajando, mentoría), 58 y 61 (16b y todas sus tomas .MOV).
- **61 v05** (`61/gabriel61_v05.py` + `sonido61_v03.py`, sobre la v04): gym con sus colores originales (fuera el eq de la v02) y su toma nueva IMG_2057 (se sienta y empieza) en vez del mismo gym más cerca; el aeropuerto ya no se repite con zoom (aeropuerto → Jaime en la laptop s4,5 → balcón tomando café s9,6); perfil de IG → zoom a su reel de Celsius de la grilla (`ZoomReel`), hasta que pasen el archivo del reel del link (Instagram bloqueado); "productos" entero: `armar61.py` con SUF=_v05 (la voz en off termina en medio de la "s": archivo entero + 0,12 s de esa "s" que se apaga), todo lo que sigue +0,233 s (DUR 75,367).
- **61 v06** (`61/gabriel61_v06.py`, mismos sonidos `sonido61_v03.py`): Gabriel por WhatsApp sobre el reel de 64,5 s: "El reel de Instagram toma alguna parte de este video" + "Este ya lo tienes" = **su video 47** (David Protein). 32b = el 47 en "y solo 150 calorías" (12,63-13,81 s: la barra con 0 g / 150 / 28 g, el recuadro rojo y él hablando), renderizado **sin los subtítulos del 47** (`61/c47_sin_subs.py`: el config del 47 con `SUBS = []` y DUR 14,56) para que no se crucen con los del 61, con el mismo encaje que el perfil (0,58, y=80) sobre el fondo desenfocado del perfil (`ReelEnPerfil`: el fondo del propio reel dejaba su cara grande y borrosa debajo de los subtítulos). Solo cambia 32b: se empalmaron sus 36 cuadros sobre el render de la v05 (`61/empalme61_v06.py`), sin volver a renderizar todo. Regla: cuando Gabriel dice "ya lo tienes" de un reel suyo, es uno de los videos que le editamos; se busca en las carpetas numeradas (`grep` de la frase en los configs).
- **60 v02** (`60/gabriel60_v02.py` + `plan60.py` + `sonido60_v02.py`, web v02): sin b-rolls personales (torre Eiffel, balcón, aeropuerto, París), sin "ILUSTRATIVO", ráfagas de 3 → 2; bodega de RYZE en "más rentables", compra real desde el celular (Arrae), cuatro anuncios dibujados y el ganador se lleva las ventas, formato ganador de AG1 en recuadros, el plan de 6 meses de Gabriel armándose (`plan60.py`), prueba social a pantalla completa en 41,61-44,61 (donde la marcó: "10 marcas que ya invierten…"). Revisión a 2 fps del coordinador: fuera el anuncio del "85 % / 95 %" (texto ajeno sobre el nuestro + promesas de salud) → gráfico propio de patrones; 10 % OFF subido 350 px; RYZE recortado sin la franja desenfocada.
- **57 v05** (`57/gabriel57_v05.py` + `sonido57_v05.py`, web v03): notas de Gabriel (sin ILUSTRATIVO, colores HDR, prueba social a pantalla completa en "Después de auditar", calendario de contenido propio en "sistema de contenido predecible", ofertas 3 → 2, evento de marca en "confianza", tiburones reales, "El plan de 6 meses" de Gabriel en "plan de acción") + revisión a 2 fps del coordinador: Goli recortada sin "ONE'S", gráfico propio del desconocido (en vez del hombre de Whoop con subtítulo), pelirroja de Liquid I.V. sin texto, IM8 en dos momentos sin subtítulo, clienta de AG1 en vez de Grüns, embudo y "Se ven igual de bien" sin texto propio bajo el subtítulo, fuera el río (b-roll personal). Las dos tomas de TONE con subtítulo pegado (la chica de la gomita del gancho, "by women,", y las gomitas de 25,1, "sk!nny f@t again") se limpiaron con relleno (`57/bolsa_sin_texto.py`, `57/tone_sin_texto.py`): el desenfoque dejaba leer el texto. La X de las gomitas bajó a 1538-1892 porque la cara de la chica manda el subtítulo abajo. Render entero 6 min; −14,1 LUFS.
- **58 v03** (`58/gabriel58_v03.py` + `sonido58_v03.py`, web v03): (después de la revisión: las mismas gomitas de TONE limpias, empalmadas con `_kit/empalme.py`) notas de Gabriel + revisión a 2 fps del coordinador. "confianza" (31,43-32,47) = la pareja de TONE reaccionando, recortada, sin el antes/después en bikini (política de Meta) ni su subtítulo; chica con micrófono, Create (tarjeta subida 150 px), Grüns, gorra con celular y la creadora recortados sin su texto; fuera IM8 "ONE SACHET A DAY" y el unboxing de IM8 (→ gráfico propio "Clientes nuevos" con sus "+1"); embudo más chico y arriba; "Por dentro, no." partido (tarjetas arriba, puntajes abajo, el subtítulo en la franja lisa del medio); miniaturas de los gráficos sin subtítulos ajenos. Prueba social 38,83-41,87. Pendiente: el evento fitness de TikTok en "confianza".
- **59 v04** (`59/gabriel59_v04.py` + `sonido59_v04.py`, web v03): Gabriel en pantalla desde el primer cuadro (b-rolls desde la muchacha de la bolsa blanca), las 3 señales como iconos con el número chico debajo, "La más común / impacta / engañosa" = él a cámara con el número en la esquina, "10 marcas" a cámara, margen sin la sartén, sin las "tuercas", prueba social desde "Después de auditar" (38,50). Revisión 2: texto quemado ajeno nunca junto a nuestro subtítulo (Goli y Black Friday como tarjetas con el subtítulo abajo, Electrolit / Liquid I.V. / LMNT recortados, creadoras sin subtítulos), 49,58 las 3 señales con "?" en vez de números solos. El texto de los envases (Fatty, Goli, cajas de David) bajo el subtítulo se dejó: Gabriel pidió que no se crucen los *subtítulos* de los videos, y esas tomas ya estaban en la versión que vio. Pendiente: la feria / evento fitness de TikTok en 26,5 (hoy el gráfico de estantes con "TU MARCA").

## 2026-12-09 · 61 v04 · `61/gabriel61_v04.py` + `sonido61_v02.py`
Agus sobre la v03: "sale todo muy rápido. Las palabras en el medio, después abajo, después arriba, no queda bien. Hacelo tipo más film overlays (las transiciones)… mismo subtítulo, pero en las palabras claves esa como iluminación, con esta misma fuente y este mismo color, como con Antonio y otros clientes".
- Subtítulos en un solo lugar (abajo, 1390/1415, `SUB_LUGARES = [None]`) y tarjetas normales de Gabriel: 135 → 77 tarjetas, mínimo 0,7 s y la clave 0,8 s; líneas blancas largas partidas para que ninguna baje de 79 px.
- Brillo verde en las claves (`SUB['brillo'] = 0.85`, motor nuevo: `brillo_de`, `pantalla`, `texto_con_brillo`), en "2.000 €" detrás de él (`detras(brillo=0.9)`) y en el "9" de "9 MARCAS".
- 14 film burns reales en los cambios de sección, cada uno con un whoosh suave (slow woosh / Momo alternados).
- Tarjeta de seguir arriba de los subtítulos (cy 1110).
- Con el lugar fijo, 18 tarjetas tocaban caras: se reencuadraron balcón, Jaime en la laptop, café, multitud 2 y Hotmart (recortes con la ventana más abajo), los collages pasaron a tener las fotos arriba, la cuadrícula de mentores a celdas de 540x640 en la mitad de arriba, el perfil de IG flotando (`encaje`) y "9 MARCAS" quedó como clave del subtítulo. Chequeo: 0 choques.
- Entregado: `entregas/GABRIEL_61.mp4` (75,13 s) y web `video-61-v02.mp4` (n 31, 12 MB). Render 11 min (con la pasada de caras); sonido: 24 efectos, la pista de efectos 24 dB bajo la voz, sin pitidos. Revisado a 2 fps + los 14 picos de film burn + el texto blanco sobre el logo de Create (se lee por la sombra).

## 2026-12-09 · 61 v03 · `61/gabriel61_v03.py`
- Aeropuerto, tercer encuadre: 1,3x con la cara arriba, para que "tan fácil?" vaya sobre la campera y no en el mentón (regla de Agus: el subtítulo nunca en la boca o el mentón).
- Hotmart, primera toma: Jaime centrado en el escenario rojo (s0,4-0,95 del clip, cámara lenta, antes del corte) con su subtítulo quemado desenfocado; el recorte de la v02 le cortaba la cabeza abajo.

## 2026-12-09 · 61 v02 (revisión de la v01 a 2 fps) · `61/gabriel61_v02.py`, mismos sonidos (`sonido61_v01.py`)
- Aeropuerto (24): solo el tramo en que sonríe (0,3-1,2 s del clip), en 3 encuadres (normal, 1,35x, 1,7x). Cruza con el 60, que usa s0,6.
- Segundo momento con otro encuadre: multinacional, gym (más claro y menos azul), avión (la punta del ala), mentoría (las manos), café.
- Llamada (21c) en un momento quieto; Hotmart (26) recortado arriba, sin sus subtítulos ni el zócalo; Jaime 1 con la zona desenfocada en y 780-1180.
- Logo de Create subido 420 px; Grüns recortado abajo (texto legal de la FDA); gomitas gigantes sin el "LIVE"; primer plano sin la "S" de "Sweet tooth".

## 2026-12-09 · Video 61 v01 · "Video personal 1" (la historia de Gabriel) · B-roll con voz en off
- Crudo `scratchpad/v61/armar61.py`: gancho 01-02 + voz en off (tomas 3-35; ya venía sin pausas, no se cortó) + 36 + 37-38 = 75,13 s, cada parte a -16 LUFS.
- Gancho y cierre: sus tomas 4K alternando plano normal / más cerca (recortes sin pérdida); "2.000 €" detrás de él; tarjeta de seguir en "Sígueme".
- Tomas 3-35: imagen nueva cada <= 1,5 s, a la palabra; collages (`Collage` del config: fotos con borde y sombra que entran de a una) y los 4 mentores en cuadrícula (`Cuadricula`) + "9 MARCAS".
- Anuncios (Grüns, Amorasana, Pure, Create): solo producto; textos de oferta y "GLP-1" desenfocados o fuera del recorte.
- Subtítulos de 3 palabras como máximo (guía del 61): con su ritmo (~4,2 palabras/s) el mínimo de lectura quedó en 0,45 s (0,5 la clave). "ni yo" en "porque ni yo lo tenía claro" (whisper oye "yo").
- Caras: 55 tarjetas movidas, 4 sin lugar (rozan una foto del niño, a Jaime en la laptop, una miniatura del perfil de IG y el arranque de "Sígueme"). Sonidos: receta 3 (16 pedidos, 15 quedan).
- Visto en la hoja a 2 fps, para una v02 si hace falta: "Ayudar a" cae encima del logo de Create (34a: `subir=420` al clip); en la 24 (selfie en el aeropuerto) se le ve la boca moverse; del subtítulo propio de Jaime 1 (13b) queda legible "inteligencia" (agrandar la zona).

## 2026-12-09 · Video 60 v01 + sonidos nuevos del 57, 58 y 59 (receta 3)

- 60 v01 entregado (`GABRIEL_60.mp4`, web `video-60-v01.mp4`, n 30): palabras grandes detrás de Gabriel, gráficos 3D propios, clips y anuncios que no usan 57–59, 20 efectos de sonido.
- Pedido de Agus: "variar los sonidos y hacerlos un poco más bajos… que no sean tan invasivos". Receta 3 en `_kit/sonido_verde.py`: 7 dB más bajo que la receta del 31, nunca dos efectos a menos de 0,9 s, nunca el mismo archivo dos veces seguidas.
- 57, 58 y 59 remezclados con la receta 3 sobre la misma imagen (sin volver a renderizar): `GABRIEL_57/58/59_correccion.mp4` y web `video-57/58/59-v02.mp4`.
- Ojo para el 61: en "14 - Evento Madrid 1" el que expone no parece Gabriel; "32 - Perfil de Instagram" choca con los subtítulos.

## 2026-12-09 · 57 v04 y 58 v02 (feedback de Agus)

- Fuera la toma de Gabriel en el gimnasio en "miedo de que se caiga": 57 → de noche frente a sus pantallas + primer plano pensativo junto al río; 58 → serio mirando la laptop + acercamiento a su cara preocupada.
- Tomas propias de Gabriel distintas entre 57 y 58 en todas las posiciones (videollamada, pantallas de noche, mentoría, infografía, consultoría con trípode).
- Cierre nuevo `cta3d` (`_kit/cta3d.py`): botón verde con volumen que entra en perspectiva (~62°) con rebote, brillo, cursor tipo Mac con estela que lo hunde, doble onda y destello, vuelta a "✓ Agendado" con partículas.

## 2026-12-09 · Video 59 · tercer ángulo del mismo anuncio (referencia: Biblioteca 885282951248557, Felipe Vergara)
- v03 (nueva referencia de Agus: el anuncio de Felipe Vergara en video): 10 íconos 3D propios sobre Gabriel (Ads, alertas por señal, %, carrito, frasco, lupa, reloj), tarjeta tecno "SEÑALES" en hexágono, feed de anuncios que se desplaza en "más de 120 marcas", `cta3d` con mano que toca. Antes de entregar se cambió un clip con primer plano bajo el subtítulo (por la toma de Amorasana de la carpeta del 61, 0,6 s) y un clip con bikinis y "after turning 40" en "No pruebas variaciones" (ahora Clear Protein+ en tres versiones).

- Carpeta "Video 59": Hook1 y Video2 nuevos ("Mis anuncios llegan a todo el mundo, menos a la gente que sí puede comprar…"); el resto = cuerpo del 57 (orden: la más común, la que impacta, la más engañosa).
- No se pudo ver el video de la referencia: Facebook lo sirve desde `video-iad6-1` / `video-iad3-1` / `video-iad3-2.xx.fbcdn.net` y la red de la sesión los bloquea (el servicio de entornos rechazó agregarlos). Se armó con lo que muestra la Biblioteca (cabeza parlante frente a micrófono, subtítulos cortos al centro del pecho, botón "Registrarse").
- v01 (55,9 s): Gabriel a cámara manda con golpes de zoom; apoyos a pantalla completa (los gráficos en tarjeta); 56 tomas; 6 film burns; `tarjeta_agenda`. Antes de entregar: se sacó una presentadora repetida, un anuncio con "Black Friday 30% OFF + código" y se desenfocó "Bryan Johnson's".
- Pendiente: si Agus manda la grabación de la referencia, ajustar el formato.
- v02 (feedback "el hook está atrasado… más variado"): el gancho no estaba desfasado: sobraban 0,45 s al arranque y whisper adelantaba las palabras → recorte por energía del audio, habla desde el primer cuadro. Ningún clip ni gráfico del 57/58: números gigantes 1-2-3 de colores, círculos 1-2-3, film burns distintos, b-roll de otras marcas. "Miedo de que se caiga": "06 - Trabajando multinacional" (laptop, mano al cuello). Cierre `cta3d`. Desenfocados: subtítulos en inglés de 3 clips y "Goodbye Creatine Belly, Hello Toned Abs".

## 2026-12-09 · Video 58 · variante del 57 con la segunda referencia (sin pantalla dividida)

- Carpeta "Video 58": Hook1 y Video2 nuevos ("si cada vez que tus ventas bajan, tu agencia te dice que hay que subir el presupuesto…"); Video3–13 = los mismos archivos del 57, en otro orden ("La que impacta" segunda, "La más común" tercera). Se le avisó a Agus.
- v01 (55,5 s, ~22 min de trabajo): 22 tomas `GABZ`, 13 en "tarjeta" (clase `Carta` en el config: apoyo en tarjeta redondeada sobre copia desenfocada y oscura), el resto apoyo a pantalla completa; 57 tomas, promedio 0,97 s; 6 film burns; `tarjeta_agenda`. Reutiliza los segundos de anuncios del 57 (se va a notar parecido). Versión web en `scratchpad/web_subir/nuevos/video-58-v01.mp4`.

## 2026-12-09 · Video 57 · ESTILO NUEVO, dinámico (referencia de Agus)

Agus mandó un reel de referencia (cafeteras de lujo: hablado a cámara con acercamientos en cada frase y apoyos cada 1–3 s en tres formatos) y pidió para el 57: "solo imágenes de apoyo (no habla de cifras), más impactos, cortes más rápidos, dinamismo dopamínico full".
- Crudo: carpeta de Drive "Video 57" (Hook1 + Video2–13, sin pantalla verde, Gabriel en jardines de París; Video9 = Video10). Unidos y sin pausas en `scratchpad/v57/dl/crudo57.mp4`. Es un anuncio de su consultora ("3 señales… da click y agenda"). Sin guía en el documento.
- v02 (52,2 s): 52 tomas, un cambio en pantalla cada 0,68 s, nunca más de 1,67 s sin cambio. Vistas `GABZ` (Gabriel a pantalla completa con golpes de zoom), `DIV`, `BUR` (apoyo a pantalla completa con Gabriel en burbuja) y apoyo solo. X rojas, cliente que pasa a gris, gráficos simples. Cierre "agenda" con la nueva `tarjeta_agenda` (calendario → "✓ Agendado").
- v01 se devolvió antes de entregar por desenfoques grandes (media pantalla borrosa en "nadie compró un suplemento"): ninguna zona desenfocada pasa del ~7 % del cuadro.
- v03 (feedback de Agus): sin cajas negras; subtítulos a la altura del pecho en los zooms y corridos solos cuando hay una cara (detector `_kit/caras.py`, `salida/caras.log`); burbuja centrada en su cara y del mismo tamaño; 6 film burns de Agus en los cambios de sección con whoosh de Naza.
- Usa 6 tomas propias de Gabriel de la carpeta del 61 (llamada, preocupado, laptop, consultoría, mentoría, infografía "Rayos X"): se le preguntó a Agus si se dejan o se guardan para el 61.

## 2026-11-30 · Correcciones de Gabriel en la web, 47–56 (de a 2)

- **Arrae** (carpeta 48, lugar "Video 48") v02: la costilla pasó a dos tomas, un hombre tosiendo (anuncio sobre asma de la Biblioteca, ILUSTRATIVA) y una radiografía real de costillas rotas (Commons, CC BY-SA) con la fractura en rojo. Cierre "Sígueme" con `tarjeta_seguir` en cy 290 y el logo de Arrae subido a cy 105, para no tapar las caras de los fundadores.
- **LMNT** (carpeta 49, lugar "Video 49") v05: botella real de Coca-Cola (Commons) que entra en la caja fuerte y la puerta se cierra en "Coca-Cola"; cierre "Compártelo" sin perfil, con la nueva `tarjeta_compartir` (avión de Enviar → "✓ Enviado").
- **Cymbiotika** (carpeta 50, lugar "Video 47") v02: 8 notas. Hospital (anuncio de clínica, ILUSTRATIVA) en vez de la tarjeta de Fortune; foto real de Durana y Shahab (Inc) con "Padres de dos hijas" (no hay foto pública con las hijas; tampoco del papá/abuelo: quedaron los gráficos, como permitió Gabriel); anuncio con sobres en vez del "?"; el producto en vez del yogur; los 3 famosos entrando uno tras otro; frascos a medio terminar en el estante en vez de la cocina; `tarjeta_seguir` en "Sígueme".
- **RYZE** (carpeta 52, lugar "Video 52") v03: sin el emoji del cerdo en el gráfico de los ahorros; sin tarjeta al final (no hay llamado).
- **Jolie** (carpeta 51, lugar "Video 51") v02: video real de Ryan Babenzien (reel público del podcast Unfinished Biz, por su embed); GREATS (anuncio real con el logo) → Steve Madden (anuncio de su tienda) en vez del boceto; 23 anuncios nuevos de Jolie para que ninguna persona se repita; "Envíale este video" con `tarjeta_compartir`.
- **Fatty15** (carpeta 53, lugar "Video 54") v02: abre con Stephanie (su única foto pública, usada una sola vez); delfín "Sano" vs "Envejecido" con bastón; foto nueva de Eric de uniforme con su hijo (post de Fatty15, Día de los Veteranos); etiquetas debajo de las caras; "Compártelo" con `tarjeta_compartir`. No hay más fotos/videos de Stephanie accesibles (prensa bloqueada, ningún anuncio con ella).
- **Whoop** (carpeta 54, lugar "Video 53") v02: gancho sin la pulsera (arranca con los 3 famosos); videos de los 3: LeBron (Nike "Athletes Salute Kobe", Commons CC BY), Cristiano (Real Madrid, Commons CC BY), Niall (anuncio de la Biblioteca); tarjeta de seguir con la foto real, en cy 600.
- **Climatic** (carpeta 55, lugar "Video 55") v02: el llamado es mandarlo → `tarjeta_compartir` en vez de su perfil.
- **Poppi** (carpeta 56, lugar "Video 56") v02: única nota, la foto real de Instagram en la tarjeta de seguir.
- **David Protein** (carpeta 47, lugar "Video 50" de la web) v03: única nota, la foto real de Instagram en la tarjeta de seguir.

## 2026-11-29 · Tanda 3: videos 47 a 56 (v01) · de a 4, uno por agente

Crudos en Drive (carpeta "Vídeos crudos tanda 3", id `1B8n1NRwQoXzUqmgMAq7l3yrK4y2UOHxa`). Guías del documento del 29/11 (`scratchpad/guia_29nov.txt`). 55 y 56 van en pantalla dividida.
- **47** David Protein, "Demostrar que tiene razón" (81,4 s). 15 anuncios de David, el post del bacalao, Entrepreneur y Fortune en tarjeta, fotos de Rahal (Wikimedia). Encuesta de X (pide sesión) como gráfico con los datos de la guía; "+14.000 %" sin cifra (Inc bloqueado). Antes de entregar se cambiaron ~5 s de capturas de texto de anuncios por anuncios en español en video con la etiqueta "La mejor fórmula". Marca oculta hasta 57,6 s. v02 (la entregada): tarjeta "Seguir → Siguiendo" en el cierre (pedido de Agus).
- **48** Arrae (72,5 s). Página real de Arrae en la Biblioteca: 108401623899597 (la primera búsqueda daba una marca de almohadas). Forbes Argentina (US$100 M) en tarjeta; contadores de ventas por mes (solo se ve la cifra de la barra que cuenta, para que no se pisen); gráficos largos cortados con un anuncio en el medio (≤ 3,3 s seguidos). Smart Marketer, The Zoe Report y arrae.com bloqueados: "#1 en TikTok Shop" como gráfico con fuente.
- **49** LMNT, "La receta regalada" (66,0 s). Se rehízo antes de entregar (v02): la v01 abría con una captura de texto y tenía ~30 s de páginas. Quedó: gancho en video (sobre vaciándose + guía casera en el celular del cofundador), 3 tarjetas de texto (receta en gramos, "too high in sugar", Sherwood US$206 M) = 7,4 s, el resto anuncios de LMNT con el logo desenfocado solo en su zona hasta 32,9 s. Wikimedia con 429 toda la sesión y res.cloudinary.com bloqueado: nevera y bóveda de Coca-Cola como gráficos. v03: "Sígueme 👇" en el cierre; v04 (la entregada): tarjeta "Seguir → Siguiendo" con su foto en el cierre (pedido de Agus).
- **51** Jolie, "Al lado de qué te ponen" (72,7 s). 18 videos de la página de Jolie; cada toma muestra lo que dice (ducha, crema, piel seca, plomería, ruleros, caja, filtro). Ráfaga de 8 cortes de 0,5 s. Marca oculta hasta 40,8 s. Sin tarjetas de texto (Shopify, Modern Retail, Marketing Brew y jolieskinco.com con 403): cifras con contadores. Commons 429: Nueva York y Greats → Steve Madden como gráficos. Cierre con `tarjeta_seguir`.
- **52** RYZE, "Antes que los clientes, la familia" (70,6 s). Anuncios de RYZE que muestran cada frase (café, hongos, renunció, depósito, regalos); fotos de Rashad Hossain y Andrée Werner de Forbes Argentina; 3 tarjetas de Forbes Argentina (6,6 s). Marca oculta hasta 43,6 s. Grupo de Facebook (pide sesión) con un video y etiqueta. Kraft Heinz y Maxwell House bloqueados: etiqueta y lata genérica. Cierre con `tarjeta_seguir` sobre la última frase (el crudo no tiene llamado).
- **53** Fatty15, "La historia que nadie puede copiar" (73,9 s). Fotos oficiales de la Marina de EE.UU. (Commons, dominio público) donde nombra delfines, San Diego, pescado; foto real de Stephanie y Eric Venn-Watson; 3 tarjetas de NutraIngredients (6,6 s); contadores ~100 delfines, 3 años, +10 años. Marca oculta hasta 37,3 s (a los 3 s se lee el lema "Fatty acids to the rescue", sin el nombre). nature.com, tufts.edu, dvidshub.net y fatty15.com bloqueados. Cierre con `tarjeta_seguir` en "Compártelo".
- **54** Whoop, "Lo que decides no tener" (64,8 s). Gancho con la pulsera en la playa + fotos de LeBron, Cristiano y Niall Horan cuando los nombra; anuncios de Whoop por frase ("sin hora / sin pantalla / sin notificaciones / sin pasos" sumándose); 3 tarjetas de Yahoo Finance (7,1 s); Will Ahmed de la entrevista de Yahoo; contadores 2,5 M miembros, 83 %, US$10.100 M. Marca oculta hasta 31,5 s. TechCrunch y whoop.com sin respuesta: la cita "Si tiene pantalla, es un reloj" como texto con fuente. Cierre con `tarjeta_seguir` en "Sígueme".
- **55** Climatic, "El vape saludable" (72,4 s). PRIMERO EN PANTALLA DIVIDIDA: el crudo no es de pantalla verde (Gabriel en su cuarto con la tele). Layout `DIV` (video de la marca en una mitad, Gabriel tal cual en la otra, línea blanca, subtítulos sobre la línea), `GAB` y pantalla completa para la revelación. Anuncios de Climatic por frase (inhalador, menta y eucalipto, clubes de corredores), humo de Nueva York 2023, Glossy en tarjeta, contadores US$67→95 y +US$10 M. Marca oculta hasta "La marca se llama Climatic". Cierre con `tarjeta_seguir`.
- **56** Poppi, "Ya no se llama Mother" (86,5 s). Pantalla dividida como el 55 (`DIV_CRUDO_Y = 430`, `ClipPanel` en el config): se turnan video arriba / Gabriel arriba / pantalla completa, nunca de una dividida a la otra sin una completa en el medio. Shark Tank solo en YouTube: tiburones de anuncios de marcas que pasaron por el programa, marcados IMAGEN ILUSTRATIVA. Fotos reales de Allison Ellsworth (Fortune, Entrepreneur) y Rohan Oza (Yahoo Finance); 2 tarjetas (Fortune, Entrepreneur). Marca oculta hasta 50,6 s. Contadores US$400.000, 25 %, US$1.950 M. Cierre con `tarjeta_seguir` en "y sígueme".
- **50** Cymbiotika, "El frasco a medio terminar" (74,8 s). Marca oculta hasta 47,1 s (solo se desenfoca el logo o la franja del texto de cada anuncio). Fortune en tarjeta con 3 marcas rojas; US$3 M en 90 días como contador (Beauty Independent bloquea bots). Sin foto familiar ni entrevista de Durana (solo YouTube): gráficos simples. Se pidió permiso para cymbiotika.com y stream.mux.com (aprobado). Aviso: más gráficos de lo normal entre 5 y 22 s porque casi todos los anuncios muestran el logo en el sobre.

## 2026-11-24 · 45 v02 (9 notas) y 46 v02 (1 nota) de Gabriel en la web

- **45:** todo a pantalla completa y en video: góndola de supermercado (anuncio de Mondelēz) en "300 tiendas"; Ollie hablando a cámara (su anuncio 985135284619460, único video que existe de él: 360×640, se ve algo blando) en "Ollie Puddick", "anuncios" y "contando su historia"; bomberos y surf de Wikimedia Commons; "dejó su trabajo de bombero" con un clip de Commons de un bombero poniéndose el equipo **pasado al revés** (no hay video libre de alguien sacándoselo): avisar.
- **46:** las cuatro tarjetas de Entrepreneur (15–21 s) pasaron a videos de Liquid I.V.; quedan solo dos tarjetas de texto (colaboración pagada y US$1.000 M). Mosaicos a pantalla completa. No existe video del equipo de Liquid I.V. hablando con clientes: van clientes y creadores usando el producto.

## 2026-11-24 · 42 y 43 aprobados por Gabriel · 44 v02 (9 notas en la web)

- 22,9 logo de baja calidad → video de la marca (Full Day, frascos); gomitas, cápsulas y melena de león también en video.
- 34,2 Flor Raggi y Pía Slapka → sus fotos de Wikimedia Commons, con su nombre. 35,6 "ser más reconocidos" → gráfico de seguidores que suben.
- 43 / 56,1 / 66,8 videos repetidos → otros momentos y otros anuncios (había tres ids que eran la misma pieza "10% OFF").
- 47,3 y 53,8 sin extractos de iProfesional → videos (escritorio, el frasco en la mano con contador "hasta 50% más"); el rótulo con promesa del anuncio se desenfoca solo en su franja.
- Todo a pantalla completa (fotos de los fundadores y de prensa sin recuadro), tarjetas sobre fondo nítido.

## 2026-11-24 · 41 v02: correcciones de Gabriel en la web (8 notas)

- Todos los videos a pantalla completa (el video corporativo de Danone iba en recuadro arriba con el resto desenfocado): recorte 9:16 por escena; foto de Ozempic a pantalla completa; tarjetas de prensa sobre fondo nítido.
- 1,6 s "comer menos": hombre con un plato chico (anuncio de Huel sin marca visible). 0–1 s: familia comiendo (anuncio de Activia).
- 4 s Danone: logo de Danone grande (cierre de su video corporativo) y después yogur.
- 6,2 s "todo borroso": videos nítidos de Huel; solo se desenfocan el rótulo "Huel saves", las letras de la bolsa y el rótulo "he eats Huel…".

## 2026-11-24 · Videos 41 a 46 (nueva tanda, v01) · armados en paralelo, uno por agente

Crudos en Drive (carpetas "41." a "46." de Gabriel). Guías del documento actualizado (exportado a `scratchpad/guia_24nov.txt`). Todos con las reglas del feedback del 38–40: hook con videos, Gabriel se mueve, final con la voz, gráficos ≤ ~4 s, contadores de plata, marcas medidas con 0 avisos. En la revisión antes de entregar se devolvieron el 41 y el 44 (gráficos chicos con mucho blanco, prensa en letra chica o en franja sobre blanco, un anuncio repetido 4 veces): de ahí salieron las reglas "gráficos grandes", "prensa como tarjeta" y "cada video una vez".
- **41** Huel / Danone (71,0 s). Ozempic de Wikimedia; supermercados, Londres y "duerme" con escenas del video corporativo de Danone; las £80k de The Grocer (anti-bots) como contador con fuente; botón "Seguir" dibujado sobre la captura real del perfil.
- **42** La trampa del descuento, Huel + Extra Life (58,5 s). La página de prueba de Huel ya no regala el shaker: se prueba con anuncios de Huel ("Free shaker with your first order", "Free T-shirt and shaker"). Sin precios.
- **43** Dirtea vs Let Loose (71,9 s). Emails de las imágenes que pasó Gabriel (carpeta "Referencias email - Let Loose y Dirtea", id `1lOvmuhL11dW4jIlDH-1iP9Yev2Vk-reO`; el link venía con I/l cambiadas). Dirtea solo recortes, sin la presentadora. The Grocer y el video de la agencia de Let Loose (YouTube) no se pudieron: gráficos con contador y "según su agencia". Frases digestivas desenfocadas.
- **44** Bloom Life (68,0 s). Forbes e iProfesional recapturados a ancho de celular (`scratchpad/v44/frase_movil.js`) y en tarjeta. Sin posteos reales de Flor Raggi / Pía Slapka (Instagram pide sesión): sus nombres marcados en Forbes.
- **45** Innerbloom (79,2 s). Fotos de bomberos de Nueva Zelanda (Wikimedia), Ollie de Our Place Magazine y de sus anuncios; podcasts Foodpreneur y Beyond the Surface marcados; anuncio con @olliepuddick.
- **46** Creadores que se quedan, Liquid I.V. + Bloom (77,9 s). Entrevista de Entrepreneur en tarjetas; Bloom solo tenía 2 videos activos (página 655412221523654), algunas escenas se repiten.
- Ninguno pudo mostrar el perfil de Gabriel con "Seguir" real (Instagram sin sesión).

## 2026-11-23 · 40 v03: correcciones de Gabriel por WhatsApp (10 capturas)

Todo lo que eran imágenes pasó a video (84,53 s). 0–3 s: fábrica de suplementos (BPW LAB) + cinta de galletas (oreo.com); 3–5 s: galletas en la mano (oreo.com); 12–15 s: fábrica + "Months of research & development" (anuncio de Mondelēz, primer Oreo violeta); 15–19 s: chica comiendo Chips Ahoy y con Sour Patch Kids (anuncio de Mondelēz); 19–22 s: comiendo Oreo + anuncio oficial; 22–25 s: galleta en leche (oreo.com); 34 s: anuncio de Ghost con el logo encima; 35–37 s: empleado de Mondelēz entre sus marcas en la tienda; 47–49 s: anuncio de Ghost.
- Dónde salió el material: la Biblioteca de Anuncios por página (Mondelēz 106000626118914, BPW LAB 538443872694494, Nutracap 754378371377950, Ghost 357038457504023 con PAIS=AU) y los videos de oreo.com (videos.ctfassets.net). Sour Patch Kids no tiene videos propios en su web.

## 2026-11-23 · Feedback de Gabriel en la web de revisión (38, 39 y 40) → 38 v03, 39 v02, 40 v02

Leído del Apps Script (`?entrega=gabriel`). Aplicado tal cual:
- **Los tres**: Gabriel cambia de lugar toma a toma (izquierda / derecha / centro; antes iba fijo al centro) y el video termina con su voz (sin la cola de 0,9 s).
- **38 v03** (67,4 s): 37,9 s "variar el diseño del gráfico, que no quede simplemente tachar la palabra" → gráfico nuevo: los tres tarros ("¿Qué tomar?") pasan a una clienta con Glow Up / Detox / Renueva ("¿Qué mejorar?").
- **39 v02** (84,53 s): hook 0–6 s con ráfaga de videos (Grüns, Create, Blueprint, Goli, ~1,5 s cada uno); 32,3 s lluvia de billetes sobre el gráfico de Unilever; 69,96–77,92 s anuncios reales de estilo de vida (Create, Goli) y de producto (Grüns, Blueprint) con "Estilo de vida → Marketing" / "Resuelve un problema → Producto" en vez del gráfico. **No se pudo**: video de Bio.me en 7,5 s (no tiene anuncios activos en la Biblioteca ni videos en su sitio): sigue la foto de su página.
- **40 v02** (84,53 s): fotos de un fisicoculturista y de un piloto (Wikimedia Commons) en "fisicoculturista" / "instructor de vuelo"; cortes rápidos de gente entrenando en "suplementos deportivos"; video de la fruta con que se hace un sabor (trycreate.co) en "dejar de inventar sabores" (no hay video de una fábrica de suplementos: avisar); anuncios de Ghost intercalados con los gráficos de 52–78 s (ninguna racha de gráfico de más de ~3,5 s).

## 2026-11-23 · Video 40 "Lo prestado se devuelve" (Ghost) · pantalla verde, historia de una marca

- **v01** (85,43 s; sin feedback todavía). Guía (VIDEO 40) + lo que Gabriel siempre corrige. Gabriel fijo abajo al centro. La marca se revela en "Les estoy hablando de Ghost" (34,94 s): antes, en las fotos de producto el logo de Ghost va desenfocado por zonas o queda fuera de cuadro, y en el comunicado de Keurig Dr Pepper cada "GHOST" va tapado (rectángulos medidos de todas las apariciones).
  - Marcas rojas: 8, todas medidas, 0 avisos: "OREO" en el tarro (por píxeles), "$990 million" y "60%" en el comunicado de KDP, Oreo en la página de marcas de Mondelēz, "lawsuit" en NutraIngredients, "come to an end" en Stack3d, "Applied Nutrition…" y "announced a collaboration with Mondelez" en Yahoo Finance.
  - Material: los productos Ghost × Sour Patch Kids / Swedish Fish / Oreo ya no están en la tienda de Ghost: las fotos oficiales salen de las notas de Stack3d. Logo de Ghost del SVG de su sitio. Un sabor propio (Legend Blue Raspberry) de su tienda.
  - Cambios respecto de la guía, para avisar: (1) la portada no vuelve al final (regla de Gabriel): el cierre es una clienta con Ghost (blog de Ghost) y un anuncio de Ghost con personas; (2) no hay foto verificada de los fundadores → gráfico "2016 · 2 amigos · Fisicoculturista · Instructor de vuelo"; (3) sin comercial de Oreo (no se baja de YouTube) → la galleta de la foto oficial; (4) Mercado Libre pide iniciar sesión y Amazon bloquea bots → gráficos propios para la farmacia / marketplace; (5) los anuncios activos de Ghost son de ropa: no hay clip de gente tomando Ghost; (6) el titular de NutraIngredients cambió a "Truce reached after Mondelēz haunts GHOST with lawsuit" (la guía dice "Agreement… with suit"): se subraya "lawsuit".
  - Gabriel dice "Amazon o Mercado Libre" (la guía decía "farmacia o Mercado Libre"): los gráficos siguen lo que dice él. La transcripción repetía "Te leo en los comentarios" al final: se descartó la repetición.

## 2026-11-23 · Video 39 "¿Compras el producto o el marketing?" · pantalla verde, veredictos (5 marcas)

- **v01** (85,43 s; sin feedback todavía). Guía (VIDEO 39) + todo lo que Gabriel fue corrigiendo: Gabriel fijo abajo al centro; portada grande con los cinco productos en cuadrícula (Bio.me, Grüns, Create, Blueprint, Goli) y título "¿Producto o marketing? 🤔"; al nombrar cada marca, su logo y debajo MARKETING o PRODUCTO, igual de tamaño y color para las cinco; cierre con personas tomando Blueprint y comiendo Grüns, con cola.
  - **La guía pedía repetir la cuadrícula de la portada en la toma 25 y en el cierre**: no se repite (regla de Gabriel). En la 25 van los cinco veredictos en fila y el cierre es con personas usando los productos. Avisarle.
  - Marcas rojas: 19, todas medidas (página, `FRASES`, o por píxeles), 0 avisos en `revisar_marcas.py`, y cada recorte leído contra el subtítulo. Se corrigió antes de entregar el recuadro de "fiber supplements" (el json de la captura estaba corrido 32 px) y el de las dosis de Blueprint (bajaba hasta los subtítulos: ahora marca las 6 primeras dosis).
  - Material: Biblioteca de Anuncios de Grüns (15 videos), Blueprint (29) y Goli (26); Create no tiene anuncios activos que cargaran: van los videos oficiales de trycreate.co. Páginas: bio.me (inicio, tienda, Kids, GLP-1, Lemonade), gruns.co (inicio, producto y suscripción), trycreate.co, blueprint (inicio, ficha del Longevity Mix, certificados), goli.com. Prensa: fallo de NAD (bbbprograms.org) y NutraIngredients ("Goli acquired after securing stay of bankruptcy").
  - Lo que no se pudo: la nota de Beauty Independent sobre Unilever y la de Fast Company sobre los US$400 M tienen verificación anti-bots → gráficos propios con "Fuente: …". Las demandas de Goli se muestran con el fallo de NAD (es lo que pide la guía como alternativa).
  - Regla 12: las páginas de producto de Bio.me van como panel (foto, título, precio; sin la lista de beneficios), la ficha de Blueprint solo con nombres y dosis, la bolsa de Grüns sin el panel de beneficios, y se sacó un anuncio de Blueprint cuyo texto decía "mental energy". No aparece Ozempic (ni plumas ni cajas): solo la palabra en el subtítulo, porque Gabriel la dice.
  - Subtítulos: la transcripción dice "Biomi", "Grooms", "Ocean Peak", "Keratina" y "Brian": se escribió Bio.me, Grüns, Ozempic, creatina y Bryan.

## 2026-11-23 · Video 38 "La estrategia del «No lo compres» de Mumu" · pantalla verde, una marca

- **v02** (68,3 s). Agus: "cuando marcas algo en rojo, que sea lo que dice, porque hay veces que marcas las cosas erróneas… que no vuelva a pasar". En la v01 había tres marcas mal: los recuadros de los tres momentos del Kit Glow Up estaban corridos (estimados a ojo), el del 15 % quedaba tapado por el texto de descuentos y el subrayado de "Kit Glow Up/Detox/Renueva" caía sobre el precio. Ahora todas salen de rectángulos medidos en la página, y `kit/revisar_marcas.py` las revisó una por una: 20 marcas, 0 avisos.

- **v01** (68,3 s; sin feedback todavía). Hecho con la guía (VIDEO 38) + la lista "lo que Gabriel siempre corrige". Gabriel fijo abajo al centro. Portada: el anuncio real «No lo compres» (video de la creadora) con el título arriba. El cierre NO repite la portada (va una clienta tomando su batido) y ninguna imagen se repite.
  - Material: 30 anuncios de la Biblioteca (página 104587134270614; en la vista "todos los países" la Biblioteca respondía vacía, con el filtro **Colombia** sí: "~100 results"); mumucol.com: colección de kits (AHORRA 15/18/25 %), Kit Glow Up, Detox y Renueva, y la página de suscripción Close Friends.
  - Lo que se ocultó por la regla 12: el Kit Desinflama y Fluye (sacado de la grilla de kits), las fotos de clientas del bloque de resultados de la página de suscripción, los testimonios de peso de la colección, el banner "pague 2 lleve 3 + mixer" y el número de clientas.
  - Diferencias con la guía, para avisar: Gabriel dice "más de 50 anuncios" y la Biblioteca (Colombia) muestra "~100". En la página del Kit Glow Up no aparece el bloque "Suscríbete y ahorra 15 %" ni la frecuencia: lo mensual se marca en la página de suscripción ("débito automático mensual"). La lista de "Mejores amigos" de Instagram (toma 25) no se grabó en un celular: es un gráfico propio con esa estética, sin nombres ni fotos de personas. No hay anuncio que diga "un minuto cada uno": va una clienta con su batido y el texto "1 minuto cada uno".
  - Subtítulos: Gabriel dice "que te elíjate" y "pesadades": se escribió "que te elija" y "pesadez".

## 2026-11-21 · Corrección de Gabriel sobre la portada del 37 (Lemme vs IM8) → v05

- Captura con un círculo sobre el hueco debajo de las fotos: "Y en este creo que queda un espacio gigante aquí, me gusta las fotos y todo el resto, solo creo que ahí se está perdiendo lo llamativo de la primera imagen y queda todo bien apretado arriba."
- **v05** (72,15 s): las fotos de los fundadores pasan de 500×430 a 520×900 y llenan desde el título hasta la cabeza de Gabriel; el logo de cada marca va abajo de su foto y el "VS" entre las dos caras. La foto de Beckham ahora sale de la página de IM8 en alta resolución (la de 692 px se veía blanda al agrandarla). El resto, igual que la v04.
- Agus: "el cliente suele pedir muchos detalles… cada vez que mandamos un video acordate que va a mandar una corrección". Quedó en SKILL.md la lista "lo que él siempre corrige" para pasarla antes de cada entrega.
- **Pendiente de revisar con ese criterio**: la portada del 35 (Liquid I.V. vs Electrolit) tiene el mismo armado viejo (productos chicos arriba, hueco debajo) y repite la portada a mitad del video. Gabriel dijo que el 35 "está brutal" salvo la última toma, así que no se tocó.

## 2026-11-21 · Corrección de Gabriel sobre el 35 (Liquid I.V. vs Electrolit) → v02

- Texto que pasó Agus: "El 35 está brutal, solo la última toma no me gusta porque es la misma del inicio, pondría de pronto algo más visual y no solo el producto, alguien tomándolos o algo así."
- **v02** (75,1 s): el cierre ya no repite la portada. Van cuatro videos reales, recortados en cuadrado y lado a lado: Liquid I.V. (el sobre cae en la botella → gente tomándolo) y Electrolit (brindis y corredor tomando → jugador de Cruz Azul tomando). Además, cierre con cola y receta 2 de sonido. La pantalla dividida a mitad del video (toma 16) quedó igual: pidió cambiar solo la última.
- Regla que confirma (ya van dos videos): **el cierre nunca repite la imagen del inicio**; va video de personas usando el producto, no el producto solo.

## 2026-11-21 · Correcciones de Gabriel (WhatsApp, capturas que pasó Agus)

- **AG1 (33) → v04** (59,0 s). Él lo llamó "35". (1) Segundo 21: después de la captura de la Biblioteca va el video real de la creadora (anuncio 1124980317094382) en vez de otra captura. (2) Clip de podcast: no se encontró ninguno en la Biblioteca (la búsqueda por "podcast", "Huberman", "episode" no devolvió anuncios) y no se baja de YouTube; quedó el gráfico, como él aceptó ("si no, igual está bien así"). Además: cierre con cola y receta 2 de sonido.
- **Lemme vs IM8 (37) → v03** (72,15 s). Él lo llamó "38". (1) Portada con los fundadores: cuadro del video oficial de Lemme con su fundadora en la tienda + foto oficial de Beckham con IM8, cada uno con el logo de su marca. (2) "Sino de 3": anuncio "The Beckham Stack · Quarterly subscription" con el recuadro en "Quarterly subscription". (3) "Esos lives": video de una creadora que nombra TikTok ("You HAVE to try TikTok's viral debloating product") y otra creadora, en vez de la grilla. (4) "Dos marcas muy exitosas" y (5) el cierre: videos de las dos marcas lado a lado; la portada ya no se repite. Los videos de Lemme salen de lemmelive.com (portada y página de embajadoras): no son los lives de TikTok.
- Sin feedback todavía sobre estas versiones.
- **Lemme vs IM8 (37) → v04** (72,15 s), pasada final pedida por Agus ("hazle una pasada final para entregarlo"). Mismas cinco correcciones de Gabriel; se pulió: (1) en el cierre, la mitad de IM8 es ahora un anuncio con tomas limpias del producto (el anterior traía su propio texto detrás de "Te leo en los comentarios"); (2) en "les dio acciones" la frase "We're not ambassadors. We're co-owners." se ve entera y con subrayado (antes salía cortada), precedida por la tarjeta de Inter Miami; (3) el video de la creadora que nombra TikTok sube para que su texto no quede detrás de Gabriel.

## 2026-11-21 · Video 37 "Lemme vs IM8: ¿quién tiene mejor estrategia?" · formato VS, SIN guía

- **v02** (72,15 s). Pedidos de Agus sobre la v01: el mismo cierre con cola que el 36, sacar "el sonido que se escucha como angelical, de fondo" y reemplazarlo, y "que los sonidos se escuchen un poco más bajitos, que acompañen". Hecho: cierre con cola (crudo entero + 0,9 s, último subtítulo hasta el final, sonido suave de cierre, audio que se apaga), receta 2 de sonido (sin Botanical ni Deep, textura de Granular Combo (13), todo 3 dB más bajo). Misma imagen que la v01 salvo el final.

- **v01** (71,0 s; sin feedback todavía). **La guía de Gabriel no trae este video** ("VIDEO 37" está vacío en el documento; se revisó de nuevo el 2026-11-21). La lista de tomas sale de lo que dice en el crudo y de las reglas del VS del 35: Lemme a la izquierda, IM8 a la derecha, pantalla dividida en la portada, a mitad y en el cierre. Gabriel fijo abajo al centro. Si después llega la guía, se compara y se corrige.
  - Control: 85 tarjetas, la más corta 0,70 s, clave mínima 0,80 s; 30 fuentes en 19 tomas, ninguna repetida salvo la pantalla dividida de la portada; 45 sonidos del paquete de Naza, entre 16,0 y 19,7 dB bajo el pico de la voz, sin pitidos; mezcla −14,5 LUFS; sin cuadros negros ni congelados.
  - Material: 13 anuncios de Lemme (página 104409665708196, "~580 results"), sus páginas de destino (una por producto: Debloat, Purr, Sleep) con el titular "Jeans Tight After Dinner?"; de IM8, los anuncios y las capturas juntados para el 32 (caja de compra con el plan de 90 días ya marcado y el kit de bienvenida, sección "not ambassadors, co-owners" con Inter Miami, Giannis y Sabalenka) y la Biblioteca de hoy ("~1,900 results").
  - Para avisar: Gabriel dice "unos 500" y "unos 1.500" y la Biblioteca muestra "~580" y "~1,900". Los US$13 M en TikTok Shop no tienen fuente a la vista (no hay link): va un gráfico propio con la cifra que él dice. No había archivo del logo de Lemme: va el nombre en una pastilla lila. Varios anuncios de las dos marcas son de Black Friday.
  - No se muestran: el anuncio de IM8 con "80% of participants…" (porcentaje de resultados), antes y después, GLP-1.
- **Agus pidió frenar al terminar el 37** (2026-11-21). Queda pendiente su feedback de 33 v03, 34 v03, 35, 36 y 37.

## 2026-11-20 · Video 36 "La estrategia del test de Aluné" · pantalla verde, una marca

- **v02** (85,4 s). Feedback de Agus sobre la v01: "cuando termina el video está espectacular. Lo que pasa es que cuando termina lo cortás. Dale tiempo a que termine todo. Dale un buen cierre". Mismo video con el cierre nuevo: el crudo corre entero (Gabriel termina y sonríe), 0,9 s de cola sobre la portada con el último subtítulo hasta el final, un sonido suave de cierre y el audio que se apaga en 0,35 s. Lleva también la receta 2 de sonido que pidió para el 37 (sin el "angelical", 3 dB más bajo). **Los otros (33 v03, 34 v03, 35 v01) terminan igual de justos y con la receta de sonido anterior**: si Agus lo pide, se les da el mismo cierre.
- **v01** (84,3 s). Gabriel fijo abajo al centro en las 31 tomas. El cuerpo del video son las pantallas reales del test de piel (quiz.alune.com.co/piel), recorrido completo hasta la oferta.
  - Control: 95 tarjetas, la más corta 0,70 s, clave mínima 0,80 s; 36 fuentes en 31 tomas, ninguna repetida salvo la portada en el cierre y la pregunta 8 antes y después de contestar (así lo pide la guía); 57 sonidos del paquete de Naza, entre 16,0 y 19,7 dB bajo el pico de la voz, sin pitidos; mezcla −14,3 LUFS; sin cuadros negros ni congelados.
  - Material: 30 anuncios de la Biblioteca (página 113045051018664, "~58 results"; Gabriel dice "unos 60"), la tarjeta con el enlace quiz.alune.com.co, alune.com.co ("Recupera tus noches. Vuelve a sentirte tú."), las portadas de los tres tests (noche, piel, ánimo) y 22 pantallas del test de piel más 6 de la oferta.
  - El test cambió respecto de la guía: la pregunta del gasto es la 8 de 11 (coincide con lo que dice Gabriel), la frase «Me miro al espejo y no me reconozco» es la 10, y la cuenta "serían otros $1.440.000" está en la 11. No hay tarjeta para raspar: el descuento aparece como "Desbloqueaste por terminar tu test · −$120.100". Cifras a la vista: $120.000 al mes, unos 2 años, $2.880.000, $1.440.000, $329.900, 3 tarros · 90 noches.
  - Subtítulos ajustados a lo que quiso decir (la transcripción oyó otra cosa): "Por esa razón" (oyó "De esa razón"), "No lo usan" ("No la usan"), "Lo usan para que… la clienta sume sola" ("Lo suman… asume sola"). Si Gabriel dice otra cosa, se corrige.
  - "A volver a dormir la noche entera": va un anuncio real de la marca (mujer despierta a las 3 a. m.). En pantalla quedan visibles precios de la marca dentro de sus propios anuncios y de la oferta.

## 2026-11-20 · Video 35 "Liquid I.V. vs Electrolit: ¿quién lo hace mejor?" · formato VS

- **v01** (74,1 s; sin feedback todavía). Gabriel fijo abajo al centro en las 24 tomas. Liquid I.V. a la izquierda, Electrolit a la derecha. Pantalla dividida en la portada, en "ninguno de los dos vende lo que crees" y en el cierre; además, dos clips lado a lado en "cada una le habla a una persona distinta".
  - Control: 80 tarjetas, la más corta 0,70 s, clave mínima 0,80 s; 44 fuentes en 24 tomas, ninguna repetida salvo la pantalla dividida de la portada (vuelve a mitad y en el cierre, como pide la guía); 47 sonidos del paquete de Naza, entre 16,0 y 19,7 dB bajo el pico de la voz, sin pitidos; mezcla −14,3 LUFS; sin cuadros negros ni congelados.
  - Material: 25 anuncios de Liquid I.V. (página 609555915738248, "~200 results") y 36 de Electrolit México (página 115583038462809, "~79 results"), los de Pumas buscados por palabra; la página de suscripción de liquid-iv.com (armador por pasos, con el paso de sabores abierto, y los beneficios) y la nota de Entrepreneur (US$1.000 M, cuatro ocasiones, microinfluencers).
  - Lo que no se pudo conseguir: **BevNET** (los US$617 M de Electrolit) tiene verificación anti-bots; va un gráfico propio con la cifra de la guía y "Fuente: BevNET". Si Agus manda la captura, se cambia.
  - Para avisar: Gabriel dice "unos 200" y "unos 80" y la Biblioteca mostraba "~200" y "~79" (coincide). En 60,4 s la transcripción entiende "De las que Electrolit usa Meta…": esas tres palabras no salen en el subtítulo; si dice otra cosa, se agrega. La página de Liquid tenía arriba un cartel de Black Friday que no entra en ninguna captura.
  - "Donde tú prefieras": los logos de Alsuper, H-E-B, Benavides y Soriana salen de las promos reales de Electrolit (sin el precio).

## 2026-11-20 · Ubicación de Gabriel: decisión final de Agus
- Después de ver las v02 (Gabriel abajo a la izquierda, como la referencia de Chase) mandó una captura del 34 v01 en el segundo 9 y dijo: "Tiene que estar en esa ubicación, no más abajo, el chico. Haz la última versión". Es el lugar `C`: abajo al centro, escala 0,74, cabeza en y 1300, en todo el video.
- **33 v03**: la v01 con Gabriel en `C` en las 26 tomas (la etiqueta "Claude" va justo arriba de su cabeza). Mismos 40 sonidos, 58,1 s, sin cuadros negros ni congelados.
- **34 v03**: es el mismo archivo que la v01, que ya lo tenía en `C` de punta a punta.
- Las v02 de los dos (lugar `R`) quedan descartadas. Sin feedback todavía sobre las v03.

## 2026-11-20 · Video 34 "La estrategia de recompra de The Everyday Lab" · pantalla verde

- **v02** = v01 con el recorte de la referencia. Agus pasó el link (reel de Chase Chappell, `instagram.com/reel/Df-d9U5y4nh`) y pidió: "mismo formato como venimos haciendo, pero que el recorte de Gabriel no pase de un lugar a otro, sino que se vea así… subtítulo, dinamismo y demás, venimos re bien". Gabriel va abajo a la izquierda (`R`) en las tomas 01 a 17 y pasa una sola vez al plano más grande al centro (`C`) en el cierre, desde "la segunda compra ya está asegurada" (47,94 s). Tomas, subtítulos y los 44 sonidos son los de la v01. Sin feedback todavía.

- **v01** (62,8 s; sin feedback todavía). Primer video con **Gabriel fijo**: abajo al centro, mismo tamaño en las 23 tomas (`GAB = 'C'`). El link de referencia de Agus no había llegado: el encuadre es una propuesta y se ajusta cuando lo pase.
  - Control: 64 tarjetas, la más corta 0,70 s, clave mínima 0,80 s, corte más corrido 0,20 s; 33 fuentes en 23 tomas, ninguna repetida salvo la portada en el cierre. Sonidos: 44 del paquete de Naza (19 archivos), entre 15,9 y 19,7 dB bajo el pico de la voz, sin pitidos; mezcla −14,1 LUFS. Sin cuadros negros ni congelados.
  - Portada: anuncio real de la marca (animación del producto) entero, con el título arriba.
  - Material: 34 anuncios de la Biblioteca (página 297987933391943, "~77 results"), el artículo patrocinado completo, la página del producto (paquetes y suscripción) y la página de suscripciones del sitio.
  - Cifras a la vista con su fuente: "Más de 11,000 mexicanas ya eligieron" (artículo), "~77 results" (Biblioteca), $899 y 5/10/15 % (página del producto), −11/−13/−15 % según frecuencia y "Mínimo 2 entregas para poder cancelar" (suscripciones).
  - En el cierre, las reseñas marcadas dicen "es el segundo bote que uso" y "ya estoy en el tercer insumo": recompra con palabras de clientas.
  - Lo que se corrigió antes de entregar (para no repetirlo): los subtítulos tapaban los precios de los paquetes (se reencuadró); seis anuncios tenían su propio texto justo detrás del nuestro (se eligió otro tramo u otro anuncio); el encabezado del sitio se repetía al recorrer el artículo (captura con tramos solapados).
  - Para avisar: Gabriel dice "más de 70 anuncios" y la Biblioteca mostraba "~77 results" (coincide). En el artículo los combos son de otro producto de la marca (desde $1,499) y en la tienda el frasco cuesta $899: cada precio aparece cuando Gabriel habla de esa página. Las fechas de la Biblioteca dicen "Oct 18, 2026" y él dice "de las últimas semanas".

## 2026-11-20 · Pedido de Agus para los próximos videos (34 en adelante)
- Sobre el 33 dijo "Top". Para los próximos: Gabriel casi siempre en el mismo lugar, cambiarlo solo cada tanto. El link de referencia llegó el mismo día (ver 34 v02): desde ahí el lugar fijo es abajo a la izquierda.

## 2026-11-20 · Video 33 "La estrategia de anuncios de 600M de AG1" · pantalla verde

- **v02** (Agus: "¿El 33 me lo vas a corregir?"). Mismo video que la v01 con Gabriel fijo abajo a la izquierda (`R`) y el plano grande al centro (`C`) solo en el cierre, desde "guarda este video" (53,92 s). Lo que hubo que acomodar por el lugar nuevo: la etiqueta "Claude" pasó a la derecha, la lista de cuatro nombres ahora baja para que el cuarto no quede detrás de él (y su recuadro ya no corta "Austin"), y los tres gráficos propios se agrandaron lo justo para no tocar los subtítulos. Mismos 40 sonidos. Sin feedback todavía.

- **v01** (58,1 s; sin feedback todavía). Mismo estilo aprobado en el 32, con subtítulos y sonidos desde la primera versión.
  - Control: 54 tarjetas, la más corta 0,70 s, clave mínima 0,80 s, corte más corrido 0,12 s; 39 fuentes en 26 tomas, ninguna repetida salvo la portada en el cierre; 40 sonidos del paquete de Naza, sin pitidos; mezcla −14,3 LUFS.
  - Portada: anuncio real de AG1 (batido verde en el shaker) entero, con el título arriba.
  - Lo que no se pudo conseguir y cómo se resolvió:
    - El total de anuncios ("más de 1.500"): la vista general de la Biblioteca respondió vacía todo el día. Se muestra la grilla sin número; el contador con recuadro es el del filtro de video ("~1,300 results").
    - Los US$600 M: en Glossy quedan detrás del muro de pago. Salen de Fortune ("projecting $600 million in annual revenue for 2024").
    - Clips de podcasts leyendo el anuncio: no se bajan de YouTube. Va la nota de Fortune con recuadro en "almost 11,000 episodes" y después en "over 700 different podcasts".
    - drinkag1.com/huberman: verificación anti-bots. Va un gráfico propio ("Cada podcast, su propia página"). En el crudo Gabriel no nombra a Huberman.
    - Logo de Claude: no había archivo oficial; va una pastilla con la palabra "Claude".
  - Para avisar: la Biblioteca muestra "~920 results" para el texto repetido (va con recuadro) y Gabriel habla de 44 entre los 121 más mostrados: son medidas distintas.

## 2026-11-20 · Video 32 "Las 6 piezas del sistema" (IM8) · pantalla verde

- **v04** = imagen de la v03 + sonidos (pedido de Agus: "el 32 está muy bueno, pero necesito que agregues los sonidos"; solo del paquete de Naza, nada sintetizado). 44 sonidos de 20 archivos, entre 15,9 y 19,7 dB bajo el pico de la voz, sin pitidos; mezcla −14,2 LUFS. **Falta que Agus lo escuche**: la cantidad y los niveles no están aprobados.
- **v03** (correcciones de Gabriel sobre la v02; estilo aprobado: "de resto está brutal").
  1. Portada: foto de Beckham entera, título arriba, fijo desde el cuadro 0, sin logo.
  2. Gráfico "lo contrario": el logo de IM8 queda una sola vez arriba. El gráfico del sobre va sin logo arriba.
  3. Tres cajas rojas reemplazadas por un anuncio real: clienta que recibe su pedido y el tramo "if she drank IM8 every day for 90 days".
  4. Captura de los US$285 una sola vez (toma 20). En "puede pagar tanto por un cliente" va un gráfico propio (US$285 → 1 cliente).
  5. Cierre nuevo: muro de 12 anuncios, dos anuncios en video, consejo científico de la página, anuncio del kit de regalo y programa para suscriptores trimestrales.
  6. Subtítulos: 79 tarjetas, la más corta 0,70 s, clave mínima 0,80 s, corte más corrido respecto de la voz 0,22 s.
  - Además, por la regla de no repetir: clips distintos en las tomas 13 y 19, otras filas de la Biblioteca en 07 y 12, otra sección de la página en 18, miniaturas nuevas en el gráfico de la toma 15, y la garantía sale de las preguntas frecuentes (sin la pregunta de Black Friday) en vez de repetir la caja de compra.
  - Control: 50 fuentes distintas en 34 tomas, ninguna repetida salvo la portada en el cierre (regla 10 de la guía).
- **v02**: v01 + subtítulos con el juego del 31 (pedido de Agus; la guía decía "sin subtítulos propios").
- **v01**: primera versión del formato pantalla verde según la guía.

### Pendiente con Gabriel sobre el 32
- Dice "unos 1.500 anuncios" y la Biblioteca mostraba "~1,800 results" el día de la edición.
- La foto oficial de Beckham mide 692 px: si tienen una más grande, se cambia.
- El cierre repite la imagen de la portada porque lo pide su guía; si prefiere que no, se cambia.

## Videos que faltan
- Del 32 al 40 entregados. **41** (Huel) y **42** (Gymshark, "Vació la cuenta"): tienen guía pero no hay crudo.

## 2026-11-15/16 · Video 31 "Suplementos Novia" · mini charla con tele
- Entregada la v13. `referencias/gabriel.md` documenta hasta la v11 (secciones 0.a a 0.i); lo que cambió en v12 y v13 no está escrito.
