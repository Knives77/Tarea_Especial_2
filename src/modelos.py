"""Vectorizador TF-IDF y modelos candidatos.

Lo usan tanto ``notebooks/modelo_upq.ipynb`` como ``src/entrenar.py`` para que
el análisis y el entrenamiento final hagan exactamente lo mismo.
"""

from __future__ import annotations

from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC

from src.config import CLASE_RECHAZO, SEMILLA  # noqa: F401  (se reexportan por compatibilidad)
from src.preprocesamiento import normalizar, tokenizar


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
    """Une vectorizador y clasificador para que la validación cruzada ajuste ambos en cada partición."""
    return Pipeline([("tfidf", crear_vectorizador()), ("clf", clasificador)])

