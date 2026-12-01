"""Lógica del chatbot: clasifica la pregunta y arma la respuesta.

``app.py`` solo dibuja la interfaz y llama a las funciones de este módulo. Así
la interfaz se puede rediseñar sin tocar la clasificación, el rechazo de
preguntas ajenas ni las respuestas por ubicación.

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

import json
import re
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

# El vectorizador guardado usa src.preprocesamiento.normalizar; importarlo
# garantiza que joblib lo encuentre al cargar el .pkl.
import src.preprocesamiento  # noqa: F401
from src.preprocesamiento import normalizar
from src.ubicaciones import es_pregunta_de_lugar, responder_ubicacion

RAIZ = Path(__file__).resolve().parent.parent
DIR_MODELOS = RAIZ / "models"
RUTA_CORPUS = RAIZ / "data" / "corpus_upq.csv"
RUTA_MAPA = RAIZ / "docs" / "fuentes" / "mapa_campus_upq.png"

FALLBACK = (
    "No estoy seguro de haber entendido tu pregunta, o no es un tema de la UPQ. ¿Puedes escribirla de otra forma? "
    "Puedo ayudarte con becas, reinscripción, calendario, servicio social, estadías, "
    "admisión, carreras, inglés, biblioteca, trámites del Sistema Integral y más."
)

NOMBRES = {
    "admision": "Admisión",
    "agradecimiento": "Agradecimiento",
    "becas": "Becas",
    "biblioteca": "Biblioteca",
    "calendario_escolar": "Calendario escolar",
    "costos_cuotas": "Costos y cuotas",
    "despedida": "Despedida",
    "documentos_constancias": "Documentos y constancias",
    "estadias_practicas": "Estancias y estadías",
    "evaluacion_calificaciones": "Evaluación y calificaciones",
    "idiomas_ingles": "Inglés y CAAL",
    "informacion_general": "Información general",
    "mapa_instalaciones": "Mapa e instalaciones",
    "movilidad_academica": "Movilidad académica",
    "oferta_educativa": "Oferta educativa",
    "posgrado": "Posgrado",
    "reinscripcion": "Reinscripción",
    "saludo": "Saludo",
    "seguro_facultativo": "Seguro facultativo",
    "servicio_social": "Servicio social",
    "sistema_integral": "Sistema Integral",
    "titulacion": "Titulación",
    "fuera_de_dominio": "Fuera de tema",
}

CONVERSACIONALES = {"saludo", "despedida", "agradecimiento"}
CLASE_RECHAZO = "fuera_de_dominio"
CONFIANZA_MINIMA_SUGERENCIA = 0.15
CONFIANZA_DUDOSA = 0.5

# Preguntas de horario ("¿a qué hora abre la biblioteca?"): aunque nombren un lugar,
# no son de ubicación, así que no activan la capa de lugares cuando el modelo duda.
_PREGUNTA_DE_HORARIO = re.compile(r"\b(horario|hora|abre|cierra|abren|cierran)\b")


@lru_cache(maxsize=1)
def cargar_modelo():
    """Carga el vectorizador, el clasificador y sus metadatos (una sola vez por proceso)."""
    vectorizador = joblib.load(DIR_MODELOS / "vectorizador.pkl")
    modelo = joblib.load(DIR_MODELOS / "modelo.pkl")
    metadatos = json.loads((DIR_MODELOS / "metadatos.json").read_text(encoding="utf-8"))
    return vectorizador, modelo, metadatos


@lru_cache(maxsize=1)
def cargar_respuestas() -> dict[str, str]:
    """Respuesta oficial de cada intención, tomada del corpus."""
    df = pd.read_csv(RUTA_CORPUS, dtype=str, keep_default_na=False)
    return df.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()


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
