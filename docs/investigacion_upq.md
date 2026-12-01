# Investigación: información oficial de la UPQ

> Base para escribir las **respuestas oficiales** del corpus (`data/corpus_upq.csv`).
> Aquí **solo van datos encontrados**. Lo que falta investigar está en [`pendientes.md`](pendientes.md).
>
> **Marcas:** [listo] confirmado con fuente oficial reciente · [verificar] dato viejo o secundario (verificar) · [falta] falta
>
> **Alcance:** solo información de la UPQ (sus servicios, trámites y programas). No se incluyen programas municipales, estatales, federales ni de otras universidades.
>
> **Privacidad:** no se registran datos personales de alumnos ni de docentes.

Última actualización: 29-nov-2026 (se agregó lo que reunió el equipo: calendario, becas, movilidad, servicio social, seguro facultativo, biblioteca, estancias y manual del SII actualizado). Todas las fuentes descargables están en [`fuentes/`](fuentes/).

## Estado por tema

| # | Tema | Estado | Intención del corpus |
|---|---|---|---|
| 1 | Datos generales y contacto | [listo] | `ubicacion_contacto` |
| 2 | Oferta educativa (licenciatura) | [listo] | `oferta_educativa` |
| 2.1 | Posgrado | [listo] | `posgrado` |
| 3 | Admisión licenciatura | [listo] (2026) | `admision` |
| 4 | Costos y documentos | [listo] / [verificar] | `costos_cuotas`, `documentos_constancias` |
| 5 | Sistema Integral | [listo] | `sistema_integral` |
| 5.2 | Evaluación y calificaciones | [listo] | `evaluacion_calificaciones` |
| 5.3 | Becas | [listo] | `becas` |
| 6 | Estancias, estadías y carrera TI | [listo] | `estadias_practicas`, `carrera_ti` |
| 7 | Lengua extranjera, CAAL y Centro de Idiomas | [listo] / [verificar] falta el nivel de egreso | `idiomas_ingles` |
| 8 | Transporte | [falta] | `transporte` |
| 9 | Vida universitaria y orientación educativa | [listo] / [verificar] | `orientacion_tutorias`, `cultura_deporte` |
| 10 | Mapa del campus | [listo] | `mapa_instalaciones` |
| 11 | Calendario escolar 2026–2027 | [listo] | `calendario_escolar`, `reinscripcion` |
| 12 | Servicio social | [listo] (falta el número de horas) | `servicio_social` |
| 13 | Seguro facultativo | [listo] | `seguro_facultativo` |
| 14 | Biblioteca | [listo] | `biblioteca` |
| 15 | Movilidad académica | [listo] | `movilidad_academica` |
| — | Titulación, Office 365, transporte | [falta] | ver `pendientes.md` |

---

## 1. Datos generales y contacto [listo]
- **Tipo:** universidad pública del estado de Querétaro, del subsistema de Universidades Politécnicas. Modelo cuatrimestral con salida intermedia como TSU (sección 6).
- **Dirección:** Carretera Estatal 420 S/N, El Marqués, Querétaro, C.P. 76240 (pie de página de upq.mx).
- **Teléfono:** 442 101 9000 · **Correo:** comunicacion@upq.mx
- **Redes:** Facebook `UPQoficial`, X/Twitter `UPQoficial`, Instagram `soyupq`, LinkedIn `school/upq`.
- **Google Maps:** https://www.google.com/maps/place/Universidad+Politécnica+de+Querétaro/@20.5467559,-100.2769947,17z
- **Identidad:** "Cardenal" (hay "Tour Cardenal" y "Beca Cardenal Azul"). Las mascotas institucionales son **Polo y Poli** (Instagram @soyupq).
- **Nota técnica:** `www.upq.mx` carga su contenido con JavaScript, así que muchas secciones solo se pueden leer abriéndolas en el navegador.

### 1.1 Historia [listo] / [verificar] donde se indica
- [listo] **Creación:** el 25 de octubre de 2005 el Poder Ejecutivo del Estado de Querétaro autorizó la constitución de la "Universidad Politécnica de Querétaro" como **organismo público descentralizado, con personalidad jurídica y patrimonio propio**, mediante decreto publicado en el Periódico Oficial "La Sombra de Arteaga". Fuente: notas a los estados financieros de la UPQ, Cuenta Pública 2024 del Gobierno del Estado (https://cuentapublica2024.queretaro.gob.mx/sites/default/files/CUENTA_PUBLICA/TOMO%20VII/PARAESTATALES-NE-NF/UPQ/notas_a_los_estados_financierosUPQ.pdf).
- [listo] **Financiamiento:** recibe presupuesto estatal, federal y recursos propios (misma fuente, ejercicio 2024).
- [listo] **Objeto (resumen del decreto, según la misma fuente):** impartir educación superior de licenciatura, especialización tecnológica y posgrado; investigación aplicada y desarrollo tecnológico; difusión del conocimiento y la cultura; y servicios tecnológicos y de asesoría a empresas. Sus planes de estudio se diseñan **por competencias profesionales** y los aprueba su **Junta Directiva**; promueve servicio social y **estadías** como vinculación con empresas.
- [listo] **Estructura:** la Junta Directiva autorizó la estructura orgánica vigente el 16 de julio de 2021 (misma fuente).
- [verificar] **Trayectoria:** en febrero de 2022 la prensa reportó que la UPQ cumplía 16 años formando profesionales, sobre todo para la industria automotriz, con alrededor de 4,705 egresados hasta entonces. Fuente no oficial: México Industry, 17-feb-2022 (https://mexicoindustry.com/noticia/upq-la-universidad-automotriz-cumple-16-anos).
- [verificar] **Matrícula:** 4,272 estudiantes en 2022, según el perfil de la UPQ en DataMéxico de la Secretaría de Economía (https://www.economia.gob.mx/datamexico/es/profile/institution/universidad-politecnica-de-queretaro). No se pudo abrir la página para confirmarlo.
- [verificar] **Identidad:** la UPQ organiza el "Cardenal Fest" (tecnología, deporte y cultura), lo que confirma al Cardenal como su identidad (Líder Empresarial, https://www.liderempresarial.com/asi-se-llevo-a-cabo-la-inauguracion-del-cardenal-fest-por-la-upq/). No se encontró fuente sobre el origen del nombre ni de las mascotas Polo y Poli.
- [falta] No se encontraron en fuentes públicas verificables: número del decreto, fecha de la primera generación, lema, misión y visión oficiales. No se incluyen en las respuestas del chatbot.

## 2. Oferta educativa [listo]
Fuente: convocatoria de admisión del 20-ene-2026 (`fuentes/convocatoria_admision_licenciatura_2026.pdf`).

| Programa (licenciatura) | TSU intermedio | Presencial | Mixta |
|---|---|---|---|
| Lic. en Comercio Internacional y Aduanas | TSU en Procesos Logísticos | Sí | Sí |
| Lic. en Administración | TSU en Gestión del Capital Humano | Sí | Sí |
| Ing. Mecatrónica | TSU en Automatización | Sí | Sí |
| Ing. en Tecnología Automotriz | TSU en Tecnología Automotriz | Sí | — |
| Ing. en Manufactura Avanzada | TSU en Procesos de Fabricación | Sí | Sí |
| Ing. en Tecnologías de la Información e Innovación Digital | TSU en Desarrollo de Software Multiplataforma | Sí | Sí |
| Ing. de Datos e Inteligencia Artificial | TSU en Ingeniería en Datos e IA | Sí | — |

- **Presencial:** el primer año es en turno matutino de 07:00 a 13:40 (a veces con actividades co-curriculares por la tarde). Desde el segundo año, las clases son vespertinas.
- **Mixta:** clases presenciales los sábados y actividades en plataforma durante la semana.

### 2.1 Posgrado [listo]
Fuente: convocatoria del 05-oct-2026 (`fuentes/convocatoria_posgrado_ene-abr_2027.pdf`).
- **Maestrías:** Ingeniería Administrativa, Alta Dirección de las Organizaciones y Sistemas Productivos y Tecnología Avanzada 4.0. Duran **2 años**.
- **2do proceso de admisión, enero–abril 2027:** registro del **5 de octubre al 30 de noviembre de 2026**, con pre-registro en https://sistemaintegral.upq.edu.mx/admisionesmaestria.php/
- **Costo de admisión:** 23.14 UMA (≈ $2,715). Incluye diagnóstico de inglés, diagnóstico de conocimientos y entrevista con el comité académico.
- **Documentos** (PDF, todos en un solo correo a **proceso.posgrado@upq.edu.mx**): título o certificado total, acta de nacimiento y recibo de pago. Los extranjeros envían además su CURP y la revalidación SEP. Si te aceptan, necesitas cédula.
- **Fechas:** diagnóstico de inglés el 2 de diciembre, entrevista el 3 de diciembre, diagnóstico de conocimientos el 4 de diciembre, resultados el 15 de diciembre (en upq.mx), inscripciones del 4 al 7 de enero de 2027 e inicio de clases el **8 de enero de 2027**. Las evaluaciones son en línea.
- **Inscripción:** 137.20 UMA para público general, 123.48 para empresas con convenio, 116.62 para egresados y 82.32 para docentes y trabajadores UPQ.
- **Contacto:** posgrado@upq.edu.mx · 442 101 9000 ext. 302 y 330.

## 3. Admisión licenciatura [listo] (proceso 2026; el de 2027 aún no se publica)
Fuente: `fuentes/convocatoria_admision_licenciatura_2026.pdf`
- **Pasos:** pre-registro en línea y luego pago con tarjeta en el sistema o con referencia bancaria.
- **Costo:** 15.93 UMA (≈ **$1,869** en 2026). Incluye curso introductorio, examen de habilidades del pensamiento y examen de conocimientos.
- **Documentos** (4 PDFs escaneados, en un solo correo a **proceso.admision@upq.edu.mx**, desde el correo del pre-registro, con el asunto `APELLIDOS NOMBRE` en mayúsculas y sin acentos):
  1. comprobante de pago
  2. certificado o constancia de bachillerato con foto
  3. acta de nacimiento
  4. identificación oficial
  Los extranjeros envían además su CURP.
- **Etapas:** curso de inducción, examen de habilidades y examen de conocimientos, en dos bloques (marzo y abril).
- **Calendario 2026:** envío de documentos del 19 de enero al 27 de marzo; resultados el 25 de mayo en upq.mx; inscripciones del 25 de mayo al 5 de junio; inicio de clases el 7 de septiembre.
- **Notas:** no hay reembolsos, no se puede cambiar la carrera elegida y no se puede tener adeudo de materias de bachillerato.

## 4. Costos y documentos
### 4.1 Documentos escolares [listo] (verificado en el Sistema Integral, 25-nov-2026)
| Documento | Costo 2026 |
|---|---|
| Constancia de estudios | **$97.00** |
| Historial académico | **$129.00** |
| Kárdex | **$129.00** |
| Reposición de boleta de calificaciones | **$129.00** |

**Proceso** (en el Sistema Integral, Pagos → Documentos → Solicitar documento):
- Se solicita el servicio y se paga. Ya con el pago, se puede descargar el documento.
- Se puede descargar dentro de los **primeros 3 días hábiles** a partir de que se valida el pago.
- La fecha de emisión es la fecha en que se validó el pago.
- **Factura (CFDI):** no puede ser anterior al mes en curso. Hay que pedirla al menos 3 días hábiles antes de que termine el mes.

### 4.2 Catálogo de cuotas [verificar] (catálogo oficial 2021, en UMA)
Fuente: `fuentes/catalogo_ingresos_propios_2021.pdf` (Sombra de Arteaga). Los pesos usan la **UMA 2026 = $117.31**, confirmada con la convocatoria del Centro de Idiomas. Los montos de la tabla 4.1 coinciden con esta conversión.

| Concepto | UMA | ≈ Pesos 2026 |
|---|---|---|
| Proceso de admisión licenciatura | 15.93 | $1,869 |
| Inscripción / reinscripción cuatrimestral | 43.29 | $5,078 |
| Reinscripción extemporánea | 47.64 | $5,589 |
| Reinscripción en 2 pagos bimestrales | 23.83 c/u | $2,795 |
| Reinscripción en 4 pagos mensuales | 11.92 c/u | $1,398 |
| Recursamiento de asignatura | 10.89 | $1,278 |
| Emisión de título | 12.26 | $1,438 |
| Certificado parcial | 6.00 | $704 |
| Reposición de credencial (TAG) | 1.77 | $208 |
| Examen de reubicación de inglés | 10.89 | $1,278 |
| Curso intensivo de inglés | 10.89 | $1,278 |
| Multa por día de retraso en biblioteca | 0.19 | $22 |
| Casillero (por cuatrimestre) | 1.00 | $117 |

## 5. Sistema Integral (portal del alumno) [listo]
Fuentes: `fuentes/manual_sistema_integral_alumnos.pdf` y revisión del portal por el equipo (25-nov-2026).
- **Portal:** https://sistemaintegral.upq.edu.mx. El usuario es la **matrícula**.
- **Si olvidas la contraseña:** usa "¿Olvidaste tu contraseña?" y te llega un código al correo registrado. Revisa SPAM; si no llega, acude a Servicios Escolares.
- Las formas de pago son tarjeta, referencia bancaria en sucursal, CLABE interbancaria y cheque electrónico.

### 5.1 Secciones (vista de alumno)
| Pestaña | Qué contiene |
|---|---|
| Notificaciones | Adeudos de pago y adeudos de servicios o documentos |
| Panel principal | Encuestas (servicios, tutoría, docente), convocatorias y avisos, **Información importante** y **Servicios bibliotecarios** |
| Trayectoria escolar | Mapa curricular, Información general |
| Información personal | Datos del alumno (se pueden actualizar) |
| Desempeño escolar | Boleta, Historial académico, Materias no acreditadas, Kárdex |
| Becas | Seguimiento de solicitudes (tipo, %, monto, renovación, estado) |
| Pagos | Pagos en proceso, Pagos realizados, **Documentos** (solicitar constancias), Adeudos |
| Seguimiento cuatrimestral | Carga académica (parciales P1–P3 y finales), Horario, Cuatrimestres |
| LE (Lengua Extranjera) | **CAAL**: reservaciones (sala, fecha, horario, lugar, sanciones), registro CAAL, materiales, **Intensivos** |
| Bolsa de trabajo | Currículum UPQ, Ofertas de empleo |
| Orientación educativa | Solicitar atención, Sesiones programadas, Historial |
| Seguimiento médico | (por revisar) |

- **"Información importante"** en el panel principal: Calendario escolar, Catálogo de cuotas, Manual alumnos SII, Trámite de seguro facultativo (IMSS), Agregar currículum, Servicio social, Estancias y estadías y Movilidad académica.
- **"Servicios bibliotecarios":** Lineamientos de la Biblioteca UPQ, Biblioteca Digital ECEST, Base de datos **EBSCOHost** y Catálogo en línea.
- **Convocatorias abiertas (nov-2026):** Becas enero–abril 2027, y Movilidad académica nacional / intercambio estudiantil enero–abril 2027 (cursar un cuatrimestre en otra universidad).

**Más detalles del manual del SII actualizado** (manual interno del portal; no se sube al repo, ver la nota en `pendientes.md`):
- **Ingreso:** desde upq.mx, ícono "Sistema Integral" → **ALUMNOS**, o directo en https://sistemaintegral.upq.edu.mx/alumnos.php/. La contraseña se renueva aproximadamente cada mes.
- **Pagos:** Pagos → Pagos en proceso → elegir el servicio → **Enviar solicitud**, y el sistema genera el pago. Formas de pago:
  - tarjeta de crédito o débito Visa/Mastercard (se refleja al instante)
  - cheque electrónico Bancomer
  - ficha para pagar en ventanilla del banco
  Si un pago no aparece en "Pagos realizados", hay que llevar el comprobante a ventanilla.
- **Materias no acreditadas:** si acumulas **5 o más**, ya no puedes llevar carga normal; tienes que cursar primero las no acreditadas, con apoyo de tu tutor, el director del programa y Orientación Educativa.
- **Alta y baja de materias:** en las fechas del calendario, desde el panel principal → "Solicitudes de Alta / o Bajas" → "Solicitar asignatura". La solicitud la autoriza el **director del programa**. Si es 2da o 3ra oportunidad (recursamiento), al autorizarse se genera la referencia de pago en "Pagos en proceso".
- **Taller cocurricular:** solo aparece a quienes están en un equipo representativo (horario y subgrupo).
- **Bolsa de trabajo / Currículum UPQ:** el CV se llena con preguntas guía, se puede imprimir o subir un archivo de **máximo 5 MB**, y lo pueden ver las empresas asociadas.
- **Seguimiento médico:** información médica básica del alumno; conviene tenerla actualizada por emergencias.
- **Estancias y estadías** (botón del panel): ahí se registra el proyecto y se consulta la tabla de competencias necesarias para liberar la estancia.
- **Servicio social** (botón del panel): se habilita cuando tienes las materias requeridas; se consulta en Trayectoria escolar → Información general → Servicio social.
- Para otras dudas del sistema: **Servicios Escolares**.

### 5.2 Evaluación y calificaciones [listo]
- **Calificación mínima aprobatoria (competente): 7.0**
- **NP** = No presentó (equivale a 0.0) · **NC** = No competente
- Cada materia tiene 3 parciales (P1–P3) y evaluaciones finales (PF1–PF3).
- **Cuatrimestres:** septiembre–diciembre, enero–abril y mayo–agosto.

### 5.3 Becas [listo] (convocatorias enero–abril 2027, publicadas el 17-nov-2026)
Fuente: `fuentes/convocatorias_becas_ene-abr_2027.pdf` (Dirección de Servicios Estudiantiles).
- Se solicitan en el **SII → Panel principal**, dentro del periodo de cada convocatoria. Fuera de fecha no se aceptan.
- **Solo se puede tener una beca por cuatrimestre.**
- **Resultados de las tres:** el **17 de diciembre de 2026**, por correo y en las redes sociales de la UPQ.
- **Base:** "Lineamientos para el Otorgamiento de Becas y Exención de Pago de la UPQ".

| Beca | En qué consiste | Periodo de solicitud | Requisitos clave |
|---|---|---|---|
| **Beca por proyecto** | Apoyo de **$2,500 al mes** del 7 de enero al 23 de abril de 2027, a cambio de **20 h por semana (4 h diarias)** colaborando en un área de la UPQ | 17 al **30 de noviembre** de 2026 | Estar inscrito (sep–dic 2026), **promedio general ≥ 8.0**, sin faltas en proyectos anteriores ni al reglamento |
| **Exención por vulnerabilidad** | Un % de descuento sobre la reinscripción, para quien demuestre una situación vulnerable | 17 de noviembre al **4 de diciembre** de 2026 | Estar inscrito, no tener otro beneficio de la UPQ, entrevista con Orientación Educativa si se requiere y sin faltas al reglamento |
| **Exención por excelencia académica** | Un % de descuento sobre la reinscripción | 17 de noviembre al **11 de diciembre** de 2026 | Estar inscrito, **promedio general ≥ 9.5** y **ninguna materia reprobada** en el historial |

**Beca por proyecto, detalles:**
- **Áreas:**
  - Comunicación y Difusión
  - Laboratorios y Talleres Pesados (vespertino, de 2 a 6 pm; 2 becas)
  - Orientación Educativa
  - Coordinación Académica (vespertino)
  - Contabilidad
  - Recursos Materiales y Servicios Generales
  - Dirección de TIC's
  - Las direcciones de cada carrera
  - Dirección de Programas Mixtos (sábado de 8 am a 4 pm, más 2 días entre semana en la mañana)
- El Comité de Becas elige según el presupuesto.
- Si te la dan, firmas una **carta compromiso y un acuerdo de confidencialidad** en Servicios Estudiantiles.
- Hay una evaluación mensual y se envían por correo a **becas.institucionales@upq.edu.mx** el "Reporte de Actividades Mensual" y el "Reporte Final de Actividades".

**Exenciones (vulnerabilidad y excelencia), detalles:**
- El Comité de Becas decide el porcentaje. En la de vulnerabilidad se basa en la encuesta socioeconómica y la entrevista; si hay entrevista, llega un correo con la fecha y un enlace para subir comprobantes de ingresos.
- Si te la dan, el **1 de enero de 2027** consultas en el SII el porcentaje autorizado, que se aplica al pago de reinscripción de enero–abril 2027.
- Cumplir los requisitos **no garantiza** la beca: depende del presupuesto.

En el calendario escolar, la solicitud de becas institucionales inicia el 17-nov-2026, el 16-mar-2027 y el 12-jul-2027 (sección 11).

## 6. Modelo educativo, estadías y carrera
- El modelo es cuatrimestral (3 cuatrimestres al año), con salida intermedia como TSU. [listo]
- [verificar] Estancias y estadías, según el manual del módulo de asesores ([PDF de 2015](https://admomestanciasyestadias.wordpress.com/wp-content/uploads/2015/05/manual-modulo-asesor-upq.pdf)):
  - Cada alumno tiene un **asesor UPQ** y un **asesor externo** de la empresa.
  - El proyecto se define con el formato **F028 "Definición del proyecto"** (hasta el 1er parcial) y se evalúa con el **F029 "Evaluación del proyecto"** (3er parcial). Ambos los firman el alumno y los dos asesores.
  - Los avances del reporte final se suben en el 1er y 2do parcial.
  - La calificación depende de que el asesor externo conteste una encuesta de satisfacción y de que el responsable de estancias y estadías apruebe la documentación.
- Cada grupo tiene un **tutor** asignado. Los correos institucionales tienen el formato `nombre.apellido@upq.edu.mx`. [listo]

### 6.1 Mapa curricular: Ing. en Tecnologías de la Información e Innovación Digital [listo]
Son **10 cuatrimestres en 3 ciclos de formación**. La **estadía de TSU** es el 6to cuatrimestre y la **estadía de Ingeniería** el 10mo. Hay **inglés** en cada cuatrimestre lectivo (Inglés I–VIII).

| Ciclo | Cuatri | Materias |
|---|---|---|
| 1° | 1 | Comunicación y Habilidades Digitales, Inglés I, Desarrollo Humano y Valores, Fundamentos Matemáticos, Fundamentos de Redes, Física, Fundamentos de Programación |
| 1° | 2 | Programación Estructurada, Sistemas Operativos, Inglés II, Habilidades Socioemocionales y Manejo de Conflictos, Cálculo Diferencial, Conmutación y Enrutamiento de Redes, Probabilidad y Estadística |
| 1° | 3 | Programación Orientada a Objetos, Proyecto Integrador I, Inglés III, Desarrollo del Pensamiento y Toma de Decisiones, Cálculo Integral, Tópicos de Calidad para el Diseño de Software, Bases de Datos |
| 2° | 4 | Aplicaciones Web, Estructura de Datos, Inglés IV, Desarrollo de Aplicaciones Móviles, Ética Profesional, Análisis y Diseño de Software, Cálculo de Varias Variables |
| 2° | 5 | Liderazgo de Equipos de Alto Desempeño, Estándares y Métricas para Desarrollo de Software, Ecuaciones Diferenciales, Proyecto Integrador II, Aplicaciones Web Orientadas a Servicios, Inglés V, Base de Datos Avanzadas |
| 2° | 6 | **Estadía TSU** (sale con el título de TSU en Desarrollo de Software Multiplataforma) |
| 3° | 7 | Fundamentos de Inteligencia Artificial, Ética y Legislación en Tecnologías de la Información, Optativa I, Seguridad Informática, Inglés VI, Habilidades Gerenciales, Formulación de Proyectos de Tecnología |
| 3° | 8 | Gestión de Proyectos de Tecnología, Programación para Inteligencia Artificial, Administración de Servidores, Optativa II, Informática Forense, Inglés VII, Electrónica Digital |
| 3° | 9 | Internet de las Cosas, Evaluación de Proyectos de Tecnología, Ciencia de Datos, Tecnologías Disruptivas, Optativa III, Proyecto Integrador III, Inglés VIII |
| 3° | 10 | **Estadía de Ingeniería** en TI e Innovación Digital |

### 6.2 Estancias y estadías: proceso vigente [listo]
Fuentes: `fuentes/agenda_estancias_estadias.pdf`, `fuentes/requisitos_estancia_II.png` (convocatoria en el SII) y el manual del módulo para alumnos (interno, no se sube).

**Requisitos (convocatoria de Estancia II en el SII):**
1. Tener **vigente el seguro facultativo** (Servicios Estudiantiles lo valida) y tu **número de IMSS registrado** en el SII. Si no lo está, acude a Servicios Escolares.
2. Ser alumno de la UPQ y estar inscrito.
3. Haber aprobado el **100 % de las materias del 1er y 2do ciclo de formación, incluido inglés**.
4. Haber cursado y aprobado la **Estancia I**.
5. Haber asistido al **taller de estancias y estadías** antes del periodo de registro.
6. Hacer el **pre-registro desde el SII**.

**Cómo conseguir proyecto:**
1. Elegir uno de la **bolsa de trabajo** del SII ("Proyectos disponibles", con su clave) o revisar el **catálogo de empresas**.
2. O conseguir empresa por tu cuenta. Si no está en el catálogo, primero hay que registrarla en el **Departamento de Vinculación**. La aceptación de empresas tarda **24 a 48 horas hábiles**.

**Agenda del proceso:**

| # | Quién | Qué | Cuándo |
|---|---|---|---|
| 1 | Alumno | Pre-registro en el SII | Semana 10, hasta una semana después de reinscripciones |
| 1b | Alumno | Registro del proyecto | Semana 10, hasta la primera semana de altas y bajas |
| 2 | Alumno | Imprimir el formato **F037** (registro de proyecto) y entregarlo firmado, en original y copia, al responsable de estancias de su programa | Semanas de altas y bajas (solo con estatus PRE-APROBADO) |
| 3 | Responsable de estancias | Autorizar el proyecto | Semanas de altas y bajas |
| 4 | Vinculación | Entregar la **carta de presentación** | Primeras 4 semanas del cuatrimestre |
| 5 | Responsable de estancias | Asignar el **asesor UPQ** | Primeras 3 semanas (solo con estatus AUTORIZADO) |
| 6 | Alumno y asesor UPQ | Llenar el **F028** (definición del proyecto, con sus etapas) | Primeras 6 semanas |
| 7 | Alumno | Subir los **avances 1 y 2** del reporte final | Durante el 1er y 2do parcial |
| 8 | Asesor UPQ | Descargar el **F029** (evaluación) y verificar que el asesor externo reciba la encuesta | Desde la semana 10 |
| 9 | Alumno y asesor UPQ | Contestar la encuesta | Desde la semana 10 |
| 10 | Asesor UPQ | Subir el reporte final, el F029 y la **carta de liberación** | De la semana 10 al último día de captura de finales |
| 11 | Responsable de estancias | Dar el Vo.Bo. de la documentación | Del 3er parcial a la captura de finales |
| 12 | Asesor UPQ | Capturar la calificación (solo con Vo.Bo. y encuestas contestadas) | Captura de finales |

- **Documentos que deben quedar cargados al final:** F028, F029, reporte final (PDF), carta de liberación (la elabora la empresa), F037 y avances.
- **Estatus del proceso:**
  - **Solicitud:** pre-registro correcto.
  - **Pre-aprobado:** proyecto autorizado; falta que inicie el cuatrimestre.
  - **Autorizado**.
  - **Corregir información:** hay que modificar la redacción.
  - **Rechazado:** proyecto o empresa no viables; hay que registrar uno nuevo.
  - **Cancelado:** no cumples requisitos.
  - **Aprobado / Reprobado:** proceso concluido.
- Los documentos de preferencia se firman con **tinta azul**.

## 7. Lengua extranjera y Centro de Idiomas
- [listo] Inglés I–VIII en el plan de estudios. El Sistema Integral lleva el registro del "Nivel Inglés" de cada alumno.
- [listo] **CAAL (Centro de Auto Aprendizaje de Lenguas):** da acceso a las áreas de la **Coordinación de Lenguas Extranjeras**. Desde la pestaña LE del SII:
  - **Reservations → Make a Reservation:** sesiones en salas de asesoría y tutoría según tu nivel. Máximo **3 sesiones por día**; si no hay cupo, el sistema te pide cambiar de opción. Los sábados hay que respetar el horario de atención.
  - **Cancelar:** botón rojo al final de cada reservación. Úsalo si no vas a ir: con **3 faltas** el sistema pone una **sanción automática** y ya no puedes reservar ni asistir al CAAL.
  - **CAAL Record:** tus asistencias, faltas y cancelaciones.
  - **Materials:** materiales que puedes descargar.
  - La pestaña también tiene **Intensivos**.
- [listo] Hay apoyo de hablantes nativos de inglés mediante programas internacionales (upq.mx, Lengua Extranjera).
- [verificar] El catálogo 2021 menciona un "Examen diagnóstico Cambridge".

### 7.1 Centro de Idiomas: curso de inglés enero–abril 2027 [listo]
Fuente: convocatoria publicada en Instagram el 20-nov-2026 (`fuentes/convocatoria_centro_idiomas_ene-abr_2027.pdf`).
- **Convocatoria abierta** del 9 de noviembre de 2026 al 9 de enero de 2027. Registro: https://forms.gle/9ciQebAV5QL6zms67
- **Modalidad:** presencial sabatina, de **08:00 a 13:00**, en la **planta alta del Edificio A**.
- **Cuatrimestre:** del **16 de enero al 24 de abril de 2027**.
- **Examen de colocación:** 24 y 25 de noviembre, y 8 y 9 de diciembre, a las 9:00 y a las 14:00.

| Participante | Costo por cuatrimestre | UMA |
|---|---|---|
| Público en general | $3,266.00 | 27.84 |
| **Comunidad estudiantil** | **$2,612.00** | 22.27 |
| Egresados y administrativos | $2,939.00 | 25.05 |
| Empresas con convenio | $2,939.00 | 25.05 |
| En pareja | $6,205.00 | 52.89 |

- **Condiciones:** ser mayor de 15 años; no hay reembolsos; las facturas se piden antes del día 24 de cada mes; hay que pagar a tiempo para tener acceso a las sesiones.
- **Contacto:** centro.idiomas@upq.edu.mx · (442) 101 9000 ext. 403 · WhatsApp 446 129 7911.
- [verificar] Una nota vieja dice que también había alemán, francés y modalidad en línea (lunes, miércoles y viernes de 18:00 a 20:00).

## 8. Transporte [falta]
- La página de Servicios Estudiantiles tiene las secciones "Transporte (Consulta las rutas disponibles)" y "Sorteo Transporte".
- La credencial (TAG) de estudiante también sirve para el transporte; reponerla cuesta 1.77 UMA (≈ $208).
- Según el mapa del campus, hay **paradas de autobús** junto a la entrada principal, en la carretera (ver sección 10).

## 9. Vida universitaria [verificar]
- Representativos: **Cultura Física, Deporte y Recreación** y **Difusión Cultural y Artística (DICART)**.
- **Orientación educativa (OE)** [listo] (manual del SII):
  - **Solicitar una cita:** SII → Orientación educativa → **Solicitar atención**, escribes el motivo y guardas. OE te agenda.
  - Solo puedes tener **una solicitud abierta** a la vez. Puedes **cancelarla** mientras OE no la haya agendado.
  - **Estatus:** PROGRAMADA (OE abrió la sesión) → EN SESIÓN (asistencia confirmada). Si OE cancela, te avisa por correo y reprograma. Al cerrar la sesión puedes dejar un comentario.
  - OE también hace las entrevistas de la beca por vulnerabilidad y organiza pláticas (por ejemplo, sobre sexualidad, en nov-2026).
- **Eventos recientes** (Instagram, nov-2026): participación en el NASA Space Apps Challenge 2026, Coloquio de Posgrado UPQ 2026 y visitas de bachilleratos a laboratorios de cómputo y de manufactura.

## 10. Mapa del campus [listo]
Fuente principal: mapa oficial "Cardenal, conoce tu nueva universidad" (`fuentes/mapa_campus_upq.png`).
Fuente secundaria: mapa anotado sobre una vista satelital de Google Maps (`fuentes/mapa_campus_satelital.png`), de donde sale la nomenclatura de salones.

![Mapa oficial del campus UPQ](fuentes/mapa_campus_upq.png)

**Nomenclatura de salones:** letra del edificio + piso + número. Por ejemplo, **A101** es Edificio A, primer piso, y **A201** es Edificio A, segundo piso.

| Instalación | Salones | Ubicación en el mapa oficial / notas |
|---|---|---|
| **Edificio A** | A101… (1er piso), A201… (2do piso) | Al sur del Edificio B, entre LT1 y el centro del campus. El **Centro de Idiomas** está en la planta alta. |
| **Edificio B** | B101… (1er piso), B201… (2do piso) | Al centro del campus. La Cafetería KFE queda al este y CIDEA y CAPTA al oeste. |
| **Edificio C** | C101… (1er piso), C201… (2do piso) | Al norte, junto al estacionamiento norte. |
| **Biblioteca (Edificio D)** | D201… (2do piso) | Al este del campus, al sureste de la Cafetería KFE. [verificar] Suponemos que la biblioteca está en el 1er piso (confirmar). |
| **CIDEA (LT2)** | E101… (1er piso) | Al oeste del Edificio B, al norte de CAPTA. En el catálogo de cuotas, CIDEA aparece con cubículos de oficina. |
| **CAPTA (LT3)** | F101… (1er piso), F201… (2do piso) | Al oeste del Edificio B, justo al sur de CIDEA. |
| **LT1** | — | Edificio circular al oeste del campus, al oeste del Edificio A. |
| **Cafetería "KFE"** | — | Al este del Edificio B, entre el Edificio B y la Biblioteca. Es la que el equipo llamaba "OXXO UPQ". |
| **Cafetería** | — | Al suroeste, junto a las canchas de usos múltiples, cerca del Edificio A y LT1. |
| **Canchas de usos múltiples** | — | Al suroeste del campus. |
| **Canchas de fútbol** | — | En el extremo noreste del campus. |
| **Talleres co-curriculares** | — | Al noreste, junto a las canchas de fútbol. |

[verificar] No sabemos qué significan "LT", "CIDEA" y "CAPTA" (¿Laboratorio-Taller?); está en `pendientes.md`. El mapa oficial solo usa los nombres CIDEA y CAPTA; "LT2" y "LT3" vienen del mapa satelital.

**Otros puntos:**
- **Cafeterías (2)** [listo]: la Cafetería KFE y la cafetería del suroeste (mapa oficial; también lo confirmó el equipo en el campus).
- **Estacionamientos:** al norte, junto al Edificio C; al este, del lado de la Biblioteca; y al sur, donde están las entradas.
- **Paradas de autobús:** en la carretera, frente a la entrada principal (mapa satelital).

## 11. Calendario escolar septiembre 2026 – agosto 2027 [listo]
Fuente: `fuentes/calendario_escolar_sep2026-ago2027.pdf` (oficial; también está en el SII).
[verificar] El calendario marca las fechas con colores y símbolos. Esta tabla es una **lectura visual**; confirmen contra el PDF antes de escribir respuestas con fechas exactas.

| Evento | Sep–Dic 2026 | Ene–Abr 2027 | May–Ago 2027 |
|---|---|---|---|
| Reinscripción ordinaria | (agosto) | 3 al 10 de enero | 24 al 28 de abril |
| Reinscripción extemporánea | 1 al 3 de septiembre | 11 al 13 de enero | 3 y 4 de mayo |
| Alta y baja de asignaturas | 1 al 11 de septiembre | 4 al 15 de enero | 3 al 18 de mayo |
| **Inicio de cuatrimestre** | **7 de septiembre** (y nuevo ingreso) | **7 de enero** | **3 de mayo** |
| Cambio de modalidad | 7 al 9 de septiembre | 7, 8 y 11 de enero | 4 al 6 de mayo |
| Límite de pago de recursamiento | 10 de septiembre | 14 de enero | 13 de mayo |
| Límite de pago de ETC | 25 de septiembre | 28 de enero | 28 de mayo |
| Último día de baja temporal | 2 de octubre | 4 de febrero | 28 de mayo |
| 1er parcial (evaluación y captura) | 5 al 11 de octubre | 2 al 7 de febrero | 1 al 6 de junio |
| 2do parcial | 9 al 15 de noviembre | 8 al 14 de marzo | 5 al 11 de julio |
| Inicia solicitud de becas institucionales | 17 de noviembre | 16 de marzo | 12 de julio |
| Último día de baja voluntaria | 4 de diciembre | 9 de abril | 30 de julio |
| 3er parcial | 7 al 13 de diciembre | 12 al 18 de abril | 2 al 8 de agosto |
| Captura de calificación final y actas | 14 al 16 de diciembre | 19 al 22 de abril | 9 al 13 de agosto |
| **Fin de cuatrimestre** | **16 de diciembre** | **23 de abril** | **13 de agosto** |
| **Vacaciones** | 21 de diciembre al 5 de enero | 29 de marzo al 3 de abril | 16 al 20 de agosto |

- **Días no laborables:** 16 de septiembre; 1, 2 y 16 de noviembre; 12 y 25 de diciembre; 1 de enero; 1 de febrero; 15, 25 y 26 de marzo; 1, 5 y 15 de mayo. El **10 de mayo** es no laborable para madres trabajadoras.
- La reinscripción para sep–dic 2027 es del **23 al 29 de agosto de 2027**.
- **ETC** = Evaluación a Título de Competencia (ver catálogo de cuotas).

## 12. Servicio social [listo]
Fuentes: `fuentes/infografia_servicio_social.pdf` y el manual del módulo de servicio social para alumnos (interno, no se sube).
- **Cuándo:** cuando tienes **más del 70 % de créditos aprobados**, el SII muestra un aviso y habilita el botón **Servicio Social** en el panel principal.
- **Dónde:** solo en organizaciones **públicas, centros de investigación o sociales** registradas en la bolsa de trabajo de la UPQ. Si la organización no aparece, acude a **Vinculación**.
- **Registro en el SII:** dos opciones, un **proyecto nuevo** o uno de la **lista de la bolsa de trabajo** (con su clave y las fechas de inicio y fin).

**Pasos:**
1. Imprimir el formato **F040 "Solicitud / Registro de Servicio Social"**, conseguir las firmas, entregarlo en Vinculación y **subirlo al SII** (en PDF).
2. Vinculación valida y cambia el estatus de *Registrado* a *Autorizado*.
3. Recoger la **carta de presentación** en Vinculación y entregarla en la dependencia.
4. Llenar en el SII los **3 reportes bimestrales**. Cada uno se imprime, se firma y se sube antes de poder llenar el siguiente.
5. Pedir la **carta de término** a la dependencia, entregarla en Vinculación y subirla al SII (en el SII aparece como "carta de liberación").
6. Vinculación da el visto bueno y el servicio queda **liberado** en el SII.

- Documentos que se suben al SII (todos en PDF): registro, reportes bimestrales 1 a 3 y carta de liberación.
- [falta] **Falta:** el número de horas (3 bimestres ≈ 6 meses; ¿480 horas?).

## 13. Seguro facultativo [listo]
Fuente: `fuentes/infografia_seguro_facultativo.pdf`.
- **Qué es:** el servicio médico del IMSS para estudiantes de nivel superior.
- **Quién tiene derecho:** todo alumno inscrito en la UPQ que **no** tenga seguro como asegurado o beneficiario de padres, cónyuge o trabajo.

**Pasos:**
1. **Verificar tu vigencia** en el portal del IMSS (https://serviciosdigitales.imss.gob.mx/gestionAsegurados-web-externo/vigencia) con tu NSS, CURP y correo personal, y descargar la **constancia de vigencia**. Si dice "inconsistencias en datos", acude a la subdelegación del IMSS.
2. ¿Te aseguró la UPQ?
   - **Sí:** envía la constancia a **seguro.facultativo@upq.edu.mx** y ve a tu clínica más cercana a sacar tu carnet de citas.
   - **No:** pide en la **ventanilla de Servicios Estudiantiles** el alta del seguro facultativo, con la constancia de vigencia.

- **Si ya tienes seguro, pero no por la UPQ:** hay que tramitar la baja de esa afiliación. Si es de otra institución educativa, ahí la pides. Luego tramitas el alta en Servicios Estudiantiles, con una constancia de vigencia que diga que no estás asegurado.
- Si decides seguir con el seguro de tus padres, cónyuge o trabajo, debes firmar un formato en Servicios Estudiantiles.
- El seguro vigente es **requisito para las estancias y estadías** (sección 6.2).

## 14. Biblioteca [listo]
Fuente: `fuentes/lineamientos_biblioteca.pdf`. La biblioteca está en el edificio D (sección 10).
- **Horario:** lunes a viernes de **7:00 a 20:40** y sábados de **9:00 a 14:00**. Cierra los días festivos del calendario escolar.
- **Préstamo a domicilio:** solo alumnos, docentes y administrativos, con **credencial actualizada (refrendada)**. Son **hasta 3 libros por 3 días**, con **1 renovación** por el mismo plazo si nadie más los pidió.
- **Préstamo interno:** máximo 3 obras a la vez en la sala de lectura.
- **Préstamo momentáneo:** hasta 2 horas dentro de la UPQ, dejando la credencial.
- **Ejemplares "uno" (etiqueta negra):** se prestan minutos antes del cierre y se devuelven a primera hora del día siguiente (también en fin de semana).
- **Solo en sala** (salvo 2 horas para una clase): diccionarios, enciclopedias, revistas, mapas y material audiovisual. Las tesis no se fotocopian; tampoco libros completos.
- Es **estantería abierta**, con catálogo automatizado.
- **Multa:** 0.1746 salarios mínimos por libro por día de retraso (el catálogo 2021 dice 0.19 UMA ≈ $22). Si es menos de $50 se paga en la caja de la UPQ; si es más, en el banco con la referencia del SII. Hay que entregar el comprobante para volver a tener préstamo.
- **Si pierdes o dañas un libro:** lo repones por uno idéntico y te suspenden el servicio 15 días; si reincides, se suspende definitivamente.
- [verificar] **Si no pagas la multa o no repones el material, no te puedes reinscribir.**
- **Recursos digitales** (en el SII): Biblioteca Digital ECEST, EBSCOHost y catálogo en línea.

## 15. Movilidad académica nacional [listo]
Fuente: `fuentes/convocatoria_movilidad_nacional_ene-abr_2027.pdf` (13-nov-2026, Oficina de Movilidad Académica).
- **Qué es:** cursar el cuatrimestre enero–abril 2027 en **otra Universidad Politécnica del país**, de forma presencial. Es solo **nacional**, no internacional.
- **Requisitos:** estatus **regular** y **promedio mínimo de 8.0**.
- **Periodo de solicitud:** del **13 al 27 de noviembre de 2026** (ya cerró).

**Pasos:**
1. Registrar la solicitud en el enlace de la convocatoria.
2. Elegir tu carrera actual y la Universidad Politécnica destino. Si no aparece, pide que la agreguen en **movilidad@upq.edu.mx**.
3. Guardar la solicitud.
4. Esperar en tu **correo institucional** los requisitos de la universidad destino.

- El estatus se consulta en el **SII → módulo de Movilidad Académica**.
- La postulación se **suspende** si repruebas alguna materia en el cuatrimestre en curso.
- **Informes:** Oficina de Movilidad Académica, en la **Dirección de Vinculación**.
