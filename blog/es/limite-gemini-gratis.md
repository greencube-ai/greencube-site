# Límite de Gemini gratis: cuántas imágenes, archivos y preguntas

> Gemini gratis: hasta 10 archivos o fotos por mensaje de 100 MB, imágenes sin número fijo y un cupo que se recarga cada 5 horas, con tope semanal.

Canonical: https://blog.greencube.app/blog/es/limite-gemini-gratis  
Published: 2026-12-07 · Updated: 2026-12-13  
Author: Hector Gras

- Ya no hay un número fijo de preguntas: desde mayo de 2026, Gemini gratis mide cuánto cálculo gasta cada una.
- Tu cupo se recarga cada 5 horas, hasta un tope semanal. Los chats largos, los PDFs grandes, Deep Research y las imágenes lo gastan antes.
- Puedes subir hasta 10 archivos o fotos por mensaje, de 100 MB cada uno. Las imágenes que crea no tienen un número fijo: gastan mucho cupo.
- ¿Te topas con el tope semanal? Una IA que funciona en tu propio PC no tiene contador, porque nada se calcula en los servidores de Google. [GreenCube](https://greencube.app/es/) es una.

[IA sin límites: cuál no limita mensajes, archivos ni imágenes](https://blog.greencube.app/blog/es/ia-sin-limites)

Todo lo que cuento de Gemini sale de las páginas de ayuda de la propia Google, leídas el 13 de diciembre de 2026 y enlazadas donde las uso.

## Qué cambió en mayo de 2026

Hasta mayo de 2026 circulaban números sencillos de preguntas al día para cada modelo de Gemini. En el I/O de ese mes, Google los cambió por límites según el cálculo ([9to5Google](https://9to5google.com/2026/05/19/google-ai-ultra-100/)). Su página de ayuda dice ahora que los límites tienen en cuenta *"la complejidad de tu petición, los modelos y las funciones que utilices, y la duración de tu conversación"*, y que se renuevan cada 5 horas hasta que alcanzas tu límite semanal ([Ayuda de Gemini](https://support.google.com/gemini/answer/16275805?hl=es)).

Así que la respuesta sincera a "cuántas preguntas" es: depende de lo que pidas. Google ordena así lo que gasta cada tipo de petición:

| Lo que pides | Cuánto gasta (según Google) |
| --- | --- |
| Una pregunta corta, sin seguir el hilo | Muy poco |
| Un chat largo que sigue y sigue | Medio, y crece cuanto más largo es el chat |
| Analizar un documento o una hoja de cálculo larga | Medio |
| Deep Research | Mucho |
| Imágenes, música y vídeo | Mucho; el vídeo es lo que más gasta |

Los chats largos gastan más porque Gemini vuelve a leer toda la conversación antes de cada respuesta. El consejo de la propia Google es abrir un chat nuevo cuando cambias de tema.

## ¿Cuántas imágenes, fotos y archivos permite Gemini gratis?

**Imágenes que crea.** Google no da un número al día. Las creas gratis con [Nano Banana 3](https://support.google.com/gemini/answer/14286560?hl=es), hasta 4 en cada petición (10 con Google AI Pro), pero cada imagen gasta mucho más cupo que una pregunta de texto, así que llegas antes al límite de 5 horas. Nano Banana 3 es para mayores de 18 años; los menores usan un modelo anterior. Crear vídeos es de pago.

**Fotos y archivos que subes.** Hasta 10 por mensaje, mezclando documentos, fotos y vídeos, de hasta 100 MB cada uno (los vídeos, hasta 2 GB y 5 minutos en total). Además hay un límite periódico de cuánto puedes subir, que se recarga con el tiempo, según la [ayuda de Google sobre archivos](https://support.google.com/gemini/answer/14903178?hl=es). Y el plan gratis solo lee unas 50 páginas a la vez.

**Preguntas.** Tampoco hay un número fijo: depende del cálculo que gaste cada una, como se explica arriba.

## Qué tienes en Gemini gratis y qué se paga

|  | Gemini gratis | Google AI Plus | Google AI Pro | IA en tu propio PC (GreenCube) |
| --- | --- | --- | --- | --- |
| Uso | "Límites estándar", de 5 horas y semanales | El doble que gratis | 4 veces más que gratis | Sin límites |
| Cuánto lee a la vez | 32.000 tokens, unas 50 páginas | 128.000 tokens | 1 millón de tokens, unas 1.500 páginas | Menos que Gemini; depende de la memoria de tu PC |
| Archivos | Hasta 10 por mensaje, de 100 MB cada uno, más un límite periódico | Límites más altos | Límites más altos | Sin límite |
| Deep Research | Sí, pero puede no estar disponible en horas punta | Sí | Sí | No |
| Crear imágenes | Sí ([Nano Banana 3](https://support.google.com/gemini/answer/14286560?hl=es)), hasta 4 por petición; gasta mucho cupo | Sí, hasta 4 por petición, descarga en 2K | Sí, hasta 10 por petición, descarga en 2K | Sin límite (necesita 12 GB de RAM; de 28 s a 2,5 min por imagen en nuestras pruebas) |
| Crear vídeos | No | Sí | Sí | No |
| Funciona sin internet | No | No | No | Sí, tras una descarga |
| Precio | Gratis | 4,99 $ al mes en EE. UU. | 19,99 $ al mes en EE. UU. | Gratis |

Los límites, la capacidad de lectura y las funciones salen de la página de Google sobre [límites y funciones disponibles](https://support.google.com/gemini/answer/16275805?hl=es); las reglas de archivos, de su página sobre [adjuntar y analizar archivos](https://support.google.com/gemini/answer/14903178?hl=es), las dos comprobadas el 13 de diciembre de 2026. Precios en EE. UU.: AI Pro según [9to5Google](https://9to5google.com/2026/04/11/google-ai-pro-ultra-features/) y AI Plus, tras su bajada de precio de junio de 2026, según [Engadget](https://engadget.com/2190039/google-cuts-the-price-of-its-ai-plus-plan-and-doubles-the-storage); en España y otros países el precio cambia. Google avisa de que los límites pueden cambiar sin previo aviso, y en Ajustes > Límites de uso de Gemini ves cómo vas.

## Por qué los límites están justo ahí

Leer un PDF de 100 páginas, hacer un informe con Deep Research o dibujar una imagen le cuesta a una IA en la nube muchísimo más cálculo que contestar una línea, y en el plan gratis todo eso lo paga Google. Por eso cuenta el cálculo y no los mensajes, y por eso avisa de que, cuando hay mucha demanda, quien no paga es el primero en notar los límites, y funciones como Deep Research se le pueden desactivar.

Una IA en tu propio PC no tiene ese problema. El trabajo lo hace tu tarjeta gráfica o tu procesador, así que no hay nada que racionar ni nadie contando. La pega es que va tan rápido como tu PC ([aquí medimos 10 PCs](https://blog.greencube.app/blog/es/ia-en-mi-pc)).

## Entonces, ¿cuál usar?

Si sobre todo haces preguntas cortas, Gemini gratis te da para mucho. Abre un chat nuevo para cada tema y guarda Deep Research para lo que de verdad lo necesite, y el tope semanal casi nunca te tocará.

Google AI Pro tiene sentido si vives en las apps de Google, necesitas darle documentos larguísimos (la ventana de 1 millón de tokens es su gran ventaja) o quieres crear vídeos, y 19,99 dólares al mes no te suponen un problema.

Una IA en tu propio PC le va bien a quien trabaja con montones de PDFs y apuntes, quiere imágenes sin contador, suele tener mal wifi o no quiere otra suscripción. [GreenCube](https://greencube.app/es/) es una: sin límites de chats, archivos ni imágenes, y funciona sin internet tras la primera descarga. No llega al nivel de los modelos más grandes de Gemini en preguntas difíciles, y no hace informes de investigación a fondo. También hay apps gratuitas que ejecutan IA en tu PC; las tenemos en [qué IAs no tienen ningún límite](https://blog.greencube.app/blog/es/ia-sin-limites).

Con los otros grandes chatbots pasa algo parecido: [ChatGPT gratis](https://blog.greencube.app/blog/es/limite-chatgpt-gratis) ya tiene texto ilimitado pero limita archivos e imágenes, y [Claude](https://blog.greencube.app/blog/claude-usage-limit) también funciona con límites de 5 horas y semanales.

Lo que pilla a la gente es el tope semanal, no el de 5 horas. Un domingo intenso de Deep Research y PDFs largos te puede dejar esperando días. Si sabes que se te viene una sesión fuerte, repártela en la semana o guarda una herramienta sin contador para la parte pesada.

## FAQ

### ¿Cuántas preguntas puedo hacerle a Gemini gratis?

Google ya no publica un número. Desde mayo de 2026, la app de Gemini usa límites según el cálculo: una pregunta corta gasta muy poco, y los chats largos, los archivos grandes, Deep Research y las imágenes gastan mucho más. Tu cupo se recarga cada 5 horas hasta que llegas a un límite semanal.

### ¿Cuándo se reinicia el límite de Gemini?

Cada 5 horas, hasta que llegas al límite semanal; después toca esperar al reinicio semanal o pagar un plan. Cuando llegas a un límite, Gemini te dice cuándo se recarga, y en Ajustes > Límites de uso ves cuánto te queda.

### ¿Cuántos archivos y fotos puedo subir a Gemini gratis?

Hasta 10 por mensaje, mezclando documentos, fotos y vídeos, de hasta 100 MB cada uno (los vídeos, hasta 2 GB y 5 minutos en total). Además hay un límite periódico de chats con archivos, y el plan gratis solo lee 32.000 tokens a la vez, unas 50 páginas.

### ¿Cuántas imágenes puedo crear con Gemini gratis?

Google no da un número al día. Puedes crearlas gratis con Nano Banana 3, hasta 4 por petición, pero cada imagen gasta mucho cupo y llegas antes al límite de 5 horas. Crear vídeos y las acciones programadas necesitan un plan de pago de Google AI.

### ¿Cuánto cuesta Google AI Pro?

19,99 dólares al mes en Estados Unidos, con límites 4 veces mayores que el plan gratis y una ventana de contexto de 1 millón de tokens. Google AI Plus cuesta 4,99 dólares al mes en Estados Unidos, con el doble de cupo que el plan gratis. En otros países el precio cambia.

### ¿Hay alguna IA sin límites de uso?

Sí, una IA que funciona en tu propio PC, porque nadie paga servidores por cada mensaje. GreenCube es una: sin límites de chats, PDFs ni imágenes, y funciona sin internet. A cambio, su velocidad depende de tu PC y sus modelos son más pequeños que los de Gemini.
