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

Requisitos: **Python 3.11 o superior** (o Anaconda/Miniconda) y git. Los modelos se guardaron con scikit-learn 1.9, por eso `requirements.txt` fija esa versión: con otra, `joblib` podría no cargar los `.pkl`.

### 1. Clonar el repositorio
```bash
git clone https://github.com/Knives77/Tarea_Especial_2.git
cd Tarea_Especial_2
```

### 2. Crear el entorno e instalar dependencias

Elige **una** de las dos opciones.

#### Opción A: Python con `venv` (sin Anaconda)

Revisa la versión con `python --version` (en algunos Linux y Mac el comando es `python3`).

Windows (PowerShell):
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Si PowerShell no deja activar el entorno, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. En `cmd` se activa con `venv\Scripts\activate.bat`.

Linux o macOS:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Opción B: Anaconda o Miniconda

Desde Anaconda Prompt (Windows) o la terminal (Linux y macOS):
```bash
conda env create -f environment.yml
conda activate chatbot-upq
```
`environment.yml` crea el entorno con Python 3.12 e instala las mismas versiones de `requirements.txt`. Para actualizarlo después de un cambio en las dependencias: `conda env update -f environment.yml --prune`.

Cada vez que abras una terminal nueva, activa el entorno (`source venv/bin/activate`, `venv\Scripts\Activate.ps1` o `conda activate chatbot-upq`) antes de correr los comandos de abajo.

## Ejecución

Todos los comandos se corren **desde la raíz del repositorio**.

### Abrir el chatbot
Los modelos ya entrenados están en `models/`, así que basta con:
```bash
streamlit run app.py
```
Se abre en el navegador en `http://localhost:8501`. La primera vez Streamlit puede pedir un correo en la terminal: se deja vacío y se presiona Enter.

Cada respuesta muestra la intención detectada y su confianza; en "¿Cómo lo clasificó el modelo?" se ven las tres intenciones más probables. Si el bot no está seguro, ofrece botones con los dos temas más probables. En la barra lateral, "Sobre el modelo" muestra las métricas y "Modo demostración" permite mover el umbral de fallback.

### Volver a entrenar (opcional)
Si se modifica el corpus:
```bash
python src/unir_corpus.py --minimo 25   # une data/corpus/*.csv en data/corpus_upq.csv y lo valida
python src/entrenar.py                  # compara los modelos, calibra el umbral y guarda models/
```

### Abrir el notebook
```bash
jupyter notebook notebooks/modelo_upq.ipynb
```
El notebook ya incluye sus resultados. Para reproducirlos, ejecuta todas las celdas (*Kernel > Restart & Run All*); también regenera `models/` y las gráficas de `reports/`.

### Pruebas
```bash
python -m src.preprocesamiento    # ejemplos de normalización (doctests)
python -m src.ubicaciones         # ejemplos de salones y lugares (doctests)
python src/probar_intenciones.py  # sistema completo con 260 preguntas nuevas; guarda reports/prueba_intenciones.csv
```
Prueba de humo de la interfaz, sin abrir el navegador:
```bash
python -c "from streamlit.testing.v1 import AppTest; at = AppTest.from_file('app.py').run(); assert not at.exception; print('ok')"
```

## Arquitectura

```mermaid
flowchart LR
    P[Pregunta] --> N["normalizar()<br/>preprocesamiento.py"]
    N --> V["TF-IDF palabras + caracteres<br/>vectorizador.pkl"]
    V --> C["Regresión logística<br/>modelo.pkl"]
    C --> R{"¿fuera_de_dominio<br/>o confianza < umbral?"}
    R -- sí --> F[Fallback y temas sugeridos]
    R -- no --> U{"¿Pregunta de lugar?<br/>ubicaciones.py"}
    U -- sí --> L[Respuesta por ubicación]
    U -- no --> O["Respuesta oficial<br/>corpus_upq.csv"]
```

La misma idea en texto:
```
pregunta del usuario
   -> normalizar()        minúsculas, sin acentos ni signos, abreviaturas expandidas ("q" -> "que")
   -> vectorizador.pkl    TF-IDF de palabras (1-2 gramas) + TF-IDF de caracteres (2-5 gramas)
   -> modelo.pkl          probabilidad de las 18 intenciones y de la clase fuera_de_dominio
   -> rechazo             si gana fuera_de_dominio o la probabilidad máxima < 0.31: fallback
   -> ubicaciones         si es de mapa o una pregunta de "dónde": reglas que identifican el lugar
   -> respuesta oficial   desde data/corpus_upq.csv
```

El código está separado en capas. La interfaz (`app.py`) solo dibuja y llama a `src/chatbot.py`. Para entrenar, `src/entrenar.py` y el notebook usan los mismos módulos, así que el análisis y el modelo final hacen exactamente lo mismo.

| Módulo | Qué hace | Lo usa |
|---|---|---|
| `src/config.py` | Rutas del proyecto, semilla y nombre de la clase de rechazo | Todos |
| `src/preprocesamiento.py` | `normalizar()` y `tokenizar()`; el vectorizador guardado apunta a estas funciones | Vectorizador, ubicaciones |
| `src/datos.py` | Carga de los CSV (corpus, fuera de dominio, prueba) | Entrenamiento, notebook, pruebas |
| `src/modelos.py` | Vectorizador TF-IDF y los 4 modelos candidatos con su rejilla | Entrenamiento, notebook |
| `src/umbral.py` | Calibración del umbral de fallback | Entrenamiento, notebook |
| `src/evaluacion.py` | División, comparación con `GridSearchCV` y regla para elegir el modelo | Entrenamiento, notebook |
| `src/persistencia.py` | Guardar y cargar `models/` | Entrenamiento, chatbot |
| `src/intenciones.py` | Nombre visible de cada intención | Chatbot, app |
| `src/respuestas.py` | Respuesta oficial de cada intención y mensaje de fallback | Chatbot |
| `src/ubicaciones.py` | Reglas para salones y lugares del campus | Chatbot |
| `src/chatbot.py` | `responder()`: une clasificación, rechazo, ubicaciones y sugerencias | App, pruebas |
| `src/unir_corpus.py` | Script: une y valida los CSV de cada integrante | Línea de comandos |
| `src/entrenar.py` | Script: entrena, compara, calibra y guarda | Línea de comandos |
| `src/probar_intenciones.py` | Script: prueba el sistema completo con preguntas nuevas | Línea de comandos |
| `app.py` | Interfaz de chat en Streamlit | `streamlit run` |

## Cómo funciona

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
requirements.txt             dependencias para pip
environment.yml              entorno para Anaconda o Miniconda
data/
  corpus/                    corpus parcial de cada integrante y negativos de la clase de rechazo
  corpus_upq.csv             corpus final: texto, intencion, respuesta
  prueba_intenciones.csv     preguntas nuevas para probar confusiones entre intenciones
  fuera_de_dominio.csv       preguntas ajenas para calibrar el umbral (no se entrena con ellas)
docs/
  investigacion_upq.md       información oficial recopilada, con fuentes
  defensa.md                 guía para la revisión presencial
  pendientes.md              checklist de entrega y reparto de trabajo
  fuentes/                   documentos públicos de la UPQ y mapa oficial del campus
models/
  vectorizador.pkl           TF-IDF ajustado
  modelo.pkl                 clasificador elegido
  metadatos.json             modelo, hiperparámetros, métricas y umbral
notebooks/
  modelo_upq.ipynb           ciclo de vida completo del modelo
reports/                     gráficas, tabla de comparación y resultado de la prueba de intenciones
src/
  config.py                  rutas y constantes
  preprocesamiento.py        normalización del texto
  datos.py                   carga de los CSV
  modelos.py                 vectorizador y modelos candidatos
  umbral.py                  calibración del umbral de fallback
  evaluacion.py              comparación de modelos y regla de elección
  persistencia.py            guardar y cargar models/
  intenciones.py             nombres visibles de las intenciones
  respuestas.py              respuestas oficiales y fallback
  ubicaciones.py             respuestas específicas por lugar del campus
  chatbot.py                 lógica del chat (la usa app.py)
  unir_corpus.py             script: unión y validación del corpus
  entrenar.py                script: entrenamiento y exportación
  probar_intenciones.py      script: prueba con intenciones parecidas
```

## Limitaciones
- Las respuestas con fechas y costos (calendario, becas, reinscripción, cuotas) corresponden al ciclo 2026-2027 y deben actualizarse cada cuatrimestre.
- El modelo reconoce la intención, no extrae datos de la pregunta: a "¿cuánto cuesta la constancia?" responde con la información completa de documentos.
- Las preguntas de una o dos palabras sin término clave son las que más se confunden; el fallback cubre buena parte de esos casos.
- El modelo ve palabras, no significado: frases como "biblioteca de C++" o "seguro de mi moto" pueden pasar como preguntas de la UPQ. Se reducen agregando negativos difíciles.

El historial de cambios está en [`CHANGELOG.md`](CHANGELOG.md).
