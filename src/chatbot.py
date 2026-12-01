"""Lógica del chatbot: clasifica la pregunta y arma la respuesta.

``app.py`` solo dibuja la interfaz y llama a las funciones de este módulo. Así
la interfaz se puede rediseñar sin tocar la clasificación, el rechazo de
preguntas ajenas ni las respuestas por ubicación.

Flujo de :func:`responder`:

1. ``clasificar``: TF-IDF + clasificador -> probabilidad de cada intención.
2. Rechazo: si gana ``fuera_de_dominio`` o la confianza queda bajo el umbral, fallback.
3. Ubicaciones: si la pregunta es de lugar, ``src/ubicaciones.py`` da la respuesta concreta.
4. Sugerencias: si no hubo respuesta, se ofrecen los temas más probables.

Contrato de :func:`responder` (lo que la interfaz puede usar):

- ``rol``: siempre ``"assistant"``.
- ``texto``: respuesta oficial, respuesta por ubicación o mensaje de fallback.
- ``intencion``: intención respondida, ``CLASE_RECHAZO`` si la pregunta es ajena
  a la UPQ o ``None`` si el modelo no estuvo seguro.
- ``lugar``: nombre del lugar detectado en preguntas de ubicación, o ``None``.
- ``confianza``: probabilidad de la intención ganadora (0 a 1).
- ``ranking``: las 3 intenciones más probables, como pares ``(intencion, probabilidad)``.
- ``mapa``: ``True`` si conviene mostrar el mapa del campus (``RUTA_MAPA``).
- ``cercanas``: intenciones sugeridas como botones cuando el modelo duda.
"""

from __future__ import annotations

import re

from src.config import CLASE_RECHAZO, RUTA_MAPA  # noqa: F401  (parte del contrato con app.py)
from src.intenciones import CONVERSACIONALES, NOMBRES  # noqa: F401
from src.persistencia import cargar_modelo
from src.preprocesamiento import normalizar
from src.respuestas import FALLBACK, cargar_respuestas
from src.ubicaciones import es_pregunta_de_lugar, responder_ubicacion

__all__ = [
    "CLASE_RECHAZO", "NOMBRES", "RUTA_MAPA", "FALLBACK",
    "cargar_modelo", "cargar_respuestas", "clasificar", "responder", "responder_tema",
]

# Debajo de esta probabilidad una intención no se ofrece como sugerencia.
CONFIANZA_MINIMA_SUGERENCIA = 0.15
# Debajo de esta confianza el modelo "duda", y si la pregunta nombra un lugar del
# campus se prefiere la respuesta por ubicación ("¿cuántas cafeterías hay?").
CONFIANZA_DUDOSA = 0.5

# Preguntas de horario ("¿a qué hora abre la biblioteca?"): aunque nombren un lugar,
# no son de ubicación, así que no activan la capa de lugares cuando el modelo duda.
_PREGUNTA_DE_HORARIO = re.compile(r"\b(horario|hora|abre|cierra|abren|cierran)\b")


def clasificar(pregunta: str) -> list[tuple[str, float]]:
    """Devuelve las intenciones ordenadas de mayor a menor probabilidad."""
    vectorizador, modelo, _ = cargar_modelo()
    proba = modelo.predict_proba(vectorizador.transform([pregunta]))[0]
    orden = proba.argsort()[::-1]
    return [(modelo.classes_[i], float(proba[i])) for i in orden]


def responder(pregunta: str, umbral: float) -> dict:
    """Clasifica la pregunta y arma la respuesta (ver el contrato al inicio del módulo)."""
    ranking = clasificar(pregunta)
    intencion, confianza = ranking[0]
    # Fallback si el modelo la manda a la clase de rechazo o si no está seguro.
    entendida = intencion != CLASE_RECHAZO and confianza >= umbral
    texto = cargar_respuestas()[intencion] if entendida else FALLBACK
    lugar = None

    # Preguntas de ubicación: el modelo reconoce la intención y las reglas de
    # src/ubicaciones.py identifican el lugar para dar una respuesta concreta. Se usa si:
    # - el modelo eligió mapa_instalaciones,
    # - la pregunta es de "dónde" aunque el tema sea otro ("¿dónde queda la biblioteca?"), o
    # - el modelo dudó (confianza menor a CONFIANZA_DUDOSA), pero la pregunta nombra un
    #   lugar concreto del campus ("¿cuántas cafeterías hay?"). Aquí no se usan los lugares sin dato.
    encontrado = responder_ubicacion(pregunta)
    lugar_concreto = encontrado is not None and encontrado[0] != "Sin dato"
    if encontrado and (
        (entendida and intencion == "mapa_instalaciones")
        or es_pregunta_de_lugar(pregunta)
        or (
            lugar_concreto
            and intencion != CLASE_RECHAZO
            and confianza < CONFIANZA_DUDOSA
            and not _PREGUNTA_DE_HORARIO.search(normalizar(pregunta))
        )
    ):
        lugar, texto = encontrado
        intencion, entendida = "mapa_instalaciones", True

    # Si no hay seguridad, se ofrecen los temas más probables en lugar de adivinar.
    # Si el modelo la mandó a la clase de rechazo, no tiene sentido sugerir temas de la UPQ.
    cercanas = [] if entendida or intencion == CLASE_RECHAZO else [
        i for i, p in ranking[:3]
        if p >= CONFIANZA_MINIMA_SUGERENCIA and i not in CONVERSACIONALES and i != CLASE_RECHAZO
    ][:2]
    return {
        "rol": "assistant",
        "texto": texto,
        "intencion": intencion if entendida or intencion == CLASE_RECHAZO else None,
        "lugar": lugar,
        "confianza": confianza,
        "ranking": ranking[:3],
        "mapa": entendida and intencion == "mapa_instalaciones",
        "cercanas": cercanas,
    }


def responder_tema(intencion: str) -> dict:
    """Respuesta cuando el usuario elige un tema sugerido (``confianza`` es ``None``)."""
    return {
        "rol": "assistant",
        "texto": cargar_respuestas()[intencion],
        "intencion": intencion,
        "lugar": None,
        "confianza": None,
        "ranking": [],
        "mapa": intencion == "mapa_instalaciones",
        "cercanas": [],
    }
