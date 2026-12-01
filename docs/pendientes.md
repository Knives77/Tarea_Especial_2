# Pendientes y reparto de trabajo

> Lo que **ya encontramos** está en [`investigacion_upq.md`](investigacion_upq.md). Aquí va **lo que falta** y **quién lo hace**.
> Cuando consigan algo: pongan `[x]`, pasen el dato a `investigacion_upq.md` con su fuente y suban el PDF o la foto a [`fuentes/`](fuentes/).

Última actualización: 1-dic-2026 (mañana).

## CHECKLIST DE ENTREGA

**Requisitos de la tarea**
- [x] Repositorio público en GitHub
- [x] `requirements.txt` (y `environment.yml` para Anaconda)
- [x] README con instalación paso a paso, ejecución, arquitectura y resultados
- [x] Notebook `.ipynb` con el ciclo de vida del modelo
- [x] `models/modelo.pkl` y `models/vectorizador.pkl`
- [x] `app.py` en Streamlit con fallback
- [x] CSV con columnas `texto`, `intencion`, `respuesta` (`data/corpus_upq.csv`)
- [x] TF-IDF, al menos 2 modelos comparados con F1 y matriz de confusión (son 4)

**Estado del proyecto**
- [x] Corpus: 18 intenciones más la clase de rechazo, 1,123 preguntas
- [x] Modelo: regresión logística, F1 macro 0.828 (CV) y 0.833 (prueba), umbral 0.31
- [x] Prueba de intenciones parecidas: 96.5 % (251 de 260)
- [x] Código separado en módulos (`src/config.py`, `datos.py`, `evaluacion.py`, `umbral.py`, `persistencia.py`, `intenciones.py`, `respuestas.py`)
- [x] Guía de defensa (`docs/defensa.md`)
- [x] Push de `main` a GitHub
- [ ] [falta] Subir los cambios de estructura y documentación del 1-dic
- [ ] [falta] Rediseño de la interfaz (`app.py`, `.streamlit/config.toml`)
- [ ] [falta] QA: probar la app con preguntas reales de compañeros y corregir lo que falle
- [ ] [falta] Prueba de instalación desde un clon limpio (venv y Anaconda)
- [ ] [falta] Ensayar la demostración de `docs/defensa.md` (cada quien su parte)

**Datos por confirmar (no bloquean la entrega)**
- [ ] [verificar] Requisitos y opciones de titulación
- [ ] [verificar] Horas de servicio social
- [ ] [verificar] Ubicación de Servicios Escolares, caja y enfermería (hoy el bot dice que no la tiene confirmada)

## RESUMEN (léanlo primero)

**Avance de la investigación: 16 de 19 temas listos**

Ya tenemos: oferta educativa, admisión, posgrado, costos de documentos, Sistema Integral, evaluación, **becas**, **estancias y estadías**, **CAAL**, Centro de Idiomas, mapa del campus, **calendario escolar**, **servicio social**, **seguro facultativo**, **biblioteca** y **movilidad**.

**Faltan solo 3 cosas importantes:**
1. **Titulación:** requisitos, opciones y costo. → Moni
2. **Nivel de inglés para egresar y qué es el CAAL** (página pública). → José Luis
3. **Horas de servicio social** y **catálogo de cuotas 2026**. → Moni

**Corpus: [listo]** 18 intenciones (16 de temas de la UPQ y 2 conversacionales) con 38 a 94 preguntas cada una, más la clase de rechazo `fuera_de_dominio` (168). **1,123 en total**. `python src/unir_corpus.py --minimo 25` pasa sin errores.

**Modelo, notebook y app: [listo].** Lo que queda: preparar la defensa con `docs/defensa.md`. Si alguien confirma un dato pendiente (titulación, horas de servicio social, calendario), corrige la respuesta en su CSV y vuelve a correr `python src/unir_corpus.py` y `python src/entrenar.py`.

**Cómo completar tu archivo** (`data/corpus/<nombre>.csv`, ya existe en tu rama):
1. Ya trae, por cada intención, la **respuesta oficial redactada** y 3 preguntas de ejemplo. Revisa que la respuesta sea correcta.
2. Agrega filas hasta tener **25–30 preguntas por intención** (el mínimo es 20). Copia la respuesta **exactamente igual** en todas las filas de esa intención.
3. Revisa que todo cuadre con:
   ```bash
   python src/unir_corpus.py
   ```
   Avisa si falta alguna variante, si hay respuestas distintas en la misma intención o si una pregunta quedó repetida en dos intenciones.

**Reglas:**
- No suban capturas con datos personales (nombre, matrícula, NSS, foto, calificaciones, becas o nombres de docentes). Los PDFs institucionales sí.
- En el Sistema Integral solo **abrir y descargar**. Nunca presionen "Enviar", "Solicitar", "Reservar" ni "Presentar encuesta".
- Solo información de la UPQ: nada municipal, estatal, federal ni de otras universidades.
- Los manuales internos del SII (SII actualizado, Estancias y Servicio Social) **no se suben al repo** porque sus capturas podrían mostrar datos de algún alumno. Ya se usaron como fuente.

---

## REPARTO DEL CORPUS (7 intenciones por persona: 6 de tema y 1 conversacional)

> **Actualización 1-dic:** se fusionaron intenciones que se confundían. `reinscripcion` y `costos_cuotas` ahora son `pagos_reinscripcion` (Vany); `servicio_social` y `titulacion` son `egreso` (Moni); `despedida` y `agradecimiento` son `despedida` (Moni); `oferta_educativa` y `posgrado` son `oferta_educativa` (José Luis), y José Luis también tiene `informacion_general`. Las tablas de abajo son el reparto original.

Cada quien escribe **su propio archivo** `data/corpus/<nombre>.csv`, en **su rama** (`vany/corpus`, `moni/corpus`, `joseluis/corpus`).

**Formato:** columnas `texto,intencion,respuesta`.
- **Mínimo 20 preguntas distintas por intención**; la meta es 25–30.
- Varíen las preguntas: formales e informales, con y sin acentos, cortas y largas, con faltas de ortografía típicas ("q", "xq", "becaa"), en primera persona y en tercera.
- La **respuesta oficial** es la misma para todas las filas de una intención: 2 a 4 oraciones, con el dato clave y un contacto o enlace.
- Las preguntas de una intención no deben parecerse a las de otra. Por ejemplo, "¿cuánto cuesta la reinscripción?" va en `reinscripcion` y no también en `costos_cuotas`.
- Preguntas fuera de tema (para probar el fallback): `data/fuera_de_dominio.csv`. Se pueden agregar más.

### Vany: trámites del Sistema Integral, becas y calendario
| Intención | De qué trata | Dónde está la información |
|---|---|---|
| `becas` | Beca por proyecto, exención por vulnerabilidad y por excelencia: requisitos, fechas y monto | investigación §5.3 |
| `movilidad_academica` | Intercambio nacional: requisitos (8.0, regular), cómo aplicar y contacto | §15 |
| `sistema_integral` | Qué es el SII, cómo entrar, contraseña olvidada, qué se consulta | §5, §5.1 |
| `documentos_constancias` | Constancia ($97), kárdex, historial y boleta ($129): cómo pedirlos | §4.1 |
| `calendario_escolar` | Inicio y fin de cuatrimestres, vacaciones, parciales, días no laborables | §11 |
| `reinscripcion` | Fechas de reinscripción ordinaria y extemporánea, alta y baja de materias, cómo pagar | §11, §4.2, §5.1 |
| `saludo` | "hola", "buenas tardes", "qué onda" | — |

**Pendientes de investigación de Vany:**
- [ ] Ver en la app de Instagram (@soyupq) las historias destacadas **"Inscripción"** y **"Reinscripción"** y copiar el texto (pasos, costos, fechas).
- [ ] **Confirmar las fechas del calendario** (§11) contra el PDF `fuentes/calendario_escolar_sep2026-ago2027.pdf`. La tabla es una lectura visual de colores y puede tener algún error. Si cambias algo, corrige también las respuestas de `calendario_escolar` y `reinscripcion`.

### Moni: servicio social, estadías y trámites de egreso
| Intención | De qué trata | Dónde está la información |
|---|---|---|
| `servicio_social` | Cuándo (70 % de créditos), dónde, pasos F040, reportes bimestrales y liberación | §12 |
| `estadias_practicas` | Requisitos, cómo conseguir empresa, formatos F037/F028/F029 y agenda | §6, §6.2 |
| `seguro_facultativo` | Qué es, quién tiene derecho, cómo verificar vigencia y darse de alta | §13 |
| `titulacion` | Requisitos para titularse, opciones y costo del título | §4.2 (costo) + **pendiente** |
| `costos_cuotas` | Inscripción y reinscripción, pagos en parcialidades, recursamiento, título | §4.2 |
| `evaluacion_calificaciones` | Calificación mínima 7.0, NP y NC, parciales, 5+ materias no acreditadas | §5.2, §5.1 |
| `despedida` | "adiós", "bye", "nos vemos" | — |

**Pendientes de investigación de Moni:**
- [ ] **Titulación:** requisitos (¿estadía, servicio social, inglés?), opciones, costo y tiempo. Preguntar en Servicios Escolares o buscar en el SII. La respuesta de `titulacion` en tu plantilla es provisional: si no se confirma, cambiamos esa intención por `carrera_ti`.
- [ ] **Horas de servicio social:** ¿480? (está en el SII o en Vinculación).
- [ ] **Catálogo de cuotas 2026** (PDF del SII → Información importante). Con eso se confirma la tabla §4.2.
- [ ] **Catálogo de tipos de evaluación** (SII → Desempeño escolar → final de la boleta): ordinario, extraordinario, etc.

### José Luis: oferta, admisión, idiomas y campus
| Intención | De qué trata | Dónde está la información |
|---|---|---|
| `oferta_educativa` | Las 7 carreras con su TSU, modalidades y turnos | §2 |
| `admision` | Proceso de admisión: costo, documentos, etapas y fechas | §3 |
| `posgrado` | Las 3 maestrías: admisión, costos, fechas y contacto | §2.1 |
| `idiomas_ingles` | Inglés I–VIII, CAAL (reservas y sanciones), Centro de Idiomas | §7, §7.1 |
| `biblioteca` | Horario, préstamos, multas y recursos digitales | §14 |
| `mapa_instalaciones` | Edificios, cómo leer los salones y dónde está cada cosa | §10, §1 |
| `agradecimiento` | "gracias", "muchas gracias", "te lo agradezco" | — |

**Pendientes de investigación de José Luis:**
- [ ] upq.mx → Formación Integral → **Lengua Extranjera** (en navegador): copiar "Niveles de Inglés" y "¿Qué es el CAAL?".
- [ ] **Nivel de inglés para egresar:** ¿Inglés VIII? ¿Qué nivel MCER? ¿Se libera con TOEFL o Cambridge?
- [ ] **Mapa:** qué significan LT, CIDEA y CAPTA; qué hay en LT1 y en el 1er piso de la biblioteca; en qué edificio están Servicios Escolares, Servicios Estudiantiles, Vinculación, CAAL, Orientación Educativa y la cafetería.

### Extras (si sobra tiempo; quien termine primero las toma)
| Intención | Estado de la información |
|---|---|
| `carrera_ti` | [listo] mapa curricular completo (§6.1) |
| `ubicacion_contacto` | [listo] dirección, teléfono, correos y redes (§1) |
| `orientacion_tutorias` | [listo] cómo pedir cita con OE y tutores (§9) |
| `bolsa_trabajo` | [listo] CV en el SII, ofertas y proyectos (§5.1) |
| `transporte` | [falta] falta todo |
| `correo_office365` | [falta] falta todo |

---

## Ya resuelto (histórico)
- [x] Calendario escolar 2026–2027 (equipo, 27-nov)
- [x] Convocatorias de becas enero–abril 2027 (equipo, 27-nov)
- [x] Convocatoria de movilidad nacional enero–abril 2027 (equipo, 27-nov)
- [x] Servicio social: infografía y manual (equipo, 27-nov)
- [x] Seguro facultativo: infografía (equipo, 27-nov)
- [x] Estancias y estadías: agenda, manual y requisitos de Estancia II (equipo, 27-nov)
- [x] Lineamientos de biblioteca (equipo, 27-nov)
- [x] Manual del SII actualizado, con el CAAL, Orientación Educativa, alta y baja y pagos (equipo, 27-nov)
- [x] Costos de documentos, secciones del SII y mapa curricular (25-nov)
- [x] Convocatorias de Centro de Idiomas y posgrado (Instagram, 25-nov)
- [x] Mapa del campus (25-nov)

## Baja prioridad (solo si da tiempo)
- [ ] Transporte de la UPQ: rutas, horarios, costo y qué es el "Sorteo Transporte".
- [ ] Office 365: dominio del correo, qué incluye y quién da soporte.
- [ ] Horario de ventanillas de Servicios Escolares y Caja.
- [ ] Admisión 2027: ¿ya hay fechas?
- [ ] Más publicaciones de Instagram (ago–nov 2026): talleres culturales y deportivos, ferias de empleo, campañas de salud.
