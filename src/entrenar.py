"""Entrena y compara los modelos, calibra el fallback y guarda el mejor.

Uso (desde la raíz del repositorio):
    python src/unir_corpus.py     # genera data/corpus_upq.csv
    python src/entrenar.py        # genera models/*.pkl y reports/

Salidas:
    models/vectorizador.pkl     TF-IDF ajustado (palabras + caracteres)
    models/modelo.pkl           clasificador ganador
    models/metadatos.json       nombre del modelo, hiperparámetros, métricas y umbral
    reports/comparacion_modelos.csv
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import joblib  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.base import clone  # noqa: E402
from sklearn.metrics import accuracy_score, f1_score  # noqa: E402
from sklearn.model_selection import (  # noqa: E402
    GridSearchCV,
    StratifiedKFold,
    cross_val_predict,
    train_test_split,
)

from src.modelos import SEMILLA, calibrar_umbral, crear_pipeline, modelos_candidatos  # noqa: E402
from src.preprocesamiento import cargar_corpus, cargar_fuera_de_dominio  # noqa: E402

DIR_MODELOS = RAIZ / "models"
DIR_REPORTES = RAIZ / "reports"


def dividir(df: pd.DataFrame, proporcion_prueba: float = 0.2):
    """Separa entrenamiento y prueba manteniendo la proporción de cada intención."""
    return train_test_split(
        df["texto"], df["intencion"], test_size=proporcion_prueba, stratify=df["intencion"], random_state=SEMILLA
    )


def comparar_modelos(X_train, y_train, X_test, y_test, verbose: bool = True):
    """Busca hiperparámetros con validación cruzada de 5 particiones y evalúa en prueba.

    Devuelve la tabla de resultados y un diccionario con el GridSearchCV de cada modelo.
    """
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    filas, busquedas = [], {}
    for nombre, (clasificador, rejilla) in modelos_candidatos().items():
        inicio = time.perf_counter()
        busqueda = GridSearchCV(crear_pipeline(clasificador), rejilla, scoring="f1_macro", cv=cv, n_jobs=-1)
        busqueda.fit(X_train, y_train)
        prediccion = busqueda.predict(X_test)
        filas.append(
            {
                "modelo": nombre,
                "mejores_parametros": {k.replace("clf__", ""): v for k, v in busqueda.best_params_.items()},
                "f1_macro_cv": busqueda.best_score_,
                "f1_macro_cv_std": busqueda.cv_results_["std_test_score"][busqueda.best_index_],
                "f1_macro_prueba": f1_score(y_test, prediccion, average="macro"),
                "exactitud_prueba": accuracy_score(y_test, prediccion),
                "segundos": time.perf_counter() - inicio,
            }
        )
        busquedas[nombre] = busqueda
        if verbose:
            f = filas[-1]
            print(f"  {nombre:<28} F1 CV {f['f1_macro_cv']:.3f} ± {f['f1_macro_cv_std']:.3f} | F1 prueba {f['f1_macro_prueba']:.3f}")
    tabla = pd.DataFrame(filas).sort_values(["f1_macro_cv", "f1_macro_prueba"], ascending=False).reset_index(drop=True)
    return tabla, busquedas


def umbral_para(pipeline, textos, etiquetas, fuera_dominio):
    """Calibra el umbral con probabilidades fuera de muestra (sin hacer trampa).

    - Preguntas de la UPQ: probabilidades de validación cruzada, cada pregunta la
      predice un modelo que no la vio.
    - Preguntas ajenas: nunca están en el entrenamiento, así que se usa el modelo
      entrenado con todo el corpus.
    """
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    proba = cross_val_predict(clone(pipeline), textos, etiquetas, cv=cv, method="predict_proba")
    clases = np.unique(etiquetas)
    confianza_dentro = proba.max(axis=1)
    acierto_dentro = clases[proba.argmax(axis=1)] == np.asarray(etiquetas)
    confianza_fuera = pipeline.predict_proba(fuera_dominio).max(axis=1)
    umbral, curva = calibrar_umbral(confianza_dentro, acierto_dentro, confianza_fuera)
    return umbral, curva, confianza_dentro, acierto_dentro, confianza_fuera


def guardar(pipeline, metadatos: dict) -> None:
    """Guarda el vectorizador y el clasificador por separado, más sus metadatos."""
    DIR_MODELOS.mkdir(exist_ok=True)
    joblib.dump(pipeline.named_steps["tfidf"], DIR_MODELOS / "vectorizador.pkl")
    joblib.dump(pipeline.named_steps["clf"], DIR_MODELOS / "modelo.pkl")
    with open(DIR_MODELOS / "metadatos.json", "w", encoding="utf-8") as f:
        json.dump(metadatos, f, ensure_ascii=False, indent=2, default=float)


def main() -> None:
    df = cargar_corpus()
    fuera = cargar_fuera_de_dominio()
    print(f"Corpus: {len(df)} preguntas, {df['intencion'].nunique()} intenciones. Fuera de dominio: {len(fuera)}.")

    X_train, X_test, y_train, y_test = dividir(df)
    print(f"Entrenamiento: {len(X_train)} | Prueba: {len(X_test)}\n\nComparación de modelos:")
    tabla, busquedas = comparar_modelos(X_train, y_train, X_test, y_test)

    DIR_REPORTES.mkdir(exist_ok=True)
    tabla.to_csv(DIR_REPORTES / "comparacion_modelos.csv", index=False)

    ganador = tabla.iloc[0]
    print(f"\nModelo elegido: {ganador['modelo']} {ganador['mejores_parametros']}")

    # Modelo final: mismos hiperparámetros, entrenado con todo el corpus.
    final = clone(busquedas[ganador["modelo"]].best_estimator_)
    final.fit(df["texto"], df["intencion"])

    umbral, curva, *_ = umbral_para(final, df["texto"], df["intencion"], fuera)
    i = int(np.argmax(curva["puntaje"]))
    print(
        f"Umbral de fallback: {umbral:.2f} "
        f"(responde bien {curva['respondidas_bien'][i]:.1%} de las preguntas de la UPQ "
        f"y rechaza {curva['rechazadas_fuera'][i]:.1%} de las ajenas)"
    )

    guardar(
        final,
        {
            "modelo": ganador["modelo"],
            "parametros": ganador["mejores_parametros"],
            "f1_macro_cv": ganador["f1_macro_cv"],
            "f1_macro_prueba": ganador["f1_macro_prueba"],
            "exactitud_prueba": ganador["exactitud_prueba"],
            "umbral": umbral,
            "intenciones": sorted(df["intencion"].unique()),
            "ejemplos": len(df),
        },
    )
    print(f"\nGuardado en {DIR_MODELOS.relative_to(RAIZ)}/: vectorizador.pkl, modelo.pkl y metadatos.json")


if __name__ == "__main__":
    main()
