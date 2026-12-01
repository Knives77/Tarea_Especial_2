"""Código del chatbot de preguntas frecuentes de la UPQ.

Módulos (de la base hacia la app):

- ``config``: rutas y constantes compartidas.
- ``preprocesamiento``: normalización del texto (la usa el vectorizador guardado).
- ``datos``: carga de los CSV.
- ``modelos``: vectorizador TF-IDF y modelos candidatos.
- ``umbral``: calibración del umbral de fallback.
- ``evaluacion``: comparación de modelos y regla de elección.
- ``persistencia``: guardar y cargar ``models/``.
- ``intenciones``, ``respuestas``, ``ubicaciones``: catálogo, textos y lugares del campus.
- ``chatbot``: une todo en ``responder()``; es lo único que importa ``app.py``.

Scripts de línea de comandos: ``unir_corpus``, ``entrenar`` y ``probar_intenciones``.
"""
