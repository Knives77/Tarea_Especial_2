# Changelog

Todos los cambios importantes del proyecto se registran aquí.
El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Sin publicar]

### 2026-12-01: Código en módulos, instalación con Anaconda y documentación

#### Agregado
- `environment.yml`: entorno para Anaconda o Miniconda con las mismas versiones de `requirements.txt`.
- README: instalación paso a paso para Windows, Linux y macOS (con `venv` o con Anaconda), sección de pruebas y sección de arquitectura con diagrama y tabla de módulos.
- `docs/pendientes.md`: checklist de entrega con el estado real.

#### Cambiado
- `src/` separado en módulos con una sola responsabilidad cada uno:
  - `config.py`: rutas, semilla y clase de rechazo (antes repetidas en varios archivos).
  - `datos.py`: carga de los CSV (antes en `preprocesamiento.py`).
  - `evaluacion.py`, `umbral.py` y `persistencia.py`: comparación de modelos, calibración del umbral y guardado (antes todo en `entrenar.py` y `modelos.py`). `entrenar.py` queda solo como script que orquesta los pasos.
  - `intenciones.py` y `respuestas.py`: catálogo de intenciones, respuestas oficiales y fallback (antes en `chatbot.py`).
- `src/chatbot.py` conserva las mismas funciones y el mismo contrato de `responder()`, así que `app.py` no cambia.
- El modelo no se reentrenó: las métricas, el umbral y la prueba de intenciones (96.5 %) son los mismos.

#### Eliminado
- Los `.gitkeep` de `data/`, `models/`, `notebooks/`, `reports/` y `src/`, que sobraban porque esas carpetas ya tienen archivos.

### 2026-12-01: Intenciones fusionadas y saludos

#### Cambiado
- De 22 a 18 intenciones: `pagos_reinscripcion` (reinscripción y costos), `oferta_educativa` (carreras y posgrado), `egreso` (servicio social y titulación) y `despedida` (despedida y agradecimiento). Eran las que el modelo confundía y cuyas respuestas se repetían.
- Saludos más amigables y con frases coloquiales ("qué onda wey", "q pex", "quiubo"); mensaje de fallback más amable.
- `src/entrenar.py`: regla de desempate. Si dos modelos quedan a menos de una desviación estándar en F1, gana el que mejor equilibra el sistema completo al calibrar el umbral, sin usar el conjunto de prueba.
- Modelo reentrenado: regresión logística (C = 10), F1 macro 0.828 en validación cruzada, umbral 0.31, 84 % de preguntas de la UPQ respondidas bien, 84 % de preguntas ajenas rechazadas y 96.5 % en la prueba de intenciones.

#### Eliminado
- `docs/fuentes/mapa_campus_satelital.png`: ya no se usa; la nomenclatura de salones la confirmó el equipo en el campus.

### 2026-12-01: Historia, mapa oficial y prueba de intenciones

#### Agregado
- `docs/investigacion_upq.md`, sección 1.1: historia de la UPQ con fuentes (creada en octubre de 2005 como organismo público descentralizado del Gobierno del Estado). La respuesta de `informacion_general` la incluye y suma 8 preguntas.
- Mapa oficial del campus en `docs/fuentes/mapa_campus_upq.png`; el satelital pasa a `docs/fuentes/mapa_campus_satelital.png`.
- `src/ubicaciones.py`: Cafetería KFE, canchas de fútbol, canchas de usos múltiples y talleres co-curriculares; posiciones según el mapa oficial.
- `data/prueba_intenciones.csv` y `src/probar_intenciones.py`: 260 preguntas nuevas para probar confusiones entre intenciones parecidas. Resultado: 96.2 % (antes de los contrastivos, 91.9 %).
- 61 ejemplos contrastivos en el corpus para los pares que se confundían.
- `src/chatbot.py`: la lógica del chat sale de `app.py`; la interfaz solo dibuja.

#### Cambiado
- Respuesta de `mapa_instalaciones` con el mapa oficial.
- Modelo reentrenado: regresión logística (C = 100), F1 macro 0.842 en validación cruzada, umbral 0.44, 84 % de preguntas de la UPQ respondidas bien y 83 % de preguntas ajenas rechazadas.

#### Corregido
- Una pregunta de horario ("¿a qué hora abre la biblioteca?") ya no se responde con la ubicación cuando el modelo duda.

### 2026-11-30: Diseño de la app y dependencias

#### Cambiado
- `app.py`: diseño más limpio. Preguntas sugeridas en la bienvenida, la intención y la confianza como etiqueta en cada respuesta, el detalle de la clasificación en un desplegable, el mapa del campus plegado y la barra lateral reorganizada ("Sobre el modelo" y "Modo demostración").
- `app.py`: si el modelo duda (confianza menor a 50 %) y la pregunta nombra un lugar del campus, responde la ubicación. Ya no sugiere temas cuando la pregunta es fuera de tema.
- `.streamlit/config.toml`: tema cálido en modo claro y oscuro (fondo crema, acento terracota, títulos con serifa) y barra de herramientas mínima.
- `app.py`: la pregunta del usuario va en una burbuja y la respuesta en letra serif, sin burbuja.
- `requirements.txt`: fija scikit-learn 1.9, la versión con la que se guardaron los modelos, y pide Streamlit 1.46 o superior.
- `README.md`: Python 3.11 o superior.

### 2026-11-30: Información general de la UPQ

#### Agregado
- Intención `informacion_general` (38 preguntas): qué es la UPQ, si es pública, contacto, redes sociales, mascotas e identidad. Antes, "¿qué es la UPQ?" se respondía con el mapa.

#### Cambiado
- `data/corpus/moni.csv`: "es pública o privada la UPQ" pasa a `informacion_general`.
- Modelo reentrenado con 22 intenciones: gana la SVM lineal calibrada (F1 macro 0.843 en validación cruzada, empatada con la regresión logística), umbral 0.23, 86 % de preguntas de la UPQ respondidas bien y 76 % de preguntas ajenas rechazadas.
- `README.md`, `docs/defensa.md` y el notebook actualizados con los resultados nuevos.

### 2026-11-30: Clase de rechazo

#### Agregado
- `data/corpus/fuera_de_dominio.csv`: clase de rechazo `fuera_de_dominio` con 150 ejemplos, incluidos negativos difíciles que usan palabras del dominio en otro contexto ("carreras de caballos", "biblioteca de Python", "seguro de mi carro").
- `data/fuera_de_dominio.csv`: 20 negativos difíciles más para evaluar el rechazo (80 en total, no se usan para entrenar).
- Ejemplos contrastivos en el corpus ("carrera de mecatrónica", "biblioteca de la UPQ", "seguro de estudiante UPQ") y preguntas sobre cafeterías en `mapa_instalaciones`.
- Notebook, sección 9.1: comparación del sistema con y sin clase de rechazo.

#### Cambiado
- `src/entrenar.py`: los modelos se eligen por el F1 macro de las 21 intenciones; el rechazo se evalúa aparte. El umbral se calibra contando como rechazadas las preguntas que van a la clase de rechazo.
- `app.py`: la clase de rechazo lleva al fallback y se muestra como "Fuera de tema".
- Modelo, métricas, gráficas, `README.md` y `docs/defensa.md` actualizados: regresión logística (C = 100), umbral 0.30, 87 % de preguntas de la UPQ respondidas bien y 83 % de preguntas ajenas rechazadas.

#### Corregido
- "carreras de caballos" se respondía como oferta educativa con 97 % de confianza.

### 2026-11-30: Ubicaciones y mejoras de la app

#### Agregado
- `src/ubicaciones.py`: respuestas específicas por lugar del campus (claves de salón, edificios, biblioteca, OXXO, estacionamientos, paradas). Avisa cuando un lugar no está en las fuentes oficiales.
- `app.py`: si el bot no está seguro, ofrece botones con los dos temas más probables.

#### Corregido
- `src/ubicaciones.py` y `docs/investigacion_upq.md`: el campus tiene dos cafeterías, el OXXO entre el Edificio B y la Biblioteca, y otra entre el Edificio A y LT1.
- `app.py`: los precios con `$` se mostraban sin el signo porque Streamlit los interpretaba como fórmulas.
- `app.py`: "¿dónde queda la biblioteca?" o "¿dónde está el Centro de Idiomas?" ahora responden la ubicación y no el horario o los cursos.

### 2026-11-30: Modelo, app y documentación

#### Agregado
- `src/preprocesamiento.py`: normalización del texto (minúsculas, sin acentos ni signos, letras repetidas, abreviaturas) y palabras vacías.
- `src/modelos.py`: TF-IDF de palabras y de caracteres, los cuatro modelos candidatos y la calibración del umbral de fallback.
- `src/entrenar.py`: compara los modelos con `GridSearchCV` (5 particiones, F1 macro), calibra el umbral y guarda `models/vectorizador.pkl`, `models/modelo.pkl` y `models/metadatos.json`.
- `notebooks/modelo_upq.ipynb`: exploración, preprocesamiento, comparación de modelos, matrices de confusión, análisis de errores, términos por intención y umbral de fallback.
- `data/corpus_upq.csv`: corpus final de 798 preguntas.
- `reports/`: gráficas y tabla de comparación de modelos.
- `app.py`: chat en Streamlit con historial, sugerencias, confianza por intención, umbral ajustable y mapa del campus.
- `docs/defensa.md`: guía para la revisión presencial.

#### Cambiado
- `README.md`: resultados, instalación paso a paso, ejecución y funcionamiento del sistema.

### 2026-11-30: Corpus completo

#### Agregado
- `data/corpus/*.csv`: 35 preguntas nuevas por intención (38 en total), con variantes formales e informales, sin acentos y con abreviaturas. El corpus queda en 798 preguntas y 21 intenciones.

#### Cambiado
- `docs/pendientes.md`: el corpus pasa a `[listo]` y se indica el siguiente paso.

#### Corregido
- `src/unir_corpus.py`: ya no falla cuando `--salida` apunta fuera del repositorio.

### 2026-11-29: Plantillas del corpus

#### Agregado
- `data/corpus/vany.csv`, `data/corpus/moni.csv` y `data/corpus/joseluis.csv`: plantillas de cada integrante con la respuesta oficial de sus 7 intenciones y preguntas de ejemplo.
- `src/unir_corpus.py`: une los corpus parciales en `data/corpus_upq.csv` y valida el formato, los duplicados, las respuestas por intención y el mínimo de variantes.
- `data/fuera_de_dominio.csv`: preguntas ajenas a la UPQ para calibrar el umbral del fallback.

#### Cambiado
- `docs/pendientes.md`: 21 intenciones (18 de temas y 3 conversacionales) e instrucciones para completar el corpus.

### 2026-11-29: Reparto del corpus

#### Cambiado
- `docs/pendientes.md`: resumen actualizado (16 de 19 temas listos) y reparto de las 18 intenciones del corpus entre Vany, Moni y José Luis, con sus pendientes de investigación.
- Documentación sin emojis; los estados se marcan como `[listo]`, `[verificar]` y `[falta]`.

### 2026-11-27: Investigación del equipo

#### Agregado
- `docs/investigacion_upq.md`: nuevas secciones con la información que reunió el equipo:
  - Calendario escolar septiembre 2026 – agosto 2027 (§11).
  - Servicio social: requisitos, registro F040, reportes bimestrales y liberación (§12).
  - Seguro facultativo: quién tiene derecho y cómo darse de alta (§13).
  - Lineamientos de biblioteca: horario, préstamos y multas (§14).
  - Movilidad académica nacional enero–abril 2027 (§15).
  - Estancias y estadías: requisitos, agenda del proceso, formatos y estatus (§6.2).
  - Becas enero–abril 2027: beca por proyecto, exención por vulnerabilidad y por excelencia (§5.3).
  - Detalles del Sistema Integral: pagos, alta y baja de materias, CAAL y orientación educativa.
- `docs/fuentes/`: calendario escolar, convocatorias de becas y de movilidad, infografías de servicio social y seguro facultativo, lineamientos de biblioteca, agenda de estancias y requisitos de Estancia II.

### 2026-11-25: Paso 1, investigación y estructura inicial

#### Agregado
- Estructura del repositorio: `data/`, `docs/`, `notebooks/`, `src/`, `models/` y `reports/`.
- `.gitignore` para entornos virtuales, cachés de Python y checkpoints de Jupyter.
- `requirements.txt` con las dependencias base: pandas, numpy, scikit-learn, matplotlib, seaborn, joblib, streamlit y jupyter.
- `README.md` base con descripción, integrantes y estructura.
- `docs/investigacion_upq.md` con información oficial de la UPQ y su fuente:
  - Oferta educativa: 7 licenciaturas e ingenierías con su TSU y modalidades.
  - Admisión a licenciatura 2026 y a posgrado enero–abril 2027.
  - Costos de documentos escolares (verificados en 2026) y catálogo de cuotas en UMA.
  - Secciones del Sistema Integral, reglas de evaluación y tipos de beca.
  - Mapa curricular de Ing. en Tecnologías de la Información e Innovación Digital.
  - Centro de Idiomas: curso de inglés enero–abril 2027 (costos, horario y sede).
  - Mapa del campus con edificios, nomenclatura de salones y servicios.
- `docs/pendientes.md`: checklist de lo que falta investigar, con resumen de prioridades e intenciones candidatas.
- `docs/prompt_gemini_investigacion.md`: prompt para que Gemini investigue lo faltante, limitado a fuentes de la UPQ.
- `docs/fuentes/`: documentos públicos usados como fuente:
  - Convocatorias de admisión a licenciatura 2026, posgrado enero–abril 2027 y Centro de Idiomas enero–abril 2027.
  - Catálogo de ingresos propios 2021.
  - Manual del Sistema Integral, módulo de alumnos.
  - Mapa del campus.
