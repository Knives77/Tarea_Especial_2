"""Prueba el chatbot completo con preguntas que no están en el corpus.

Usa ``data/prueba_intenciones.csv`` (columnas ``texto`` e ``intencion_esperada``):
unas 10 preguntas nuevas por intención y 40 ajenas a la UPQ. Muchas están hechas
a propósito para confundir al modelo: comparten palabras con otra intención
("cuánto cuesta la constancia" frente a "cuánto cuesta el cuatrimestre").

Evalúa el sistema tal como responde en la app (``src.chatbot.responder``), con la
clase de rechazo, el umbral de ``models/metadatos.json`` y las respuestas por ubicación.

Una pregunta cuenta como acierto si:

- se esperaba ``fuera_de_dominio`` y el chatbot respondió con el fallback, o
- la intención respondida es la esperada.

Uso:
    python src/probar_intenciones.py
    python src/probar_intenciones.py --salida reports/prueba_intenciones.csv
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Permite correrlo como "python src/probar_intenciones.py" desde la raíz del repositorio.
RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import pandas as pd  # noqa: E402

from src.chatbot import CLASE_RECHAZO, cargar_modelo, responder  # noqa: E402
from src.config import DIR_REPORTES  # noqa: E402
from src.datos import cargar_prueba  # noqa: E402

SALIDA = DIR_REPORTES / "prueba_intenciones.csv"


def evaluar(prueba: pd.DataFrame, umbral: float) -> pd.DataFrame:
    """Responde cada pregunta y marca si el resultado es el esperado."""
    filas = []
    for texto, esperada in zip(prueba["texto"], prueba["intencion_esperada"]):
        r = responder(texto, umbral)
        fallback = r["intencion"] in (None, CLASE_RECHAZO)
        obtenida = CLASE_RECHAZO if fallback else r["intencion"]
        filas.append({
            "texto": texto,
            "esperada": esperada,
            "obtenida": obtenida,
            "confianza": round(r["confianza"], 3),
            "acierto": obtenida == esperada,
        })
    return pd.DataFrame(filas)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--salida", type=Path, default=SALIDA, help="CSV con el resultado de cada pregunta")
    args = parser.parse_args()

    _, _, metadatos = cargar_modelo()
    prueba = cargar_prueba()
    res = evaluar(prueba, float(metadatos["umbral"]))

    print(f"Modelo: {metadatos['modelo']} | umbral {metadatos['umbral']:.2f} | {len(res)} preguntas de prueba")
    print(f"Exactitud global: {res['acierto'].mean():.1%} ({res['acierto'].sum()} de {len(res)})\n")

    por_intencion = (res.groupby("esperada")["acierto"].agg(["mean", "sum", "count"])
                     .rename(columns={"mean": "exactitud", "sum": "aciertos", "count": "preguntas"})
                     .sort_values("exactitud"))
    print("Exactitud por intención (de peor a mejor):")
    print(por_intencion.to_string(formatters={"exactitud": "{:.0%}".format}))

    fallos = res[~res["acierto"]]
    if len(fallos):
        print(f"\nFallos ({len(fallos)}):")
        print(fallos[["texto", "esperada", "obtenida", "confianza"]].to_string(index=False))
        pares = fallos.groupby(["esperada", "obtenida"]).size().sort_values(ascending=False)
        print("\nPares más confundidos (esperada -> obtenida):")
        for (esperada, obtenida), n in pares.head(10).items():
            print(f"  {n} x {esperada} -> {obtenida}")

    args.salida.parent.mkdir(exist_ok=True)
    res.to_csv(args.salida, index=False, encoding="utf-8")
    salida = args.salida.resolve()
    print(f"\nResultado guardado en {salida.relative_to(RAIZ) if salida.is_relative_to(RAIZ) else salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
