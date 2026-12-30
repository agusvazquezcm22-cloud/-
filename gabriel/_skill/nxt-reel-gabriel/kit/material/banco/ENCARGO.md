# Encargo: elegir el mejor material para un reel de Gabriel (formato pantalla verde)

Gabriel (persona real, agencia NXT) sale recortado abajo del cuadro, contando la historia de una marca. Vos elegís QUÉ SE VE DETRÁS en cada frase. Todavía no está el crudo: los tiempos son los de la guía. Agus, el editor, pidió: "junta lo mejor". El resultado tiene que ser mucho mejor que un banco de imágenes puesto al azar: cada toma tiene que contar la frase sin sonido.

## Leer primero (en este orden)
1. `m8/guias/NN_*.txt`: la guía ENTERA del video (reglas propias de esa marca: qué no se puede mostrar o escribir; mandan sobre todo lo demás).
2. `m8/pedidos/NN.md`: mis ideas por toma. Son punto de partida, mejoralas.
3. `SKILL.md`: líneas 22–60 y 111–190 (lo que Gabriel siempre corrige).
(`m8` = m8)

## Cómo quiere las imágenes (resumen de sus correcciones, manda sobre los "GRÁFICO propio" de la guía)
- **Más video real que gráficos.** Si la guía pide un dibujo pero existe un video real que dice lo mismo con más fuerza, va el video real (elegido) y el gráfico queda descripto como 3D. El 3D queda para la imagen central del video y para 5–8 momentos que de verdad no se pueden filmar. Nunca más de ~4 s seguidos de gráfico.
- **Representación literal de la frase exacta**, no del tema general. "Lo sacaron de la mitad de las tiendas" → persianas que se cierran; no "una tienda".
- **Siluetas**: cuando la guía pide siluetas (alguien sin mostrar la cara), buscá primero gente REAL a contraluz, de espaldas o en sombra. Es mucho más cinematográfico que un dibujo.
- Nada de gráficos hechos de palabras. El texto en pantalla lo ponemos nosotros; el clip no puede traer letras, subtítulos ni logos legibles.
- **Nada repetido**: ni el mismo clip dos veces, ni dos clips que parezcan el mismo (misma persona, mismo lugar). Cuando la guía dice "vuelve el video de la toma X", buscá OTRO momento distinto de la misma idea (otra persona o plano), salvo que sea la imagen central.
- **Que no parezca catálogo**: afuera sonrisas a cámara, fondos blancos de estudio, gente posando, saludos corporativos. Adentro: luz natural o de noche, grano, contraluz, manos, espaldas, planos cercanos con acción, movimiento de cámara. En la duda, el más cinematográfico.
- El **movimiento** tiene que pasar dentro de los 1–3 s de la toma (que caiga, abra, cierre, golpee, reaccione). Elegí el segundo exacto.
- Primeros 3–5 tomas (el gancho): lo más llamativo de todo el video.
- Cierre: personas reales, nunca un gráfico solo.
- Sin cuerpos de cerca, sin antes/después, sin nada médico salvo lo que pida la guía. Menores: solo de espaldas, manos o en silueta.
- Historia sin producto: hasta la toma donde se nombra la marca, nada de su logo, nombre ni envase reconocible.

## Composición (vertical 1080×1920)
- Gabriel tapa abajo: cabeza desde y=1300. El subtítulo va entre y=735 y y=1060. **Lo importante de la imagen va arriba de y=735** (o llena todo el cuadro). Una cara importante, con los ojos y la boca arriba de esa franja.
- Lugar de Gabriel: `CI` (izquierda), `C` (centro), `CD` (derecha). Con video, al costado que no tapa lo importante; `C` con gráficos. Que cambie con cada idea, sin quedarse siempre en el mismo.
- La imagen tiene que llegar hasta abajo del cuadro. Preferí clips en 4K o verticales: el recorte de uno de 720p queda blando (usalo solo si es claramente el mejor).

## Herramientas (correr siempre con `python3 -I`, desde tu carpeta `m8/NN_*/trabajo/`)
- `m8/py/buscar.py hoja.jpg "consulta" "consulta" …` → busca en el catálogo completo de un banco libre (46.000 videos, texto en INGLÉS, licencia libre comercial) y arma una hoja con 3 miniaturas de cada uno. Admite `(a OR b)`, `NOT x`, `"frase exacta"`, `prefijo*`. `N=18` delante cambia la cantidad. Meté 4–6 consultas por hoja y mirá la hoja con Read. Los tachados en rojo ya están usados. Si sale poco, menos palabras o sinónimos.
- `m8/py/bajar.py id id…` → baja los candidatos (avisa si hay 4K).
- `m8/py/cuadros.py hoja.jpg id[:desde[:paso]] …` → cuadros enteros con regla cada 10 %, para elegir segundo y centro del recorte. La miniatura miente: mirar siempre.
- `m8/py/vista.py hoja.jpg "id|desde|dura|cx|zoom|cy|lugar" …` → cómo queda en el reel, con la silueta de Gabriel y la franja del subtítulo. **Toda toma elegida pasa por acá antes.**
- `m8/py/elegir.py NN TOMA nombre ORIGEN desde dura --cx 50 [--zoom 1.1 --cy 40] --lugar CI --que "qué se ve" [--nota "…"] [--alt]` → la deja elegida (corta de la 4K y la anota). `--alt` = segunda opción. ORIGEN también puede ser la ruta de un archivo (imagen: `0 0`; captura o foto que va entera: `--entera`). Una frase larga (>2,5 s) se parte en dos tomas: `7` y `7b`.
- `m8/py/grafico.py NN TOMA "escena"` → anota la escena 3D/gráfico de esa toma (concreta: objetos, qué se mueve, cámara, qué texto lleva).
- `m8/py/pendientes.py NN`, `m8/py/hoja_material.py NN` (hojas finales, mirarlas enteras), `m8/py/material_md.py NN`.

## Límites
- Solo hosts habilitados. Nada de abrir páginas de mixkit.co (pide verificación; las herramientas usan solo sus servidores de archivos), facebook.com (lo cosecho yo, despacio), Pexels, YouTube, Instagram, TikTok, GQ. Si un host da 403 del proxy o pide verificación: no insistir ni buscar vueltas, anotarlo. Wikimedia Commons y la prensa ya habilitada sí (Commons: dominio público o CC0 primero; si es CC BY anotar autor y licencia en `--fuente`).
- Sin IA generativa, sin Higgsfield. No cambiar la cara ni el cuerpo de personas reales.
- No tocar los repos git, no subir nada, no mandar nada afuera, no borrar cosas que no hiciste. Escribir solo dentro de tu carpeta (y `stock/` por medio de bajar.py).
- La máquina es de 4 núcleos y somos varios: no más de 2 procesos pesados a la vez, comandos de menos de 1 minuto.
- Trabajá en tandas (varias consultas y varios candidatos por llamada): apuntá a terminar en unas 80–100 llamadas.

## Entrega (fase 1)
1. `pendientes.py NN` sin ninguna `FALTA`, salvo las tomas que dependen de la marca o de una nota que todavía no se puede abrir (marcalas en `notas.md` con qué hace falta).
2. Al menos una alternativa en las tomas del gancho, la imagen central, el giro y el cierre.
3. Hojas finales hechas y MIRADAS: por cada toma, ¿se entiende la frase sin sonido?, ¿lo importante está arriba del subtítulo?, ¿no se repite?, ¿no hay marcas ni letras?
4. `notas.md`: decisiones que importan, lo que falta y con qué se reemplaza mientras tanto, riesgos.
5. `material_md.py NN`. Tu informe final: 12 líneas máximo, con lo que falta y las 3 tomas más flojas (decilo con honestidad).
Después te mando la fase 2 (web oficial, anuncios y notas de prensa) para completar las tomas de la marca.
