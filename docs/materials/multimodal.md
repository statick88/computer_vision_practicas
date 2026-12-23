# Prácticas y matrices: segmentación, seguimiento y visión multimodal

Las filas **Formativa** sirven para comprobar la práctica guiada; **No indicado** significa que el eBook no asigna un peso a ese entregable. Las filas **Rúbrica** conservan los pesos por criterio del laboratorio: no son notas por archivo ni se suman a las filas de entrega. Para repetir una práctica, registra el entorno y dispositivo, y comprueba la ejecución desde un kernel limpio (`SETUP.qmd`, «Jupyter Notebook, Spyder y VS Code» y «Convención de Código del Curso»).

## S09 — Segmentación Semántica y Segmentación de Instancias

**Fuente:** `modulos/modulo4/sesion9.qmd` — «9.1 De cajas a máscaras: tres tipos de segmentación», «Práctica guiada (Laboratorio)» (pasos 1–6), «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** En una imagen en gris de 96 × 96 con un círculo o un cuadrado, la tarea es etiquetar cada píxel, no distinguir objetos individuales de la misma clase. Genera los 600 ejemplos de entrenamiento y 120 de validación de la guía. Comprueba las etiquetas de máscara (0: fondo, 1: círculo, 2: cuadrado) y la salida de `SmallUNet` (`B, 3, 96, 96`). Entrena con entropía cruzada ponderada y Dice; registra el mIoU de validación y compara cuatro tríos de imagen, verdad y predicción. Usa la matriz de confusión (filas: verdad; columnas: predicción) para distinguir un error de borde de una confusión de clase.

La práctica guiada de S09 y el laboratorio L07 usan generadores, entradas y pérdidas distintos; sus protocolos no se intercambian.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Inspección de máscaras y reflexión | Relaciona la confusión por píxel con los errores visuales y distingue segmentación semántica, de instancias y panóptica. | Formativa |
| Desafío: implementación | Cuaderno con U-Net modificada y referencia | Compara al menos 2 versiones, justifica la modificación y conserva partición, optimizador, número de épocas y las mismas 3 semillas por configuración. Declara el uso de IA si corresponde. | No indicado |
| Desafío: métricas | Tabla de validación con media ± desviación estándar | Incluye IoU y Dice por clase, mIoU con y sin fondo y al menos una métrica de error de borde o de área. | No indicado |
| Desafío: seguimiento del entrenamiento | Gráficas de entrenamiento | Identifica configuraciones y permite comparar la evolución bajo el mismo protocolo. | No indicado |
| Desafío: errores y conclusión | Análisis visual y recomendación en el cuaderno | Muestra 3 casos que empeoran y 2 que mejoran; relaciona el patrón con la modificación y justifica la elección considerando parámetros o tiempo por época. | No indicado |

## S10 — Object Tracking y Video Analytics

**Fuente:** `modulos/modulo4/sesion10.qmd` — «10.6 Métricas de seguimiento (MOT)», «Práctica guiada (Laboratorio)» (pasos 1–7), «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Simula el paso de tres objetos en 60 fotogramas y la oclusión del objeto 1 del fotograma 20 al 27. Asocia cajas por IoU con el algoritmo húngaro; compara umbrales de 0,1 y 0,8 y observa qué pares sobreviven. Sigue el mismo ID antes y después de la oclusión al variar `max_age` entre 0 y 15; registra cruces por cambio de lado y evalúa FN, FP, cambios de ID y MOTA contra las cajas verdaderas. El paso 6 ilustra `model.track` con ByteTrack sobre video real; esa llamada no se permite en el desafío propio.

**Discrepancias de la guía:** el texto describe una línea vertical `x=60`, pero la tupla que devuelve el paso 1, `(60, 20, 260, 20)`, representa una horizontal. El simulador también agrega una entrada a `frames` cuando un objeto sale del margen, además de la que agrega al final de la iteración. Comprueba geometría y correspondencia fotograma–anotación antes de interpretar un conteo. Mide FN e IDSW por separado: la guía atribuye una reducción de FN a la memoria durante la oclusión, pero el ejemplo no reporta trayectorias perdidas mientras no tienen detección.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Registro de asociaciones, cruces y reflexión | Distingue un falso negativo de un cambio de ID y observa qué cambia al variar el umbral y la memoria. | Formativa |
| Desafío: rastreador y conteo | Notebook o script `.py` reproducible | Implementa asociación por IoU y predicción de velocidad con `iou_thresh`, `max_age` y confirmación opcional `min_hits`; cuenta trayectorias confirmadas por sentido sin duplicarlas. Usa SciPy para la asignación húngara y, si procede, YOLO como detector, no una librería de tracking. | No indicado |
| Desafío: video | Video anotado con ID y trayectoria | El escenario contiene al menos una oclusión y un cruce entre dos objetos; adjunta la referencia de cajas de al menos 60 fotogramas y cita el video si es ajeno. La consigna pide anotación manual y sus restricciones también admiten verdad de base creada por ti para el escenario sintético. | No indicado |
| Desafío: evaluación | Tabla de métricas por configuración | Al menos 3 pares `(iou_thresh, max_age)`; compara MOTA, FN, FP e IDSW con IoU de evaluación de 0,5 y contrasta el conteo por sentido con el real. | No indicado |
| Desafío: diagnóstico | Informe de máximo 1 página | Localiza una pérdida de identidad; explica qué aportarían la apariencia o la asociación en dos etapas y discute `max_age` alto con `iou_thresh` bajo. | No indicado |

## S11 — Vision Transformers y Modelos Modernos de Visión Artificial

**Fuente:** `modulos/modulo5/sesion11.qmd` — «11.3 Vision Transformer (ViT)», «Práctica guiada (Laboratorio)» (pasos 1–6), «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Clasifica círculos, cuadrados y triángulos sintéticos de 32 × 32 con color y posición variables. Empieza con 3 tokens de dimensión 4: comprueba que cada fila de atención suma 1. Luego divide la imagen en parches de 8 × 8, inspecciona los 16 tokens antes de añadir `[CLS]` y verifica que el mini-ViT devuelve un logit por clase. Entrena y compara las curvas de validación con `ShapeCNN` sobre los mismos datos. Separa este experimento de la comparación de latencia en CPU de ViT y ResNet preentrenados: etiqueta el accuracy@1 de los metadatos como publicado para esos pesos, no como una medición propia.

**Preparación de entradas:** en el paso 6 actualizado del eBook, `benchmark` recibe `weights.transforms()` de cada variante. Aplica esa transformación a la misma imagen RGB antes de medir, porque no todos los pesos esperan la misma resolución. L09 se comparte con S12; no sustituye este desafío.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Comprobaciones de formas, curvas y tabla de modelos preentrenados | Verifica normalización y dimensiones, y separa la latencia medida de la precisión publicada. | Formativa |
| Desafío: implementación | Notebook o script `.py` reproducible con mini-ViT y CNN propios | Incluye atención multicabeza, parches, `[CLS]`, posiciones, bloques y cabeza. Mini-ViT de ≤ 500 k parámetros y CNN de presupuesto similar. El mini-ViT no usa `nn.MultiheadAttention`, `nn.TransformerEncoder` ni `torchvision.models.vision_transformer`. | No indicado |
| Desafío: verificación | Tests de forma y equivalencia | Comprueba la forma de salida y, con una cabeza, una diferencia absoluta máxima menor que `1e-5` frente a tu atención escalada manual. | No indicado |
| Desafío: comparación desde cero | Resultados de 3 semillas en CSV o DataFrame | Mantiene el mismo número de épocas y optimizador; registra accuracy de validación (media ± desviación), parámetros, tiempo por época y latencia de inferencia con lote 1. | No indicado |
| Desafío: ajuste de modelos preentrenados | Resultados comparativos de `vit_b_16` y `resnet18` | Ajusta solo la cabeza del ViT en un subconjunto real de 3 clases; reporta accuracy y tiempo de entrenamiento frente a ResNet con el mismo protocolo de S05. | No indicado |
| Desafío: visualización | Curva de accuracy frente al tamaño del entrenamiento y gráfico para el informe | Identifica modelos y tamaños de entrenamiento; la consigna propone como ejemplo 10 %, 25 %, 50 % y 100 %. | No indicado |
| Desafío: interpretación | Informe de máximo 1 página, con tabla y al menos un gráfico | Usa tus resultados para discutir el sesgo inductivo y el coste cuadrático de la atención; considera la entrada de 512 × 512 con parches de 16 × 16. | No indicado |

## S12 — IA Multimodal y Aplicaciones Avanzadas de Computer Vision

**Fuente:** `modulos/modulo5/sesion12.qmd` — «12.5 Extracción documental: OCR, layout y validación», «Práctica guiada (Laboratorio)» (pasos 1–6 y preguntas de reflexión), «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Usa el catálogo sintético de círculos, cuadrados y triángulos para comparar una plantilla CLIP con el ensamble sobre las mismas imágenes y etiquetas. Recupera una imagen con una consulta textual y contrasta descripciones BLIP con y sin prompt frente a lo visible. Después, ponte en el caso de un equipo de facturación: compara tres salidas OCR simuladas con sus referencias (correcta, total alterado y campo ausente), registra la coincidencia exacta por campo y revisa qué alertas genera la validación. Este ejercicio usa texto OCR simulado; el desafío sí empieza con imágenes de facturas.

**Discrepancias de la guía:** el comentario del paso 3 dice «30 ejemplos por clase», pero el bucle genera 30 en total, con clases al azar. El paso 1 carga CLIP preentrenado; la nota inicial atribuye la descarga a los pasos 5–6, aunque el paso 6 valida datos simulados y su OCR es opcional. No presupongas un conjunto balanceado ni que la ruta de CPU sea sin descargas.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada y autoevaluación | Comparación de prompts, recuperación y revisión de salidas | Registra las mediciones y vincula las discrepancias de captioning o extracción con evidencia; distingue el promedio global de los resultados por campo. | Formativa |
| Desafío: datos de evaluación | Al menos 15 imágenes de facturas con sus referencias JSON | Incluye ruido realista y datos no vistos al diseñar el pipeline; si usas facturas reales públicas, documenta la procedencia y anonimiza los datos personales. | No indicado |
| Desafío: reconocimiento y extracción | Pipeline de imagen a campos | Extrae `nit`, `fecha`, `subtotal`, `iva` y `total`; declara herramientas y justifica su elección por coste, privacidad, latencia y precisión esperada. | No indicado |
| Desafío: validación | Estado y alertas por factura | Registra `auto_ok`, `revisar` o `rechazada`, con errores identificables de formato de NIT, fecha futura, consistencia aritmética o duplicado por NIT+fecha+total. | No indicado |
| Desafío: evaluación | Tabla por campo y tasa de revisión | Reporta exact match, precisión y recall por campo, con extracciones fallidas como nulos; distingue la tasa de `revisar` + `rechazada` del promedio global. | No indicado |
| Desafío: análisis de errores | Recortes y propuestas de mejora | Identifica los 3 errores más frecuentes, muestra el origen visual de cada uno y propone una acción concreta. | No indicado |
| Desafío: decisión | Informe de una página | Reúne diagrama del pipeline, tabla, análisis y una decisión argumentada sobre automatización y revisión humana. | No indicado |
| Criterios de S12 («Se evalúa») | Conjunto de evidencias anterior | Cobertura de datos, corrección de extracción y validación, métricas por campo con nulos, calidad del análisis y claridad del informe. | No indicado |

## L07 — Segmentación semántica con U-Net

**Fuente:** `lab-practicos/7_segmentacion_unet.qmd` — pasos 1–8, «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Segmenta imágenes sintéticas de 128 × 128 con fondo, círculos, cuadrados y triángulos, incluso cuando hay solapamiento. Inspecciona en paralelo cada imagen y su máscara; verifica etiquetas 0–3, lotes de 16 y logits `(16, 4, 128, 128)`. Con 240 ejemplos de entrenamiento y 60 de validación, usa CE+Dice (el Dice de la pérdida excluye el fondo), mide IoU y Dice por clase y mIoU de las 4 clases, y observa qué errores aparecen al restaurar el mejor estado de validación.

**Notas de la fuente:** el entrenamiento guiado restaura por mayor mIoU, aunque la pregunta del paso 6 menciona también menor pérdida de validación. El paso 8 y la rúbrica dicen «al menos dos versiones», mientras la lista de entrega nombra V0/V1/V2; registra esta diferencia, no la conviertas en tres cambios nuevos además de la base. `run_variant` de la guía aún no aplica `dice_w` en la pérdida; comprueba que el cambio declarado realmente se use. Conserva como referencia `lab07-segmentacion-unet/lab07.ipynb` junto a `metrics.py` en la revisión fijada `21bf74bceafcb5e214b42b7a857b318eba8d43fb`; el fragmento «start snippet metrics» del paso 5 permite cotejar las métricas.

Reúne la entrega en `lab7_segmentacion_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Datos | `make_sample` y 4 pares imagen/máscara | Máscaras alineadas y etiquetas válidas con las figuras inspeccionadas. | No indicado |
| Modelo | `SmallUNet` con recuento de parámetros | Verifica la forma de salida y muestra una prueba de la conexión de salto o de su efecto. | No indicado |
| Pérdida y evaluación | CE+Dice, matriz de confusión y métricas | Registra IoU y Dice por clase y mIoU; comprueba la pérdida con un caso de referencia. | No indicado |
| Entrenamiento | Curvas y estado restaurado (`smallunet.pt` en el paso 6) | Muestra loss y mIoU, parada temprana y evidencia de selección del mejor estado en validación. | No indicado |
| Comparación Anti-IA | Tabla V0/V1/V2 e interpretación | Registra hipótesis, un cambio por variante, protocolo controlado y media ± desviación de mIoU con 3 semillas por versión. | No indicado |
| Diagnóstico | Análisis visual de errores | Clasifica casos en error de frontera, confusión de clases u objeto pequeño perdido. | No indicado |
| Rúbrica: Implementación U-Net | Evidencia de la fila Modelo | `SmallUNet` correcta, conexiones de salto y parámetros verificados. | 30% |
| Rúbrica: Pérdida y métricas | Evidencia de Pérdida y evaluación | CE+Dice e IoU/mIoU/Dice correctos. | 25% |
| Rúbrica: Entrenamiento | Evidencia de la fila Entrenamiento | Curvas, parada temprana y restauración del mejor estado. | 25% |
| Rúbrica: Experimentos Anti-IA | Evidencia de Comparación Anti-IA | ≥2 versiones, 3 semillas, control e interpretación. | 20% |

## L08 — Seguimiento y análisis de video

**Fuente:** `lab-practicos/8_tracking_video.qmd` — pasos 1–6, «Práctica independiente / Desafío Anti-IA», «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Cuatro objetos rebotan durante 120 fotogramas en un lienzo de 640 × 360, con detecciones que pueden faltar, desplazarse o ser falsas. Verifica la matriz de IoU de dos pares de cajas con el ejemplo manual antes de activar el seguimiento. Prueba `max_age=15, min_hits=3`, registra trayectorias y cruces por la línea `x=320` y contrasta IDs con la verdad de base a IoU de evaluación de 0,5. Observa qué pasa si un objeto cambia de lado antes de que se confirme su trayectoria; no confundas “no contado” con “no cruzó”.

**Discrepancias de la fuente:** los pasos guiados usan `simulate` y `Obj`, pero la lista de entrega nombra el generador `make_clip`. La introducción presenta Ultralytics como opcional para el paso 6, pero la lista y la rúbrica solicitan la comparación ByteTrack/BoT-SORT. Mantén esa demostración aparte del desafío: `ByteLikeTracker` es propio y no puede llamar a `model.track`. El código de ejemplo no limita ambos rastreadores al mismo tramo; no interpretes una diferencia de IDs únicos como mejora sin comprobar que se comparó el mismo tramo y que hay evidencia de fragmentación.

Reúne la entrega en `lab8_tracking_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Simulación | Generador sintético y 3 fotogramas con cajas verdaderas | Distingue cajas de referencia con ID de detecciones con confianza, con pérdidas y ruido. | No indicado |
| Asociación | `iou_matrix` y `associate` | Coteja con la matriz manual y verifica qué cajas quedan sin pareja tras aplicar el umbral. | No indicado |
| Rastreador base | `CentroidTracker` con salida de pares `(tid, box)` | Prueba predicción, asociación húngara y confirmación con `max_age=15, min_hits=3`. | No indicado |
| Conteo | `side_of_line`, cruces y trayectorias | Registra ID, fotograma y dirección sin duplicar la identidad; explica el sesgo de confirmación del objeto 2. | No indicado |
| Evaluación base | Tabla de 5 configuraciones | Incluye MOTA, FN, FP, IDSW y GT; interpreta los compromisos entre umbral, confirmación y memoria. | No indicado |
| Seguimiento en video real | Corrida de ByteTrack y comparación con BoT-SORT | Muestra IDs y estelas; registra el tramo y los IDs únicos de ambos, sin deducir calidad solo del número de IDs. | No indicado |
| Anti-IA: implementación | `ByteLikeTracker` propio y detecciones con confianza simulada | Usa `0.85` para las cajas de partida y agrega cajas de ruido con confianza entre `0.1` y `0.4` en aproximadamente el 20 % de los fotogramas. Verifica asociación en dos etapas por IoU y húngaro, predictor Kalman simple o de velocidad constante y evidencia de reasociaciones de baja confianza en la segunda etapa. | No indicado |
| Anti-IA: evaluación | Tabla de al menos 3 configuraciones | Varía `(iou_thresh, max_age, high_thresh)` y reporta MOTA, FN, FP, IDSW e IDs creados contra la verdad de base del mismo clip sintético. | No indicado |
| Anti-IA: diagnóstico | Informe de máximo 1 página | Localiza pérdidas de identidad, discute el aporte de la segunda etapa e interpreta el compromiso entre FP, FN e IDSW. | No indicado |
| Rúbrica: Asociación y tracker | Evidencia de Asociación y Rastreador base | IoU, húngaro, confirmación y `max_age` correctos. | 30% |
| Rúbrica: Métricas MOT | Evidencia de Evaluación base | MOTA/FN/FP/IDSW/GT correctos y tabla completa. | 25% |
| Rúbrica: Conteo y trayectorias | Evidencia de Conteo | Cruce por identidad con dirección y sesgo declarado. | 25% |
| Rúbrica: Anti-IA y ByteTrack | Evidencia de las filas Anti-IA y Seguimiento en video real | Dos etapas propias, ≥3 configuraciones, informe y prueba con ByteTrack. | 20% |

## L09 — Vision Transformers e IA multimodal

**Fuente:** `lab-practicos/9_vit_multimodal.qmd` — partes 1–6, «Entregables y Rúbrica» (incluidos los criterios adicionales) y «Checklist de Autoevaluación (Antes de Entregar)».

**Ejemplo y práctica:** En una demo de catálogo visual, primero inspecciona cómo un ViT convierte una entrada de 224 × 224 en 196 parches de 16 × 16 antes de añadir `[CLS]`. Compara un mapa `[CLS]` → parches de la última capa con un *attention rollout* y superpón ambos a la imagen; no los trates como prueba causal de una predicción. Después carga imágenes al catálogo, busca por texto con CLIP y contrasta el ranking con relevancias anotadas (Recall@1/5/10 y mAP). Prueba en la demo las cuatro funciones de la guía: agregar imágenes, buscar, hacer una pregunta visual y generar una descripción con BLIP. Revisa respuestas y descripciones frente a la imagen.

Este es **un solo laboratorio compartido por S11 y S12**: partes 1–3 para ViT, atención y ajuste fino; partes 4–6 para CLIP, BLIP y la demo. No reemplaza las consignas independientes de las sesiones.

**Notas de la fuente:** el informe pide comparar ViT con CNN, pero el ejemplo de ajuste de la parte 3 muestra solo ViT en CIFAR-10 y no fija una CNN ni un protocolo de comparación. El ejemplo de métricas del §4.3 omite consultas sin relevantes al sumar, pero divide por el total de consultas; declara esa convención al informar resultados. S12 promedia logits antes de `softmax`; L09 promedia después del `softmax` sobre textos. No presentes ambos procedimientos como si fueran el mismo ni la salida de L09 como probabilidades calibradas. Para un entorno sin NVIDIA, la rueda CUDA del ejemplo de preparación no es una instrucción universal: consulta `SETUP.qmd`, «Opción 2: Entorno Local».

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Implementación integrada | Notebook completo (`.ipynb` o `.py`) | Código ejecutable para ViT desde cero, visualización de atención, CLIP, BLIP y demo; comprueba las formas de parches y logits. | No indicado |
| Documentación técnica | Informe PDF de 2–3 páginas | Incluye mapas de calor con interpretación, comparativa ViT vs CNN y métricas de recuperación. | No indicado |
| Demostración | Video de 2–3 min o enlace a la demo Gradio/Streamlit | Evidencia del funcionamiento de la carga de imágenes, búsqueda, VQA y descripciones. | No indicado |
| Código fuente | Repositorio GitHub modular | Organiza `models/`, `viz/`, `demo/`, `notebooks/` y comprueba `README`, `requirements.txt` y licencia según el checklist. | No indicado |
| Extensiones de la guía (ejercicios 1.1 y 6.1) | Pruebas de extensión | Explora tamaños variables de imagen y ampliaciones de la demo: guardar o cargar catálogo, filtrar por similitud, buscar por imagen y evaluar si hay referencias. No figuran como entregables obligatorios. | Formativa |
| Rúbrica: ViT Implementation | Implementación integrada | ViT desde cero con parches, MHSA, encoder y cabeza con formas correctas. | 25 pts |
| Rúbrica: Attention Visualization | Implementación e informe | Mapas `[CLS]` → parches y *rollout* con superposiciones e interpretación. | 20 pts |
| Rúbrica: CLIP Pipeline | Implementación e informe | Clasificación zero-shot, recuperación imagen–texto y métricas Recall@K y mAP. | 25 pts |
| Rúbrica: BLIP Integration | Implementación y demo | VQA y captioning generan salidas desde la interfaz. | 15 pts |
| Rúbrica: Demo Interactiva | Demostración y código fuente | Interfaz con carga de catálogo, búsqueda, VQA y captioning. | 15 pts |
| Bonus: Criterios adicionales | Evidencia de las extensiones que realices | La fuente enumera Swin (atención local frente a global), FAISS en más de 10 000 imágenes, LoRA en ViT/CLIP y exportación ONNX/TensorRT; no desglosa puntos por extensión. | +10 pts (bloque) |
