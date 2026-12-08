# ¿Puede una IA local mantener una conversación larga? Lo medimos en un portátil (2026)

> En un portátil normal, la IA local tiene poca memoria de trabajo y los chats largos pierden el hilo. Lo que medimos en 81 mensajes en un portátil de 16 GB sin tarjeta gráfica, y lo que arreglamos en la app.

Canonical: https://blog.greencube.app/blog/es/ia-local-conversaciones-largas  
Published: 2026-12-08  
Author: Hector Gras

- En un portátil normal de 16 GB sin tarjeta gráfica, una IA local tiene poca memoria de trabajo, unos 4.096 tokens, así que los chats largos pierden el hilo.
- Arreglamos casi todo en la app, no en la IA: ahora recupera las partes adecuadas de tus apuntes, tu primera respuesta y los datos que puede comprobar.
- En seis chats largos de prueba (81 mensajes), los fallos de la app bajaron de unos 16 a unos 6 en un día.
- Incluso nuestro motor más pequeño mantuvo un chat en catalán durante 12 turnos y siguió un código a lo largo de 11 cambios.

Notas de laboratorio, 7 de diciembre de 2026: nuestras propias pruebas con [GreenCube](https://greencube.app/es/), en un portátil normal.

## Por qué los chats largos pierden el hilo en un portátil

Un modelo de IA solo puede leer cierta cantidad de texto de una vez. Ese límite es su ventana de contexto, contada en tokens (un token es más o menos tres cuartos de una palabra). Tus mensajes, sus respuestas y cualquier apunte que hayas pegado tienen que caber dentro.

En un portátil sin tarjeta gráfica, la IA comparte memoria con todo lo demás que tengas abierto. En nuestro portátil de prueba de 16 GB, la IA tiene una ventana de 4.096 tokens, que deja sitio para unos 2.000 tokens de conversación. Hacia el décimo mensaje, solo el último intercambio cabe palabra por palabra. Si preguntas algo del principio, la IA sola simplemente no lo ve.

La respuesta típica es "usa una ventana más grande". En este tipo de portátil eso cuesta memoria que no tienes, y cada respuesta tarda más en empezar. Así que probamos lo contrario: meter lo adecuado en la ventana pequeña.

## Lo que hace la app ahora

- **Tus apuntes, recortados a lo que importa.** Si pegaste apuntes antes y haces una pregunta nueva, la app recupera las partes que tienen que ver con esa pregunta, no todo.
- **Los documentos, solo cuando son el tema.** Un documento que compartiste vuelve cuando la pregunta va sobre él, y se aparta cuando no.
- **Tu primera respuesta, cuando haces referencia a ella.** Cuando mencionas algo del principio del chat, la app encuentra esa primera respuesta y se la da a la IA.
- **Los datos que la app puede comprobar.** Hay cosas que no necesitan que la IA adivine. Por ejemplo, si un número resuelve de verdad una ecuación: la app lo calcula y le pasa el resultado a la IA.

Nada de esto añade instrucciones a los mensajes normales, así que las respuestas de siempre no van más lentas.

## Cómo lo probamos

Escribimos seis chats largos, 81 mensajes en total, del tipo que la gente tiene de verdad:

- planear un viaje y cambiar el presupuesto a mitad;
- repaso de matemáticas en español;
- corregir una redacción en 12 rondas de cambios;
- arreglar código a lo largo de 11 turnos;
- repaso de biología en catalán;
- un chat que mezcla varias tareas.

La app hizo cada chat en el portátil de 16 GB con un modelo de 4B (Qwen 3.5 4B). Leímos cada respuesta entera, en los chats guardados y en el registro de la app, no en una nota resumen. Cada fallo se marcó como culpa de la app (le dio a la IA lo que no tocaba o mostró mal la respuesta) o de la IA (tenía lo necesario y aun así se equivocó).

## Lo que encontramos

|  | Antes | Tras un día de arreglos |
| --- | --- | --- |
| Fallos causados por la app (6 chats, 81 mensajes) | unos 16 | unos 6 |
| Instrucciones extra en mensajes normales | ninguna, así que sin espera extra |  |

Versiones posteriores arreglaron más de los que quedaban. También hicimos los chats con nuestro motor más pequeño, Cube 2B (Gemma 4 E2B). Siguió respondiendo en catalán durante 12 turnos, llevó un trozo de código a lo largo de 11 cambios y al final aún nombró el fallo original, y explicó una pregunta de un test que había hecho él mismo cuando se lo pidieron de forma informal.

## En lo que trabajamos ahora

- **Menos despistes con los datos.** Un modelo pequeño aún puede decir mal algún detalle, así que la app comprueba más datos por sí misma antes de que responda la IA.
- **Que el motor más pequeño siga a la app.** A veces responde de memoria en vez de con los datos que le da la app; el arreglo está en marcha.
- **Un conjunto de pruebas nuevo e independiente.** Los resultados estarán aquí cuando esté listo.

## Qué significa si usas una IA local

Uses la app que uses, un modelo pequeño en un portátil mantiene mucho mejor un chat largo cuando la app elige lo que lee. Si tu IA local pierde el hilo, prueba a abrir un chat nuevo para cada tema y pega solo la parte de tus apuntes sobre la que preguntas. En [GreenCube](https://greencube.app/es/), esa parte la hace la app por ti.

Más de nuestras pruebas: velocidades en 10 PCs reales en [¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc#checker), y cómo se compara [GreenCube](https://greencube.app/es/) con otras apps en [Ollama vs GreenCube](https://blog.greencube.app/blog/es/ollama-vs-greencube). El resumen está en [¿Por qué GreenCube?](https://blog.greencube.app/blog/es/por-que-greencube)

## FAQ

### ¿Puede una IA local mantener una conversación larga?

Sí, con ayuda de la app. En un portátil de 16 GB sin tarjeta gráfica, la IA tiene una memoria de trabajo de unos 4.096 tokens, así que hacia el décimo mensaje solo el último intercambio cabe palabra por palabra. En nuestras pruebas, una app que recupera las partes adecuadas del chat mantuvo a un modelo pequeño en el hilo durante 12 a 15 turnos.

### ¿Por qué los modelos de IA local olvidan los mensajes anteriores?

Porque todo lo que el modelo lee de una vez tiene que caber en su ventana de contexto, y en un portátil que comparte memoria con el chip gráfico esa ventana es pequeña. Cuando el chat la supera, los mensajes más antiguos se quedan fuera, salvo que la app guarde las partes importantes.

### ¿Qué es una ventana de contexto?

La cantidad de texto, contada en tokens, que un modelo de IA puede leer de una vez: tus mensajes, sus respuestas y cualquier apunte o documento. Un token es más o menos tres cuartos de una palabra en inglés.

### ¿Una ventana de contexto más grande lo arregla?

Ayuda, pero una ventana más grande necesita más memoria y hace que cada respuesta tarde más en empezar en un portátil. Elegir qué entra en la ventana importa tanto como su tamaño.
