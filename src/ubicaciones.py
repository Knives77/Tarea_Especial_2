"""Respuestas específicas para preguntas de ubicación dentro del campus.

El clasificador solo sabe que una pregunta es de la intención ``mapa_instalaciones``;
no sabe *qué* lugar busca el usuario. Este módulo extrae el lugar con reglas
(extracción de entidades) y arma una respuesta concreta:

- Salones por su clave: "A201" -> Edificio A, segundo piso.
- Edificios y puntos del mapa: biblioteca, cafeterías, canchas, talleres, estacionamientos, LT1, CIDEA, etc.
- Lugares que no están documentados (enfermería, Servicios Escolares...):
  se dice que no hay dato confirmado en lugar de inventarlo.

Fuente: mapa oficial "Cardenal, conoce tu nueva universidad" (``docs/fuentes/mapa_campus_upq.png``)
y ``docs/investigacion_upq.md``, sección 10. La nomenclatura de salones sale del mapa satelital
anotado (``docs/fuentes/mapa_campus_satelital.png``).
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
    "a": "el Edificio A, al sur del Edificio B",
    "b": "el Edificio B, al centro del campus",
    "c": "el Edificio C, al norte del campus",
    "d": "el Edificio D, donde está la Biblioteca",
    "e": "el edificio CIDEA (LT2), al oeste del Edificio B",
    "f": "el edificio CAPTA (LT3), al oeste del Edificio B",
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
        "La Biblioteca está en el Edificio D, al este del campus, al sureste de la Cafetería KFE. "
        "En el segundo piso de ese edificio están los salones D (D201, D202...).",
    ),
    Lugar(
        "Cafetería KFE",
        (r"\boxxo", r"\bkfe\b", r"\btienda"),
        "La Cafetería KFE está al este del Edificio B, entre el Edificio B y la Biblioteca. "
        "También hay otra cafetería al suroeste, junto a las canchas de usos múltiples, cerca del Edificio A y LT1.",
    ),
    Lugar(
        "Cafeterías",
        (r"[ck]afeteri", r"\bcomida", r"\bcomer\b", r"\bsnack", r"\b[ck]afes?\b", r"\bdesayun", r"\balmorz"),
        "En el campus hay dos cafeterías: la Cafetería KFE, al este del Edificio B, entre el Edificio B y la Biblioteca, "
        "y otra al suroeste, junto a las canchas de usos múltiples, cerca del Edificio A y LT1.",
    ),
    Lugar(
        "Canchas de fútbol",
        (r"cancha(s)? de futbol", r"\bfutbol", r"\bfut\b", r"\bsoccer"),
        "Las canchas de fútbol están en el extremo noreste del campus, junto a los talleres co-curriculares.",
    ),
    Lugar(
        "Canchas de usos múltiples",
        (r"usos multiples", r"\bcancha", r"\bbasquet", r"\bbasket", r"\bvoley", r"\bvolei", r"\bvoleibol", r"\bdeporte"),
        "Las canchas de usos múltiples están al suroeste del campus, junto a la cafetería del suroeste, cerca del Edificio A y LT1. "
        "Las canchas de fútbol están en el extremo noreste.",
    ),
    Lugar(
        "Talleres co-curriculares",
        (r"\btaller", r"co ?curricular", r"extra ?curricular"),
        "Los talleres co-curriculares están al noreste del campus, junto a las canchas de fútbol.",
    ),
    Lugar(
        "LT2 - CIDEA",
        (r"\bcidea", r"\blt ?2\b", r"salon(es)? e\b"),
        "El edificio CIDEA (LT2) está al oeste del Edificio B, al norte de CAPTA. Ahí están los salones E, en el primer piso (E101, E102...).",
    ),
    Lugar(
        "LT3 - CAPTA",
        (r"\bcapta", r"\blt ?3\b", r"salon(es)? f\b"),
        "El edificio CAPTA (LT3) está al oeste del Edificio B, justo al sur de CIDEA. Ahí están los salones F: F101 en el primer piso y F201 en el segundo.",
    ),
    Lugar(
        "LT1",
        (r"\blt ?1\b",),
        "LT1 es el edificio circular al oeste del campus, al oeste del Edificio A.",
    ),
    Lugar(
        "Estacionamientos",
        (r"estacionamiento", r"\bestacion(a|o|ar)\b"),
        "Hay estacionamientos al norte, junto al Edificio C; al este, sobre el lado de la Biblioteca; y al sur, donde están las entradas.",
    ),
    Lugar(
        "Transporte",
        (r"\bparada", r"\bcamion", r"\bautobus", r"\bruta", r"\btransporte", r"como llego", r"como llegar"),
        f"La UPQ está en {DIRECCION}. Las paradas de autobús están en la carretera, frente a la entrada principal.",
    ),
    Lugar(
        "Edificio A",
        (r"edificio a\b",),
        "El Edificio A está al sur del Edificio B, entre LT1 y el centro del campus. Tiene salones en el primer piso (A101...) y en el segundo (A201...); "
        "en la planta alta está el Centro de Idiomas.",
    ),
    Lugar(
        "Edificio B",
        (r"edificio b\b",),
        "El Edificio B está al centro del campus, con la Cafetería KFE al este y CIDEA y CAPTA al oeste. Tiene salones en el primer piso (B101...) y en el segundo (B201...).",
    ),
    Lugar(
        "Edificio C",
        (r"edificio c\b",),
        "El Edificio C está al norte del campus, junto al estacionamiento norte. Tiene salones en el primer piso (C101...) y en el segundo (C201...).",
    ),
)

# Lugares por los que preguntan, pero que no aparecen en las fuentes oficiales que tenemos.
SIN_DATO = {
    "Servicios Escolares": (r"servicios escolares", r"\bescolares\b", r"control escolar"),
    "la caja": (r"\bcaja\b",),
    "la enfermería o el servicio médico": (r"enfermeri", r"\bmedico\b", r"\bdoctor"),
    "el gimnasio": (r"gimnasio", r"\bgym\b"),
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
    >>> responder_ubicacion("donde esta la cafeteria kfe")[0]
    'Cafetería KFE'
    >>> responder_ubicacion("donde esta el oxxo")[0]
    'Cafetería KFE'
    >>> responder_ubicacion("donde juego futbol")[0]
    'Canchas de fútbol'
    >>> responder_ubicacion("hay canchas de basquet")[0]
    'Canchas de usos múltiples'
    >>> responder_ubicacion("donde estan los talleres co-curriculares")[0]
    'Talleres co-curriculares'
    >>> responder_ubicacion("donde esta el gimnasio")[0]
    'Sin dato'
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
                "Los lugares que sí tengo ubicados son los edificios A, B y C, la Biblioteca (D), LT1, CIDEA, CAPTA, "
                "las dos cafeterías, las canchas y los talleres co-curriculares."
            )
    return None


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
