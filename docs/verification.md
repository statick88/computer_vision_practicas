# Verificación del piloto y cambios pendientes

## Prueba local

Se ejecutó `tests/check_pilot.py` en macOS arm64, CPU, Python 3.9.6, NumPy 2.0.2, Matplotlib 3.9.4 y OpenCV 4.11.0. Cada archivo usó un kernel nuevo de Jupyter (`nbclient` 0.10.2, `ipykernel` 6.31.0). Las dependencias se instalaron antes en un entorno virtual aislado; se omitió solo la celda de instalación al probar los notebooks.

- `color_example`: ejecución completa, figura PNG en memoria, forma `(32, 32, 3)` y píxeles centrales `(0, 0, 255)` / `(255, 0, 0)` comprobados. Incluye la práctica guiada.
- `color_exercise`, `color_submission`, `shape_submission`, `lab01_submission`: inicio desde cero sin resolver los TODO. Se verificó que las celdas de estudiante solo contienen comentarios y que no hay salidas guardadas.
- El primer intento del verificador detectó salida a stderr en el ejemplo y se detuvo. No se recuperó ese mensaje; un diagnóstico aislado no lo reprodujo. La siguiente ejecución completa pasó sin stderr.
- Los destinos de los enlaces Colab coinciden con las rutas locales. No se comprobó que los destinos remotos estén disponibles. Colab estaba abierto, pero el control de escritorio denegó confirmar el selector; no se importó ni ejecutó el ejemplo en la nube.

## Comprobación del catálogo

`python3 tests/check_course_map.py` valida las 22 entradas: M00, S01–S12 y L01–L09. Comprueba referencias entre sesiones y laboratorios, existencia de los notebooks declarados y correspondencia de los enlaces de Colab con sus rutas locales. L07 se registra como material existente con la revisión fijada, no como parte del piloto. Una entrada sin notebook no equivale a material entregado.

Tras ampliar el manifiesto, volvieron a pasar los cinco cuadernos del piloto en Jupyter local con CPU: el ejemplo se ejecutó completo y los cuatro materiales de estudiante arrancaron sin resolver los TODO. También pasaron cuatro pruebas de la comprobación del catálogo y se confirmó que no hubo cambios en `lab07-segmentacion-unet/`. Este control no ejecutó Colab ni verificó enlaces remotos.

Para registrar una prueba nueva de Colab, anota la ruta del notebook, la revisión probada, el modo de acceso (archivo local subido o enlace remoto), el tipo de entorno y hasta qué celda se ejecutó. Una carga local no confirma que el enlace de GitHub funcione. Distingue siempre el inicio de una plantilla con TODO de la ejecución completa de un ejemplo.

## Evidencia de Colab aún no sincronizada

El registro de gentle-dot en Engram (`10223`) informa que se revisaron cinco copias de trabajo en Colab: el ejemplo de color se ejecutó completo con figura, y el ejercicio y las tres plantillas ejecutaron sus celdas de preparación sin resolver los TODO. Esas copias corregidas quedaron guardadas en Colab, no en esta rama. La evidencia no confirma que los enlaces a `main` estén disponibles ni que el contenido ejecutado coincida byte por byte con estos archivos. El estado de los enlaces del manifiesto sigue pendiente hasta recibir las exportaciones, cotejarlas y ejecutar la revisión que se va a enlazar.

## Cuadernos incorporados después del piloto

| Unidades | Evidencia en Jupyter local registrada en Engram | Evidencia en Colab y publicación |
|---|---|---|
| S02 y L02 | `10230`: 4/4, ejemplo de correspondencias ejecutado y preparación de ejercicio y plantillas sin soluciones. | `10238`: cuadernos incorporados sin duplicarlos al repositorio y abiertos en Colab. Sin ejecución en Colab ni enlace remoto verificado. |
| S03 | `10233`: 3/3, ejemplo escalar con figura y aserciones; preparación de ejercicio y plantilla sin resolver. El ejemplo no sustituye la red de dos capas ni L03. | `10238`: cuadernos incorporados y abiertos en Colab; sin ejecución en Colab ni enlace remoto verificado. |
| S04 y L03 | `10234`: se probaron los 3 bloques de preparación de datos. No se ejecutaron la arquitectura, el entrenamiento ni la evaluación de S04 por falta de PyTorch en ese kernel. | `10234`: abiertos en Colab mediante carga local; sin ejecución de celdas ni enlace remoto verificado. |

| S05 | `10241`: estructura y sintaxis revisadas; particiones comprobadas con etiquetas sintéticas. No se verificó entrenamiento. | Ambos cuadernos abrieron por carga local; sin entrenamiento verificado en Colab. |
| L04 | `10241`: la plantilla conserva sus `TODO`. | Se ejecutaron en Colab solo las dos celdas de preparación con FashionMNIST: 750/120/240 y sin solapamiento entre entrenamiento y validación. |
| S06 | `10243`: Jupyter comprobó la preparación con 50 imágenes, cinco clases y umbrales 0.50/0.75. Tres `TODO` intactos. | La revisión 3 de `10243` confirma que la preparación también produjo la salida esperada en Colab. No se ejecutaron soluciones. |
| S07 y L05 | `10244`: preparación comprobada en Jupyter (12 combinaciones; video de 80 fotogramas a 20 FPS, con presupuesto de 50 ms por fotograma). | Ambos abrieron mediante carga local. Sin ejecución de celdas en Colab ni mediciones YOLO confirmadas. |
| S08 y L06 | `10248`: preparación comprobada en Jupyter para ambos cuadernos; S08 declara `train/val/test` y L06 `train/val`. Los `TODO` siguen intactos. | Ambos abrieron mediante carga local. No se ejecutaron celdas en Colab ni se verificó entrenamiento YOLO. |
| S09 | `10250`: preparación comprobada en Jupyter con 600 muestras de entrenamiento, 120 de validación, imágenes de 96 × 96, tres clases y tres semillas. Tres `TODO` intactos. | Abrió mediante carga local; no hubo ejecución en Colab. La comprobación de L07 en Colab sigue pendiente y su revisión fijada se conserva. |
| S10 y L08 | `10253`: estructura y sintaxis comprobadas; tres `TODO` intactos por cuaderno. | La preparación pasó en Colab: S10 con 110 fotogramas y oclusión 20–27; L08 con 120 fotogramas y 480 cajas de referencia. No se ejecutaron los desafíos. |
| S11 | `10261`: preparación comprobada en Jupyter, con 90 imágenes, tres clases, 16 parches y 17 tokens incluido `[CLS]`. Cuatro `TODO` intactos. | No se cargó: el controlador de escritorio no abrió el selector de archivos. |
| S12 | Preparación comprobada en Jupyter sin descargas; 4 `TODO` sin soluciones ni salidas guardadas. | Carga pendiente; no se ejecutó OCR ni se evaluaron modelos. |
| L09 | Preparación comprobada en Jupyter sin descargas; 6 `TODO` sin soluciones ni salidas guardadas. Un solo laboratorio para S11 y S12. | Carga pendiente; no se ejecutaron modelos ni la demo. |

Abrir un cuaderno cargado localmente en Colab no prueba sus celdas ni confirma el enlace público a una rama de GitHub. Los enlaces remotos de esta tabla siguen sin verificar.

## Correcciones locales del eBook para la siguiente tanda

Las guías conservan las discrepancias detectadas en el inventario. Al preparar los cuadernos, coteja estos casos con el **eBook local actualizado**, no con el HTML público sin actualizar:

| Unidad | Cambio validado con pruebas offline en el eBook |
|---|---|
| L03 | La función completa `fit` recibe `weight_decay` y lo pasa a Adam. |
| L04 | Entrenamiento y validación usan índices disjuntos; el test queda separado y la etiqueta original `7` se convierte en `2`. |
| S11 | El benchmark usa `weights.transforms()` antes del cronómetro; las dos variantes V1 reciben 224 × 224 y SWAG E2E recibe 384 × 384. |
| L01 | El círculo sintético es azul en BGR. En el fondo claro, los tres métodos marcan objetos oscuros como primer plano. Las cajas y el conteo usan los mismos contornos válidos. |
| S10 | El simulador mantiene un registro por fotograma y una línea vertical en `x=160`. Las tres trayectorias de referencia cruzan la línea; eso no fija el resultado que debe producir el rastreador. |
| L05 | La latencia por fotograma se mide desde la lectura hasta el retorno de la llamada de escritura. Incluye inferencia y dibujo; no es la misma medición que `Results.speed["inference"]`. |
| L06 | Las predicciones de `images/val` son evidencia de validación, no de prueba independiente. La L2 de miniaturas con píxeles escalados a `[0, 1]` no está normalizada; para 32 × 32, negro frente a blanco da `32`. |

Estas pruebas cubren el código mostrado con datos sintéticos o modelos simulados; no acreditan entrenamiento real, latencias, Colab ni enlaces remotos. No se modificaron notebooks ni la revisión fijada de L07.

## Integración pendiente

| Recurso | Acción pendiente |
|---|---|
| eBook | En `SETUP.qmd#practica-color`, enlazar ejemplo, ejercicio y plantilla; en `sesion1.qmd`, enlazar el puente de color y distinguirlo de la práctica de cuatro objetos y el desafío; en `1_opencv_fundamentos.qmd`, enlazar la plantilla L01. Validar anclas y render; corregir las discrepancias del inventario antes de migrar la práctica completa. |
| PowerPoint | Apuntar al mismo ejemplo desde M00, diapositivas 8–9, a la entrega desde la 10 y al puente de color desde M01, diapositiva 5. Enlazar L01 desde M01, diapositiva 7, al destino de la plantilla del manifiesto. No se modificaron diapositivas. |
| PDF | Sin cambios; incorporar enlaces cuando corresponda reexportar la versión de PowerPoint revisada. |
| NotebookLM | Revisar las tres fichas locales y confirmar el episodio de S01 en el cuaderno autorizado; verificar los títulos de S02–S10 y buscar M00, S11, S12 y L01 antes de proponer episodios nuevos. No se modificó el cuaderno. |
| Prácticas | Migrar la guía completa de S01 y preparar materiales de S02–S12 y L02–L09 por módulos; L07 conserva su código existente. Verificar en Colab el piloto antes de ampliar o publicar. |

No se cambió el SHA de `metrics.py`, no se reemplazaron PDF y no se publicaron archivos ni se enviaron invitaciones.
