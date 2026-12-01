"""Calibración del umbral de confianza del fallback.

El clasificador siempre devuelve alguna intención. El umbral decide cuándo su
confianza es tan baja que conviene pedir al usuario que reformule en lugar de
arriesgar una respuesta equivocada. Se calibra con datos que el modelo no vio:

- preguntas de la UPQ: probabilidades de validación cruzada;
- preguntas ajenas: ``data/fuera_de_dominio.csv``, que nunca entra al entrenamiento.
"""

from __future__ import annotations

import numpy as np
from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_val_predict

from src.config import CLASE_RECHAZO, SEMILLA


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

    Se elige el umbral que maximiza el promedio de ambas (exactitud balanceada):
    subirlo rechaza más preguntas ajenas, pero también deja sin respuesta preguntas
    válidas; el promedio pesa igual los dos errores.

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


def umbral_para(pipeline, textos, etiquetas, fuera_dominio):
    """Calibra el umbral de un pipeline ya entrenado con probabilidades fuera de muestra.

    - Preguntas de la UPQ: probabilidades de validación cruzada, cada pregunta la
      predice un modelo que no la vio. Se excluyen los ejemplos de la clase de rechazo.
    - Preguntas ajenas: las de ``data/fuera_de_dominio.csv``, que nunca están en el
      entrenamiento, así que se usa el modelo entrenado con todo el corpus. Cuentan
      como rechazadas si el modelo las manda a la clase de rechazo o si su confianza
      queda bajo el umbral.

    Devuelve ``(umbral, curva, confianza_dentro, acierto_dentro, confianza_fuera, fuera_por_clase)``;
    el notebook usa los arreglos para graficar.
    """
    etiquetas = np.asarray(etiquetas)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    proba = cross_val_predict(clone(pipeline), textos, etiquetas, cv=cv, method="predict_proba")
    clases = np.unique(etiquetas)
    dentro = etiquetas != CLASE_RECHAZO
    confianza_dentro = proba[dentro].max(axis=1)
    acierto_dentro = clases[proba[dentro].argmax(axis=1)] == etiquetas[dentro]
    proba_fuera = pipeline.predict_proba(fuera_dominio)
    confianza_fuera = proba_fuera.max(axis=1)
    fuera_por_clase = pipeline.classes_[proba_fuera.argmax(axis=1)] == CLASE_RECHAZO
    umbral, curva = calibrar_umbral(confianza_dentro, acierto_dentro, confianza_fuera, fuera_por_clase)
    return umbral, curva, confianza_dentro, acierto_dentro, confianza_fuera, fuera_por_clase
