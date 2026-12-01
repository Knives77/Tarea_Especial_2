# Guía para la revisión presencial

Resumen de lo que hay que saber explicar el 1 y 2 de diciembre. Cada quien domina su parte, pero todos deben poder contestar las preguntas generales.

## 1. Demostración (3 minutos)

1. `streamlit run app.py`
2. Escribir "hola": responde el saludo.
3. "cuando es la reinscripcion" (sin acentos): responde reinscripción con confianza alta.
4. "donde esta el salon A201": responde "Edificio A, segundo piso" y muestra el mapa del campus.
5. "donde queda la biblioteca": responde la ubicación (Edificio D), no el horario. "horario de la biblioteca" sí responde el horario.
6. "carreras de caballos": cae en el fallback como "Fuera de tema". Luego "carrera de mecatrónica": responde oferta educativa. Es el mejor ejemplo de la clase de rechazo.
7. "cuantas cafeterias hay": responde las dos (Cafetería KFE entre B y la Biblioteca, y la del suroeste junto a las canchas de usos múltiples). "donde esta la enfermeria": dice que no la tiene confirmada en lugar de inventar.
8. En la barra lateral, abrir "Modo demostración", mover el umbral a 0.95 y preguntar algo ambiguo ("hay apoyos?") para mostrar que el bot se vuelve más estricto. Regresarlo al valor calibrado. En cualquier respuesta, abrir "¿Cómo lo clasificó el modelo?" para enseñar las tres intenciones más probables.
9. Abrir `notebooks/modelo_upq.ipynb` en la sección de comparación de modelos y en la de matrices de confusión.

## 2. Quién explica qué

| Parte | Responsable | Archivos |
|---|---|---|
| Investigación y fuentes | Juan | `docs/investigacion_upq.md`, `docs/fuentes/` |
| Corpus y unión | Vany, Moni, José Luis | `data/corpus/*.csv`, `src/unir_corpus.py` |
| Preprocesamiento y datos | José Luis | `src/preprocesamiento.py`, `src/datos.py` |
| Modelos, métricas y umbral | Moni | `src/modelos.py`, `src/evaluacion.py`, `src/umbral.py`, `src/entrenar.py`, notebook |
| App, chat y ubicaciones | Vany | `app.py`, `src/chatbot.py`, `src/respuestas.py`, `src/intenciones.py`, `src/ubicaciones.py` |
| Configuración y guardado del modelo | Juan | `src/config.py`, `src/persistencia.py` |

## 3. Preguntas probables

**¿Qué es TF-IDF?**
Convierte cada pregunta en un vector de números. TF es qué tanto aparece un término en la pregunta y IDF castiga los términos que aparecen en muchas preguntas. Así "beca" pesa mucho y "upq" pesa poco.

**¿Por qué TF-IDF de palabras y de caracteres?**
Las palabras captan frases como "servicio social". Los n-gramas de caracteres (2 a 5 letras) toleran faltas de ortografía: "reinscripsion" comparte casi todos sus fragmentos con "reinscripcion".

**¿Qué hace el preprocesamiento?**
Minúsculas, quita acentos y signos, reduce letras repetidas ("holaaa") y expande abreviaturas ("q", "xq", "SII"). En las palabras quitamos palabras vacías (artículos, preposiciones), pero dejamos "cuándo", "cuánto" y "dónde", porque distinguen intenciones.

**¿Qué modelos compararon y por qué ganó la regresión logística?**
Regresión logística, SVM lineal calibrada, Naive Bayes complementario y KNN. Los lineales ganan porque el texto con TF-IDF tiene miles de dimensiones y ahí las clases se separan bien con un hiperplano. La regla, fijada antes de entrenar: gana el mayor F1 macro en validación cruzada; si otro modelo queda a menos de una desviación estándar, es un empate y se desempata con el sistema completo (promedio de preguntas de la UPQ respondidas bien y de ajenas rechazadas al calibrar el umbral), sin usar el conjunto de prueba. La regresión logística (0.828 ± 0.032) y la SVM (0.823) empatan en F1, y la regresión logística gana el desempate (0.839 frente a 0.806). Además da probabilidades directamente, que el umbral necesita.

**¿Por qué F1 macro?**
Promedia el F1 de cada intención con el mismo peso, así que una intención mal aprendida baja la métrica aunque sea una sola. El F1 combina precisión (de lo que predijo como becas, cuánto era becas) y exhaustividad (de las preguntas de becas, cuántas encontró).

**¿Por qué validación cruzada y no solo una partición?**
Con 225 preguntas de prueba (unas 12 por intención), una sola pregunta mal clasificada mueve mucho el F1. La validación cruzada de 5 particiones promedia 5 evaluaciones y es más estable. El conjunto de prueba se reserva para confirmar al final.

**¿Hay fuga de información?**
No. El TF-IDF va dentro de un `Pipeline`, así que en cada partición de la validación cruzada se ajusta solo con los datos de entrenamiento de esa partición. El conjunto de prueba no participa en la búsqueda de hiperparámetros.

**¿Cómo leen la matriz de confusión?**
Filas: intención real. Columnas: intención predicha. La diagonal son aciertos; lo que queda fuera son confusiones. Por ejemplo, "beca para pagar la reinscripción" (becas) se predijo como reinscripción.

**¿Cómo funciona el fallback y cómo eligieron el umbral?**
Hay dos defensas. Primero, una clase de rechazo `fuera_de_dominio` con 168 ejemplos, incluidos negativos difíciles ("carreras de caballos", "biblioteca de Python", "seguro de mi carro"). Segundo, si la probabilidad de la intención ganadora es menor que 0.31, el bot pide reformular. El umbral se eligió maximizando el promedio de dos cosas: preguntas de la UPQ respondidas correctamente (con probabilidades de validación cruzada) y preguntas ajenas rechazadas (80 preguntas de `data/fuera_de_dominio.csv` que nunca se usan para entrenar).

**¿Por qué no basta con el umbral?**
Porque un clasificador siempre elige alguna clase y a veces con mucha seguridad: "carreras de caballos" salía como oferta educativa con 97 %. Con el mismo modelo, agregar la clase de rechazo subió las preguntas de la UPQ respondidas bien de 73 % a 84 % y las ajenas rechazadas de 74 % a 84 % (sección 9.1 del notebook).

**¿Qué son los ejemplos contrastivos?**
Preguntas válidas con la misma forma que los negativos: "carrera de mecatrónica" frente a "carrera de motos". Sin ellas, el modelo aprendía que "carrera de ..." siempre es ajeno y rechazaba "carrera de TI".

**¿Cómo responde dónde está un salón si solo hay una intención de mapa?**
El clasificador decide la intención (`mapa_instalaciones`) y después `src/ubicaciones.py` extrae el lugar con reglas: expresiones regulares para claves de salón (letra = edificio, primer número = piso) y palabras clave para edificios y servicios. Es una extracción de entidades sencilla encima del modelo. Si el lugar no está en nuestras fuentes, el bot lo dice en lugar de inventarlo.

**¿Qué pasa si el bot no está seguro?**
Responde el fallback y ofrece botones con los dos temas más probables (si tienen al menos 15 % de confianza). Así el usuario puede llegar a la respuesta sin reescribir la pregunta.

**¿Qué errores comete?**
45 de 225 en prueba. Casi la mitad son negativos difíciles que no se rechazaron ("beca deportiva de béisbol", "admisión al hospital"): el modelo ve palabras, no contexto. El resto son preguntas con vocabulario compartido ("pestaña LE del sistema integral" es del CAAL; "beca para pagar la reinscripción" se fue a reinscripción y pagos) o preguntas válidas sin palabras clave que caen en el rechazo ("unidad de medicina familiar").

**¿Por qué fusionaron intenciones?**
Empezamos con 22. Juntamos las que el modelo confundía entre sí y cuyas respuestas se repetían: reinscripción con costos, oferta con posgrado, servicio social con titulación y despedida con agradecimiento. Quedaron 18: cada una con más ejemplos, menos confusiones y un corpus más fácil de mantener.

**¿Cómo probaron que no se confunde con palabras parecidas?**
Con `python src/probar_intenciones.py`: 260 preguntas nuevas (`data/prueba_intenciones.csv`), 220 de la UPQ y 40 ajenas, escritas a propósito con palabras compartidas ("cuánto cuesta la constancia" frente a "cuánto cuesta el cuatrimestre", "horario de la biblioteca" frente a "dónde está la biblioteca") y negativos difíciles ("maestría en Harvard"). Prueba el sistema completo: modelo, rechazo y ubicaciones. La primera corrida dio 91.9 %; agregamos 61 ejemplos contrastivos al corpus (distintos a los de la prueba), fusionamos las intenciones que se confundían y subió a 96.5 %. Como los contrastivos se escribieron después de ver los fallos, la tomamos como prueba de diagnóstico, no como métrica principal.

**¿De dónde sale la información de las respuestas?**
De documentos públicos de la UPQ: convocatorias de admisión, becas, movilidad y posgrado; catálogo de cuotas; calendario escolar; manual del Sistema Integral; infografías de servicio social y seguro facultativo; lineamientos de biblioteca. Todo está citado en `docs/investigacion_upq.md`.

**¿Cómo está organizado el código?**
En capas. `app.py` solo dibuja la interfaz y llama a `responder()` de `src/chatbot.py`. `chatbot.py` une las piezas: carga el modelo (`persistencia.py`), clasifica, aplica el rechazo, consulta `ubicaciones.py` y toma la respuesta de `respuestas.py`. Para entrenar, el script `src/entrenar.py` y el notebook usan los mismos módulos (`modelos.py`, `evaluacion.py`, `umbral.py`), así que el análisis del notebook y el modelo que usa la app salen exactamente del mismo código. Las rutas y constantes están en un solo lugar: `src/config.py`.

**¿Qué guardan en los .pkl?**
`vectorizador.pkl` es el TF-IDF ya ajustado (vocabulario e IDF). `modelo.pkl` es la regresión logística ya entrenada. Se guardan por separado y la app los carga con `joblib` (`src/persistencia.py`). El vectorizador guarda una referencia a `normalizar()` de `src/preprocesamiento.py`, por eso ese archivo no se mueve ni se renombra. El umbral y las métricas van en `models/metadatos.json`.

**¿Qué mejorarían?**
Más ejemplos en los pares que se confunden, guardar las preguntas que caen en el fallback para ampliar el corpus, y actualizar cada cuatrimestre las respuestas con fechas.

## 4. Números clave

| Dato | Valor |
|---|---|
| Intenciones | 18 (16 de temas y 2 conversacionales) + clase de rechazo |
| Preguntas en el corpus | 1,123 (955 de la UPQ y 168 de rechazo) |
| Entrenamiento / prueba | 898 / 225 |
| F1 macro en validación cruzada (18 intenciones) | 0.828 ± 0.032 |
| F1 macro en prueba (18 intenciones) | 0.833 |
| Umbral de fallback | 0.31 |
| Preguntas de la UPQ respondidas bien | 84 % |
| Preguntas ajenas rechazadas | 84 % |
| Prueba de intenciones parecidas | 96.5 % (251 de 260) |
