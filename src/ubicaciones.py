"""Respuestas específicas para preguntas de ubicación dentro del campus.

El clasificador solo sabe que una pregunta es de la intención ``mapa_instalaciones``;
no sabe *qué* lugar busca el usuario. Este módulo extrae el lugar con reglas
(extracción de entidades) y arma una respuesta concreta:

- Salones por su clave: "A201" -> Edificio A, segundo piso.
- Edificios y puntos del mapa: biblioteca, OXXO, estacionamientos, LT1, CIDEA, etc.
- Lugares que no están documentados (cafetería, enfermería, Servicios Escolares...):
  se dice que no hay dato confirmado en lugar de inventarlo.

Fuente: ``docs/investigacion_upq.md``, sección 10, y ``docs/fuentes/mapa_campus_upq.png``;
las cafeterías las confirmó el equipo en el campus.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from src.preprocesamiento import normalizar

DIRECCION = "Carretera Estatal 420 S/N, El Marqués, Querétaro"


@dataclass(frozen=True)
class Lugar:
    nombre: str
    patrones: tuple[str, ...]
    respuesta: str


EDIFICIOS = {
    "a": "el Edificio A, junto a la entrada principal",
    "b": "el Edificio B, al centro y oriente del campus, junto al OXXO",
    "c": "el Edificio C, al norte del campus, junto a un estacionamiento",
    "d": "el Edificio D, donde está la Biblioteca",
    "e": "el edificio LT2 (CIDEA)",
    "f": "el edificio LT3 (CAPTA)",
}
PISOS = {"1": "primer", "2": "segundo", "3": "tercer"}

# El orden importa: se usa el primer lugar que coincida.
LUGARES = (
    Lugar(
        "Centro de Idiomas",
        (r"centro (de )?idiomas", r"\bingles sabatino"),
        "El Centro de Idiomas está en la planta alta del Edificio A, junto a la entrada principal.",
    ),
    Lugar(
        "Biblioteca",
        (r"\bbiblioteca", r"edificio d\b"),
        "La Biblioteca está en el Edificio D. En el segundo piso de ese edificio están los salones D (D201, D202...).",
    ),
    Lugar(
        "OXXO",
        (r"\boxxo", r"\btienda"),
        "El OXXO UPQ está entre el Edificio B y la Biblioteca (Edificio D). "
        "También hay otra cafetería entre el Edificio A y LT1.",
    ),
    Lugar(
        "Cafeterías",
        (r"[ck]afeteri", r"\bcomida", r"\bcomer\b", r"\bsnack", r"\b[ck]afes?\b", r"\bdesayun", r"\balmorz"),
        "En el campus hay dos cafeterías: el OXXO UPQ, entre el Edificio B y la Biblioteca (Edificio D), "
        "y otra entre el Edificio A y LT1, el edificio circular al suroeste.",
    ),
    Lugar(
        "LT2 - CIDEA",
        (r"\bcidea", r"\blt ?2\b", r"salon(es)? e\b"),
        "LT2 es el edificio CIDEA. Ahí están los salones E, en el primer piso (E101, E102...).",
    ),
    Lugar(
        "LT3 - CAPTA",
        (r"\bcapta", r"\blt ?3\b", r"salon(es)? f\b"),
        "LT3 es el edificio CAPTA. Ahí están los salones F: F101 en el primer piso y F201 en el segundo.",
    ),
    Lugar(
        "LT1",
        (r"\blt ?1\b",),
        "LT1 es el edificio circular al suroeste del campus, junto al estacionamiento suroeste.",
    ),
    Lugar(
        "Estacionamientos",
        (r"estacionamiento", r"\bestacion(a|o|ar)\b", r"\bcarro", r"\bcoche"),
        "Hay dos estacionamientos: uno al norte, junto al Edificio C, y otro al suroeste, junto a LT1.",
    ),
    Lugar(
        "Transporte",
        (r"\bparada", r"\bcamion", r"\bautobus", r"\bruta", r"\btransporte", r"como llego", r"como llegar"),
        f"La UPQ está en {DIRECCION}. Las paradas de autobús están en la carretera, frente a la entrada principal.",
    ),
    Lugar(
        "Edificio A",
        (r"edificio a\b",),
        "El Edificio A está junto a la entrada principal. Tiene salones en el primer piso (A101...) y en el segundo (A201...); "
        "en la planta alta está el Centro de Idiomas.",
    ),
    Lugar(
        "Edificio B",
        (r"edificio b\b",),
        "El Edificio B está al centro y oriente del campus, junto al OXXO. Tiene salones en el primer piso (B101...) y en el segundo (B201...).",
    ),
    Lugar(
        "Edificio C",
        (r"edificio c\b",),
        "El Edificio C está al norte del campus, junto a un estacionamiento. Tiene salones en el primer piso (C101...) y en el segundo (C201...).",
    ),
)

# Lugares por los que preguntan, pero que no aparecen en las fuentes oficiales que tenemos.
SIN_DATO = {
    "Servicios Escolares": (r"servicios escolares", r"\bescolares\b", r"control escolar"),
    "la caja": (r"\bcaja\b",),
    "la enfermería o el servicio médico": (r"enfermeri", r"\bmedico\b", r"\bdoctor"),
    "el gimnasio o las canchas": (r"gimnasio", r"\bgym\b", r"cancha"),
    "el auditorio": (r"auditorio",),
    "los baños": (r"\bbanos?\b",),
    "la rectoría": (r"rectori",),
    "los laboratorios de cómputo": (r"laboratorio", r"\blabs?\b"),
}

_PREGUNTA_DE_LUGAR = re.compile(
    r"\b(donde|ubicacion|ubica|ubicado|ubicada|queda|en que (edificio|piso)|como (llego|llegar)|mapa|croquis)\b"
)
_SALON = re.compile(r"\b([a-f])\s?-?\s?([1-3])(\d{2})\b")


def buscar_salon(texto: str) -> str | None:
    """Reconoce claves de salón como A201, b-105 o F 101."""
    m = _SALON.search(texto)
    if not m:
        return None
    letra, piso, numero = m.groups()
    clave = f"{letra.upper()}{piso}{numero}"
    return (
        f"El salón {clave} está en {EDIFICIOS[letra]}, {PISOS[piso]} piso. "
        "La letra indica el edificio y el primer número, el piso."
    )


def es_pregunta_de_lugar(pregunta: str) -> bool:
    """True si la pregunta pide una ubicación ("dónde", "en qué edificio", "cómo llego")."""
    return bool(_PREGUNTA_DE_LUGAR.search(normalizar(pregunta)))


def responder_ubicacion(pregunta: str) -> tuple[str, str] | None:
    """Devuelve ``(lugar, respuesta)`` si la pregunta menciona un lugar conocido.

    >>> responder_ubicacion("¿Dónde está el salón A201?")[0]
    'Salón'
    >>> responder_ubicacion("cuantas cafeterias hay en la universidad")[0]
    'Cafeterías'
    >>> responder_ubicacion("donde esta servicios escolares")[0]
    'Sin dato'
    >>> responder_ubicacion("cuando es la reinscripcion") is None
    True
    >>> es_pregunta_de_lugar("¿Dónde queda la biblioteca?"), es_pregunta_de_lugar("horario de la biblioteca")
    (True, False)
    """
    texto = normalizar(pregunta)
    salon = buscar_salon(texto)
    if salon:
        return "Salón", salon
    for lugar in LUGARES:
        if any(re.search(p, texto) for p in lugar.patrones):
            return lugar.nombre, lugar.respuesta
    for nombre, patrones in SIN_DATO.items():
        if any(re.search(p, texto) for p in patrones):
            return "Sin dato", (
                f"No tengo confirmada la ubicación de {nombre} en la información oficial del campus. "
                "Te recomiendo preguntar en la entrada principal o en Servicios Escolares. "
                "Los edificios que sí tengo ubicados son A, B, C, la Biblioteca (D), LT1, LT2-CIDEA y LT3-CAPTA."
            )
    return None


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
