# Ejemplos de Colab de S06 a S12
Proyectar los ejemplos del eBook en cuadernos de estudiante. GitHub será la fuente única; el enlace se comprueba después de que exista una revisión remota.

## Specs
- S1: «cada ejemplo, cada practica, cada laboratorio, y la plantilla de cada tarea, asi como cada presentacion y cada pdf, todo sincronizado y vinculado a colab».
- S2: «recuerda no subir nada de ia a los repositorios esto incluye odd/rdd agents, testing,».
- S3: «ya gentle-dot hara su trabajo cuando termines cada ejemplo».

## Tasks
- T1 — S1–S3 — S06, S07, S08: IoU, primera inferencia YOLO y auditoría de etiquetas — GS; extracción canónica, S06/S08 pasaron CPU, S07 pendiente — commit: pendiente.
- T2 — S1–S3 — S09, S10, S11, S12: lote de máscaras, asociación por IoU, atención y validación documental — GS; extracción canónica, S10/S12 ejecutados, S09/S11 esperan entorno PyTorch — commit: pendiente.
- T3 — S1–S3 — Verificar paridad, preparar revisión pública y verificar enlaces del alumnado tras publicación — GS — pendiente.
- T4 — S1–S3 — Cotejar copias de presentaciones y PDF, enlazar las revisiones verificadas y cargar sin duplicar — Gentle Dot — pendiente.

## Log
- L1: no quiero en local eso debe estar en produccion, continua ya gentle-dot hara su trabajo cuando termines cada ejemplo, cada practica, cada laboratorio, y la plantilla de cada tarea, asi como cada presentacion y cada pdf, todo sincronizado y vinculado a colab
- L2: Engram `10285` y catálogo: 12 plantillas de desafío y 9 laboratorios, L07 fijado, solo S01–S05 tienen ejemplo separado. Exploración `mxy70lkc-10-3u8p` localizó siete demostraciones canónicas. No resolver TODO de las tareas ni crear segundo L09. Validaciones y documentos internos quedan fuera de publicación.
- L3: Job-46 verificó el candidato preliminar sobre las dos ramas `main` públicas (35 páginas, 12 sesiones, 30 cuadernos con formato válido). Job-48 generó 7 ejemplos y comprobó la paridad de celdas. Job-49 ejecutó S06, S08, S10 y S12; S09 y S11 no arrancaron sin PyTorch; job-50 comprueba ambos en un entorno aislado. S07 requiere modelo YOLO. No se publicó.
