# Inventario de cobertura del curso

Cotejo de fuentes locales: eBook, XML de los PPTX actuales y árbol Git de prácticas en `21bf74b`. Los números de las secciones son líneas del `.qmd`, no enlaces publicados. En todas las sesiones: ejemplo integrado y práctica guiada en el eBook; autoevaluación formativa y desafío independiente en el mismo capítulo. No existían notebooks de sesión ni plantillas iniciales separados en el clon, salvo el recurso de laboratorio L07 indicado abajo. No equivale a inventariar el cuaderno remoto.

| ID | Capítulo | PPTX: diapositivas | Práctica | Desafío/tarea de capítulo | Lab | Pódcast citado en eBook |
|---|---|---|---|---|---|---|
| M00 | `SETUP.qmd#practica-color` | M00: 2–10 | Cuadrado sintético | Variar el color y documentar ejecución limpia | — | No localizado |
| S01 | `modulos/modulo1/sesion1.qmd` · Fundamentos de Computer Vision y Procesamiento Inteligente de Imágenes | M01: 2–7 | 216: Práctica guiada (Laboratorio) | 386: Práctica independiente / Desafío Anti-IA | L01 | 33: Pódcast: De los canales de color a una máscara |
| S02 | `modulos/modulo1/sesion2.qmd` · Extracción de Características, Detección y Reconocimiento Visual | M01: 8–11 | 247: Práctica guiada (Laboratorio) | 499: Práctica independiente / Desafío Anti-IA | L02 | 33: Pódcast: Características y correspondencias |
| S03 | `modulos/modulo2/sesion3.qmd` · DNN, Gradient Descent y Backpropagation | M02: 2–5; 8 compartida | 204: Práctica guiada (Laboratorio) | 469: Práctica independiente / Desafío Anti-IA | L03 (compartido) | 33: Pódcast: Pérdida, gradientes y aprendizaje |
| S04 | `modulos/modulo2/sesion4.qmd` · Diseño y Entrenamiento de CNN | M02: 6–8 | 216: Práctica guiada (Laboratorio) | 517: Práctica independiente / Desafío Anti-IA | L03 (compartido) | 33: Pódcast: Cómo procesa una imagen una CNN |
| S05 | `modulos/modulo2/sesion5.qmd` · Arquitecturas CNN, Transfer Learning y Fine-Tuning | M02: 9–10 | 175: Práctica guiada (Laboratorio) | 401: Práctica independiente / Desafío Anti-IA | L04 | 32: Podcast: ¿Congelar el extractor o hacer ajuste fino? |
| S06 | `modulos/modulo3/sesion6.qmd` · Object Detection y Reconocimiento Avanzado | M03: 2–6 | 179: Práctica guiada (Laboratorio) | 367: Práctica independiente / Desafío Anti-IA | — | 32: Pódcast: ¿Qué detectó el modelo y dónde? |
| S07 | `modulos/modulo3/sesion7.qmd` · Detección en Tiempo Real con YOLO | M03: 7–8 | 199: Práctica guiada (Laboratorio) | 461: Práctica independiente / Desafío Anti-IA | L05 | 32: Pódcast: YOLO en video: medir la latencia |
| S08 | `modulos/modulo3/sesion8.qmd` · Entrenamiento de Modelos YOLO con Datasets Personalizados | M03: 9–10 | 267: Práctica guiada (Laboratorio) | 528: Práctica independiente / Desafío Anti-IA | L06 | 33: Pódcast: Entrenar YOLO con datos propios sin fuga |
| S09 | `modulos/modulo4/sesion9.qmd` · Segmentación Semántica e Instancias | M04: 2–6 | 184: Práctica guiada (Laboratorio) | 384: Práctica independiente / Desafío Anti-IA | L07 | 33: Pódcast: ¿Una clase por píxel o una máscara por objeto? |
| S10 | `modulos/modulo4/sesion10.qmd` · Object Tracking y Video Analytics | M04: 7–10 | 193: Práctica guiada (Laboratorio) | 399: Práctica independiente / Desafío Anti-IA | L08 | 33: Pódcast: Seguir la identidad entre fotogramas |
| S11 | `modulos/modulo5/sesion11.qmd` · Vision Transformers y Modelos Modernos | M05: 2–6 | 152: Práctica guiada (Laboratorio) | 382: Práctica independiente / Desafío Anti-IA | L09 (compartido) | No localizado |
| S12 | `modulos/modulo5/sesion12.qmd` · IA Multimodal y Aplicaciones Avanzadas | M05: 7–10 | 176: Práctica guiada (Laboratorio) | 389: Práctica independiente / Desafío Anti-IA | L09 (compartido) | No localizado |

## Laboratorios

| ID | Sesiones | Enunciado y evaluación en el eBook | Notebook al inicio |
|---|---|---|---|
| L01 | S01 | `lab-practicos/1_opencv_fundamentos.qmd` · Lab 1 — Fundamentos de OpenCV · 279: Entregables y rúbrica | No localizado en el clon |
| L02 | S02 | `lab-practicos/2_caracteristicas_matching.qmd` · Lab 2 — Características, Detección y Matching · 367: Entregables y rúbrica | No localizado en el clon |
| L03 | S03–S04 | `lab-practicos/3_cnn_pytorch.qmd` · Lab 3 — Diseño y Entrenamiento de CNNs en PyTorch · 375: Entregables y rúbrica | No localizado en el clon |
| L04 | S05 | `lab-practicos/4_transfer_learning.qmd` · Lab 4 — Transfer Learning y Fine-Tuning con torchvision · 296: Entregables y rúbrica | No localizado en el clon |
| L05 | S07 | `lab-practicos/5_yolo_inferencia.qmd` · Lab 5 — Inferencia con YOLO: Imagen, Video y Cámara · 248: Entregables y rúbrica | No localizado en el clon |
| L06 | S08 | `lab-practicos/6_yolo_custom.qmd` · Lab 6 — Entrenamiento de YOLO con Datasets Personalizados · 314: Entregables y rúbrica | No localizado en el clon |
| L07 | S09 | `lab-practicos/7_segmentacion_unet.qmd` · Lab 7 — Segmentación Semántica con U-Net · 348: Entregables y rúbrica | `lab07-segmentacion-unet/lab07.ipynb` y `metrics.py` fijados |
| L08 | S10 | `lab-practicos/8_tracking_video.qmd` · Lab 8 — Object Tracking y Video Analytics · 355: Entregables y rúbrica | No localizado en el clon |
| L09 | S11–S12 | `lab-practicos/9_vit_multimodal.qmd` · Lab 9: Vision Transformers y IA Multimodal (CLIP, BLIP) · 899: Entregables y Rúbrica | No localizado en el clon |

## Huecos y discrepancias confirmados

- M00 ofrece elegir un entorno, pero el listado de ejercicios pide Colab y local; además `cv2.imshow` no es una opción portátil en Colab. El piloto usa Matplotlib y CPU.
- La práctica de S06 no es un L05 propio. L03 y L09 son compartidos; no crear duplicados.
- S01: la práctica guiada de cuatro objetos no es el desafío de ≥12 escenas ni la entrega de L01. La consigna de S01 no define cómo agregar el 90 %; no se inventa una regla.
- L01: el círculo descrito como azul tiene predominio del canal rojo en BGR. Se observó un posible desacuerdo de polaridad entre métodos y referencia, y un conteo de contornos sin aplicar el filtro de las cajas. Revisar estos tres detalles antes de trasladar código guiado.
- El eBook cita episodios para S01–S10; S11–S12 no tienen cita visible. El cuaderno remoto no fue inspeccionado.
- M01: la demostración de cuadrado es un puente al paso de canales, no cubre todo el pipeline guiado de S01.
- No se revisaron en profundidad discrepancias de datos, métricas y GPU fuera del piloto. Registrar antes de crear cada notebook.
- Mantener la comparación de `metrics.py` del eBook con el SHA `21bf74bceafcb5e214b42b7a857b318eba8d43fb`.
