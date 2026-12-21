# Ollama vs LM Studio: diferencias y cuál va más rápido (2026)

> Ollama vs LM Studio: velocidad y memoria en el mismo portátil, NVIDIA, AMD y Mac, APIs para programar, MCP y precio. Comprobado el 21 de diciembre de 2026.

Canonical: https://blog.greencube.app/blog/es/ollama-vs-lm-studio  
Published: 2026-10-23 · Updated: 2026-12-21  
Author: Hector Gras

Medidas en el mismo portátil, datos comprobados el 21 de diciembre de 2026

Las dos apps ejecutan modelos de IA en tu propio ordenador, gratis. Ollama es de código abierto, funciona en segundo plano y se conecta con otros programas. LM Studio te da una ventana completa para buscar modelos, chatear y cambiar ajustes, y su segunda app, Bionic, hace documentos y escribe código.

Les dimos a las dos las mismas tareas y los mismos archivos de modelo. LM Studio fue más rápida con textos largos. Ollama fue más rápida con preguntas cortas y cuentos, y usó menos memoria.

## Elige Ollama si

- quieres una app de código abierto
- quieres la IA en segundo plano para otros programas
- tu ordenador va justo de memoria
- tienes un Mac con Intel
- quieres usarla en Docker

[Ir a ollama.com](https://ollama.com)

## Elige LM Studio si

- quieres buscar y comparar modelos en una ventana
- trabajas sobre todo con documentos largos
- quieres que use la gráfica integrada de tu portátil sin tocar ningún ajuste
- quieres una app que también haga presentaciones y documentos
- quieres herramientas MCP en el chat

[Ir a lmstudio.ai](https://lmstudio.ai)

## ¿Prefieres no elegir ningún modelo?

GreenCube mira tu PC con Windows y prepara un modelo que encaja, en tu tarjeta gráfica o en el procesador, sin tocar nada. También puedes traer cualquier archivo GGUF. Cuesta 19,99 € una sola vez.

[Consigue GreenCube](https://greencube.app/es/buy)[Pruébalo aquí primero](https://blog.greencube.app/blog/es/ollama-vs-lm-studio#try)

## ¿Cuál va más rápido?

Depende de la tarea. Les dimos a las dos las mismas siete tareas en un portátil normal de 16 GB, cinco veces cada una. Con los tres modelos de IA, LM Studio acabó antes el informe, y Ollama acabó antes las preguntas sueltas y el cuento. En el código quedaron muy cerca.

### Segundos hasta terminar la respuesta

Cuanto más corta la barra, más rápido. Elige el modelo de IA que usaron las dos: Interactive, on the page: https://blog.greencube.app/blog/es/ollama-vs-lm-studio#vs-chart

### Por qué ganó LM Studio con el texto largo

Usa la gráfica que ya trae el portátil desde que la instalas, y esa gráfica lee los textos largos mucho más rápido que el procesador. Con Gemma 4 E4B y el informe de dos páginas, LM Studio escribió su primera palabra a los 5 segundos y Ollama a los 18.

### Cómo conseguir lo mismo con Ollama

Ollama deja apagada la gráfica integrada. Pon `OLLAMA_IGPU_ENABLE` en `1` y reiníciala. Cuando lo hicimos, el informe fue más rápido con los tres modelos y las preguntas cortas fueron más lentas. A partir de ahí, las dos apps iban más o menos igual de rápido.

**Lo que esta prueba dejó fuera:** las descargas de Gemma 4 de la propia Ollama traen un pequeño modelo ayudante, de unos 100 MB para E2B y E4B, que adivina las siguientes palabras para que el modelo grande escriba más rápido (se ve como la parte «draft» de la descarga en el [registro de Ollama](https://registry.ollama.ai/v2/library/gemma4/manifests/e4b)). A las dos apps les dimos los mismos archivos de modelo, así que Ollama usó Gemma 4 sin él, y con su propia descarga puede que escriba más rápido que aquí. Su descarga de Llama 3.2 3B no trae ayudante, así que esos resultados se mantienen. LM Studio solo usa un ayudante si lo eliges tú ([documentación](https://lmstudio.ai/docs/app/advanced/speculative-decoding)). Lo siguiente: medir las dos tal como vienen.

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

**Las apps:** Ollama 0.40.22 y el motor de LM Studio sin su ventana (llmster 0.1.5), en la noche del 13 al 14 de diciembre de 2026, por turnos y sin otros programas trabajando. Las dos cargaron los mismos archivos de modelo, sin el modo de pensar y con el contexto en 8.192 tokens, así que Ollama usó Gemma 4 sin el modelo ayudante que añade su propia descarga. Lo demás, tal como se instalan. Las dos se midieron por su API, desde que se envía el mensaje hasta la última palabra. Bionic también usa el motor de LM Studio para sus modelos locales, pero Bionic en sí no la hemos medido.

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

## ¿Funcionan con gráficas NVIDIA, AMD e Intel?

- **NVIDIA:** las dos. Ollama necesita una tarjeta con capacidad de cómputo 5.0 o superior y el driver 550 o posterior ([documentación](https://docs.ollama.com/gpu)). LM Studio usa las tarjetas NVIDIA con su motor CUDA, también las RTX 50 desde la versión 0.3.15, y recomienda al menos 4 GB de memoria gráfica ([documentación](https://lmstudio.ai/docs/app/system-requirements)).
- **AMD:** las dos. Ollama usa ROCm v7 de AMD en Linux y Windows, y Vulkan, activado por defecto, para las tarjetas que ROCm no cubre, como algunas RX 6000 en Windows ([documentación](https://docs.ollama.com/windows)). LM Studio usa ROCm en Linux, y sus notas de versión nombran un motor Vulkan para otras gráficas ([novedades](https://lmstudio.ai/changelog/lmstudio)).
- **La gráfica Intel integrada de un portátil:** LM Studio la usó en cuanto la instalamos. Ollama la dejó apagada hasta que pusimos `OLLAMA_IGPU_ENABLE` en `1`, como contamos arriba.
- **Mac:** Ollama usa Metal con chip de Apple, ofrece versiones MLX de algunos modelos y en los Mac con Intel funciona solo con el procesador ([documentación](https://docs.ollama.com/macos)). LM Studio usa llama.cpp y MLX de Apple, solo con chip de Apple.

## ¿Cuál se conecta mejor con otras apps?

Las dos abren un servidor local con el que hablan otros programas: Ollama en el puerto 11434 y LM Studio en el 1234. De serie las dos escuchan solo en tu propio ordenador y no piden ninguna clave. LM Studio también puede exigir un token de API ([documentación](https://lmstudio.ai/docs/developer/core/authentication)).

- **Apps hechas para OpenAI:** las dos. Ollama cubre el chat, la API Responses, los embeddings y la voz ([documentación](https://docs.ollama.com/api/openai-compatibility)). LM Studio cubre el chat, la API Responses y los embeddings, además de su propia API ([documentación](https://lmstudio.ai/docs/developer/rest)).
- **Claude Code y otras herramientas de Anthropic:** las dos, con `/v1/messages`. Ollama lo admite en parte, sin caché de prompts, PDF ni tool_choice ([documentación](https://docs.ollama.com/api/anthropic-compatibility)). LM Studio lo añadió en la versión 0.4.1 ([blog](https://lmstudio.ai/blog/claudecode)).
- **Herramientas MCP:** LM Studio conecta servidores MCP en su chat desde la versión 0.3.17, y también por su propia API ([documentación](https://lmstudio.ai/docs/app/mcp)). En la documentación de Ollama no encontramos ningún ajuste de MCP.
- **Varias peticiones a la vez:** LM Studio atiende hasta 4 a la vez por defecto con su motor llama.cpp ([documentación](https://lmstudio.ai/docs/app/advanced/parallel-requests)). Ollama atiende una cada vez por modelo salvo que subas `OLLAMA_NUM_PARALLEL`, y cada una de más necesita más memoria ([documentación](https://docs.ollama.com/faq)).
- **Un servidor sin ventana:** Ollama ya funciona en segundo plano y tiene imagen de Docker, con tarjetas NVIDIA en Linux y en Windows a través de WSL2 ([documentación](https://docs.ollama.com/faq)). LM Studio tiene llmster, su motor sin la ventana, desde la versión 0.4.0 ([documentación](https://lmstudio.ai/docs/developer)).

## ¿Ollama o LM Studio para documentos?

LM Studio es más cómoda con un archivo largo. Adjuntas al chat un PDF, un Word o un archivo de texto. Si cabe en la memoria del chat, LM Studio lo lee entero, y si es muy largo busca los fragmentos que encajan con tu pregunta ([documentación](https://lmstudio.ai/docs/app/basics/rag)).

La ventana de Ollama también acepta PDF y archivos de texto. En un PC con menos de 24 GB de memoria gráfica empieza con sitio para 4.096 tokens, unas 3.000 palabras ([documentación](https://docs.ollama.com/context-length)). Para un documento más largo, sube antes la longitud de contexto en sus ajustes. Eso necesita más memoria.

## Qué te da cada una

|  | Ollama | LM Studio |
| --- | --- | --- |
| Precio | Gratis en tu propio ordenador. Sus modelos en la nube se pagan aparte, por uso o desde 20 $ al mes | Gratis en tu propio ordenador, [también para el trabajo](https://lmstudio.ai/blog/free-for-work). Sus modelos en la nube se pagan aparte, con créditos o desde 20 $ al mes |
| Código abierto | Sí, licencia MIT | No |
| Windows | Windows 10 22H2 o posterior | Sí, con un procesador con AVX2, o en ARM (Snapdragon X) |
| Mac | Chip de Apple, e Intel solo con el procesador. macOS 14 o posterior | Solo chip de Apple. macOS 14 o posterior |
| Linux | Sí | Sí, x64 y ARM64, como AppImage. Ubuntu 20.04 o posterior |
| Tarjetas NVIDIA | Capacidad de cómputo 5.0 o superior, driver 550 o posterior | Sí, con su motor CUDA |
| Tarjetas AMD | ROCm v7 en Linux y Windows, Vulkan para el resto, activado por defecto | ROCm en Linux, y un motor Vulkan |
| Archivos de modelo | Su propia biblioteca, o un archivo GGUF que importas | GGUF y MLX, que buscas en Hugging Face desde la app |
| Modelo ayudante para escribir más rápido | Viene con algunas descargas, como Gemma 4 | Si lo eliges tú |
| Cómo se usa | Línea de comandos, una API y una ventana de chat sencilla en Windows y Mac | Una ventana completa con chat, buscador de modelos y ajustes, además de línea de comandos y una API |
| Presentaciones y documentos | En su propia app no, que responde con texto | Sí, en Bionic |
| Tus archivos y tu correo | En su propia app no | Bionic cambia archivos, ordena carpetas y se conecta con Gmail |
| Programar | Se conecta con herramientas como Codex y VS Code | Un agente que programa en Bionic, y se conecta con herramientas como Codex |
| API para otras apps | La suya, más al estilo de OpenAI y de Anthropic, puerto 11434 | La suya, más al estilo de OpenAI y de Anthropic, puerto 1234 |
| Herramientas MCP | No aparece en su documentación | Sí, desde la 0.3.17 |
| Varias peticiones a la vez | Una por modelo, salvo que lo cambies | Hasta 4 por defecto |
| Versión más reciente | 0.40.25, 19 de diciembre de 2026 | 0.4.32, 19 de diciembre de 2026 |
| Sin internet | Sí, una vez descargado el modelo | Sí, una vez descargado el modelo |
| Qué sale a internet | Lo que escribes no, con un modelo local. Puede recoger datos limitados sobre tu dispositivo y el uso | Lo que escribes no, con un modelo local. Sin telemetría, pero se conecta para actualizarse y descargar modelos |

Los datos salen de las páginas de cada app. Gráficas, archivos de modelo, APIs, MCP, peticiones a la vez y versiones se comprobaron el 21 de diciembre de 2026: Ollama [gráficas](https://docs.ollama.com/gpu), [preguntas frecuentes](https://docs.ollama.com/faq), [versiones](https://github.com/ollama/ollama/releases); LM Studio [documentación para desarrolladores](https://lmstudio.ai/docs/developer), [novedades](https://lmstudio.ai/changelog/lmstudio). Lo demás, el 14 de diciembre de 2026. Ollama: [precios](https://ollama.com/pricing), [Mac](https://docs.ollama.com/macos), [Windows](https://docs.ollama.com/windows), [privacidad](https://ollama.com/privacy) y [ventana de chat](https://ollama.com/blog/new-app). LM Studio: [precios](https://lmstudio.ai/pricing), [requisitos](https://lmstudio.ai/docs/app/system-requirements), [Bionic](https://lmstudio.ai/docs/bionic) y [privacidad](https://lmstudio.ai/app-privacy).

## ¿Y GreenCube?

GreenCube es una app para Windows que elige sola el modelo y sus ajustes para tu PC, y abre cualquier archivo GGUF que traigas. Esa noche la medimos en el mismo portátil, pero allí Ollama usó nuestro archivo de modelo en vez de su propia descarga de Gemma 4, así que enseñaremos esa carrera cuando hayamos medido las tres tal como vienen. Lo que hace cada una está en [Ollama vs GreenCube](https://blog.greencube.app/blog/ollama-vs-greencube) y [LM Studio vs GreenCube](https://blog.greencube.app/blog/lm-studio-vs-greencube), y hay más apps para elegir en [alternativas a LM Studio](https://blog.greencube.app/blog/lm-studio-alternatives).

## Ejecuta modelos de IA en tu PC

GreenCube elige el modelo que encaja en tu PC y se instala sola. Pagas 19,99 € una vez, y tienes 15 días para pedir la devolución.

[Consigue GreenCube](https://greencube.app/es/buy)[¿Funcionará en mi PC?](https://greencube.app/es/what-you-get)

## FAQ

### ¿Qué va más rápido, Ollama o LM Studio?

Depende de la tarea. Medimos las dos en un portátil de 16 GB sin tarjeta gráfica, con los mismos tres modelos de IA. LM Studio acabó antes un informe de dos páginas con los tres. Ollama acabó antes las preguntas cortas y un cuento de 300 palabras con los tres, y usó menos memoria. Las dos usaron los mismos archivos de modelo. La descarga de Gemma 4 de la propia Ollama añade un pequeño modelo ayudante que puede hacer que escriba más rápido, y eso todavía no lo hemos medido, ni un PC con tarjeta gráfica.

### ¿Qué diferencia hay entre Ollama y LM Studio?

Ollama es de código abierto (MIT). Funciona en segundo plano, con línea de comandos, una API para otros programas y una ventana de chat sencilla. LM Studio es de código cerrado, con una ventana completa donde buscas modelos, chateas y cambias ajustes. También tiene una segunda app, Bionic, que hace documentos y escribe código. Las dos son gratis en tu propio ordenador.

### ¿Cuál es mejor para empezar, Ollama o LM Studio?

LM Studio, porque buscas un modelo, lo descargas y chateas en la misma ventana. Ollama es mejor comienzo si quieres conectar la IA con otros programas. Si prefieres no elegir modelo, GreenCube (Windows, 19,99 € una vez) elige uno para tu PC.

### ¿Cómo hago que Ollama vaya más rápido en un portátil?

Si tu portátil no tiene tarjeta gráfica aparte, pon OLLAMA_IGPU_ENABLE en 1 y reinicia Ollama. Así se activa la gráfica que ya trae el procesador, que Ollama deja apagada. En nuestra prueba, los textos largos fueron más rápido con los tres modelos, pero las preguntas cortas fueron más lentas. Merece la pena si trabajas sobre todo con documentos largos.

### ¿Ollama o LM Studio funcionan en un Mac con Intel?

Ollama sí, solo con el procesador y con macOS 14 o posterior. LM Studio necesita un Mac con chip de Apple.

### ¿Ollama y LM Studio funcionan con tarjetas gráficas AMD?

Sí, las dos. Ollama usa ROCm v7 de AMD en Linux y Windows, y Vulkan, activado por defecto, para las tarjetas que ROCm no cubre, como algunas RX 6000 en Windows. LM Studio usa ROCm en Linux, y sus notas de versión nombran un motor Vulkan para otras gráficas. Comprobado en sus propias páginas el 21 de diciembre de 2026.

### ¿Puedo usar Claude Code con Ollama o LM Studio?

Sí, con las dos. Cada una tiene un endpoint /v1/messages al estilo de Anthropic, así que apuntas Claude Code a http://localhost:11434 para Ollama o a http://localhost:1234 para LM Studio. Ollama lo admite en parte: sin caché de prompts, sin PDF y sin tool_choice. LM Studio lo añadió en la versión 0.4.1.

### ¿Ollama y LM Studio envían datos a internet?

Lo que escribes no, mientras el modelo funcione en tu ordenador. Las dos lo dicen en su página de privacidad. Ollama puede recoger datos limitados sobre tu dispositivo y cómo la usas. LM Studio dice que no tiene telemetría, y se conecta para actualizarse y para descargar modelos. Las dos ofrecen también modelos en la nube, y esos sí funcionan en sus servidores.
