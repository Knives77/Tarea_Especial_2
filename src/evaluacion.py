"""División de datos, comparación de modelos y regla para elegir el ganador."""

from __future__ import annotations

import time

import pandas as pd
from sklearn.base import clone
from sklearn.metrics import accuracy_score, f1_score, make_scorer
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split

from src.config import CLASE_RECHAZO, SEMILLA
from src.modelos import crear_pipeline, modelos_candidatos
from src.umbral import umbral_para


def dividir(df: pd.DataFrame, proporcion_prueba: float = 0.2):
    """Separa entrenamiento y prueba manteniendo la proporción de cada intención."""
    return train_test_split(
        df["texto"], df["intencion"], test_size=proporcion_prueba, stratify=df["intencion"], random_state=SEMILLA
    )


def intenciones_reales(etiquetas) -> list[str]:
    """Las 18 intenciones de la UPQ, sin la clase de rechazo."""
    return sorted(set(etiquetas) - {CLASE_RECHAZO})


def comparar_modelos(X_train, y_train, X_test, y_test, verbose: bool = True):
    """Busca hiperparámetros con validación cruzada de 5 particiones y evalúa en prueba.

    La métrica es el F1 macro de las **18 intenciones de la UPQ**. La clase de rechazo
    se entrena junto con ellas, pero se evalúa aparte con ``data/fuera_de_dominio.csv``
    al calibrar el umbral: sus ejemplos son muy variados a propósito y, si entraran al
    promedio, el modelo se elegiría por qué tan bien reconoce lo que no es de la UPQ
    en lugar de por qué tan bien responde lo que sí es.

    Devuelve la tabla de resultados y un diccionario con el GridSearchCV de cada modelo.
    """
    etiquetas = intenciones_reales(y_train)
    f1_intenciones = make_scorer(f1_score, average="macro", labels=etiquetas, zero_division=0)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    filas, busquedas = [], {}
    for nombre, (clasificador, rejilla) in modelos_candidatos().items():
        inicio = time.perf_counter()
        busqueda = GridSearchCV(crear_pipeline(clasificador), rejilla, scoring=f1_intenciones, cv=cv, n_jobs=-1)
        busqueda.fit(X_train, y_train)
        prediccion = busqueda.predict(X_test)
        filas.append(
            {
                "modelo": nombre,
                "mejores_parametros": {k.replace("clf__", ""): v for k, v in busqueda.best_params_.items()},
                "f1_macro_cv": busqueda.best_score_,
                "f1_macro_cv_std": busqueda.cv_results_["std_test_score"][busqueda.best_index_],
                "f1_macro_prueba": f1_score(y_test, prediccion, average="macro", labels=etiquetas, zero_division=0),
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


def elegir_modelo(tabla: pd.DataFrame, busquedas: dict, textos, etiquetas, fuera_dominio, verbose: bool = True) -> int:
    """Elige el modelo final y devuelve su posición en ``tabla``.

    Regla, fijada antes de ver resultados de prueba:
    1. Gana el de mayor F1 macro en validación cruzada (``tabla`` ya viene ordenada).
    2. Si otros quedan a menos de una desviación estándar del mejor, es un empate
       estadístico. Se desempata con el sistema completo: el promedio de preguntas de
       la UPQ respondidas bien y de preguntas ajenas rechazadas al calibrar el umbral
       (validación cruzada más ``data/fuera_de_dominio.csv``). No se usa el conjunto
       de prueba ni ``data/prueba_intenciones.csv``, para no elegir con los datos que
       después sirven para reportar el resultado.
    """
    mejor = tabla.iloc[0]
    limite = mejor["f1_macro_cv"] - mejor["f1_macro_cv_std"]
    empatados = tabla[tabla["f1_macro_cv"] >= limite]
    if len(empatados) == 1:
        return 0
    puntajes = {}
    for posicion, fila in empatados.iterrows():
        final = clone(busquedas[fila["modelo"]].best_estimator_).fit(textos, etiquetas)
        _, curva, *_ = umbral_para(final, textos, etiquetas, fuera_dominio)
        puntajes[posicion] = float(curva["puntaje"].max())
        if verbose:
            print(f"  Empate en F1: {fila['modelo']:<28} puntaje del sistema {puntajes[posicion]:.3f}")
    return max(puntajes, key=puntajes.get)
