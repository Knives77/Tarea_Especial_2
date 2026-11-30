# Guía para la revisión presencial

Resumen de lo que hay que saber explicar el 1 y 2 de diciembre. Cada quien domina su parte, pero todos deben poder contestar las preguntas generales.

## 1. Demostración (3 minutos)

1. `streamlit run app.py`
2. Escribir "hola": responde el saludo.
3. "cuando es la reinscripcion" (sin acentos): responde reinscripción con confianza alta.
4. "donde esta el salon A201": responde "Edificio A, segundo piso" y muestra el mapa del campus.
5. "donde queda la biblioteca": responde la ubicación (Edificio D), no el horario. "horario de la biblioteca" sí responde el horario.
6. "receta de pozole": cae en el fallback. Señalar en la barra lateral que la confianza es baja (menos de 0.37).
7. "cuantas cafeterias hay": responde las dos (OXXO entre B y la Biblioteca, y la de A y LT1). "donde esta la enfermeria": dice que no la tiene confirmada en lugar de inventar.
8. Mover el umbral a 0.95 y preguntar algo ambiguo ("hay apoyos?") para mostrar que el bot se vuelve más estricto. Regresarlo al valor calibrado.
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

**¿Qué modelos compararon y por qué ganó la regresión logística?**
Regresión logística, SVM lineal calibrada, Naive Bayes complementario y KNN. Los lineales ganan porque el texto con TF-IDF tiene miles de dimensiones y ahí las clases se separan bien con un hiperplano. La regresión logística y la SVM empatan casi exacto; elegimos la regresión logística por su F1 en validación cruzada (0.892 frente a 0.888) y porque da probabilidades directamente, sin calibrar.

**¿Por qué F1 macro?**
Promedia el F1 de cada intención con el mismo peso, así que una intención mal aprendida baja la métrica aunque sea una sola. El F1 combina precisión (de lo que predijo como becas, cuánto era becas) y exhaustividad (de las preguntas de becas, cuántas encontró).

**¿Por qué validación cruzada y no solo una partición?**
Con 160 preguntas de prueba (unas 8 por intención), una sola pregunta mal clasificada mueve mucho el F1. La validación cruzada de 5 particiones promedia 5 evaluaciones y es más estable. El conjunto de prueba se reserva para confirmar al final.

**¿Hay fuga de información?**
No. El TF-IDF va dentro de un `Pipeline`, así que en cada partición de la validación cruzada se ajusta solo con los datos de entrenamiento de esa partición. El conjunto de prueba no participa en la búsqueda de hiperparámetros.

**¿Cómo leen la matriz de confusión?**
Filas: intención real. Columnas: intención predicha. La diagonal son aciertos; lo que queda fuera son confusiones. Por ejemplo, "tienen doctorado" (posgrado) se predijo como oferta educativa.

**¿Cómo funciona el fallback y cómo eligieron el umbral?**
Si la probabilidad de la intención ganadora es menor que 0.37, el bot pide reformular. El umbral se eligió maximizando el promedio de dos cosas: preguntas de la UPQ respondidas correctamente (con probabilidades de validación cruzada) y preguntas ajenas rechazadas (60 preguntas de `data/fuera_de_dominio.csv` que nunca se usan para entrenar).

**¿Cómo responde dónde está un salón si solo hay una intención de mapa?**
El clasificador decide la intención (`mapa_instalaciones`) y después `src/ubicaciones.py` extrae el lugar con reglas: expresiones regulares para claves de salón (letra = edificio, primer número = piso) y palabras clave para edificios y servicios. Es una extracción de entidades sencilla encima del modelo. Si el lugar no está en nuestras fuentes, el bot lo dice en lugar de inventarlo.

**¿Qué pasa si el bot no está seguro?**
Responde el fallback y ofrece botones con los dos temas más probables (si tienen al menos 15 % de confianza). Así el usuario puede llegar a la respuesta sin reescribir la pregunta.

**¿Qué errores comete?**
Unos 20 de 160 en prueba. Son preguntas que mencionan otro tema ("pestaña LE del sistema integral" es del CAAL), cortesías mezcladas ("gracias y adiós") o preguntas sin palabras clave ("hay apoyos si mi familia no tiene recursos"). La mitad tiene confianza baja y en la app recibiría el fallback.

**¿De dónde sale la información de las respuestas?**
De documentos públicos de la UPQ: convocatorias de admisión, becas, movilidad y posgrado; catálogo de cuotas; calendario escolar; manual del Sistema Integral; infografías de servicio social y seguro facultativo; lineamientos de biblioteca. Todo está citado en `docs/investigacion_upq.md`.

**¿Qué guardan en los .pkl?**
`vectorizador.pkl` es el TF-IDF ya ajustado (vocabulario e IDF). `modelo.pkl` es la regresión logística entrenada. Se guardan por separado y la app los carga con `joblib`. El umbral y las métricas van en `models/metadatos.json`.

**¿Qué mejorarían?**
Más ejemplos en los pares que se confunden, guardar las preguntas que caen en el fallback para ampliar el corpus, y actualizar cada cuatrimestre las respuestas con fechas.

## 4. Números clave

| Dato | Valor |
|---|---|
| Intenciones | 21 (18 de temas y 3 conversacionales) |
| Preguntas en el corpus | 798 (38 por intención) |
| Entrenamiento / prueba | 638 / 160 |
| F1 macro en validación cruzada | 0.892 ± 0.021 |
| F1 macro en prueba | 0.876 |
| Umbral de fallback | 0.37 |
| Preguntas de la UPQ respondidas bien | 82 % |
| Preguntas ajenas rechazadas | 87 % |
