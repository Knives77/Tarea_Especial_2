"""Preprocesamiento del texto antes de vectorizarlo con TF-IDF.

Los alumnos escriben con y sin acentos, con abreviaturas ("q", "xq", "info")
y alargando letras ("holaaa"). La función :func:`normalizar` lleva todas esas
variantes a una misma forma para que el vectorizador las cuente como iguales.

El vectorizador se guarda en ``models/vectorizador.pkl`` con una referencia a
:func:`normalizar`, así que la app usa exactamente el mismo preprocesamiento que
el entrenamiento.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
RUTA_CORPUS = RAIZ / "data" / "corpus_upq.csv"
RUTA_FUERA_DOMINIO = RAIZ / "data" / "fuera_de_dominio.csv"

# Abreviaturas y modismos frecuentes en mensajes de alumnos.
ABREVIATURAS = {
    "q": "que",
    "k": "que",
    "xq": "porque",
    "pq": "porque",
    "porq": "porque",
    "x": "por",
    "tmb": "tambien",
    "tb": "tambien",
    "info": "informacion",
    "uni": "universidad",
    "cuatri": "cuatrimestre",
    "profe": "profesor",
    "grax": "gracias",
    "thx": "gracias",
    "ty": "gracias",
    "pls": "por favor",
    "porfa": "por favor",
    "d": "de",
    "sii": "sistema integral",
}

# Palabras vacías del español. Se dejan fuera las interrogativas (cuándo, dónde,
# cuánto, cómo) porque distinguen intenciones: "cuánto cuesta" vs "cuándo es".
# "que" sí se quita: aparece en todas las intenciones y en saludos como "qué onda",
# así que solo agregaba ruido.
STOPWORDS = frozenset(
    """
    a al algo algun alguna algunas alguno algunos ante antes con contra de del desde
    e el ella ellas ellos en entre era eran es esa esas ese eso esos esta estan estas
    este esto estos fue fueron ha han hay la las le les lo los me mi mis mucho muy nos
    o os para pero por que se sea ser si sin sobre son su sus te ti tu tus un una unas uno
    unos y ya yo
    """.split()
)

_NO_ALFANUMERICO = re.compile(r"[^a-z0-9ñ\s]")
_LETRAS_REPETIDAS = re.compile(r"([a-zñ])\1{2,}")
_ESPACIOS = re.compile(r"\s+")


def quitar_acentos(texto: str) -> str:
    """Quita acentos y diéresis pero conserva la ñ."""
    texto = texto.replace("ñ", "\0")
    sin_marcas = "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )
    return sin_marcas.replace("\0", "ñ")


def normalizar(texto: str) -> str:
    """Normaliza un mensaje para el modelo.

    1. Minúsculas y sin acentos.
    2. Quita signos de puntuación y símbolos.
    3. Reduce letras repetidas tres o más veces ("holaaa" -> "hola").
    4. Expande abreviaturas comunes ("q" -> "que").

    >>> normalizar("¿Cuándo es la REINSCRIPCIÓN???")
    'cuando es la reinscripcion'
    >>> normalizar("holaaa q onda, xq no entro al SII")
    'hola que onda porque no entro al sistema integral'
    """
    if not isinstance(texto, str):
        return ""
    texto = quitar_acentos(texto.lower())
    texto = _NO_ALFANUMERICO.sub(" ", texto)
    texto = _LETRAS_REPETIDAS.sub(r"\1", texto)
    palabras = [ABREVIATURAS.get(p, p) for p in texto.split()]
    return _ESPACIOS.sub(" ", " ".join(palabras)).strip()


def tokenizar(texto: str) -> list[str]:
    """Separa un texto ya normalizado en palabras, sin las palabras vacías."""
    return [p for p in texto.split() if p not in STOPWORDS]


def cargar_corpus(ruta: Path = RUTA_CORPUS) -> pd.DataFrame:
    """Lee el corpus unido (``texto``, ``intencion``, ``respuesta``)."""
    if not ruta.exists():
        raise FileNotFoundError(f"No existe {ruta}. Primero corre: python src/unir_corpus.py")
    return pd.read_csv(ruta, dtype=str, keep_default_na=False)


def cargar_fuera_de_dominio(ruta: Path = RUTA_FUERA_DOMINIO) -> list[str]:
    """Lee las preguntas ajenas a la UPQ que sirven para calibrar el fallback."""
    return pd.read_csv(ruta, dtype=str, keep_default_na=False)["texto"].tolist()


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
