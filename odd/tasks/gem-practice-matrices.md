# GEM: guías y matrices de prácticas y tareas
Material de repositorio trazable al eBook. gentle-dot mantiene los notebooks y la verificación en Colab.

## Specs
- S1: «haz lo mismo con todas las practicas y ejemplos, asi como las matrices de las tareas».
- S2: «tu desarrolla lo del repositorio y gentle-dot los colab».

## Tasks
- T1 — S1–S2 — Guías del repositorio para M00, S01–S04 y L01–L03 — worker — commit: `55e2b8b`.
- T2 — S1–S2 — Guías del repositorio para S05–S08 y L04–L06 — worker — commit: `990e50d`.
- T3 — S1–S2 — Guías del repositorio para S09–S12 y L07–L09 — worker — commit: `990e50d`.
- T4 — S1–S2 — Integrar índice, catálogo y verificador de guías — inline — verificado localmente; sin commit para no incluir el piloto previo que comparte el README y el manifiesto.

## Log
- L1: haz lo mismo con todas las practicas y ejemplos, asi como las matrices de las tareas
- L2: tu desarrolla lo del repositorio y gentle-dot los colab
- L3: Rama actual `feat/gem-practice-pilot`, con cambios previos en README, manifiesto, docs, odd, pilot y tests. No modificar notebooks `.ipynb`, código de L07, su revisión fija ni el eBook; no publicar.
- L4: 22 guías y matrices enlazadas en `course-map.json` y `README.md`. Pasaron `check_course_map.py`, `check_materials.py` y siete pruebas CLI. La primera comprobación integral detectó que L04–L06 tenían el nombre del cuaderno en línea con el encabezado de la matriz; se movió el nombre al rótulo «Formato de entrega» sin modificar criterios ni relajar el verificador.
- L5: Dos cortes locales independientes y por debajo de ~400 líneas: `55e2b8b` (176 líneas, fundamentos) y `990e50d` (315 líneas, detección y visión avanzada); 491 en conjunto, no una sola unidad de revisión. El segundo corte se evaluó como pasivo, revisión nativa no requerida. No se reejecutaron ejemplos ni Colab: tarea documental; se confirmó que L07 no cambió.
