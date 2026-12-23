# Guías y matrices: transferencia de aprendizaje y detección de objetos

Usa la práctica guiada para comprobar el flujo y el desafío independiente para producir tu propia evidencia. Las entregas de sesión y de laboratorio son distintas. **Formativa** indica práctica o autoevaluación; **No indicado** significa que la fuente no asigna un peso específico. En los laboratorios, los porcentajes aparecen solo en las filas de rúbrica. Para preparar los cuadernos, separa la demostración de las celdas por completar y deja las tablas de resultados sin rellenar. Consulta `SETUP.qmd` («Opción 1: Google Colab (Recomendada)» y «Opción 2: Entorno Local») para verificar versiones y disponibilidad del dispositivo antes de medir.

## S05 — Transferencia de aprendizaje y ajuste fino

**Fuente:** `modulos/modulo2/sesion5.qmd` — «5.3 Selección por precisión frente a costo», «Práctica guiada (Laboratorio)», «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Adapta ResNet-18 y MobileNetV3-Small a camisetas, pantalones y zapatillas de FashionMNIST. Prepara entradas de 64 × 64, tres canales y normalización de ImageNet. Entrena primero la cabeza, comprueba qué parámetros son entrenables y compara con ResNet-18 tras descongelar `layer4`. Contrasta el ajuste parcial con y sin tasas de aprendizaje separadas. Repite la medición de latencia con lote de una imagen y usa la tabla para discutir el escenario de CPU con presupuesto inferior a 15 ms por imagen, sin dar por hecho que alguna configuración lo cumple.

**Para el cuaderno:** el ejemplo vigente toma entrenamiento y validación de conjuntos disjuntos del entrenamiento oficial de FashionMNIST; usa transformaciones de evaluación para validar y reserva la partición oficial de prueba para el modelo elegido. En CUDA, el reloj espera al dispositivo antes y después de las pasadas medidas. L04 tiene su propio protocolo: no traslades sus particiones al desafío S05.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Registro de las configuraciones y reflexión | Distingues la cabeza entrenable del extractor congelado y explicas el compromiso entre exactitud y costo al descongelar la última etapa. | Formativa |
| Diseñar la comparación | Cuaderno con el código del protocolo | Tarea con al menos 5 clases y 100 imágenes reales o de un dataset público pequeño; al menos 3 backbones preentrenados de `torchvision`; mismo dispositivo, tamaño de imagen, calentamiento, repeticiones, métrica de latencia y split de evaluación. | No indicado |
| Medir extracción de características | Tabla comparativa | Para cada backbone: parámetros totales y entrenables, tamaño de pesos en MB, media y desviación estándar de la latencia en ms/imagen y exactitud en validación, medidos con el protocolo propio. | No indicado |
| Contrastar el ajuste fino | Resultados de fine-tuning parcial | Ajuste de la última etapa o bloque de los dos mejores backbones; comparación con su extracción de características y discusión de costo y riesgo de sobreajuste. | No indicado |
| Identificar el frente de Pareto | Gráfica de exactitud frente a latencia | Señalas configuraciones dominadas y no dominadas, y justificas cuál conviene para el escenario elegido. | No indicado |
| Sustentar la elección | Recomendación escrita de media página | Usa exactitud, latencia, tamaño, parámetros entrenables y riesgos residuales. Reporta la exactitud en prueba solo para el modelo elegido, sin usarla para revisar la decisión. Un ranking externo no sustituye las mediciones; justifica la búsqueda manual previa si usas AutoML o NPU search. | No indicado |

## S06 — Object Detection y Reconocimiento Avanzado de Objetos

**Fuente:** `modulos/modulo3/sesion6.qmd` — «6.2 Intersection over Union (IoU)», «6.3 Non-Maximum Suppression (NMS)», «Práctica guiada (Laboratorio)», «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Audita detecciones sintéticas, sin descargas y con NumPy. Empieza por cajas idénticas, disjuntas y parcialmente solapadas. Prueba NMS con varias cajas alrededor de una persona y una caja de mochila que se solapa; comprueba qué cambia al variar el umbral y si el NMS respeta las clases. Después empareja detecciones y anotaciones dentro de cada imagen y contrasta TP, FP y FN. El escenario guiado parte de 20 imágenes y 3 clases; `mean_ap` queda intencionalmente incompleta para practicar la agregación global por clase en lugar de promediar AP por imagen. Esta práctica pertenece a S06: L05 acompaña a S07.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Pruebas pequeñas y reflexión | Puedes explicar cómo cambian el emparejamiento y la supresión al variar IoU, y distinguir el umbral de confianza del umbral de emparejamiento. | Formativa |
| Implementar las métricas | Cuaderno con `iou_matrix`, `nms` y `mAP_at` | Matriz detecciones × anotaciones vectorizada sin bucles anidados; NMS por clase; TP/FP acumulados globalmente por clase en orden de confianza, PR, AP interpolado a 11 puntos y mAP. Solo NumPy para implementar, sin utilidades de detección de terceros. | No indicado |
| Probar NMS | Prueba con entradas y salidas esperadas | Incluye los casos guiados y un caso adicional de dos clases con cajas solapadas. | No indicado |
| Evaluar el escenario ampliado | Tablas de AP por clase y mAP@0.5 y mAP@0.75 | Al menos 5 clases y 50 imágenes; una comparación numérica explica el efecto del umbral de IoU. | No indicado |
| Examinar la peor clase | Curva precisión-recall y minianálisis de errores | Justificas qué clase requiere atención con conteos de errores de localización y de clasificación. Si usas IA para revisar, decláralo y demuestra el cálculo a mano en un caso pequeño. | No indicado |

## S07 — Detección de Objetos en Tiempo Real con YOLO

**Fuente:** `modulos/modulo3/sesion7.qmd` — «7.8 Protocolo para medir desempeño de inferencia», «Práctica guiada (Laboratorio)», «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Usa `yolo11n.pt` y `bus.jpg` para detectar personas y un autobús. Inspecciona `xyxy`, `conf` y `cls`, dibuja las detecciones con OpenCV y comprueba los conteos durante el barrido de confianza e IoU. Luego procesa el paneo sintético de 80 fotogramas a 20 FPS: observa las cajas cortadas por los bordes y registra por separado los tiempos de `Results.speed` y el reloj del video completo (lectura, dibujo y escritura). Prueba el generador `stream=True` como alternativa; la cámara es opcional y el acceso directo corresponde al entorno local.

**Para el cuaderno:** El desafío admite el video sintético del laboratorio como alternativa a un video propio o descargado de al menos 100 fotogramas o 6 segundos; no impongas ese mínimo al demo de 80 fotogramas. El paso 5 del desafío llama «de extremo a extremo» a una medición «solo inferencia sobre frames precargados». Identifica el alcance de esa prueba y no la presentes como FPS del video completo con lectura, dibujo y escritura.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Registro del barrido y de los tiempos | Interpretas la salida de `Results`, distingues los umbrales y explicas por qué los FPS del modelo y del video completo no son la misma medida. | Formativa |
| Construir el auditor | Cuaderno con código de `run_inference` y del pipeline | Devuelve `xyxy`, `class_name`, `conf`, `area_frac` y `truncated` con margen de 2 px; filtra por clase y área mínima. El dibujo y las métricas son propios (OpenCV y NumPy), sin dibujo o guardado integrado de Ultralytics, `Results.pandas()` ni librerías de tracking. | No indicado |
| Anotar el video | Video anotado completo | Las cajas tienen colores por clase, etiquetas legibles y un contador por fotograma. | No indicado |
| Registrar el procesamiento | CSV por fotograma | Incluye `frame`, `n_person` y `n_bus` (u otras clases presentes), `mean_conf`, `inference_ms` y `pipeline_ms`. | No indicado |
| Medir sensibilidad | Tabla de sensibilidad y explicación | Cruza al menos 4 valores de `conf` (0.10, 0.25, 0.50, 0.75) y 3 de `iou` (0.30, 0.50, 0.70); registra totales, conteos por clase y desviación estándar entre fotogramas. Identifica duplicados, pérdidas de recall o conteos inestables con evidencia. | No indicado |
| Auditar detecciones | Tabla manual en al menos 5 fotogramas | Registra aciertos, FP y FN con el criterio de misma clase e IoU ≥ 0.5. Estima precisión y recall a `conf=0.25` y `conf=0.50`. | No indicado |
| Explicar errores | Dos recortes: un FP y un FN | Cada recorte se acompaña de una hipótesis de causa y una mitigación. Si usas IA para revisar, decláralo y demuestra a mano el filtrado y la métrica de un fotograma. | No indicado |
| Comparar modelos | Benchmark de `yolo11n` y `yolo11s` | Mismos 30 fotogramas y dispositivo, 3–5 inferencias de calentamiento descartadas, `imgsz=640`, `batch=1`; declara hardware y reporta parámetros, latencia media y p95 de inferencia, FPS del modelo, FPS sobre fotogramas precargados con alcance explícito y detecciones medias. | No indicado |
| Recomendar para el borde | Conclusión de máximo 8 líneas | Justificas la elección para un caso *edge* por el compromiso de Pareto observado, no por cifras de otro equipo. | No indicado |

## S08 — Entrenamiento YOLO con datos propios

**Fuente:** `modulos/modulo3/sesion8.qmd` — «8.4 Formato YOLO y `data.yaml`», «8.5 Particiones sin fuga», «8.7 Evaluación: más allá del mAP», «Práctica guiada (Laboratorio)», «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Usa las 8 imágenes de `coco8` para seguir el flujo, no para estimar calidad en tu dominio. Inspecciona el YAML y un par imagen-etiqueta, dibuja sus cajas y localiza las curvas, la matriz de confusión y `best.pt`. Después prepara el mini-dataset guiado de una clase (`luna`), con 60 imágenes de entrenamiento y 15 de validación. Comprueba visualmente una caja tras convertir de píxeles a YOLO y de vuelta antes de entrenar. La fuente recomienda GPU en Colab; la demostración admite CPU con pocas épocas.

**Para el cuaderno:** La introducción de la práctica dice que `coco8` tiene cuatro clases, mientras que el comentario del paso 3 habla de 24 clases declaradas. No fijes ninguno de esos conteos como requisito: distingue nombres declarados en el YAML de clases presentes en las etiquetas. El paso 6 rotula `metrics.box.maps` como mAP@0.5 por clase; verifica qué intervalo de IoU entrega la versión utilizada antes de nombrar la columna. Para iterar, el desafío manda comparar mejoras en validación y reservar prueba para el reporte final, aunque §8.8 mencione comparar sobre el mismo test.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Inspección del formato, conversión y reflexión | Verificas que la caja reconstruida coincide con la etiqueta y puedes explicar por qué `coco8` no estima el desempeño en datos nuevos. | Formativa |
| Documentar el dataset | Ficha del dataset | Al menos 2 clases y 80 imágenes etiquetadas; fuente, fecha, cámara, licencia o consentimiento, conteos por clase, criterio de etiquetado, decisiones sobre oclusión y truncamiento y justificación de la taxonomía. | No indicado |
| Auditar la partición y las etiquetas | Código del pipeline y reporte de auditoría | `train/val/test` por sesión o escena con semilla fija; reporta conteo y destino de casi duplicados. Verifica `.txt` por imagen, cinco campos por línea, coordenadas normalizadas en `[0, 1]` e ID de clase válido. | No indicado |
| Configurar los datos | `data.yaml` | Raíz, rutas de los splits y nombres de clase concuerdan con los archivos auditados. | No indicado |
| Entrenar y diagnosticar | Registro de la corrida y curvas (`results.png`) | `yolo11n.pt` con `data.yaml`, `epochs`, `imgsz`, `batch`, `patience`, `seed` y `device` documentados; época de selección de `best.pt` y diagnóstico de sobreajuste o subajuste con evidencia. | No indicado |
| Evaluar `best.pt` | Métricas por split y matriz de confusión | Separa `val` de `test`, reservado hasta el final. Reporta mAP@0.5, mAP@[.5:.95], precisión, recall y mAP por clase; no uses `model.val()` como única evidencia. | No indicado |
| Contar y clasificar errores | Tabla de aciertos, FP, FN y conteos por categoría | Aplica explícitamente misma clase e IoU ≥ 0.5; cuantifica las causas de error e indica de qué split salen los ejemplos. | No indicado |
| Mostrar fallos | Recortes de al menos 4 casos: 2 FP y 2 FN | Etiqueta cada caso según la consigna: objeto pequeño, oclusión, borde, desenfoque, iluminación, confusión de clase, etiqueta incorrecta o fondo engañoso. | No indicado |
| Proponer una iteración | Plan de mejora con evidencia | Propón 2 acciones concretas y, si el presupuesto lo permite, ejecuta una y compara la misma métrica en validación. Si usas IA para revisar código, decláralo y explica a mano cómo verificas la conversión píxel → YOLO. | No indicado |

## L04 — Transferencia y ajuste fino con torchvision

**Fuente:** `lab-practicos/4_transfer_learning.qmd` — «Paso 1 — Dataset: subconjunto de FashionMNIST», «Paso 4 — Fine-tuning selectivo con learning rate diferencial», «Paso 5 — Benchmark: precisión vs costo», «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Evalúa si un clasificador de ropa cabe en el presupuesto de un teléfono de 30 ms por fotograma. Trabaja con el subconjunto de tres clases de FashionMNIST (750/120/240 ejemplos previstos para entrenamiento, validación y prueba), verifica el congelamiento de ResNet18, compara su curva de `val_acc` al ajustar solo la cabeza y al descongelar `layer4` con tasas de `1e-5` para el extractor y `1e-3` para la cabeza. En el benchmark, contrasta ResNet18 con MobileNetV3-Small con lote de una imagen y calentamiento; verifica qué mide el reloj antes de recomendar un modelo.

**Para el cuaderno:** `load_subset` selecciona para validación los primeros 40 ejemplos por clase del mismo split del que toma los primeros 250 para entrenamiento; no son conjuntos disjuntos. Además, `Subset` conserva las etiquetas originales (`0`, `1`, `7`), aunque la cabeza tiene 3 salidas. Verifica índices y remapeo antes de entrenar. En el paso 5, `size_MB` se estima a partir de los parámetros FP32; no es el tamaño medido de un archivo. El paso 4 afirma que el ajuste fino no debe degradar la exactitud, mientras S05 advierte que puede no mejorarla. Conserva ese criterio en la rúbrica, pero registra el resultado observado sin dar por sentada la mejora ni atribuir una caída a una única causa.

**Formato de entrega:** cuaderno `lab4_transfer_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Verificar el congelamiento | Tabla de congelamiento | ResNet18 congelado y con `layer4` descongelada: parámetros totales, entrenables y porcentaje. | No indicado |
| Comparar estrategias | Curvas de `val_acc` | Comparación por época entre modelo congelado y ajuste fino diferencial, con interpretación de los resultados. | No indicado |
| Medir costo y exactitud | Tabla de benchmark | Al menos dos arquitecturas; columnas `arch`, `params`, `size_MB`, `latency_ms` y `test_acc`. | No indicado |
| Elegir arquitectura | Párrafo de recomendación | Delimita un escenario (móvil, servidor o tiempo real) y justifica la elección con los números de la tabla. | No indicado |
| Reflexionar | Respuesta razonada | Explicas cuándo el ajuste completo podría superar al selectivo y lo relacionas con el tamaño del dataset. | No indicado |
| Rúbrica: Congelamiento correcto | Tabla de congelamiento | Verificas los parámetros entrenables y explicas por qué cambian. | 30% |
| Rúbrica: Fine-tuning diferencial | Curvas y comparación | Usas tasas separadas y aportas evidencia sobre si el ajuste degrada el desempeño. | 25% |
| Rúbrica: Benchmark | Tabla y análisis | Mides latencia con calentamiento, completas la tabla y extraes conclusiones. | 25% |
| Rúbrica: Recomendación | Párrafo de recomendación | Eliges con criterio de costo para un escenario concreto. | 20% |

## L05 — Inferencia con YOLO

**Fuente:** `lab-practicos/5_yolo_inferencia.qmd` — «Paso 2 — Primera inferencia y estructura de resultados», «Paso 4 — Barrido de umbrales: confianza × IoU», «Paso 6 — Video sintético: procesamiento frame a frame», «Paso 7 — Procesar el video y medir latencia real», «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Empieza por `bus.jpg` con `yolo11n.pt`. Comprueba que las cajas se refieren a la imagen original, dibújalas a mano y barre 4 umbrales de confianza por 3 de IoU para comparar el conteo de personas. Luego genera el video de 80 fotogramas a 20 FPS con un círculo y un rectángulo en movimiento (no es el paneo de S07). Comprueba que se pueda leer, procesa fotograma a fotograma y compara los tiempos medidos con el presupuesto de 20 FPS. En las figuras sintéticas, no presupongas detecciones de clases COCO ni errores que no se observen.

**Para el cuaderno:** En el paso 7 actualizado de L05, el cronómetro empieza antes de leer el fotograma y termina al retornar `writer.write`, después de inferir y dibujar. No incluye el cierre del codificador. No uses la latencia de inferencia sola para afirmar que el bucle de video alcanza 20 FPS. El paso 3 llama naranja al color de las personas, pero la tupla dada se aplica en BGR y no corresponde a ese color; revisa la visualización, sin convertir el tono en requisito.

**Formato de entrega:** cuaderno `lab5_yolo_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Explorar el modelo | Salida de `model.info()` y explicación | Distingues número de parámetros de GFLOPs; no infieres la latencia solo a partir de uno de esos números. | No indicado |
| Leer `Results` | Tabla de la imagen de prueba | Forma y significado de `xyxy`, `conf`, `cls` y `orig_shape`; identifica el sistema de coordenadas. | No indicado |
| Ajustar umbrales | Tabla `conf × iou → n`, gráfica y conclusión | Barrido completo con conteos y recomendación justificada para contar personas. | No indicado |
| Procesar el video | `demo_annotated.mp4` | Video legible y anotado, con correspondencia entre fotogramas de entrada y salida. | No indicado |
| Medir tiempo real | Resumen de latencia y FPS | Media, p95 y FPS efectivo; diagnóstico frente a 20 FPS con alcance explícito de la medición. Si no se alcanza, identifica el cuello de botella y propone una mitigación. | No indicado |
| Auditar errores | Revisión de 3 fotogramas del video anotado | Documenta un FP o FN por fotograma; si no observas ninguno, explica por qué el video sintético resulta un caso fácil. | No indicado |
| Rúbrica: Lectura de resultados | Tabla de `Results` | Explicas qué representa cada campo y su sistema de coordenadas. | 30% |
| Rúbrica: Análisis de umbrales | Barrido, gráfica y recomendación | El barrido está completo y la recomendación se apoya en los conteos. | 25% |
| Rúbrica: Pipeline de video | Video y resumen de tiempos | Procesas, anotas, mides latencia y diagnosticas si cumple el tiempo real. | 25% |
| Rúbrica: Auditoría de errores | Revisión de fotogramas | Inspeccionas y clasificas los FP/FN observados con evidencia. | 20% |

## L06 — Entrenamiento YOLO con datos personalizados

**Fuente:** `lab-practicos/6_yolo_custom.qmd` — «Paso 1 — `coco8`: un dataset de juguete para entender el flujo», «Paso 3 — Generar un dataset sintético propio», «Paso 6 — Leer las curvas de entrenamiento (`results.csv`)», «Paso 8 — Verificar *data leakage* y duplicados cercanos», «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Valida primero el flujo con `coco8`. Luego genera escenas de 416 × 416 con `moon`, `star` y `planet` (120 imágenes de entrenamiento y 40 de validación en el ejemplo). Empareja los nombres de imágenes y etiquetas, reconstruye visualmente una caja y revisa que se ajuste a la figura antes de entrenar `yolo11n`. Lee las curvas en `results.csv`, inspecciona las predicciones de validación y compara ambos splits con huellas de archivo para duplicados exactos y distancias entre miniaturas para casi duplicados.

**Para el cuaderno:** El generador usa la caja del círculo también para la estrella y no toma en cuenta la extensión del anillo del planeta; revisa las cajas sobre las figuras antes de atribuir fallos al modelo. El paso 7 usa `images/val`, aunque el comentario diga «como un test»: etiqueta esa evidencia como validación. No traslades a L06 la evaluación final en `test` ni los cuatro recortes obligatorios del desafío de S08: L06 pide seis ejemplos visuales y al menos un error catalogado.

**Formato de entrega:** cuaderno `lab6_yolo_custom_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Comprobar el flujo | Comandos, métricas finales y explicación de `coco8` | La ejecución sirve para validar el pipeline; las métricas no se presentan como prueba de calidad en el dominio propio. | No indicado |
| Organizar el dataset propio | `images/`, `labels/` y `data.yaml` | Al menos 80 imágenes y 2 clases; las etiquetas tienen formato YOLO válido y las rutas y clases del YAML corresponden a los datos. | No indicado |
| Documentar los datos | Ficha breve (*datasheet*) | Registra origen, captura, etiquetado y limitaciones. | No indicado |
| Guardar y analizar el entrenamiento | Corrida guardada con `results.csv`, curvas y diagnóstico | Curvas de pérdida y mAP; justificas con ellas si observas sobreajuste, subajuste u otra limitación, sin ocultar un mAP bajo. | No indicado |
| Revisar predicciones | 6 ejemplos visuales con análisis de errores | Catalogas al menos un error observado, indicando su tipo (FP, FN, clase confundida o caja imprecisa), y propones una hipótesis. | No indicado |
| Controlar fugas | Resultado del chequeo de duplicados y descripción del split | Evidencia de la comprobación y explicación de la partición por grupo o escena, no aleatoria por imagen. | No indicado |
| Rúbrica: Dataset y etiquetas | Dataset y ficha | Cumples mínimos, formato, estructura y documentación. | 30% |
| Rúbrica: Entrenamiento y curvas | Corrida y diagnóstico | El entrenamiento es reproducible y el diagnóstico se sostiene en las curvas. | 25% |
| Rúbrica: Análisis de errores | Ejemplos visuales y análisis | Presentas los seis ejemplos, clasificas los errores observados y planteas hipótesis de causa. | 25% |
| Rúbrica: Control de leakage | Auditoría y split | Ejecutas el chequeo, presentas evidencia y describes cómo agrupaste las imágenes. | 20% |
