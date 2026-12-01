# Chatbot UPQ: clasificación de intenciones con aprendizaje supervisado

Asistente de preguntas frecuentes con información oficial de la **Universidad Politécnica de Querétaro**.
Clasifica la pregunta del usuario en una de **18 intenciones** con TF-IDF y un modelo supervisado de scikit-learn, y responde con la respuesta oficial de esa intención. Para no inventar, tiene una **clase de rechazo** entrenada con preguntas ajenas a la UPQ y un **umbral de confianza**: en ambos casos responde con un mensaje de *fallback*.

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

Se compararon cuatro modelos con validación cruzada estratificada de 5 particiones (`GridSearchCV`) y un conjunto de prueba separado (20 %). La métrica es el **F1 macro de las 18 intenciones de la UPQ**; el rechazo de preguntas ajenas se mide aparte.

| Modelo | F1 macro (validación cruzada) | F1 macro (prueba) |
|---|---|---|
| **Regresión logística** (C = 10) | **0.828** | **0.833** |
| SVM lineal calibrada | 0.823 | 0.831 |
| Naive Bayes complementario | 0.791 | 0.790 |
| K vecinos más cercanos | 0.756 | 0.777 |

- **Modelo elegido:** regresión logística. La regla es el mayor F1 macro en validación cruzada; si otro modelo queda a menos de una desviación estándar (empate), se desempata con el sistema completo al calibrar el umbral, sin usar el conjunto de prueba. La regresión logística y la SVM empatan en F1, y la regresión logística gana el desempate (0.839 frente a 0.806).
- **Rechazo de preguntas ajenas:** clase `fuera_de_dominio` (168 ejemplos, incluidos *negativos difíciles* como "carreras de caballos" o "biblioteca de Python") más un umbral de confianza de 0.31. Se evaluó con 80 preguntas ajenas que nunca se usan para entrenar.

| Sistema completo (mismo modelo) | Sin clase de rechazo | **Con clase de rechazo** |
|---|---|---|
| F1 macro de las 18 intenciones | 0.893 | 0.883 |
| Preguntas de la UPQ respondidas bien | 73 % | **84 %** |
| Preguntas ajenas rechazadas | 74 % | **84 %** |
| Negativos difíciles rechazados | 25 % | **60 %** |

**Prueba de intenciones parecidas:** `python src/probar_intenciones.py` evalúa el sistema completo (modelo, rechazo y ubicaciones) con 260 preguntas nuevas de `data/prueba_intenciones.csv`, escritas a propósito con palabras compartidas entre intenciones ("cuánto cuesta la constancia" frente a "cuánto cuesta el cuatrimestre") y con negativos difíciles. Acierta **96.5 %** (251 de 260); antes de agregar ejemplos contrastivos al corpus y de fusionar intenciones acertaba 91.9 %. Como los contrastivos se escribieron después de ver qué fallaba, esta prueba sirve de diagnóstico y no sustituye a la validación cruzada.

| Comparación de modelos | Umbral de fallback |
|---|---|
| ![Comparación de modelos](reports/comparacion_modelos.png) | ![Umbral de fallback](reports/umbral_fallback.png) |

![Matriz de confusión del modelo elegido](reports/matriz_confusion_mejor.png)

El análisis completo (exploración, preprocesamiento, matrices de confusión de los 4 modelos, análisis de errores, términos más importantes por intención y calibración del umbral) está en [`notebooks/modelo_upq.ipynb`](notebooks/modelo_upq.ipynb).

## Instalación

Requisitos: **Python 3.11 o superior** y git. Los modelos se guardaron con scikit-learn 1.9, por eso `requirements.txt` fija esa versión: con otra, `joblib` podría no cargar los `.pkl`.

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

Cada respuesta muestra la intención detectada y su confianza; en "¿Cómo lo clasificó el modelo?" se ven las tres intenciones más probables. Si el bot no está seguro, ofrece botones con los dos temas más probables. En la barra lateral, "Sobre el modelo" muestra las métricas y "Modo demostración" permite mover el umbral de fallback.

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
   -> modelo.pkl          probabilidad de las 18 intenciones y de la clase fuera_de_dominio
   -> rechazo             si gana fuera_de_dominio o la probabilidad máxima < 0.31: fallback
   -> ubicaciones         si es de mapa o una pregunta de "dónde": reglas que identifican el lugar
   -> respuesta oficial   desde data/corpus_upq.csv
```

- **Ubicaciones:** el modelo sabe que la pregunta es de `mapa_instalaciones`, pero no qué lugar busca. `src/ubicaciones.py` lo extrae con reglas: claves de salón ("A201" es Edificio A, segundo piso), edificios, biblioteca, cafeterías, canchas, talleres, estacionamientos y paradas, según el mapa oficial. Si preguntan por un lugar que no está en las fuentes (enfermería, Servicios Escolares), lo dice en lugar de inventar.

- **Corpus:** 1,123 preguntas: 955 de las 18 intenciones (38 a 94 por intención) y 168 de la clase de rechazo. Están escritas en distintos registros (formales, informales, sin acentos y con abreviaturas). Cada integrante trabajó en su propio archivo de `data/corpus/` y `src/unir_corpus.py` los une y valida.
- **Clase de rechazo:** un clasificador siempre elige alguna clase, así que "carreras de caballos" se respondía como oferta educativa con 97 % de confianza. La clase `fuera_de_dominio` aprende esos casos con negativos difíciles, y los ejemplos contrastivos ("carrera de mecatrónica", "biblioteca de la UPQ") evitan que rechace preguntas válidas.
- **Respuestas:** redactadas a partir de documentos públicos de la UPQ (convocatorias, catálogo de cuotas, calendario escolar, manual del Sistema Integral). Las fuentes están en [`docs/investigacion_upq.md`](docs/investigacion_upq.md) y [`docs/fuentes/`](docs/fuentes/).

### Intenciones
| Tema | Intenciones |
|---|---|
| Trámites y Sistema Integral | `sistema_integral`, `documentos_constancias`, `pagos_reinscripcion`, `calendario_escolar` |
| Apoyos | `becas`, `movilidad_academica`, `seguro_facultativo` |
| Egreso | `egreso` (servicio social y titulación), `estadias_practicas` |
| Escolar | `evaluacion_calificaciones` |
| Ingreso y oferta | `informacion_general`, `oferta_educativa` (carreras y posgrado), `admision` |
| Servicios | `idiomas_ingles`, `biblioteca`, `mapa_instalaciones` |
| Conversación | `saludo`, `despedida` (incluye agradecimiento) |

Empezamos con 22 intenciones y juntamos las que el modelo confundía y cuyas respuestas se repetían (reinscripción con costos, oferta con posgrado, servicio social con titulación y despedida con agradecimiento). Con menos clases, cada una tiene más ejemplos y el corpus es más fácil de mantener.

## Estructura
```
app.py                       interfaz de chat (Streamlit)
data/
  corpus/                    corpus parcial de cada integrante y negativos de la clase de rechazo
  corpus_upq.csv             corpus final: texto, intencion, respuesta
  prueba_intenciones.csv     preguntas nuevas para probar confusiones entre intenciones
  fuera_de_dominio.csv       preguntas ajenas para evaluar el rechazo y calibrar el umbral (no se entrena con ellas)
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
  chatbot.py                 lógica del chat: clasificación, rechazo y ubicaciones (la usa app.py)
  probar_intenciones.py      prueba del sistema con preguntas de intenciones parecidas
  unir_corpus.py             unión y validación del corpus
```

## Limitaciones
- Las respuestas con fechas y costos (calendario, becas, reinscripción, cuotas) corresponden al ciclo 2026-2027 y deben actualizarse cada cuatrimestre.
- El modelo reconoce la intención, no extrae datos de la pregunta: a "¿cuánto cuesta la constancia?" responde con la información completa de documentos.
- Las preguntas de una o dos palabras sin término clave son las que más se confunden; el fallback cubre buena parte de esos casos.
- El modelo ve palabras, no significado: frases como "biblioteca de C++" o "seguro de mi moto" pueden pasar como preguntas de la UPQ. Se reducen agregando negativos difíciles.

El historial de cambios está en [`CHANGELOG.md`](CHANGELOG.md).
