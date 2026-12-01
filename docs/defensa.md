# Guía para la revisión presencial

Resumen de lo que hay que saber explicar el 1 y 2 de diciembre. Cada quien domina su parte, pero todos deben poder contestar las preguntas generales.

## 1. Demostración (3 minutos)

1. `streamlit run app.py`
2. Escribir "hola": responde el saludo.
3. "cuando es la reinscripcion" (sin acentos): responde reinscripción con confianza alta.
4. "donde esta el salon A201": responde "Edificio A, segundo piso" y muestra el mapa del campus.
5. "donde queda la biblioteca": responde la ubicación (Edificio D), no el horario. "horario de la biblioteca" sí responde el horario.
6. "carreras de caballos": cae en el fallback como "Fuera de tema". Luego "carrera de mecatrónica": responde oferta educativa. Es el mejor ejemplo de la clase de rechazo.
7. "cuantas cafeterias hay": responde las dos (OXXO entre B y la Biblioteca, y la de A y LT1). "donde esta la enfermeria": dice que no la tiene confirmada en lugar de inventar.
8. En la barra lateral, abrir "Modo demostración", mover el umbral a 0.95 y preguntar algo ambiguo ("hay apoyos?") para mostrar que el bot se vuelve más estricto. Regresarlo al valor calibrado. En cualquier respuesta, abrir "¿Cómo lo clasificó el modelo?" para enseñar las tres intenciones más probables.
9. Abrir `notebooks/modelo_upq.ipynb` en la sección de comparación de modelos y en la de matrices de confusión.

## 2. Quién explica qué

| Parte | Responsable | Archivos |
|---|---|---|
| Investigación y fuentes | Juan | `docs/investigacion_upq.md`, `docs/fuentes/` |
| Corpus y unión | Vany, Moni, José Luis | `data/corpus/*.csv`, `src/unir_corpus.py` |
| Preprocesamiento | José Luis | `src/preprocesamiento.py` |
| Modelos, métricas y umbral | Moni | `src/modelos.py`, `src/entrenar.py`, notebook |
| App y ubicaciones | Vany | `app.py`, `src/ubicaciones.py` |

## 3. Preguntas probables

**¿Qué es TF-IDF?**
Convierte cada pregunta en un vector de números. TF es qué tanto aparece un término en la pregunta y IDF castiga los términos que aparecen en muchas preguntas. Así "beca" pesa mucho y "upq" pesa poco.

**¿Por qué TF-IDF de palabras y de caracteres?**
Las palabras captan frases como "servicio social". Los n-gramas de caracteres (2 a 5 letras) toleran faltas de ortografía: "reinscripsion" comparte casi todos sus fragmentos con "reinscripcion".

**¿Qué hace el preprocesamiento?**
Minúsculas, quita acentos y signos, reduce letras repetidas ("holaaa") y expande abreviaturas ("q", "xq", "SII"). En las palabras quitamos palabras vacías (artículos, preposiciones), pero dejamos "cuándo", "cuánto" y "dónde", porque distinguen intenciones.

**¿Qué modelos compararon y por qué ganó la SVM?**
Regresión logística, SVM lineal calibrada, Naive Bayes complementario y KNN. Los lineales ganan porque el texto con TF-IDF tiene miles de dimensiones y ahí las clases se separan bien con un hiperplano. La SVM y la regresión logística quedan prácticamente empatadas (0.843 frente a 0.836, menos que la desviación entre particiones). El criterio que fijamos antes de entrenar fue el F1 macro en validación cruzada, así que se elige la SVM. La SVM no da probabilidades por sí sola; se envuelve en `CalibratedClassifierCV` para obtenerlas, porque el umbral las necesita.

**¿Por qué F1 macro?**
Promedia el F1 de cada intención con el mismo peso, así que una intención mal aprendida baja la métrica aunque sea una sola. El F1 combina precisión (de lo que predijo como becas, cuánto era becas) y exhaustividad (de las preguntas de becas, cuántas encontró).

**¿Por qué validación cruzada y no solo una partición?**
Con 204 preguntas de prueba (unas 8 por intención), una sola pregunta mal clasificada mueve mucho el F1. La validación cruzada de 5 particiones promedia 5 evaluaciones y es más estable. El conjunto de prueba se reserva para confirmar al final.

**¿Hay fuga de información?**
No. El TF-IDF va dentro de un `Pipeline`, así que en cada partición de la validación cruzada se ajusta solo con los datos de entrenamiento de esa partición. El conjunto de prueba no participa en la búsqueda de hiperparámetros.

**¿Cómo leen la matriz de confusión?**
Filas: intención real. Columnas: intención predicha. La diagonal son aciertos; lo que queda fuera son confusiones. Por ejemplo, "beca para pagar la reinscripción" (becas) se predijo como reinscripción.

**¿Cómo funciona el fallback y cómo eligieron el umbral?**
Hay dos defensas. Primero, una clase de rechazo `fuera_de_dominio` con 150 ejemplos, incluidos negativos difíciles ("carreras de caballos", "biblioteca de Python", "seguro de mi carro"). Segundo, si la probabilidad de la intención ganadora es menor que 0.23, el bot pide reformular. El umbral se eligió maximizando el promedio de dos cosas: preguntas de la UPQ respondidas correctamente (con probabilidades de validación cruzada) y preguntas ajenas rechazadas (80 preguntas de `data/fuera_de_dominio.csv` que nunca se usan para entrenar).

**¿Por qué no basta con el umbral?**
Porque un clasificador siempre elige alguna clase y a veces con mucha seguridad: "carreras de caballos" salía como oferta educativa con 97 %. Con el mismo modelo, agregar la clase de rechazo subió las preguntas de la UPQ respondidas bien de 72 % a 86 % y las ajenas rechazadas de 73 % a 76 % (sección 9.1 del notebook).

**¿Qué son los ejemplos contrastivos?**
Preguntas válidas con la misma forma que los negativos: "carrera de mecatrónica" frente a "carrera de motos". Sin ellas, el modelo aprendía que "carrera de ..." siempre es ajeno y rechazaba "carrera de TI".

**¿Cómo responde dónde está un salón si solo hay una intención de mapa?**
El clasificador decide la intención (`mapa_instalaciones`) y después `src/ubicaciones.py` extrae el lugar con reglas: expresiones regulares para claves de salón (letra = edificio, primer número = piso) y palabras clave para edificios y servicios. Es una extracción de entidades sencilla encima del modelo. Si el lugar no está en nuestras fuentes, el bot lo dice en lugar de inventarlo.

**¿Qué pasa si el bot no está seguro?**
Responde el fallback y ofrece botones con los dos temas más probables (si tienen al menos 15 % de confianza). Así el usuario puede llegar a la respuesta sin reescribir la pregunta.

**¿Qué errores comete?**
44 de 204 en prueba. Casi la mitad son negativos difíciles que no se rechazaron ("biblioteca de Java", "título de campeón de la Champions"): el modelo ve palabras, no contexto. El resto son preguntas con vocabulario compartido ("es gratis la UPQ" se fue a información general; "título y servicio social liberado" a servicio social), sin palabras clave ("días de asueto") o cortesías mezcladas ("gracias y adiós").

**¿De dónde sale la información de las respuestas?**
De documentos públicos de la UPQ: convocatorias de admisión, becas, movilidad y posgrado; catálogo de cuotas; calendario escolar; manual del Sistema Integral; infografías de servicio social y seguro facultativo; lineamientos de biblioteca. Todo está citado en `docs/investigacion_upq.md`.

**¿Qué guardan en los .pkl?**
`vectorizador.pkl` es el TF-IDF ya ajustado (vocabulario e IDF). `modelo.pkl` es la SVM lineal calibrada ya entrenada. Se guardan por separado y la app los carga con `joblib`. El umbral y las métricas van en `models/metadatos.json`.

**¿Qué mejorarían?**
Más ejemplos en los pares que se confunden, guardar las preguntas que caen en el fallback para ampliar el corpus, y actualizar cada cuatrimestre las respuestas con fechas.

## 4. Números clave

| Dato | Valor |
|---|---|
| Intenciones | 21 (19 de temas y 3 conversacionales) + clase de rechazo |
| Preguntas en el corpus | 1,017 (867 de la UPQ y 150 de rechazo) |
| Entrenamiento / prueba | 813 / 204 |
| F1 macro en validación cruzada (22 intenciones) | 0.843 ± 0.025 |
| F1 macro en prueba (22 intenciones) | 0.831 |
| Umbral de fallback | 0.23 |
| Preguntas de la UPQ respondidas bien | 86 % |
| Preguntas ajenas rechazadas | 76 % |
