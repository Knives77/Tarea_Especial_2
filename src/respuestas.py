"""Textos que devuelve el chatbot: respuestas oficiales y mensaje de fallback."""

from __future__ import annotations

from functools import lru_cache

import pandas as pd

from src.config import RUTA_CORPUS

# Se usa cuando la pregunta es ajena a la UPQ o el modelo no está seguro.
# Lista los temas que sí cubre para orientar al usuario.
FALLBACK = (
    "Mmm, no te entendí bien o no es un tema de la UPQ. ¿Me lo escribes de otra forma? "
    "Puedo ayudarte con becas, reinscripción y pagos, calendario, servicio social, estadías, "
    "carreras, inglés, biblioteca, trámites del Sistema Integral y dónde queda cada edificio."
)


@lru_cache(maxsize=1)
def cargar_respuestas() -> dict[str, str]:
    """Respuesta oficial de cada intención, tomada del corpus (una por intención)."""
    df = pd.read_csv(RUTA_CORPUS, dtype=str, keep_default_na=False)
    return df.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()
