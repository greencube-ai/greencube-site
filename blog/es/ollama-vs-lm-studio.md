# Ollama vs LM Studio: diferencias y cuál va más rápido (2026)

> Medimos Ollama y LM Studio en el mismo portátil con los mismos modelos. LM Studio ganó con textos largos y Ollama con preguntas cortas. También memoria, precio y Mac.

Canonical: https://blog.greencube.app/blog/es/ollama-vs-lm-studio  
Published: 2026-10-23 · Updated: 2026-12-14  
Author: Hector Gras

Medidas en el mismo portátil, diciembre de 2026

Las dos apps ejecutan modelos de IA en tu propio ordenador, gratis. Ollama es de código abierto, funciona en segundo plano y se conecta con otros programas. LM Studio te da una ventana completa para buscar modelos, chatear y cambiar ajustes, y su segunda app, Bionic, hace documentos y escribe código.

Les dimos a las dos las mismas tareas y los mismos modelos de IA. LM Studio fue más rápida con textos largos. Ollama fue más rápida con preguntas cortas y cuentos, y usó menos memoria.

## Elige Ollama si

- quieres una app de código abierto
- quieres la IA en segundo plano para otros programas
- tu ordenador va justo de memoria
- tienes un Mac con Intel

[Ir a ollama.com](https://ollama.com)

## Elige LM Studio si

- quieres buscar y comparar modelos en una ventana
- trabajas sobre todo con documentos largos
- quieres que use la gráfica integrada de tu portátil sin tocar ningún ajuste
- quieres una app que también haga presentaciones y documentos

[Ir a lmstudio.ai](https://lmstudio.ai)

## ¿Prefieres no elegir ningún modelo?

GreenCube mira tu PC con Windows, elige una IA que encaja y la prepara. Después hace con ella presentaciones, documentos de Word y flashcards. Cuesta 19,99 € una sola vez.

[Consigue GreenCube](https://greencube.app/es/buy)[Pruébalo aquí primero](https://blog.greencube.app/blog/es/ollama-vs-lm-studio#try)

## ¿Cuál va más rápido?

Depende de la tarea. Les dimos a las dos las mismas siete tareas en un portátil normal de 16 GB, cinco veces cada una. Con los tres modelos de IA, LM Studio acabó antes el informe, y Ollama acabó antes las preguntas sueltas y el cuento. En el código quedaron muy cerca.

### Segundos hasta terminar la respuesta

Cuanto más corta la barra, más rápido. Elige el modelo de IA que usaron las dos: Interactive, on the page: https://blog.greencube.app/blog/es/ollama-vs-lm-studio#vs-chart

### Por qué ganó LM Studio con el texto largo

Usa la gráfica que ya trae el portátil desde que la instalas, y esa gráfica lee los textos largos mucho más rápido que el procesador. Con Gemma 4 E4B y el informe de dos páginas, LM Studio escribió su primera palabra a los 5 segundos y Ollama a los 18.

### Cómo conseguir lo mismo con Ollama

Ollama deja apagada la gráfica integrada. Pon `OLLAMA_IGPU_ENABLE` en `1` y reiníciala. Cuando lo hicimos, el informe fue más rápido con los tres modelos y las preguntas cortas fueron más lentas. A partir de ahí, las dos apps iban más o menos igual de rápido.

Todos los tiempos, las palabras escritas y cómo lo probamos

Segundos y palabras escritas, el valor del medio de cinco rondas. En negrita, la más rápida de las dos primeras.

| Tarea | Ollama | LM Studio | Ollama con la gráfica integrada activada |
| --- | --- | --- | --- |
| Gemma 4 E2B |  |  |  |
| Resumir un informe de dos páginas | 24 s, 230 palabras | **21 s, 250 palabras** | 19 s, 221 palabras |
| Cambiar un trozo de código | 16 s, 101 palabras | 16 s, 101 palabras | 16 s, 101 palabras |
| Reescribir un mensaje con educación | **31 s, 424 palabras** | 33 s, 439 palabras | 33 s, 462 palabras |
| Responder a otra pregunta sobre lo mismo | 10 s, 148 palabras | 10 s, 132 palabras | 10 s, 136 palabras |
| Responder a una pregunta en inglés | **8 s, 131 palabras** | 9 s, 128 palabras | 8 s, 124 palabras |
| Responder a una pregunta en español | **9 s, 139 palabras** | 11 s, 145 palabras | 11 s, 159 palabras |
| Escribir un cuento de 300 palabras | **20 s, 289 palabras** | 23 s, 288 palabras | 21 s, 314 palabras |
| Memoria usada | 3,5 GB | 5,5 GB | 3,5 GB |
| Gemma 4 E4B |  |  |  |
| Resumir un informe de dos páginas | 49 s, 213 palabras | **39 s, 216 palabras** | 44 s, 239 palabras |
| Cambiar un trozo de código | **29 s, 104 palabras** | 32 s, 101 palabras | 33 s, 102 palabras |
| Reescribir un mensaje con educación | **55 s, 437 palabras** | 61 s, 435 palabras | 65 s, 453 palabras |
| Responder a otra pregunta sobre lo mismo | **17 s, 122 palabras** | 19 s, 116 palabras | 20 s, 126 palabras |
| Responder a una pregunta en inglés | **13 s, 117 palabras** | 19 s, 115 palabras | 18 s, 117 palabras |
| Responder a una pregunta en español | **15 s, 131 palabras** | 21 s, 140 palabras | 21 s, 144 palabras |
| Escribir un cuento de 300 palabras | **38 s, 333 palabras** | 45 s, 313 palabras | 44 s, 311 palabras |
| Memoria usada | 5,0 GB | 8,0 GB | 6,0 GB |
| Llama 3.2 3B |  |  |  |
| Resumir un informe de dos páginas | 41 s, 240 palabras | **25 s, 211 palabras** | 27 s, 239 palabras |
| Cambiar un trozo de código | 20 s, 114 palabras | **19 s, 119 palabras** | 21 s, 137 palabras |
| Reescribir un mensaje con educación | **19 s, 222 palabras** | 21 s, 222 palabras | 19 s, 225 palabras |
| Responder a otra pregunta sobre lo mismo | **16 s, 214 palabras** | 21 s, 219 palabras | 17 s, 194 palabras |
| Responder a una pregunta en inglés | **10 s, 143 palabras** | 12 s, 143 palabras | 13 s, 143 palabras |
| Responder a una pregunta en español | **16 s, 184 palabras** | 20 s, 183 palabras | 20 s, 184 palabras |
| Escribir un cuento de 300 palabras | **26 s, 333 palabras** | 28 s, 310 palabras | 27 s, 300 palabras |
| Memoria usada | 3,3 GB | 6,2 GB | 5,7 GB |

**El portátil:** Intel Core Ultra 5 125U, 16 GB de memoria, gráfica Intel integrada, sin tarjeta aparte.

**Las apps:** Ollama 0.40.22 y el motor de LM Studio sin su ventana (llmster 0.1.5), en la noche del 13 al 14 de diciembre de 2026, por turnos y sin otros programas trabajando. Las dos cargaron los mismos archivos de modelo, sin el modo de pensar y con el contexto en 8.192 tokens. Lo demás, tal como se instalan. Las dos se midieron por su API, desde que se envía el mensaje hasta la última palabra. Bionic también usa el motor de LM Studio para sus modelos locales, pero Bionic en sí no la hemos medido.

**La memoria:** cuánta memoria de más usaba el portátil con la app y el modelo funcionando.

## ¿Cuál usa menos memoria?

Ollama, con los tres modelos. Con Gemma 4 E4B fueron 5 GB frente a 8 GB, y con Llama 3.2 3B, 3,3 GB frente a 6,2 GB. En un portátil de 16 GB eso se nota, porque el navegador también necesita memoria.

Una parte de la diferencia es la gráfica integrada. Con ella activada, Ollama subió a 6 GB con Gemma 4 E4B.

- **3,5 GB**Ollama con Gemma 4 E2B
- **5,5 GB**LM Studio con Gemma 4 E2B

## ¿Y si tienes tarjeta gráfica?

Entonces la tarjeta decide casi toda la velocidad en cualquiera de las dos, sobre todo si el modelo cabe en su memoria. Todavía no hemos medido las dos apps con una. Estos números son de GreenCube en 10 PCs, y las mismas reglas valen para cualquier app:

- **¿Cabe el modelo en la tarjeta?** El mismo modelo de 12B escribía 35,6 tokens por segundo cuando cabía entero en una tarjeta de 8 GB, y 5,9 cuando una parte se quedaba fuera. Es [6 veces más lento](https://blog.greencube.app/blog/how-much-vram-for-ai).
- **¿Tarjeta o procesador?** La misma IA en el mismo ordenador de mesa escribía 72 tokens por segundo con una RX 5700 XT y 5 con el procesador.
- **¿Cómo de nueva es la tarjeta?** Cuatro tarjetas de 8 GB iban de unos 11 a 72 tokens por segundo con el mismo modelo.

Así que elige un modelo que quepa en tu tarjeta y deje libres unos 1,5 GB. El [Local AI Index](https://greencube.app/local-ai-index) (en inglés) te dice cuáles caben en la tuya y lo rápido que escriben.

## ¿Ollama o LM Studio para documentos?

LM Studio es más cómoda con un archivo largo. Adjuntas al chat un PDF, un Word o un archivo de texto. Si cabe en la memoria del chat, LM Studio lo lee entero, y si es muy largo busca los fragmentos que encajan con tu pregunta ([documentación](https://lmstudio.ai/docs/app/basics/rag)).

La ventana de Ollama también acepta PDF y archivos de texto. En un PC con menos de 24 GB de memoria gráfica empieza con sitio para 4.096 tokens, unas 3.000 palabras ([documentación](https://docs.ollama.com/context-length)). Para un documento más largo, sube antes la longitud de contexto en sus ajustes. Eso necesita más memoria.

## Qué te da cada una

|  | Ollama | LM Studio |
| --- | --- | --- |
| Precio | Gratis en tu propio ordenador. Sus modelos en la nube se pagan aparte, por uso o desde 20 $ al mes | Gratis en tu propio ordenador, [también para el trabajo](https://lmstudio.ai/blog/free-for-work). Sus modelos en la nube se pagan aparte, con créditos o desde 20 $ al mes |
| Código abierto | Sí, licencia MIT | No |
| Windows | Sí, Windows 10 y 11 | Sí, si el procesador tiene AVX2 |
| Mac | Chip de Apple, e Intel solo con el procesador. macOS 14 o posterior | Solo chip de Apple. macOS 14 o posterior |
| Linux | Sí | Sí |
| Cómo se usa | Línea de comandos, una API y una ventana de chat sencilla en Windows y Mac | Una ventana completa con chat, buscador de modelos y ajustes, además de línea de comandos y una API |
| Presentaciones y documentos | En su propia app no, que responde con texto | Sí, en Bionic |
| Tus archivos y tu correo | En su propia app no | Bionic cambia archivos, ordena carpetas y se conecta con Gmail |
| Programar | Se conecta con herramientas como Codex y VS Code | Un agente que programa en Bionic, y se conecta con herramientas como Codex |
| Sin internet | Sí, una vez descargado el modelo | Sí, una vez descargado el modelo |
| Qué sale a internet | Lo que escribes no, con un modelo local. Puede recoger datos limitados sobre tu dispositivo y el uso | Lo que escribes no, con un modelo local. Sin telemetría, pero se conecta para actualizarse y descargar modelos |

Los datos salen de las páginas de cada app, consultadas el 14 de diciembre de 2026. Ollama: [precios](https://ollama.com/pricing), [Mac](https://docs.ollama.com/macos), [Windows](https://docs.ollama.com/windows), [privacidad](https://ollama.com/privacy) y [ventana de chat](https://ollama.com/blog/new-app). LM Studio: [precios](https://lmstudio.ai/pricing), [requisitos](https://lmstudio.ai/docs/app/system-requirements), [Bionic](https://lmstudio.ai/docs/bionic) y [privacidad](https://lmstudio.ai/app-privacy).

## ¿Y GreenCube en la misma prueba?

Esa noche probamos también GreenCube en el mismo portátil. Con los dos modelos Gemma cambió el código en más o menos la mitad de tiempo que las otras dos. Con el cuento tardó más o menos el doble, porque escribe un segundo borrador. Todos sus tiempos están en [Ollama vs GreenCube](https://blog.greencube.app/blog/ollama-vs-greencube) y [LM Studio vs GreenCube](https://blog.greencube.app/blog/lm-studio-vs-greencube), y hay más apps para elegir en [alternativas a LM Studio](https://blog.greencube.app/blog/lm-studio-alternatives).

## Una IA que es tuya

GreenCube elige la IA que encaja en tu PC y se instala sola. Pagas 19,99 € una vez, y tienes 15 días para pedir la devolución.

[Consigue GreenCube](https://greencube.app/es/buy)[¿Funcionará en mi PC?](https://greencube.app/es/what-you-get)

## FAQ

### ¿Qué va más rápido, Ollama o LM Studio?

Depende de la tarea. Medimos las dos en un portátil de 16 GB sin tarjeta gráfica, con los mismos tres modelos de IA. LM Studio acabó antes un informe de dos páginas con los tres. Ollama acabó antes las preguntas cortas y un cuento de 300 palabras con los tres, y usó menos memoria. En un PC con tarjeta gráfica puede ser distinto, y eso todavía no lo hemos medido.

### ¿Qué diferencia hay entre Ollama y LM Studio?

Ollama es de código abierto (MIT). Funciona en segundo plano, con línea de comandos, una API para otros programas y una ventana de chat sencilla. LM Studio es de código cerrado, con una ventana completa donde buscas modelos, chateas y cambias ajustes. También tiene una segunda app, Bionic, que hace documentos y escribe código. Las dos son gratis en tu propio ordenador.

### ¿Cuál es mejor para empezar, Ollama o LM Studio?

LM Studio, porque buscas un modelo, lo descargas y chateas en la misma ventana. Ollama es mejor comienzo si quieres conectar la IA con otros programas. Si prefieres no elegir modelo, GreenCube (Windows, 19,99 € una vez) elige uno para tu PC.

### ¿Cómo hago que Ollama vaya más rápido en un portátil?

Si tu portátil no tiene tarjeta gráfica aparte, pon OLLAMA_IGPU_ENABLE en 1 y reinicia Ollama. Así se activa la gráfica que ya trae el procesador, que Ollama deja apagada. En nuestra prueba, los textos largos fueron más rápido con los tres modelos, pero las preguntas cortas fueron más lentas. Merece la pena si trabajas sobre todo con documentos largos.

### ¿Ollama o LM Studio funcionan en un Mac con Intel?

Ollama sí, solo con el procesador y con macOS 14 o posterior. LM Studio necesita un Mac con chip de Apple.

### ¿Ollama y LM Studio envían datos a internet?

Lo que escribes no, mientras el modelo funcione en tu ordenador. Las dos lo dicen en su página de privacidad. Ollama puede recoger datos limitados sobre tu dispositivo y cómo la usas. LM Studio dice que no tiene telemetría, y se conecta para actualizarse y para descargar modelos. Las dos ofrecen también modelos en la nube, y esos sí funcionan en sus servidores.
