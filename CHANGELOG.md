# Changelog

Todos los cambios importantes del proyecto se registran aquí.
El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Sin publicar]

### 2026-11-25: Paso 1, investigación y estructura inicial

#### Agregado
- Estructura del repositorio: `data/`, `docs/`, `notebooks/`, `src/`, `models/` y `reports/`.
- `.gitignore` para entornos virtuales, cachés de Python y checkpoints de Jupyter.
- `requirements.txt` con las dependencias base: pandas, numpy, scikit-learn, matplotlib, seaborn, joblib, streamlit y jupyter.
- `README.md` base con descripción, integrantes y estructura.
- `docs/investigacion_upq.md` con información oficial de la UPQ y su fuente:
  - Oferta educativa: 7 licenciaturas e ingenierías con su TSU y modalidades.
  - Admisión a licenciatura 2026 y a posgrado enero–abril 2027.
  - Costos de documentos escolares (verificados en 2026) y catálogo de cuotas en UMA.
  - Secciones del Sistema Integral, reglas de evaluación y tipos de beca.
  - Mapa curricular de Ing. en Tecnologías de la Información e Innovación Digital.
  - Centro de Idiomas: curso de inglés enero–abril 2027 (costos, horario y sede).
  - Mapa del campus con edificios, nomenclatura de salones y servicios.
- `docs/pendientes.md`: checklist de lo que falta investigar, con resumen de prioridades e intenciones candidatas.
- `docs/prompt_gemini_investigacion.md`: prompt para que Gemini investigue lo faltante, limitado a fuentes de la UPQ.
- `docs/fuentes/`: documentos públicos usados como fuente:
  - Convocatorias de admisión a licenciatura 2026, posgrado enero–abril 2027 y Centro de Idiomas enero–abril 2027.
  - Catálogo de ingresos propios 2021.
  - Manual del Sistema Integral, módulo de alumnos.
  - Mapa del campus.
