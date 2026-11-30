"""Chatbot de preguntas frecuentes de la Universidad Politécnica de Querétaro.

Ejecutar desde la raíz del repositorio:
    streamlit run app.py
"""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# El vectorizador guardado usa src.preprocesamiento.normalizar; importarlo
# garantiza que joblib lo encuentre al cargar el .pkl.
import src.preprocesamiento  # noqa: F401
from src.ubicaciones import es_pregunta_de_lugar, responder_ubicacion

RAIZ = Path(__file__).resolve().parent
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

SUGERENCIAS = [
    "¿Qué becas hay?",
    "¿Cuándo es la reinscripción?",
    "¿Cómo libero mi servicio social?",
    "¿A qué hora abre la biblioteca?",
]


@st.cache_resource
def cargar_modelo():
    vectorizador = joblib.load(DIR_MODELOS / "vectorizador.pkl")
    modelo = joblib.load(DIR_MODELOS / "modelo.pkl")
    metadatos = json.loads((DIR_MODELOS / "metadatos.json").read_text(encoding="utf-8"))
    return vectorizador, modelo, metadatos


@st.cache_data
def cargar_respuestas() -> dict[str, str]:
    df = pd.read_csv(RUTA_CORPUS, dtype=str, keep_default_na=False)
    return df.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()


def clasificar(pregunta: str, vectorizador, modelo) -> list[tuple[str, float]]:
    """Devuelve las intenciones ordenadas de mayor a menor probabilidad."""
    proba = modelo.predict_proba(vectorizador.transform([pregunta]))[0]
    orden = proba.argsort()[::-1]
    return [(modelo.classes_[i], float(proba[i])) for i in orden]


def responder(pregunta: str, umbral: float) -> dict:
    vectorizador, modelo, _ = cargar_modelo()
    ranking = clasificar(pregunta, vectorizador, modelo)
    intencion, confianza = ranking[0]
    # Fallback si el modelo la manda a la clase de rechazo o si no está seguro.
    entendida = intencion != CLASE_RECHAZO and confianza >= umbral
    texto = cargar_respuestas()[intencion] if entendida else FALLBACK
    lugar = None

    # Preguntas de ubicación: el modelo reconoce la intención y las reglas de
    # src/ubicaciones.py identifican el lugar para dar una respuesta concreta. Se usa si:
    # - el modelo eligió mapa_instalaciones,
    # - la pregunta es de "dónde" aunque el tema sea otro ("¿dónde queda la biblioteca?"), o
    # - el modelo dudó, pero la pregunta nombra un lugar concreto del campus
    #   ("¿cuántas cafeterías hay?"). En ese caso no se usan los lugares sin dato.
    encontrado = responder_ubicacion(pregunta)
    if encontrado and (
        (entendida and intencion == "mapa_instalaciones")
        or es_pregunta_de_lugar(pregunta)
        or (not entendida and intencion != CLASE_RECHAZO and encontrado[0] != "Sin dato")
    ):
        lugar, texto = encontrado
        intencion, entendida = "mapa_instalaciones", True
    # Si no hay seguridad, se ofrecen los temas más probables en lugar de adivinar.
    cercanas = [] if entendida else [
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


def elegir_tema(intencion: str) -> None:
    """Responde con el tema que el usuario eligió desde las sugerencias del fallback."""
    st.session_state.historial[-1]["cercanas"] = []
    st.session_state.historial.append({
        "rol": "assistant",
        "texto": cargar_respuestas()[intencion],
        "intencion": intencion,
        "confianza": None,
        "mapa": intencion == "mapa_instalaciones",
    })


def mostrar_mensaje(mensaje: dict, indice: int) -> None:
    with st.chat_message("user" if mensaje["rol"] == "user" else "assistant"):
        # Streamlit interpreta el texto entre dos "$" como fórmula; se escapan los precios.
        st.markdown(mensaje["texto"].replace("$", "\\$"))
        if mensaje.get("mapa") and RUTA_MAPA.exists():
            st.image(str(RUTA_MAPA), caption="Mapa del campus de la UPQ")
        if mensaje.get("cercanas"):
            st.markdown("¿Quizá preguntabas por alguno de estos temas?")
            columnas = st.columns(len(mensaje["cercanas"]))
            for col, intencion in zip(columnas, mensaje["cercanas"]):
                col.button(NOMBRES[intencion], key=f"tema-{indice}-{intencion}",
                           on_click=elegir_tema, args=(intencion,), use_container_width=True)
        if mensaje["rol"] == "assistant" and "intencion" in mensaje:
            etiqueta = NOMBRES.get(mensaje["intencion"], "Sin intención (fallback)")
            if mensaje["confianza"] is None:
                st.caption(f"Intención: {etiqueta} · elegida por el usuario")
            else:
                detalle = f" · lugar: {mensaje['lugar']}" if mensaje.get("lugar") else ""
                st.caption(f"Intención: {etiqueta}{detalle} · confianza {mensaje['confianza']:.0%}")


def enviar(pregunta: str) -> None:
    pregunta = pregunta.strip()
    if not pregunta:
        return
    if st.session_state.historial:
        st.session_state.historial[-1]["cercanas"] = []
    st.session_state.historial.append({"rol": "user", "texto": pregunta})
    st.session_state.historial.append(responder(pregunta, st.session_state.umbral))


# ---------------------------------------------------------------- interfaz
st.set_page_config(page_title="Asistente UPQ", page_icon=":material/school:", layout="centered")

_, _, metadatos = cargar_modelo()
st.session_state.setdefault("historial", [])
st.session_state.setdefault("umbral", float(metadatos["umbral"]))

with st.sidebar:
    st.header("Asistente UPQ")
    st.write(
        "Chatbot de preguntas frecuentes de la Universidad Politécnica de Querétaro. "
        "Clasifica tu pregunta con TF-IDF y aprendizaje supervisado y responde con información oficial."
    )

    st.subheader("Modelo")
    c1, c2 = st.columns(2)
    c1.metric("F1 macro (CV)", f"{metadatos['f1_macro_cv']:.3f}")
    c2.metric("F1 macro (prueba)", f"{metadatos['f1_macro_prueba']:.3f}")
    st.caption(
        f"{metadatos['modelo']} · {len(metadatos['intenciones'])} intenciones · "
        f"{metadatos['ejemplos']} preguntas de entrenamiento"
    )

    st.subheader("Umbral de confianza")
    st.slider(
        "Si la confianza es menor, el bot responde con el mensaje de fallback.",
        min_value=0.0, max_value=1.0, step=0.01, key="umbral",
    )
    st.caption(f"Valor calibrado: {metadatos['umbral']:.2f}")

    ultima = next((m for m in reversed(st.session_state.historial) if "ranking" in m), None)
    if ultima:
        st.subheader("Última pregunta")
        for intencion, p in ultima["ranking"]:
            st.progress(p, text=f"{NOMBRES.get(intencion, intencion)}: {p:.0%}")

    st.divider()
    if st.button("Borrar conversación", use_container_width=True):
        st.session_state.historial = []
        st.rerun()
    st.caption("La información puede cambiar cada cuatrimestre. Confirma fechas y costos en los canales oficiales de la UPQ.")

st.title("Asistente virtual UPQ")
st.caption("Pregúntame sobre becas, trámites, calendario, servicio social, estadías, admisión y más.")

if not st.session_state.historial:
    with st.chat_message("assistant"):
        st.markdown("¡Hola! Soy el asistente de la UPQ. Escribe tu pregunta o prueba con una de estas:")
        columnas = st.columns(len(SUGERENCIAS))
        for col, sugerencia in zip(columnas, SUGERENCIAS):
            if col.button(sugerencia, use_container_width=True):
                enviar(sugerencia)
                st.rerun()

for indice, mensaje in enumerate(st.session_state.historial):
    mostrar_mensaje(mensaje, indice)

if pregunta := st.chat_input("Escribe tu pregunta..."):
    enviar(pregunta)
    st.rerun()
