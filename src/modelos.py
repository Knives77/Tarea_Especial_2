"""Vectorizador, modelos candidatos y calibración del umbral de fallback.

Lo usan tanto ``notebooks/modelo_upq.ipynb`` como ``src/entrenar.py`` para que
el análisis y el entrenamiento final hagan exactamente lo mismo.
"""

from __future__ import annotations

import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC

from src.preprocesamiento import normalizar, tokenizar

SEMILLA = 42

# Clase de rechazo: preguntas ajenas a la UPQ, incluidas las que usan palabras de
# nuestras intenciones en otro contexto ("carreras de caballos", "mapa de Europa").
CLASE_RECHAZO = "fuera_de_dominio"


def crear_vectorizador() -> FeatureUnion:
    """TF-IDF combinado de palabras y de caracteres.

    - Palabras (1 y 2 n-gramas): capta frases como "servicio social" o "cuánto cuesta".
    - Caracteres (2 a 5 n-gramas dentro de cada palabra): tolera faltas de ortografía
      ("reinscripsion", "becaa") y palabras que nunca aparecieron completas.
    """
    palabras = TfidfVectorizer(
        preprocessor=normalizar,
        tokenizer=tokenizar,
        token_pattern=None,
        ngram_range=(1, 2),
        sublinear_tf=True,
    )
    caracteres = TfidfVectorizer(
        preprocessor=normalizar,
        analyzer="char_wb",
        ngram_range=(2, 5),
        sublinear_tf=True,
        min_df=2,
    )
    return FeatureUnion([("palabras", palabras), ("caracteres", caracteres)])


def modelos_candidatos() -> dict[str, tuple[object, dict]]:
    """Modelos a comparar y su rejilla de hiperparámetros para GridSearchCV.

    Todos entregan probabilidades (``predict_proba``), que la app necesita para
    decidir si responde o si usa el fallback.
    """
    return {
        "Regresión logística": (
            LogisticRegression(max_iter=5000, random_state=SEMILLA),
            {"clf__C": [1, 10, 100]},
        ),
        "SVM lineal (calibrada)": (
            CalibratedClassifierCV(LinearSVC(random_state=SEMILLA), cv=3),
            {"clf__estimator__C": [0.1, 0.5, 1]},
        ),
        "Naive Bayes complementario": (
            ComplementNB(),
            {"clf__alpha": [0.1, 0.3, 1.0]},
        ),
        "K vecinos más cercanos": (
            KNeighborsClassifier(metric="cosine", weights="distance"),
            {"clf__n_neighbors": [3, 5, 9]},
        ),
    }


def crear_pipeline(clasificador) -> Pipeline:
    return Pipeline([("tfidf", crear_vectorizador()), ("clf", clasificador)])


def calibrar_umbral(
    confianza_dentro: np.ndarray,
    acierto_dentro: np.ndarray,
    confianza_fuera: np.ndarray,
    fuera_rechazada_por_clase: np.ndarray | None = None,
    candidatos: np.ndarray | None = None,
) -> tuple[float, dict]:
    """Elige el umbral de confianza que mejor separa preguntas válidas de ajenas.

    Para cada umbral candidato se mide:

    - ``respondidas_bien``: fracción de preguntas de la UPQ que el bot responde y acierta.
    - ``rechazadas_fuera``: fracción de preguntas ajenas que manda al fallback, ya sea
      porque el modelo las clasificó en la clase de rechazo o porque su confianza
      quedó bajo el umbral.

    Se elige el umbral que maximiza el promedio de ambas (exactitud balanceada).

    Devuelve el umbral y una tabla con la curva para graficarla.
    """
    if candidatos is None:
        candidatos = np.round(np.arange(0.05, 0.91, 0.01), 2)
    respondidas_bien = np.array([np.mean((confianza_dentro >= t) & acierto_dentro) for t in candidatos])
    if fuera_rechazada_por_clase is None:
        fuera_rechazada_por_clase = np.zeros(len(confianza_fuera), dtype=bool)
    rechazadas_fuera = np.array([np.mean((confianza_fuera < t) | fuera_rechazada_por_clase) for t in candidatos])
    puntaje = (respondidas_bien + rechazadas_fuera) / 2
    mejor = int(np.argmax(puntaje))
    curva = {
        "umbral": candidatos,
        "respondidas_bien": respondidas_bien,
        "rechazadas_fuera": rechazadas_fuera,
        "puntaje": puntaje,
    }
    return float(candidatos[mejor]), curva
