# Chatbot UPQ: clasificación de intenciones con aprendizaje supervisado

Asistente de preguntas frecuentes con información oficial de la **Universidad Politécnica de Querétaro**.
Clasifica la pregunta del usuario en una de **21 intenciones** con TF-IDF y un modelo supervisado de scikit-learn, y responde con la respuesta oficial de esa intención. Si el modelo no está seguro, responde con un mensaje de *fallback* en lugar de inventar.

Todo corre localmente, sin APIs externas.

Tarea Especial 2, Fundamentos de Inteligencia Artificial (FIA 215), UPQ.

## Equipo
| Integrante | GitHub | Aportación principal |
|---|---|---|
| Juan | [@Knives77](https://github.com/Knives77) | Coordinación, investigación, documentación |
| Vany | [@Vannys19](https://github.com/Vannys19) | Corpus de trámites y becas, app en Streamlit |
| Moni | [@RoblesMorenoMonicaMorela](https://github.com/RoblesMorenoMonicaMorela) | Corpus de egreso, unión del corpus, notebook y modelos |
| José Luis | [@Apoquellia](https://github.com/Apoquellia) | Corpus de oferta y servicios, preguntas fuera de dominio, preprocesamiento |

## Resultados

Se compararon cuatro modelos con validación cruzada estratificada de 5 particiones (`GridSearchCV`) y un conjunto de prueba separado (20 %).

| Modelo | F1 macro (validación cruzada) | F1 macro (prueba) |
|---|---|---|
| **Regresión logística** (C = 10) | **0.892** | **0.876** |
| SVM lineal calibrada | 0.888 | 0.876 |
| Naive Bayes complementario | 0.853 | 0.868 |
| K vecinos más cercanos | 0.810 | 0.797 |

- **Modelo elegido:** regresión logística, por su F1 macro en validación cruzada.
- **Umbral de fallback:** 0.37, calibrado con 60 preguntas ajenas a la UPQ. Con él, el bot responde correctamente el 82 % de las preguntas de la UPQ y rechaza el 87 % de las ajenas. La mitad de los errores de clasificación del conjunto de prueba se convierte en un "no entendí" en lugar de una respuesta equivocada.

| Comparación de modelos | Umbral de fallback |
|---|---|
| ![Comparación de modelos](reports/comparacion_modelos.png) | ![Umbral de fallback](reports/umbral_fallback.png) |

![Matriz de confusión del modelo elegido](reports/matriz_confusion_mejor.png)

El análisis completo (exploración, preprocesamiento, matrices de confusión de los 4 modelos, análisis de errores, términos más importantes por intención y calibración del umbral) está en [`notebooks/modelo_upq.ipynb`](notebooks/modelo_upq.ipynb).

## Instalación

Requisitos: **Python 3.10 o superior** y git.

### 1. Clonar el repositorio
```bash
git clone https://github.com/Knives77/Tarea_Especial_2.git
cd Tarea_Especial_2
```

### 2. Crear un entorno e instalar dependencias

Con `venv`:
```bash
python -m venv venv
# Linux o macOS
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Con Anaconda:
```bash
conda create -n chatbot-upq python=3.12
conda activate chatbot-upq
pip install -r requirements.txt
```

## Ejecución

### Abrir el chatbot
Los modelos ya entrenados están en `models/`, así que basta con:
```bash
streamlit run app.py
```
Se abre en el navegador en `http://localhost:8501`.

Si el bot no está seguro, ofrece botones con los dos temas más probables. En la barra lateral se ven las métricas del modelo, la confianza de las tres intenciones más probables para la última pregunta y un control para mover el umbral de fallback.

### Volver a entrenar (opcional)
Si se modifica el corpus, desde la raíz del repositorio:
```bash
python src/unir_corpus.py    # une data/corpus/*.csv en data/corpus_upq.csv y lo valida
python src/entrenar.py       # compara los modelos y guarda models/*.pkl
```

### Abrir el notebook
```bash
jupyter notebook notebooks/modelo_upq.ipynb
```
El notebook ya incluye sus resultados. Para reproducirlos, ejecuta todas las celdas (*Kernel > Restart & Run All*); también regenera `models/` y las gráficas de `reports/`.

## Cómo funciona

```
pregunta del usuario
   -> normalizar()        minúsculas, sin acentos ni signos, abreviaturas expandidas ("q" -> "que")
   -> vectorizador.pkl    TF-IDF de palabras (1-2 gramas) + TF-IDF de caracteres (2-5 gramas)
   -> modelo.pkl          probabilidad de cada una de las 21 intenciones
   -> umbral              si la probabilidad máxima < 0.37: fallback con los 2 temas más probables
   -> ubicaciones         si es de mapa o una pregunta de "dónde": reglas que identifican el lugar
   -> respuesta oficial   desde data/corpus_upq.csv
```

- **Ubicaciones:** el modelo sabe que la pregunta es de `mapa_instalaciones`, pero no qué lugar busca. `src/ubicaciones.py` lo extrae con reglas: claves de salón ("A201" es Edificio A, segundo piso), edificios, biblioteca, OXXO, estacionamientos y paradas. Si preguntan por un lugar que no está en las fuentes (cafetería, enfermería, Servicios Escolares), lo dice en lugar de inventar.

- **Corpus:** 798 preguntas, 38 por intención, escritas en distintos registros (formales, informales, sin acentos y con abreviaturas). Cada integrante trabajó en su propio archivo de `data/corpus/` y `src/unir_corpus.py` los une y valida.
- **Respuestas:** redactadas a partir de documentos públicos de la UPQ (convocatorias, catálogo de cuotas, calendario escolar, manual del Sistema Integral). Las fuentes están en [`docs/investigacion_upq.md`](docs/investigacion_upq.md) y [`docs/fuentes/`](docs/fuentes/).

### Intenciones
| Tema | Intenciones |
|---|---|
| Trámites y Sistema Integral | `sistema_integral`, `documentos_constancias`, `reinscripcion`, `calendario_escolar` |
| Apoyos | `becas`, `movilidad_academica`, `seguro_facultativo` |
| Egreso | `servicio_social`, `estadias_practicas`, `titulacion` |
| Escolar | `evaluacion_calificaciones`, `costos_cuotas` |
| Ingreso y oferta | `oferta_educativa`, `admision`, `posgrado` |
| Servicios | `idiomas_ingles`, `biblioteca`, `mapa_instalaciones` |
| Conversación | `saludo`, `despedida`, `agradecimiento` |

## Estructura
```
app.py                       interfaz de chat (Streamlit)
data/
  corpus/                    corpus parcial de cada integrante
  corpus_upq.csv             corpus final: texto, intencion, respuesta
  fuera_de_dominio.csv       preguntas ajenas para calibrar el fallback
docs/
  investigacion_upq.md       información oficial recopilada, con fuentes
  defensa.md                 guía para la revisión presencial
  fuentes/                   documentos públicos de la UPQ
models/
  vectorizador.pkl           TF-IDF ajustado
  modelo.pkl                 clasificador elegido
  metadatos.json             modelo, hiperparámetros, métricas y umbral
notebooks/
  modelo_upq.ipynb           ciclo de vida completo del modelo
reports/                     gráficas y tabla de comparación
src/
  preprocesamiento.py        normalización del texto y carga de datos
  modelos.py                 vectorizador, modelos candidatos y calibración del umbral
  entrenar.py                entrenamiento y exportación por línea de comandos
  ubicaciones.py             respuestas específicas por lugar del campus
  unir_corpus.py             unión y validación del corpus
```

## Limitaciones
- Las respuestas con fechas y costos (calendario, becas, reinscripción, cuotas) corresponden al ciclo 2026-2027 y deben actualizarse cada cuatrimestre.
- El modelo reconoce la intención, no extrae datos de la pregunta: a "¿cuánto cuesta la constancia?" responde con la información completa de documentos.
- Las preguntas de una o dos palabras sin término clave son las que más se confunden; el fallback cubre buena parte de esos casos.

El historial de cambios está en [`CHANGELOG.md`](CHANGELOG.md).
