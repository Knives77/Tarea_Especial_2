"""Carga de los CSV del proyecto."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import RUTA_CORPUS, RUTA_FUERA_DOMINIO, RUTA_PRUEBA


def cargar_corpus(ruta: Path = RUTA_CORPUS) -> pd.DataFrame:
    """Lee el corpus unido (``texto``, ``intencion``, ``respuesta``)."""
    if not ruta.exists():
        raise FileNotFoundError(f"No existe {ruta}. Primero corre: python src/unir_corpus.py")
    return pd.read_csv(ruta, dtype=str, keep_default_na=False)


def cargar_fuera_de_dominio(ruta: Path = RUTA_FUERA_DOMINIO) -> list[str]:
    """Lee las preguntas ajenas a la UPQ que sirven para calibrar el fallback."""
    return pd.read_csv(ruta, dtype=str, keep_default_na=False)["texto"].tolist()


def cargar_prueba(ruta: Path = RUTA_PRUEBA) -> pd.DataFrame:
    """Lee la prueba de intenciones parecidas (``texto``, ``intencion_esperada``)."""
    return pd.read_csv(ruta, dtype=str, keep_default_na=False)
