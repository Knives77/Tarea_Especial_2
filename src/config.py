"""Rutas y constantes compartidas por todo el proyecto.

Todas las rutas se calculan desde la raíz del repositorio, así que los scripts,
el notebook y la app funcionan sin importar desde qué carpeta se ejecuten.
"""

from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Datos
DIR_CORPUS_PARCIALES = RAIZ / "data" / "corpus"           # un CSV por integrante
RUTA_CORPUS = RAIZ / "data" / "corpus_upq.csv"            # corpus unido (lo genera unir_corpus.py)
RUTA_FUERA_DOMINIO = RAIZ / "data" / "fuera_de_dominio.csv"  # solo para calibrar el umbral, nunca se entrena con él
RUTA_PRUEBA = RAIZ / "data" / "prueba_intenciones.csv"    # prueba de intenciones parecidas

# Salidas
DIR_MODELOS = RAIZ / "models"
DIR_REPORTES = RAIZ / "reports"

# Mapa oficial del campus que la app muestra en preguntas de ubicación.
RUTA_MAPA = RAIZ / "docs" / "fuentes" / "mapa_campus_upq.png"

# Semilla para que la división de datos y la validación cruzada sean reproducibles.
SEMILLA = 42

# Clase de rechazo: preguntas ajenas a la UPQ, incluidas las que usan palabras de
# nuestras intenciones en otro contexto ("carreras de caballos", "mapa de Europa").
# Un clasificador siempre elige alguna clase; esta le da una opción para decir "no es de aquí".
CLASE_RECHAZO = "fuera_de_dominio"
