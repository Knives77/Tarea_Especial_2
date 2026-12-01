"""Guardar y cargar el modelo entrenado (``models/``).

El vectorizador y el clasificador se guardan por separado (``vectorizador.pkl`` y
``modelo.pkl``) porque así lo pide la tarea; ``metadatos.json`` guarda el nombre
del modelo, sus hiperparámetros, las métricas y el umbral calibrado.
"""

from __future__ import annotations

import json
from functools import lru_cache

import joblib

# El vectorizador guardado apunta a src.preprocesamiento.normalizar y tokenizar;
# importarlo garantiza que joblib los encuentre al cargar el .pkl.
import src.preprocesamiento  # noqa: F401
from src.config import DIR_MODELOS


def guardar(pipeline, metadatos: dict) -> None:
    """Guarda el vectorizador y el clasificador por separado, más sus metadatos."""
    DIR_MODELOS.mkdir(exist_ok=True)
    joblib.dump(pipeline.named_steps["tfidf"], DIR_MODELOS / "vectorizador.pkl")
    joblib.dump(pipeline.named_steps["clf"], DIR_MODELOS / "modelo.pkl")
    with open(DIR_MODELOS / "metadatos.json", "w", encoding="utf-8") as f:
        json.dump(metadatos, f, ensure_ascii=False, indent=2, default=float)


@lru_cache(maxsize=1)
def cargar_modelo():
    """Carga el vectorizador, el clasificador y sus metadatos (una sola vez por proceso)."""
    vectorizador = joblib.load(DIR_MODELOS / "vectorizador.pkl")
    modelo = joblib.load(DIR_MODELOS / "modelo.pkl")
    metadatos = json.loads((DIR_MODELOS / "metadatos.json").read_text(encoding="utf-8"))
    return vectorizador, modelo, metadatos
