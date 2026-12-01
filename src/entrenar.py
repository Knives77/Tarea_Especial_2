"""Entrena y compara los modelos, calibra el fallback y guarda el mejor.

Uso (desde la raíz del repositorio):
    python src/unir_corpus.py     # genera data/corpus_upq.csv
    python src/entrenar.py        # genera models/*.pkl y reports/

Este archivo solo orquesta los pasos; la lógica vive en módulos aparte:

    src/datos.py         carga de los CSV
    src/evaluacion.py    división, comparación de modelos y regla de elección
    src/umbral.py        calibración del umbral de fallback
    src/persistencia.py  guardado de los .pkl y metadatos

Salidas:
    models/vectorizador.pkl     TF-IDF ajustado (palabras + caracteres)
    models/modelo.pkl           clasificador ganador
    models/metadatos.json       nombre del modelo, hiperparámetros, métricas y umbral
    reports/comparacion_modelos.csv
"""

from __future__ import annotations

import sys
from pathlib import Path

# Permite correrlo como "python src/entrenar.py" desde la raíz del repositorio.
RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import numpy as np  # noqa: E402
from sklearn.base import clone  # noqa: E402

from src.config import CLASE_RECHAZO, DIR_MODELOS, DIR_REPORTES  # noqa: E402
from src.datos import cargar_corpus, cargar_fuera_de_dominio  # noqa: E402
from src.evaluacion import comparar_modelos, dividir, elegir_modelo  # noqa: E402
from src.persistencia import guardar  # noqa: E402
from src.umbral import umbral_para  # noqa: E402


def main() -> None:
    """Corre el ciclo completo: cargar, comparar, elegir, reentrenar con todo, calibrar y guardar."""
    df = cargar_corpus()
    fuera = cargar_fuera_de_dominio()
    n_rechazo = (df["intencion"] == CLASE_RECHAZO).sum()
    print(
        f"Corpus: {len(df)} preguntas, {df['intencion'].nunique() - 1} intenciones + clase de rechazo "
        f"({n_rechazo} ejemplos). Calibración fuera de dominio: {len(fuera)}."
    )

    X_train, X_test, y_train, y_test = dividir(df)
    print(f"Entrenamiento: {len(X_train)} | Prueba: {len(X_test)}\n\nComparación de modelos:")
    tabla, busquedas = comparar_modelos(X_train, y_train, X_test, y_test)

    DIR_REPORTES.mkdir(exist_ok=True)
    tabla.to_csv(DIR_REPORTES / "comparacion_modelos.csv", index=False)

    ganador = tabla.iloc[elegir_modelo(tabla, busquedas, df["texto"], df["intencion"], fuera)]
    print(f"\nModelo elegido: {ganador['modelo']} {ganador['mejores_parametros']}")

    # Modelo final: mismos hiperparámetros, entrenado con todo el corpus. El conjunto de
    # prueba ya cumplió su función (reportar el F1); para la app conviene usar todos los ejemplos.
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
            "intenciones": sorted(set(df["intencion"]) - {CLASE_RECHAZO}),
            "clase_rechazo": CLASE_RECHAZO,
            "ejemplos": len(df),
        },
    )
    print(f"\nGuardado en {DIR_MODELOS.relative_to(RAIZ)}/: vectorizador.pkl, modelo.pkl y metadatos.json")


if __name__ == "__main__":
    main()
