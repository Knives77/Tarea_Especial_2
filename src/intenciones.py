"""Catálogo de intenciones: nombre visible de cada una y cuáles son conversacionales."""

from __future__ import annotations

from src.config import CLASE_RECHAZO

# Nombre que ve el usuario para cada intención del corpus (18 de la UPQ más la de rechazo).
NOMBRES = {
    "admision": "Admisión",
    "becas": "Becas",
    "biblioteca": "Biblioteca",
    "calendario_escolar": "Calendario escolar",
    "despedida": "Despedida y agradecimiento",
    "documentos_constancias": "Documentos y constancias",
    "egreso": "Servicio social y titulación",
    "estadias_practicas": "Estancias y estadías",
    "evaluacion_calificaciones": "Evaluación y calificaciones",
    "idiomas_ingles": "Inglés y CAAL",
    "informacion_general": "Información general",
    "mapa_instalaciones": "Mapa e instalaciones",
    "movilidad_academica": "Movilidad académica",
    "oferta_educativa": "Carreras y posgrado",
    "pagos_reinscripcion": "Reinscripción y pagos",
    "saludo": "Saludo",
    "seguro_facultativo": "Seguro facultativo",
    "sistema_integral": "Sistema Integral",
    CLASE_RECHAZO: "Fuera de tema",
}

# Intenciones de cortesía: nunca se ofrecen como "¿quizá preguntabas por...?".
CONVERSACIONALES = {"saludo", "despedida"}
