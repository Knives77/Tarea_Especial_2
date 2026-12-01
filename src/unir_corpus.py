"""Une y valida los corpus parciales de cada integrante en un solo CSV.

Cada integrante trabaja en su propio archivo ``data/corpus/<nombre>.csv`` con las
columnas ``texto``, ``intencion`` y ``respuesta``. Este script:

1. Lee todos los CSV de ``data/corpus/``.
2. Valida el formato: columnas, celdas vacías y una sola respuesta por intención.
3. Elimina preguntas duplicadas (misma pregunta e intención).
4. Detecta preguntas repetidas en intenciones distintas, que confundirían al modelo.
5. Reporta cuántas variantes tiene cada intención y avisa si alguna tiene menos de 20.
6. Escribe el corpus final en ``data/corpus_upq.csv``.

Uso:
    python src/unir_corpus.py
    python src/unir_corpus.py --minimo 25
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

# Permite correrlo como "python src/unir_corpus.py" desde la raíz del repositorio.
RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.config import DIR_CORPUS_PARCIALES as DIR_PARCIALES  # noqa: E402
from src.config import RUTA_CORPUS as SALIDA  # noqa: E402

COLUMNAS = ["texto", "intencion", "respuesta"]


def leer_parciales(directorio: Path) -> pd.DataFrame:
    """Lee todos los CSV del directorio y agrega una columna ``origen`` con el nombre del archivo."""
    archivos = sorted(directorio.glob("*.csv"))
    if not archivos:
        raise FileNotFoundError(f"No hay archivos CSV en {directorio}")

    partes = []
    for archivo in archivos:
        df = pd.read_csv(archivo, dtype=str, keep_default_na=False)
        faltantes = set(COLUMNAS) - set(df.columns)
        if faltantes:
            raise ValueError(f"{archivo.name}: faltan las columnas {sorted(faltantes)}")
        df = df[COLUMNAS].copy()
        df["origen"] = archivo.name
        partes.append(df)
    return pd.concat(partes, ignore_index=True)


def limpiar(df: pd.DataFrame) -> pd.DataFrame:
    """Quita espacios sobrantes y descarta filas con alguna celda vacía."""
    for col in COLUMNAS:
        df[col] = df[col].str.strip().str.replace(r"\s+", " ", regex=True)
    df["intencion"] = df["intencion"].str.lower()

    vacias = df[COLUMNAS].eq("").any(axis=1)
    if vacias.any():
        print(f"[aviso] Se descartan {vacias.sum()} filas con celdas vacías:")
        print(df.loc[vacias, ["origen", "texto", "intencion"]].to_string(index=False))
    return df.loc[~vacias].reset_index(drop=True)


def validar(df: pd.DataFrame, minimo: int) -> list[str]:
    """Revisa la consistencia del corpus y devuelve la lista de errores encontrados."""
    errores: list[str] = []

    # Cada intención debe tener una única respuesta oficial.
    respuestas = df.groupby("intencion")["respuesta"].nunique()
    for intencion in respuestas[respuestas > 1].index:
        errores.append(f"La intención '{intencion}' tiene más de una respuesta distinta.")

    # Una misma pregunta no puede pertenecer a dos intenciones.
    clave = df["texto"].str.lower()
    conflictos = df.assign(clave=clave).groupby("clave")["intencion"].nunique()
    for pregunta in conflictos[conflictos > 1].index:
        intenciones = sorted(df.loc[clave == pregunta, "intencion"].unique())
        errores.append(f"La pregunta '{pregunta}' aparece en varias intenciones: {intenciones}.")

    # Número mínimo de variantes por intención.
    conteo = df["intencion"].value_counts()
    for intencion, n in conteo[conteo < minimo].items():
        errores.append(f"La intención '{intencion}' tiene {n} variantes (mínimo {minimo}).")

    return errores


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--minimo", type=int, default=20, help="variantes mínimas por intención (default: 20)")
    parser.add_argument("--salida", type=Path, default=SALIDA, help="ruta del CSV final")
    args = parser.parse_args()

    df = limpiar(leer_parciales(DIR_PARCIALES))

    antes = len(df)
    df = df.drop_duplicates(subset=["texto", "intencion"]).reset_index(drop=True)
    if antes != len(df):
        print(f"[aviso] Se eliminaron {antes - len(df)} preguntas duplicadas.")

    print("\nVariantes por intención:")
    resumen = df.groupby(["origen", "intencion"]).size().rename("variantes")
    print(resumen.to_string())
    print(f"\nTotal: {len(df)} preguntas en {df['intencion'].nunique()} intenciones.")

    errores = validar(df, args.minimo)
    if errores:
        print("\n[pendiente] Revisar antes de entrenar:")
        for e in errores:
            print(f"  - {e}")

    df = df.sort_values(["intencion", "texto"]).drop(columns="origen")
    df.to_csv(args.salida, index=False, encoding="utf-8")
    salida = args.salida.resolve()
    print(f"\nCorpus escrito en {salida.relative_to(RAIZ) if salida.is_relative_to(RAIZ) else salida}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
