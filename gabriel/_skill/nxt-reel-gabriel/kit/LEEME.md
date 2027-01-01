# Kit del formato pantalla verde

- `render_verde.py`: motor. `python3 render_verde.py <config.py> --prev t1,t2 --cols 4 --ancho 540 --out hoja.jpg`
  (hoja de cuadros grande), `--control` (tiempo de lectura y visuales repetidos), `--out video.mp4` (render).
- `verde_ayudas.py`: constructores comunes para la lista de tomas (desde el 33). `sonido_verde.py`: recetas de sonido y montaje.
- `ejemplos/gabriel66_v01.py`, `graficos66.py` y `sonido66_v01.py`: video 66 (Hiya), PANTALLA DIVIDIDA con el crudo de
  pantalla verde (`CRUDO_VERDE = True`; vistas 'DIV' / 'ARR' / None por toma). `entregar66.sh`: render + control de duración +
  sonido + copia web con UN solo candado (`flock render.lock`) cuando hay varios videos a la vez en la máquina.
- `empalme.py`: rehace las tomas sin Gabriel de un crudo armado; `ejemplos/empalme_c67.py`: la variante para tomas con
  Gabriel en 'C' (67).
- `ejemplos/gabriel62_v02.py`: video 62 con el b-roll que subió Gabriel (3 s, 576×1024) en vez del gráfico provisorio de la
  herramienta: UN clip seguido en 3 tomas (`_herr`: `ss` encadenado, `vel=0.745`) y su último cuadro en chico en el cierre.
- `ejemplos/gabriel36_v02.py` y `sonido36_v02.py`: video 36, recorrido de un test (pantallas con `pant` y `r_`).
- `ejemplos/gabriel37_v05.py` y `sonido37_v05.py`: video 37, otro VS (usa además material de IM8 del 32: variable `GAB_IM8`).
- `ejemplos/gabriel35_v02.py` y `sonido35_v02.py`: video 35, formato VS (pantalla dividida con `Mitades`, logos por marca con `G2`).
- `ejemplos/gabriel34_v03.py` y `sonido34_v01.py`: video 34 (The Everyday Lab). PLANTILLA para los siguientes:
  Gabriel fijo abajo al centro (`GAB = 'C'`) en todas las tomas; lo señalado arriba de los subtítulos.
- `ejemplos/gabriel33_v04.py`: el 33 pasado al lugar fijo (sobre-escribe el lugar de todas las tomas al final de la lista).
- `ejemplos/gabriel33_v01.py` y `sonido33_v01.py`: video 33 (AG1) como se hizo primero, con Gabriel cambiando de lado (ya no se hace así).
- `ejemplos/gabriel32_v03.py`: lista de tomas aprobada del video 32 (IM8), con sus ayudas adentro.
  Espera una carpeta de trabajo (variable `GAB_ASSETS`) con `dl/` (crudo, logo, foto de portada), `cap/` (capturas),
  `ads/` (anuncios) y `pal32.json` (transcripción). Ese material no viene en la skill: se vuelve a bajar.
- `nxt_sonido.py`: motor de la pista de efectos (el del video 31). `ejemplos/sonido32_v04.py`: los sonidos del 32.
  Los archivos de sonido no vienen en la skill: se bajan de la carpeta de Naza en Drive a `<GAB_ASSETS>/sonidos/`.
- `transcribir.py`, `bajar_anuncios.py`, `web/*.js`: ver el flujo en SKILL.md. `web/pagina_larga.js` captura una página
  entera en tramos solapados; `web/test_por_pasos.js` recorre un test y captura cada pantalla con sus textos; `web/ejemplo_pasos_liquid.js` mide y captura un armador por pasos; `web/buscar_pagina.js` encuentra el id de la página de una marca en la Biblioteca; `web/reel_referencia.js` abre un reel de referencia de Instagram para estudiarlo; `web/ejemplo_producto_tel.js` captura la página de un producto sin esconder la columna de compra.

## Agregado en la tanda 69–71 (2026-12-29)
- `estudio3d/`: escenas 3D propias (three.js + GSAP) para la imagen central de cada historia. `escena.html` + `estudio.js` (luces, papel,
  fotos sobre paneles, teléfonos, frascos) y `r3d.js` (graba cuadro a cuadro). `escenas/*.js`: las del 69, 70 y 71, para copiar.
  Hoja: `node r3d.js <escena> --op x --n 1 --prev 0,0.5,1 --ancho 400 --out hoja.jpg`; clip: `node r3d.js <escena> --op x --n 4 --out clip.mp4`.
- `prev_rapida.py`: cuadros sueltos con Gabriel y subtítulos SIN la pasada de caras (segundos en vez de minutos). Para probar tomas.
- `recorte_fino.py`: limpia manchas verdes en manos rápidas y, con `tela=True`, lo que la app dejó pegado al hombro (69: un almohadón a
  rayas). Solo camiseta oscura. `material/restos_verde.py` y `material/manos_verdes.py` dicen en qué segundos hay restos.
- `hombros.py`: redondea el borde recto con el que el crudo corta los hombros (camiseta clara u oscura); se abre cuando pasa una mano.
- `clave_ok.py`: conserva la pasada de caras ya hecha cuando un cambio del config no mueve tomas, encuadres ni subtítulos.
- `material/`: `mixkit.py` y `bajar.py` (tomas de apoyo del banco que la guía permite), `hoja_banco.sh` (hojas para elegir mirando el
  tramo exacto), `cita.js` (recorte de una frase de una nota con la marca tapada), `sr.py` (nitidez de fotos viejas, solo fotos). `material/clips71/`: cómo se armaron los clips del 71 (página real en un celular de croma,
  cartel luminoso atado a la cámara, relleno de abajo sin costura, nota que sigue debajo del subtítulo).
- `ejemplos/`: `gabriel69_v02.py`, `gabriel70_v01.py` y `gabriel71_v01.py` (historias de marca con escenas 3D + prensa + apoyo), `gabriel67_v03.py`, `gabriel66_v02.py`,
  `gabriel64_v04.py` (las versiones aprobadas de esa tanda) y sus `sonidoNN_vXX.py`.

Necesita: ffmpeg, Python con numpy, opencv-python-headless, pillow y openai-whisper; Node con Playwright;
fuentes Inter Display y Noto Color Emoji.

## Agregado en la tanda 72–79 (2026-12-30): el material antes que el crudo
- `material/banco/`: elegir y armar. `ENCARGO.md` (cómo se elige cada imagen), `preparar_banco.sh` + `indexar.py` (índice del banco libre), `buscar.py`, `bajar.py`, `cuadros.py`,
  `vista.py`, `elegir.py`, `grafico.py`, `pendientes.py`, `hoja_material.py`, `material_md.py` (por video), `revisar_todo.py` (todos juntos), `adelanto.py` (video mudo con la silueta y las frases), `parecidos.py` (la misma escena entre todos los videos, aunque esté recortada distinto), `simular.py NN crudo_viejo.mp4 carpeta` (ensayo del armado sin el crudo),
  `3d.json` + `render3d.py` + `hoja_3d.py` (imágenes propias), `rearmar.py` (vuelve a bajar los clips desde la lista).
- `material/banco/gente_real.py cruzados|aplauden salida.mp4`: actores de fondo verde pasados a siluetas a contraluz (tres personas en un mismo lugar). Los números de los clips y las posiciones están arriba del archivo; con `x --prev 0.05,0.6 hoja.jpg` se ve antes de renderizar.
- `material/banco/armar_base.py NN crudo.mp4 pal.json salida.py --guia guia.txt`: primera versión del config y del sonido con todo puesto en su segundo. Usa `material_tomas.py` (`M('5')` = lo elegido, `M.d3('8', 1.6)` = el 3D ajustado a la frase).
  Las carpetas de trabajo se indican con las variables `GAB_SP` (carpeta de trabajo) y `GAB_M` (carpeta de los videos).
- `estudio3d/escenas/`: las de los ocho videos. Para copiar: `mas73.js` (cartel, hoja, sello, calendario, contador, almanaque, chat sobre video real), `globo76.js` (globo que habla, flecha, chulo, racimo), `taller.js` (cinta, estantes, carteles, monedas),
  `gente.js` (siluetas), `fondo.js` (video real de fondo), `envases.js` (pote, frasco, lata, botella, cajita).
- Con el crudo en la mano, también en `material/banco/`: `arreglar_pal.py` (une cifras partidas y corrige nombres en la transcripción), `escribir_base.py`, `cual_dijo.py` (qué frases cambió respecto de la guía), `desfase.py`
  (dónde se separan guion y transcripción), `ver_subs.py` (cada tarjeta con su duración y su clave), `hoja_todas.py` (hojas de todas las tomas), `grande.py` (cuadros sueltos en grande o una zona ampliada),
  `componer.py` (un video apaisado en vertical, más ancho o más arriba, con el fondo continuado abajo), `sobre.py` (recorte de prensa, placa, marcas, tachado, sobre el video), `cuadros_fr.py` (cuadros de una toma para usarla de fondo de un contador 3D),
  `manos.py` (manos cortadas por el borde del crudo).
- `material/banco/guardar_material.py <config.py> <carpeta>`: junta solo los archivos que ese config usa de verdad y no se pueden volver a bajar (3D, capturas, recortes, transcripción), con las mismas rutas que la carpeta de trabajo, y anota en
  `reproducibles.txt` los clips del banco que rehace `rearmar.py`. Va al repo privado de entregas (`material_72-79/NN`); cómo volver a armar todo está en su `RESTAURAR.md`. `--listar` muestra la lista sin copiar; `--todo` guarda también los clips del banco (así se guardó esta tanda: 130 MB más y no hay que volver a bajar nada). `guardar_carpeta.py <destino> <rutas>`: lo mismo para un video que todavía no tiene crudo ni config.
- `ejemplos/gabriel72_v01.py` a `gabriel79_v01.py` y sus `sonidoNN_v01.py`: listas de tomas completas de la tanda, todas con la misma estructura. La más ordenada para copiar: `gabriel79_v01.py`.
- `estudio3d/escenas/cifra.js`: el contador de dinero sobre cualquier video (cartel claro, etiqueta chica arriba, recuadro rojo dibujado al llegar). `mas75.js`, `mas78.js`, `monte79.js`, `uno79.js`: objetos de esta tanda.

## Agregado en las correcciones 72–79 (2026-12-31)
- `material/correcciones/`: aplicar una tanda de notas y revisar el video final. Carpeta de trabajo en la variable `GAB_SP`, repo de ediciones en `GAB_REPO`.
  `todo.py salida video.mp4 tiempos.txt [cols ancho por_hoja]` (un cuadro entero por toma del mp4 final, con la línea de la zona segura en y 270 y los márgenes), `zona.py` (solo la franja de arriba),
  `revisar_edit.py config.py` (cuántas tomas, la más larga, las de más de 1,5 s y la línea `TS` con el medio de cada toma: esa lista es el `tiempos.txt`), `hojas.sh NN v02 <prefijo ABSOLUTO> t1,t2,… cols ancho por_hoja` (vista previa),
  `parche.py config.py mudo.mp4 final.mp4 salida.mp4 id1,id2` (rehace solo esas tomas y cose el resto sin recomprimir), `entregar2.sh NN v02 DUR`, `achicar.sh NN v02 97` (para el límite de 100 MB),
  `lineas.py video.mp4 config.py` (rayas donde termina una imagen), `probar_fuentes.py` (que cada clip exista y alcance), `planos.py` / `planos_de.py` / `tira.py` / `rejilla.py` / `ver_t.py` (elegir planos de los anuncios de una marca y medir dónde está su logo), `nitido.sh` (recorte de una fuente de 720p).
- `render_verde.py` · `Clip` acepta `subir` negativo (baja la imagen), `correr=±px` y `achicar=(escala, y)`. `verde_ayudas.py` · las tarjetas del llamado tienen `esc` y no suben de la zona segura.
- `material/banco/`: `marcas.py` (videos y fotos de una marca con zonas desenfocadas que siguen al logo), `sobre2.py` (`cartel`, `globos`, `logos`, `titulo`, `palabra` encima de un video), `pantalla.py`.
- `material/ejemplos/`: `clips72.sh`, `clips74.sh`, `clips75.sh`, `muro72.py` (mosaico que se abre), `tarros73.py`, `bicis75.py`, `pocari74.py`, `colecta.py`, `netflix.py`, `pantallas7X.py`.
- `ejemplos/gabriel72_v02.py` … `gabriel79_v02.py` y sus sonidos: las listas corregidas. Son la base para el próximo video.
