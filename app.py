"""Chatbot de preguntas frecuentes de la Universidad Politécnica de Querétaro.

Ejecutar desde la raíz del repositorio:
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from src.chatbot import CLASE_RECHAZO, NOMBRES, RUTA_MAPA, cargar_modelo, responder, responder_tema

SUGERENCIAS = [
    "¿Qué becas hay?",
    "¿Cuándo es la reinscripción?",
    "¿Cómo libero mi servicio social?",
    "¿Dónde está el salón A201?",
    "¿Qué carreras tiene la UPQ?",
    "¿A qué hora abre la biblioteca?",
]


def elegir_tema(intencion: str) -> None:
    """Responde con el tema que el usuario eligió desde las sugerencias del fallback."""
    st.session_state.historial[-1]["cercanas"] = []
    st.session_state.historial.append(responder_tema(intencion))


AVATARES = {"user": ":material/person:", "assistant": ":material/school:"}


def mostrar_mensaje(mensaje: dict, indice: int) -> None:
    rol = "user" if mensaje["rol"] == "user" else "assistant"
    with st.chat_message(rol, avatar=AVATARES[rol]):
        # Streamlit interpreta el texto entre dos "$" como fórmula; se escapan los precios.
        st.markdown(mensaje["texto"].replace("$", "\\$"))
        if rol == "user":
            return

        if mensaje.get("mapa") and RUTA_MAPA.exists():
            with st.expander("Ver mapa del campus", icon=":material/map:"):
                st.image(str(RUTA_MAPA))

        if mensaje.get("cercanas"):
            st.markdown("**¿Quizá preguntabas por alguno de estos temas?**")
            columnas = st.columns(len(mensaje["cercanas"]))
            for col, intencion in zip(columnas, mensaje["cercanas"]):
                col.button(NOMBRES[intencion], key=f"tema-{indice}-{intencion}", icon=":material/arrow_forward:",
                           on_click=elegir_tema, args=(intencion,), use_container_width=True)

        if not mensaje.get("intencion") and mensaje.get("confianza") is None:
            return
        etiqueta = NOMBRES.get(mensaje["intencion"], "Sin intención")
        if mensaje["confianza"] is None:
            st.badge(f"{etiqueta} · elegida por ti", icon=":material/touch_app:", color="gray")
            return
        rechazada = mensaje["intencion"] in (None, CLASE_RECHAZO)
        color = "orange" if rechazada else "gray"
        icono = ":material/help:" if rechazada else ":material/label:"
        lugar = f" · {mensaje['lugar']}" if mensaje.get("lugar") else ""
        st.badge(f"{etiqueta}{lugar} · {mensaje['confianza']:.0%}", icon=icono, color=color)
        with st.expander("¿Cómo lo clasificó el modelo?"):
            for intencion, p in mensaje["ranking"]:
                st.progress(p, text=f"{NOMBRES.get(intencion, intencion)}: {p:.0%}")
            st.caption(
                f"Umbral de confianza: {st.session_state.umbral:.2f}. Si la intención ganadora queda por debajo "
                "o es \"Fuera de tema\", el asistente pide reformular la pregunta."
            )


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

# Estilo de los mensajes: la pregunta del usuario va en una burbuja y la respuesta
# del asistente va sin burbuja, con letra serif para que se lea como un texto.
st.markdown(
    """
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,500&display=swap");

    [data-testid="stChatMessage"] { background: transparent; padding: 0.5rem 0.25rem; }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background: rgba(120, 110, 90, 0.10);
        border-radius: 1rem;
        padding: 0.6rem 1rem;
        margin: 1.25rem 0 0.25rem auto;
        max-width: 85%;
    }
    [data-testid="stChatMessageAvatarUser"] { display: none; }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stMarkdownContainer"] p {
        font-family: "Source Serif 4", Georgia, serif;
        font-size: 1.05rem;
        line-height: 1.7;
    }
    [data-testid="stChatMessageAvatarAssistant"] { background: #c96442; color: #ffffff; border-radius: 0.5rem; }
    [data-testid="stChatInput"] { border-radius: 1.25rem; box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06); }
    h2 { letter-spacing: -0.01em; }
    </style>
    """,
    unsafe_allow_html=True,
)

_, _, metadatos = cargar_modelo()
st.session_state.setdefault("historial", [])
st.session_state.setdefault("umbral", float(metadatos["umbral"]))

TEMAS = [
    ("Trámites", "Sistema Integral, constancias, reinscripción y calendario"),
    ("Apoyos", "Becas, movilidad y seguro facultativo"),
    ("Egreso", "Servicio social, estancias, estadías y titulación"),
    ("Ingreso", "Carreras, admisión y posgrado"),
    ("Campus", "Biblioteca, inglés y CAAL, edificios y cafeterías"),
]

with st.sidebar:
    st.markdown("### :material/school: Asistente UPQ")
    st.caption("Preguntas frecuentes de la Universidad Politécnica de Querétaro.")

    st.markdown("**Puedo ayudarte con**")
    for tema, detalle in TEMAS:
        st.markdown(f"**{tema}:** {detalle}")

    st.divider()
    if st.button("Nueva conversación", icon=":material/refresh:", use_container_width=True):
        st.session_state.historial = []
        st.rerun()

    with st.expander("Sobre el modelo", icon=":material/insights:"):
        c1, c2 = st.columns(2)
        c1.metric("F1 macro (CV)", f"{metadatos['f1_macro_cv']:.3f}")
        c2.metric("F1 (prueba)", f"{metadatos['f1_macro_prueba']:.3f}")
        st.caption(
            f"{metadatos['modelo']} con TF-IDF de palabras y caracteres. "
            f"{len(metadatos['intenciones'])} intenciones más una clase de rechazo, "
            f"{metadatos['ejemplos']} preguntas de entrenamiento."
        )

    with st.expander("Modo demostración", icon=":material/tune:"):
        st.slider(
            "Umbral de confianza",
            min_value=0.0, max_value=1.0, step=0.01, key="umbral",
            help="Si la confianza de la intención ganadora es menor, el asistente pide reformular.",
        )
        st.caption(f"Valor calibrado: {metadatos['umbral']:.2f}")

    st.caption("La información puede cambiar cada cuatrimestre. Confirma fechas y costos en los canales oficiales de la UPQ.")

st.caption(":material/school: Asistente virtual de la UPQ")
st.markdown("## ¿En qué te ayudo hoy?")
st.caption("Pregunta como le escribirías a un compañero: becas, trámites, fechas, servicio social, estadías, admisión y más.")

if not st.session_state.historial:
    # Bienvenida con preguntas sugeridas; desaparece en cuanto empieza la conversación.
    bienvenida = st.empty()
    with bienvenida.container():
        with st.chat_message("assistant", avatar=AVATARES["assistant"]):
            st.markdown("¡Hola! Soy el asistente de la UPQ. Escribe tu pregunta o elige una para empezar:")
            elegida = st.pills("Sugerencias", SUGERENCIAS, label_visibility="collapsed")
    if elegida:
        bienvenida.empty()
        enviar(elegida)

for indice, mensaje in enumerate(st.session_state.historial):
    mostrar_mensaje(mensaje, indice)

if pregunta := st.chat_input("Escribe tu pregunta..."):
    enviar(pregunta)
    st.rerun()
