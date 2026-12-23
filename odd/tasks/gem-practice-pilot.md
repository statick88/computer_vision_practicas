# Recorrido piloto GEM
Base: `21bf74bceafcb5e214b42b7a857b318eba8d43fb`; rama local `feat/gem-practice-pilot`.
Entrega inicial: M00 → S01 → L01, sin publicación.

## Specs

- S1: «Haz un inventario por sesión: qué ejemplo, práctica, ejercicio, tarea, laboratorio, presentación y recurso de NotebookLM existen; cuáles faltan; y cuáles se contradicen.»
- S2: «Crea un manifiesto versionado en el repositorio de prácticas. Usa identificadores estables como `M00`, `S01` y `L01`, respetando la numeración real.»
- S3: «Implementa y verifica primero este recorrido completo antes de ampliar al resto. Usa una imagen sintética, sin descarga de datos ni GPU:»
- S4: «El ejemplo muestra el mismo cuadrado interpretado como BGR y como RGB.» «La práctica pide predecir el color antes de ejecutar y luego compara la forma y el píxel central.» «El ejercicio cambia el color o la región y pide justificar el nuevo resultado.»
- S5: «La plantilla de entrega pide registrar la revisión Git, el entorno, la salida observada y cómo repetirla desde una sesión limpia.» «No soluciones la tarea en comentarios, salidas guardadas, metadatos, notas o código auxiliar.»
- S6: «El eBook y la presentación apuntan al mismo material. El recurso de NotebookLM, si existe, repasa la intuición sin revelar la tarea.»
- S7: «Añade un enlace **Abrir en Colab** por notebook. Verifica que apunte al archivo correcto. No presentes como probado un enlace remoto a un archivo que todavía no está publicado.»
- S8: «No publiques ni envíes cambios a GitHub o a NotebookLM hasta que se verifique el conjunto y se autorice la publicación.»
- S9: «Preserva el control del eBook que compara el fragmento fijado de `metrics.py` con el laboratorio de segmentación. No cambies el SHA fijado hasta que exista y se haya validado la revisión que lo sustituya.»

## Tasks

- T1 · S1–S2: inventario y manifiesto local del piloto; completados; sin commit.
- T2 · S3–S7: cinco notebooks y navegación local; completados; integración eBook/PPTX pendiente de la comprobación en Colab; sin commit.
- T3 · S5–S9: prueba local completada; prueba en Colab bloqueada por el control del selector de archivos. Sin publicación.

## Log

- L1: «Ya puedes usar esa ruta para preparar el recorrido M00 → S01 → L01. No creé una rama de trabajo, no modifiqué archivos ni publiqué nada.»
- L2: clon limpio, `origin` confirmado y `HEAD` igual a `origin/main` antes de crear la rama local. eBook con cambios previos: preservar.
- L3: `tests/check_pilot.py` pasó en cinco kernels locales de CPU; Colab abierto, confirmación del selector denegada. Evidencia y próximos cambios en `docs/verification.md`.
- L4: «debes agregar los colaboradores dentro del repositorio». Sin cambios de acceso: faltan identidades y permisos o nombres para créditos locales. «esta abierto e instalado colaboratory» confirmó la disponibilidad de la interfaz, no la importación del archivo.
