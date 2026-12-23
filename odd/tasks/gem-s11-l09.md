# GEM · Cuadernos S11, S12 y L09
Fuente: `docs/materials/multimodal.md`. L09 es un solo laboratorio compartido.

## Specs
- S1 «muy bien avanza»
- S2 «continua no avances sin anter preguntar a engram server para no duplicar trabajo»
- S3 «mueve al repo de practicas que es donde debe estar, y ahora necesito que los subas a colab»
- S4 «registra las que faltan para que gs las realice y tu solo las subes»

## Tasks
- T1 | S1–S2 | inventario y memoria | completado
- T2 | S1–S3 | S11 creada y verificada localmente; cuatro TODO intactos | completado antes del cambio de asignación
- T3 | S2–S4 | Gentle Dot: cargar S11 en Colab tras descartar duplicados | bloqueado: el control de escritorio rechazó abrir el selector de archivos
- T4 | S4 | GS: crear S12 (CLIP, BLIP y OCR) | preparación verificada en Jupyter; commit pendiente
- T5 | S4 | GS: crear un único L09 (ViT, CLIP y BLIP) | preparación verificada en Jupyter; commit pendiente
- T6 | S2–S4 | Gentle Dot: subir S12 y L09 a Colab una vez entregados y confirmar apertura sin duplicados | pendiente de T4–T5

## Log
- L1 «muy bien avanza»
- L2 S10 y L08 no se repiten. S11, S12 y L09 no aparecían en el inventario inicial.
- L3 S11 quedó en `session11-vision-transformer/vit_submission.ipynb`. Preparación comprobada en Jupyter (90 imágenes, tres clases equilibradas, 16 parches y 17 tokens con [CLS]). No se implementó ni ejecutó el desafío.
- L4 «registra las que faltan para que gs las realice y tu solo las subes». GS prepara S12 y el único L09 en el repositorio de prácticas, sin resolver los TODO. Gentle Dot solo se ocupa de cargarlos en Colab. No se identificó una sesión GS a la que enviar el traspaso.
- L5 S11 no apareció en la búsqueda en Colab; el panel de carga abrió, pero el control rechazó el clic en «Explorar». No se subió ningún archivo.
- L6: Confirmación directa en GS: «Sí, delega S12 y L09 aquí». Crear solo las dos plantillas faltantes sin resolver los TODO ni subirlas a Colab. Cotejo de Engram `10261`/`10262` y Git: S11 ya existe; no se encontraron S12 ni L09 en el árbol local.
- L7: Plantillas listas en `session12-multimodal/multimodal_submission.ipynb` y `lab09-vit-multimodal/lab9_multimodal_submission.ipynb`. Jupyter ejecutó solo preparación, de forma aislada; verificación independiente del formato y 4/6 TODO como comentarios, sin salidas guardadas. La carga se mantiene en T6 a cargo de Gentle Dot.
