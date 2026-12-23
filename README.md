# Prácticas de la Especialización Internacional en Computer Vision

## Recorrido piloto: M00 → S01 → L01

| Paso | Notebook | Qué hacer |
|---|---|---|
| M00 · Predecir y observar | [Ejemplo y práctica guiada](pilot/color_example.ipynb) | Predice qué verá el visor antes de comparar ambas imágenes. |
| M00 · Variar el caso | [Ejercicio de canales](pilot/color_exercise.ipynb) | Cambia el color de entrada y justifica el resultado. |
| M00 · Entregar | [Plantilla de ejecución reproducible](pilot/color_submission.ipynb) | Registra revisión, entorno, salidas y pasos de reproducción. |
| S01 · Entregar el desafío independiente | [Plantilla de figuras](pilot/shape_submission.ipynb) | Completa la tarea del capítulo. El ejemplo de color no reemplaza la práctica guiada completa. |
| L01 · Entregar el laboratorio | [Plantilla de OpenCV](pilot/lab01_submission.ipynb) | Compara métodos y explica la evidencia sobre tus dos imágenes. |

Los enlaces **Abrir en Colab** apuntan al destino previsto en `main` y todavía no se han verificado como enlaces públicos. Gentle-dot probó copias locales cargadas en Colab; esas copias corregidas no se han sincronizado con esta rama. Para usar los archivos de la rama local, ábrelos con Jupyter o con **Subir notebook** de Colab. El piloto usa CPU y no descarga datasets. L01 requiere además la imagen real que aporte el estudiante.

- [Manifiesto del curso](course-map.json) y [cobertura de las 12 sesiones y 9 laboratorios](docs/coverage.md). El manifiesto distingue el material que ya existe del que está pendiente; no inventa enlaces para los notebooks que aún faltan.
- [Repaso local para NotebookLM](docs/review-cards.md) y [verificación y pendientes](docs/verification.md).
- [L07 · Laboratorio de segmentación con U-Net](lab07-segmentacion-unet/): material existente, sin cambios.

## Cuadernos incorporados al repositorio

| Unidad | Material local | Evidencia disponible |
|---|---|---|
| S02 | [Ejemplo guiado, ejercicio y desafío](session02-feature-matching/) | Ejemplo ejecutado en Jupyter; preparación del ejercicio y desafío comprobada. |
| L02 | [Plantilla de correspondencias](lab02-feature-matching/lab02_submission.ipynb) | Inicio comprobado en Jupyter sin resolver la tarea. |
| S03 | [Ejemplo, ejercicio y desafío de gradiente](session03-gradient-descent/) | Ejemplo escalar ejecutado; no sustituye la práctica guiada con una red de dos capas. |
| S04 | [Ejemplo guiado y desafío de CNN](session04-cnn/) | Preparación de datos comprobada; entrenamiento y evaluación no ejecutados. |
| L03 | [Plantilla de CNN](lab03-cnn-pytorch/lab3_cnn_submission.ipynb) | Preparación de datos comprobada; plantilla sin soluciones. |

| S05 | [Ejemplo y desafío de transferencia](session05-transfer-learning/) | Particiones comprobadas con datos sintéticos; entrenamiento no verificado. |
| L04 | [Plantilla de transferencia](lab04-transfer-learning/lab4_transfer_submission.ipynb) | Dos celdas de preparación ejecutadas en Colab; plantilla sin soluciones. |
| S06 | [Plantilla de métricas de detección](session06-detection-metrics/detection_metrics_submission.ipynb) | Preparación comprobada en Jupyter y Colab; `TODO` sin resolver. |
| S07 | [Plantilla del desafío de inferencia](session07-yolo-inference/yolo_video_submission.ipynb) | Preparación comprobada en Jupyter; sin mediciones YOLO. |
| L05 | [Plantilla de inferencia en video](lab05-yolo-inference/lab5_yolo_submission.ipynb) | Preparación comprobada en Jupyter; sin mediciones de latencia. |
| S08 | [Plantilla del desafío de YOLO personalizado](session08-custom-yolo/yolo_custom_submission.ipynb) | Preparación comprobada en Jupyter; declara entrenamiento, validación y prueba. |
| L06 | [Plantilla del laboratorio de YOLO personalizado](lab06-custom-yolo/lab6_yolo_custom_submission.ipynb) | Preparación comprobada en Jupyter; declara entrenamiento y validación. |
| S09 | [Plantilla del desafío de segmentación](session09-semantic-segmentation/segmentation_submission.ipynb) | Preparación comprobada en Jupyter; no sustituye el laboratorio L07. |
| S10 | [Plantilla del desafío de seguimiento](session10-object-tracking/tracking_submission.ipynb) | Preparación comprobada en Colab: 110 fotogramas. |
| L08 | [Plantilla del laboratorio de seguimiento](lab08-tracking-video/lab8_tracking_submission.ipynb) | Preparación comprobada en Colab: 120 fotogramas y 480 cajas de referencia. |
| S11 | [Plantilla del desafío de Vision Transformers](session11-vision-transformer/vit_submission.ipynb) | Preparación comprobada en Jupyter; no se cargó en Colab. |
| S12 | [Plantilla del desafío de facturas multimodales](session12-multimodal/multimodal_submission.ipynb) | Preparación comprobada en Jupyter; carga en Colab pendiente. |
| L09 | [Plantilla del laboratorio multimodal](lab09-vit-multimodal/lab9_multimodal_submission.ipynb) | Compartida entre S11 y S12; preparación comprobada en Jupyter, sin ejecutar modelos. |

Los cuadernos de esta tabla, salvo S11, S12 y L09, se abrieron mediante carga local en Colab. L04, S06, S10 y L08 tienen ejecución de la preparación documentada allí; los enlaces públicos todavía no se han verificado. Consulta [los resultados y pendientes](docs/verification.md).

## Guías de prácticas, ejemplos y matrices de tareas

| Recorrido | Guías y matrices |
|---|---|
| Nivelación, fundamentos y primeras redes · M00, S01–S04, L01–L03 | [Nivelación y fundamentos](docs/materials/foundations.md) |
| Transferencia y detección · S05–S08, L04–L06 | [Transferencia y YOLO](docs/materials/detection.md) |
| Segmentación, seguimiento y visión multimodal · S09–S12, L07–L09 | [Visión avanzada](docs/materials/multimodal.md) |

Cada guía indica qué practicar, qué entregar y con qué evidencia comprobar el resultado. Los pesos se toman de la rúbrica del eBook; «No indicado» no añade una ponderación. Las guías no son cuadernos ejecutables: el manifiesto distingue los notebooks que ya existen de los que aún prepara gentle-dot.

## Comprobar el catálogo (Python 3.9 o posterior)

Desde la raíz del repositorio:

```bash
python3 tests/check_course_map.py
python3 tests/check_materials.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

El primer comando comprueba los identificadores, los vínculos recíprocos entre sesiones y laboratorios, y que cada enlace de Colab apunte a la ruta local declarada. El segundo verifica que cada unidad tenga una guía, una referencia al capítulo y una matriz con filas de entrega. **No abre Colab ni ejecuta notebooks.** Para integrar un notebook nuevo, añádelo en `resources` de la unidad correspondiente en `course-map.json`; deja el estado de Colab pendiente hasta verificar su ejecución y el enlace remoto. Registra el resultado en [verificación](docs/verification.md). L07 conserva la revisión fijada que consume el eBook.
