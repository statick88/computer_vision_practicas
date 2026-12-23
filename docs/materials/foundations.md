# Fundamentos: ejemplos, prácticas y matrices de entrega

Empieza por el ejemplo guiado para saber qué inspeccionar; después reúne tu propia evidencia para el desafío de sesión o el laboratorio. Los puntos de control son referencias del eBook, no resultados de tu ejecución. En las matrices, **Formativa** identifica la práctica guiada y **No indicado** significa que la fuente no asigna un peso a ese entregable. Las filas de rúbrica se aplican a la evidencia indicada, no añaden entregables ni reparten el peso entre ellos.

La práctica de S06 se trata como ejercicio guiado, sin un L05 propio (L05 corresponde a S07). L03 se comparte entre S03 y S04, y L09 entre S11 y S12. Una entrega de laboratorio no sustituye el desafío de su sesión.

## M00 — Diagnostica los canales de color

**Fuente:** `SETUP.qmd` — «Práctica de salida: diagnostica los canales de color» (`#practica-color`), «Git y GitHub: registra una práctica que otro pueda repetir», «Preguntas de Comprensión», «Desafío de Ingeniería (Anti-IA)» y «Ejercicios».

**Ejemplo y práctica:** Vas a mostrar con Matplotlib una imagen creada en OpenCV. En CPU, genera en memoria el cuadrado sintético de 32 × 32 del ejemplo y predice su apariencia antes de mostrarlo. Compara lado a lado los arreglos sin convertir y convertidos a RGB: registra el píxel central y comprueba que ambas formas sean `(32, 32, 3)` aunque cambie el orden de sus componentes. No necesitas descargar imágenes ni conectar una cámara. Luego reinicia el núcleo o abre una terminal limpia y repite con la variante azul, sin alterar la conversión.

**Nota de la fuente:** la nivelación permite elegir Colab o local, pero «Ejercicios» enumera comprobaciones en ambos entornos. Se distinguen abajo de la práctica de salida; no se presentan ambos como requisito de esa práctica. El ejemplo local usa `cv2.imshow`, pero el eBook indica usar Matplotlib en Colab o sin ventana.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Diagnóstico guiado | Predicción y comparación de los dos paneles | Forma y píxel central antes y después; relación entre el orden de canales y el color visible. | Formativa |
| Práctica de salida: ejecución limpia | Salida observada de la variante azul y explicación | Repetición desde un núcleo reiniciado o una terminal limpia; qué cambió y qué se mantuvo en la conversión. | No indicado |
| Práctica de salida: reproducibilidad | `README.md` breve | Comando o núcleo usado, entorno, salida y explicación suficientes para que otra persona repita la prueba. | No indicado |
| Desafío de ingeniería | Propuesta de entorno para Windows, macOS Apple Silicon y Linux con GPU NVIDIA | Justificación de dependencias y estrategia para evitar conflictos; verificación prevista en cada sistema. | No indicado |
| Ejercicio 1: Colab | Captura de la verificación de versión | Instalación de Ultralytics comprobada en Colab. | No indicado |
| Ejercicio 2: instalación local | Comprobación del entorno `venv` | Versiones de OpenCV, PyTorch y Ultralytics verificadas en ese entorno. | No indicado |
| Ejercicio 3: guardar una imagen | `test.png` | Imagen sintética de 300 × 300 con rectángulo rojo, guardada con `cv2.imwrite`. | No indicado |

## S01 — Fundamentos de Computer Vision y Procesamiento Inteligente de Imágenes

**Fuente:** `modulos/modulo1/sesion1.qmd` — «Práctica guiada (Laboratorio)», pasos 1–6; «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Imagina que debes contar piezas claras sobre una bandeja oscura. Inspecciona la escena guiada de 300 × 420 con dos círculos, un rectángulo y un triángulo; revisa BGR/RGB, gris y HSV, incluido el recuadro rojo de la demostración. Compara traslación, rotación e interpolación; usa el ejemplo de la etiqueta de S01 para contrastar un recorte con la rectificación de perspectiva mediante cuatro esquinas conocidas; contrasta el error absoluto medio de los filtros en los ejemplos de ruido gaussiano y sal y pimienta, y compara ecualización global con CLAHE. Después aplica Otsu, apertura y cierre y contrasta los contornos antes y después del filtro de área. Compara el conteo con los cuatro objetos dibujados y prueba núcleos de `(3, 3)` y `(11, 11)`: ¿qué ocurre con el círculo pequeño?

**Nota de la consigna:** el desafío fija ≥90 % de exactitud en el conteo total y en la clasificación por forma, pero no define cómo agregar la exactitud entre escenas o clases. Conserva el detalle por imagen y declara cómo calculaste cualquier resumen, sin tratarlo como regla oficial. El desafío no es el ejemplo de cuatro objetos ni la entrega de L01. Usa solo OpenCV clásico para el procesamiento: sin redes, modelos preentrenados, APIs de visión, código de referencia copiado ni IA generativa para programar.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada | Figuras intermedias y conteos anotados | Comparación de canales, filtros y contraste; revisión de los cuatro objetos y del efecto del tamaño del núcleo. | Formativa |
| Desafío: datos | Generador y referencia por imagen en el cuaderno `.ipynb` | Al menos 12 escenas propias de fondo oscuro con círculos, cuadrados y triángulos de varios tamaños: 3–10 figuras, ruido gaussiano σ de 10–35 y sal y pimienta de 1–6 % simultáneos, con casos de huecos internos. | No indicado |
| Desafío: implementación | Función `segmentar_y_contar(img_bgr)` en el mismo cuaderno | Devuelve enteros en `n_objetos`, `n_circulos`, `n_cuadrados` y `n_triangulos`, mediante procesamiento clásico. | No indicado |
| Desafío: evaluación | Tabla por imagen de referencia frente a predicción | Comparación de total y clases para examinar la meta del 90 %, con el cálculo empleado explicitado si se presenta un resumen. | No indicado |
| Desafío: fallos | Análisis de al menos dos casos de fallo | Caso identificable, causa técnica y mejora concreta. | No indicado |
| Desafío: conclusión | Un párrafo en el cuaderno | Identifica el parámetro más sensible y relaciona la conclusión con la evidencia. | No indicado |

## S02 — Extracción de características y correspondencias

**Fuente:** `modulos/modulo1/sesion2.qmd` — «2.7 Reconocimiento con características locales: homografía y RANSAC», «Práctica guiada (Laboratorio)», pasos 1–6; «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** En una escena sintética con marcas de carretera, monedas y un polígono, compara mapas de Sobel, Laplaciano y Canny; anota cómo cambia el número de píxeles de borde al variar los umbrales. Luego mide contornos y prueba Hough para segmentos en una región de interés y para círculos. En la segunda escena, busca una tarjeta texturizada, girada 25°, escalada a 0,65 y parcialmente tapada. Inspecciona sus puntos clave con SIFT, ORB y AKAZE; para localizarla, compara SIFT y ORB después del test de razón y RANSAC. Distingue coincidencias retenidas de inliers y coteja el polígono proyectado con la referencia mediante IoU; registra también si no se obtiene homografía.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada | Comparaciones de bordes, detecciones y proyección de la tarjeta | Cambios al variar umbrales; coincidencias retenidas, inliers y cotejo con la referencia cuando hay proyección. | Formativa |
| Desafío: generación de datos | Plantillas, escenas y referencia geométrica en un cuaderno | 3 plantillas texturizadas de al menos 200 × 260 píxeles y 20 escenas con escala 0,4–1,2, rotación de −60° a 60°, ruido gaussiano σ de 5–25, recortes parciales y un distractor parecido. | No indicado |
| Desafío: evaluador | Comparación de SIFT, ORB y AKAZE | OpenCV clásico: detector, descriptor, emparejamiento y verificación geométrica. Registra coincidencias tras el test de razón, inliers RANSAC, tiempo e IoU del polígono respecto a la referencia; sin *deep learning* ni código generado con IA. | No indicado |
| Desafío: tabla comparativa | Tabla de síntesis por algoritmo | Media de inliers, media de IoU y tiempo medio. | No indicado |
| Desafío: conclusiones | Elección justificada del algoritmo | La recomendación se apoya en las mediciones, no solo en el aspecto del polígono. | No indicado |
| Desafío: evaluación de fallos | Análisis de al menos dos condiciones de fallo | Evidencia, causa técnica y mejora concreta. | No indicado |

## S03 — Deep Learning: DNN, Gradient Descent y Backpropagation

**Fuente:** `modulos/modulo2/sesion3.qmd` — «Práctica guiada (Laboratorio)», pasos 1–7; «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Clasifica puntos de un círculo interior y un anillo exterior, un problema que no se resuelve trazando una recta. Visualiza los datos y separa 70 % para entrenamiento, 15 % para validación y 15 % para prueba. Compara alternativas en validación y evalúa en prueba solo el modelo elegido. Antes de entrenar la red de dos capas en NumPy, compara los gradientes analíticos con diferencias finitas en el subconjunto de 40 ejemplos; el punto de control es un error relativo máximo menor que `1e-5`. Compara las curvas de pérdida y las fronteras de decisión con SGD y momentum. Después contrasta el ciclo con `autograd` en PyTorch (SGD, momentum y Adam); distingue las diferencias de implementación de las de inicialización y orden de los lotes. PyTorch pertenece al ejemplo guiado, no al desafío ni a su verificación manual. El laboratorio de enlace es L03, compartido con S04.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada | Comprobación de gradientes, curvas y fronteras | Registra el error relativo; compara los entrenamientos sin asumir que las curvas coincidirán. | Formativa |
| Desafío: datos | Generador y particiones en el cuaderno | Datos no linealmente separables distintos de los círculos del ejemplo; 70 % entrenamiento, 15 % validación y 15 % prueba. | No indicado |
| Desafío: red | Código de la red de dos capas, ReLU, softmax y entropía cruzada | Pase hacia delante y retropropagación analítica de todos los parámetros en NumPy puro: sin frameworks, scikit-learn, autograd ni código generado con IA. | No indicado |
| Desafío: verificación | Comparación con diferencias finitas | Informa el error relativo máximo en una muestra pequeña y contrástalo con `1e-5` (debe ser menor). | No indicado |
| Desafío: optimización | Implementaciones e historial de pérdidas | SGD, SGD con momentum y Adam con corrección de sesgo desde cero; pérdida de entrenamiento y validación en cada época. | No indicado |
| Desafío: tablas comparativas | Tabla de experimentos por optimizador y tasa | Al menos tres tasas de aprendizaje por optimizador; exactitud de validación, época de convergencia y estabilidad (pérdida final de validación). Reporta aparte la exactitud de prueba del único modelo elegido, sin reentrenarlo. | No indicado |
| Desafío: gráficas | Gráficas del experimento y frontera del mejor modelo | Frontera de decisión y explicación propia de por qué la red separa los datos. | No indicado |
| Desafío: conclusión | Media página | Elección de optimizador y tasa de aprendizaje respaldada por los resultados. | No indicado |

## S04 — Diseño y Entrenamiento de Redes Neuronales Convolucionales (CNN)

**Fuente:** `modulos/modulo2/sesion4.qmd` — «Práctica guiada (Laboratorio)», pasos 1–7; «Práctica independiente / Desafío Anti-IA» y «Autoevaluación formativa».

**Ejemplo y práctica:** Entrena un clasificador de círculos, cuadrados y triángulos ruidosos de 32 × 32 píxeles. Genera 300 muestras por clase, separa entrenamiento, validación y prueba (70/15/15) y revisa que un lote completo tenga forma `(64, 1, 32, 32)`; aplica las transformaciones aleatorias solo a entrenamiento. Inspecciona los bloques convolucionales y el recuento de parámetros, y compara curvas y matriz de confusión con el mejor estado de validación. Usa la misma semilla y presupuesto de épocas para contrastar el modelo base, aumento de datos, dropout con penalización de pesos y la combinación; registra la brecha entre entrenamiento y validación en vez de dar por hecho que disminuye.

**Notas de la fuente:** S04 llama *early stopping* a una rutina que restaura el mejor estado por exactitud de validación pero no interrumpe el bucle antes del límite de épocas. No es la parada por paciencia de L03. La introducción de la práctica también anticipa FashionMNIST para L03, pero el enunciado de ese laboratorio genera sus propias formas; no se añade FashionMNIST como requisito.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Práctica guiada | Inspección de lotes, curvas, matriz de confusión y comparación de regularización | Entrenamiento y evaluación separados; lectura de la brecha y de los errores por clase. | Formativa |
| Desafío: hipótesis | Al menos cuatro hipótesis en el cuaderno | Cada hipótesis anticipa un efecto y da una razón técnica comprobable. | No indicado |
| Desafío: código y experimentos | Código y tabla con un experimento por hipótesis | Misma partición, semilla y número de épocas; cambia solo la variable estudiada. Compara exactitud de entrenamiento y validación; reserva prueba para una evaluación final del checkpoint seleccionado, sin reentrenar. Contrasta la mejora en validación con la meta de ≥5 puntos porcentuales sobre el modelo base. Sin pesos preentrenados, AutoML, código generado con IA ni arquitectura copiada sin justificación. | No indicado |
| Desafío: gráficas comparativas | Figuras comparativas en el cuaderno | Cada comparación identifica el modelo base y el cambio probado. | No indicado |
| Desafío: matriz de confusión | Matriz del mejor modelo en validación | Distingue etiquetas reales de predicciones y muestra qué clases se confunden. | No indicado |
| Desafío: análisis de errores | Al menos dos fallos concretos en validación | Imagen, etiqueta real, predicción e hipótesis que explique cada error. | No indicado |
| Desafío: varianza | Repeticiones del modelo base y del mejor | Al menos tres semillas; media y desviación estándar de la exactitud de validación para ambos. | No indicado |
| Desafío: conclusión | Media página | Justifica qué cambio aportó más y cuál descartarías. | No indicado |

## L01 — Lab 1 — Fundamentos de OpenCV

**Fuente:** `lab-practicos/1_opencv_fundamentos.qmd` — pasos 1–7, en particular «Espacios de color», «Medir la calidad de la segmentación» y «Pipeline completo»; «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Practica primero con la escena de un círculo y un rectángulo sobre fondo claro. Revisa BGR al leer y RGB al mostrar; ensaya la máscara HSV y compara escalado, rotación sin recorte, traslación, volteo y recorte. Después compara ruido y filtrado con la varianza del Laplaciano, y coteja las máscaras global, Otsu y adaptativa contra la referencia usando IoU y Dice. Inspecciona qué contornos sobreviven a la morfología y al filtro de área. Los dos objetos dibujados son el punto de control del pipeline sintético; en la foto propia documenta lo que encuentres, sin suponer el mismo conteo.

**Discrepancias que debes comprobar:** el Paso 1 llama azul al círculo, pero su tripleta BGR `(40, 90, 200)` tiene predominio rojo; la máscara azul del Paso 2 no demuestra el aislamiento de ese círculo. Además, las máscaras no invertidas del Paso 5 pueden señalar el fondo claro, mientras que la referencia del Paso 6 marca las figuras y el Paso 7 usa Otsu invertido. Verifica la polaridad antes de comparar métricas. El Paso 5 imprime todos los contornos, aunque solo dibuja cajas para los que pasan el filtro de área: distingue ambos conteos.

Reúne la evidencia en `lab1_opencv_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Recorrido guiado | Vistas de color, transformaciones y máscaras | Inspección de canales y polaridad; comparación de máscaras con la referencia y del conteo antes y después del filtro de área. | Formativa |
| 1. Segmentación | Pipeline aplicado a dos imágenes | Una imagen sintética y una foto real propia; número de objetos y cajas delimitadoras en cada una. | No indicado |
| 2. Umbralización | Tabla por imagen | Método, objetos detectados, IoU frente a la referencia y observación; incluye como mínimo global, Otsu y adaptativo. | No indicado |
| 3. Filtrado | Barrido sobre una imagen y conclusión de 3 líneas | Gauss, mediana y bilateral para cada condición de ruido: gaussiano con σ = 15, 25 y 40; sal y pimienta con 1 % y 3 %. Registra la varianza del Laplaciano y explica qué filtro usarías en cada caso. | No indicado |
| 4. Comparación de color | Párrafo sobre HSV frente a BGR | Evidencia de un experimento propio con cambios de iluminación que sustente la explicación. | No indicado |
| 5. Reflexión personal | Conclusión de 5–8 líneas | Qué aprendiste, qué te costó y qué harías distinto. | No indicado |
| Rúbrica: Pipeline funcional | Evidencia de la actividad 1 | Funciona en las dos imágenes sin ajustes manuales y maneja errores de ruta. | 30 % |
| Rúbrica: Medición con métricas | Evidencia de la actividad 2 y del Paso 6 | Calcula IoU y Dice correctamente y usa las métricas para elegir el método. | 25 % |
| Rúbrica: Experimento de filtrado | Evidencia de la actividad 3 | Barrido sistemático de ruido por filtro, mediciones y conclusión justificada. | 25 % |
| Rúbrica: Documentación y honestidad | Documentación transversal (incluidas 4 y 5) | Explica el porqué de los pasos y declara limitaciones y errores con evidencia, como un mensaje de error o captura. | 20 % |

## L02 — Características y correspondencias

**Fuente:** `lab-practicos/2_caracteristicas_matching.qmd` — pasos 1–8, en particular «Matching con ratio test de Lowe», «Homografía: localizar un objeto en la escena» y «Análisis: ¿cuándo falla el matching?»; «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Empieza con la escena de formas, líneas y textura suave; compara bordes y contornos y revisa cómo cambia Hough al variar los votos. Luego toma el recorte del rectángulo verde como referencia para buscarlo en una escena girada 25°, escalada a 0,8 y con brillo modificado. Compara SIFT, ORB y AKAZE sobre la misma pareja de imágenes; prueba razones 0,6, 0,75 y 0,9 y examina la diferencia entre retener más coincidencias y obtener una homografía útil. Contrasta el polígono proyectado con el objeto y observa cómo varía la proporción de inliers con rotación, escala o desenfoque. Antes de empezar, comprueba que tu instalación exponga `SIFT_create`.

**Nota de la fuente:** el Paso 1 dibuja un rectángulo de ancho y alto distintos, pero el Paso 3 espera la etiqueta `cuadrado`; verifica la geometría del contorno antes de tratar esa etiqueta como resultado. El mínimo geométrico de cuatro pares de puntos para la homografía no es el umbral inicial de diez coincidencias del ejemplo de `locate_object`.

Reúne la evidencia en `lab2_caracteristicas_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Recorrido guiado | Mapas de borde, detecciones y visualizaciones de coincidencias | Revisión de la proyección sobre el objeto y de la proporción de inliers en las variantes. | Formativa |
| 1. Comparar detectores | Tabla de SIFT, ORB y AKAZE | Misma pareja de imágenes; detector, puntos clave, dimensión del descriptor, coincidencias buenas, inliers RANSAC y tiempo de cómputo. | No indicado |
| 2. Medir robustez | Dos gráficas para el detector elegido | Proporción de inliers frente a rotación (0°–180°) y frente a escala (0,25–2,0); eje Y de 0 a 1 en ambas. | No indicado |
| 3. Localizar | `locate_object` documentada | Explica qué hace RANSAC y por qué `findHomography` necesita al menos cuatro pares de puntos. | No indicado |
| 4. Aplicar a un caso propio | Prueba con dos fotos de un mismo objeto real | Condiciones distintas de ángulo o luz; indica si funcionó y por qué. Si falla, incluye la imagen de coincidencias y una hipótesis. | No indicado |
| 5. Recomendar | Conclusión crítica de 6–10 líneas | Cuándo usarías ORB en vez de SIFT; considera costo computacional y patentes, como pide la consigna. | No indicado |
| Rúbrica: Comparación de detectores | Evidencia de la actividad 1 | Tabla completa con tiempos e interpretación del compromiso entre costo y desempeño. | 25 % |
| Rúbrica: Robustez cuantificada | Evidencia de la actividad 2 | Ambas curvas e interpretación basada en la teoría de escala. | 30 % |
| Rúbrica: Pipeline de homografía | Evidencia de las actividades 3 y 4 | Localiza el objeto propio y explica RANSAC y el mínimo de cuatro puntos. | 25 % |
| Rúbrica: Conclusión y honestidad | Evidencia de las actividades 4 y 5 | Recomendación sustentada en evidencia propia y fallos documentados. | 20 % |

## L03 — Diseño y entrenamiento de CNN en PyTorch

**Fuente:** `lab-practicos/3_cnn_pytorch.qmd` — pasos 1–8, en particular «Diseño de la CNN», «Bucle de entrenamiento con early stopping», «Experimento de regularización» y «Visualizar feature maps»; «Entregables y rúbrica» y «Honestidad técnica».

**Ejemplo y práctica:** Este laboratorio compartido aplica el ciclo de entrenamiento de S03 y el diseño convolucional de S04 a un clasificador de formas sintéticas. Genera círculos, cuadrados y triángulos en gris de 32 × 32; comprueba la forma `(1800, 1, 32, 32)` y el balance de 600 ejemplos por clase en entrenamiento, con 150 por clase en validación y 150 en prueba. Inspecciona un lote y sigue la salida espacial de los bloques (32 → 16 → 8) antes del pooling adaptativo. Sigue las curvas de pérdida y exactitud: comprueba si se activa la parada por paciencia de cuatro épocas sin mejora suficiente en pérdida de validación y revisa la restauración del mejor estado. Compara el modelo base con dropout 0,3, con penalización de pesos `1e-3` y con ambos, y examina la matriz de confusión y un mapa de activación. Informa la exactitud observada incluso si no llegas al 95 % que cita el eBook como comprobación.

**Discrepancias para el cuaderno:** aquí se usan formas sintéticas, no FashionMNIST. El Paso 3 cita 136 131 parámetros, el total de la arquitectura con capa densa de S04, pero el código de L03 usa `BatchNorm2d`, pooling adaptativo y un clasificador diferente. No fuerces ese total: registra el recuento de la arquitectura usada. El `fit` inicial tampoco acepta `weight_decay`; el Paso 7 indica incorporarlo en el optimizador antes de comparar las cuatro configuraciones.

Reúne la evidencia en `lab3_cnn_<tunombre>.ipynb`.

**Matriz de entrega:**

| Actividad | Entregable | Evidencia de logro | Peso |
|---|---|---|---|
| Recorrido guiado | Inspección de datos, lotes y activaciones | Forma, balance, normalización a `[-1, 1]` y separación de los tres conjuntos; relaciona activaciones con la imagen de entrada. | Formativa |
| 1. Justificar el diseño | Tabla de bloques de `ShapeCNN` | Capa, salida, parámetros y propósito; explica la elección de `AdaptiveAvgPool2d` frente a un `Flatten` de tamaño fijo. | No indicado |
| 2. Analizar el entrenamiento | Dos curvas del modelo base: pérdida y exactitud | Muestra entrenamiento y validación; indica en qué época terminó, por qué y qué estado se restauró. Distingue parada anticipada de llegar al límite de épocas. | No indicado |
| 3. Comparar regularización | Tabla de cuatro configuraciones y un párrafo | `val_acc`, `test_acc` y `gap` con la misma partición y semilla; interpreta qué funcionó y por qué. La combinación contrasta el efecto conjunto. | No indicado |
| 4. Analizar errores | Matriz de confusión del modelo base y al menos dos imágenes mal clasificadas | Distingue etiquetas reales de predicciones y plantea una hipótesis por caso; si faltan ejemplos de error, declara lo observado sin fabricarlos. | No indicado |
| 5. Interpretar mapas | Figura del Paso 8 y comentario de 3–5 líneas | Describe qué parecen detectar los canales mostrados en la figura. | No indicado |
| Rúbrica: Diseño justificado | Evidencia de la actividad 1 | Justifica kernel, padding, pooling y clasificador. | 30 % |
| Rúbrica: Entrenamiento correcto | Evidencia de la actividad 2 | Parada por validación, restauración del mejor estado y curvas claras. | 25 % |
| Rúbrica: Experimento controlado | Evidencia de la actividad 3 | Cambios aislados antes de probar la combinación, misma semilla, tabla y conclusión. | 25 % |
| Rúbrica: Análisis de errores | Evidencia de la actividad 4 | Matriz, inspección de ejemplos e hipótesis verificables. | 20 % |
