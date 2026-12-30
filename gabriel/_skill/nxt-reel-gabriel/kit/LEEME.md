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
