# IA que funciona sin internet: 12 apps comparadas (diciembre 2026)

> Comparamos 12 apps de IA que funcionan sin internet en PC, Mac y móvil: cuáles son gratis, cuáles leen tus PDF y qué datos siguen saliendo a internet.

Canonical: https://blog.greencube.app/blog/es/mejor-chatbot-ia-sin-internet  
Published: 2026-10-21 · Updated: 2026-12-16  
Author: Hector Gras

- Gratis en el ordenador: LM Studio, Jan, Ollama y GPT4All funcionan sin internet en cuanto descargas tú un modelo.
- En el móvil: Google AI Edge Gallery, PocketPal AI y Atomic Chat ejecutan modelos en el propio teléfono, gratis.
- Todas necesitan internet una vez, para la primera descarga. Después, la velocidad depende más de tu ordenador que de la app.
- ¿No quieres elegir y descargar modelos tú? [GreenCube](https://greencube.app/es/) hace esa parte en Windows: elige la IA que encaja con tu PC y después chatea, lee PDF y hace presentaciones e imágenes con el wifi apagado.

Las apps no están en ningún orden de mejor a peor. Cada dato de abajo sale de la web, la documentación o la página de GitHub de la propia app, leídas el 21 de octubre de 2026 y enlazadas en cada fila; los precios, las fechas de las últimas versiones y las páginas de privacidad de Jan, Ollama y Atomic Chat los volvimos a comprobar el 12 de diciembre de 2026, y las fechas de las versiones y las apps de móvil, el 16 de diciembre de 2026. Cuando las páginas de una app no dicen algo, la tabla pone "no lo dice". En diciembre cronometramos [GreenCube](https://greencube.app/es/), Ollama y LM Studio a la vez en el mismo portátil (mira [¿Qué velocidad tiene una IA sin internet?](https://blog.greencube.app/blog/es/mejor-chatbot-ia-sin-internet#velocidad)); las demás apps no las hemos cronometrado.

## Las 12 apps, una al lado de otra

| App | Funciona en | Precio | Cómo se usa | Lee tus PDF | Mira fotos |
| --- | --- | --- | --- | --- | --- |
| LM Studio ([web](https://lmstudio.ai/docs/app/system-requirements)) | Windows (necesita AVX2), Mac con chip de Apple (macOS 14+), Linux | Gratis, también para el trabajo ([fuente](https://lmstudio.ai/blog/free-for-work)). Código cerrado | App de escritorio con ventana de chat; también servidor local | Sí: PDF, DOCX, TXT ([documentación](https://lmstudio.ai/docs/app/basics/rag)) | Sí, con modelos de visión ([documentación](https://lmstudio.ai/docs/typescript/llm-prediction/image-input)) |
| Jan ([web](https://github.com/janhq/jan)) | Windows 10+, macOS 13.6+, Linux | Gratis, código abierto (Apache 2.0) | App de escritorio con ventana de chat | Sí: PDF, archivos de Office, código ([documentación](https://docs.jan.ai/desktop/file-upload)) | Sí, con modelos de visión |
| [GreenCube](https://greencube.app/es/) ([web](https://greencube.app)) | Windows | 19,99 € una vez, sin límites. Código visible ([GitHub](https://github.com/greencube-ai/greencube)) | App de escritorio con ventana de chat; elige y descarga la IA que encaja con tu PC. También puede llegar a tu correo, Google Drive y WhatsApp cuando se lo pides (esas partes sí salen a internet) | Sí: PDF, apuntes, contratos | Sí: fotos y capturas de pantalla; además crea imágenes |
| Ollama ([web](https://ollama.com/download)) | Windows, macOS, Linux | Gratis en tu ordenador; modelos en la nube opcionales, con pago por uso o desde 20 $ al mes ([fuente](https://ollama.com/pricing)). Código abierto (MIT) | Línea de comandos, y una ventana de chat de escritorio en Windows y Mac desde julio de 2025 ([fuente](https://ollama.com/blog/new-app)) | Sí, arrastrando texto o PDF | Sí, con los modelos que lo admiten |
| GPT4All ([web](https://github.com/nomic-ai/gpt4all)) | Windows, macOS 12.6+, Linux (no PCs ARM) | Gratis, código abierto (MIT) | App de escritorio con ventana de chat | Sí: PDF, TXT, MD con LocalDocs ([documentación](https://docs.gpt4all.io/gpt4all_desktop/localdocs.html)) | No lo dice |
| AnythingLLM ([web](https://anythingllm.com/desktop)) | Windows, macOS, Linux; app para Android | Escritorio gratis, código abierto (MIT) | App de escritorio; o un servidor para equipos (Docker) | Sí: PDF, TXT, DOCX ([fuente](https://github.com/Mintplex-Labs/anything-llm)) | No lo dicen las páginas que leímos |
| Msty ([web](https://msty.ai/pricing)) | Windows 10/11, macOS 11+, Linux | Plan gratuito; Aurum 149 $ al año o 349 $ una vez. Licencia no indicada | App de escritorio con ventana de chat | Sí, con Knowledge Stacks | No lo dice |
| Atomic Chat ([web](https://atomic.chat/offline-ai)) | Windows, macOS 13.6+, Linux; apps para iPhone y Android | Gratis, código abierto (Apache 2.0) | App de escritorio o de móvil con ventana de chat | Sí: archivos y PDF | No lo dice |
| KoboldCpp ([web](https://github.com/LostRuins/koboldcpp)) | Windows, Linux, Mac con chip de Apple; Android mediante Termux | Gratis, código abierto (AGPL-3.0) | Un solo .exe con lanzador; chateas en el navegador | Búsqueda en texto (TextDB); PDF no lo dice | Sí, con un modelo de visión y su archivo adicional |
| Open WebUI ([web](https://github.com/open-webui/open-webui)) | Donde haya Docker o Python (3.11 o 3.12); también app de escritorio | Gratis si lo alojas tú; licencia propia (mantener su marca a partir de 50 usuarios) ([licencia](https://github.com/open-webui/open-webui/blob/main/LICENSE)) | Chat en el navegador; normalmente encima de un motor como Ollama | Sí ([documentación](https://docs.openwebui.com/getting-started/)) | No lo dice |
| llama.cpp ([web](https://github.com/ggml-org/llama.cpp)) | Windows, macOS, Linux; se puede compilar para Android | Gratis, código abierto (MIT) | Línea de comandos; su servidor incluye una página de chat en el navegador | No lo dice | Sí, marcado como experimental |
| PocketPal AI ([web](https://github.com/a-ghorbani/pocketpal-ai)) | iPhone/iPad (iOS 15.1+), Android | Gratis, código abierto (MIT); extras opcionales dentro de la app | App de móvil | No lo dice | Admite modelos de visión (notas de la app) |

## ¿Cuáles se siguen actualizando?

Una app que deja de actualizarse se queda atrás enseguida, porque los modelos nuevos suelen necesitar código nuevo para funcionar. El 16 de diciembre de 2026, las páginas de versiones en GitHub mostraban esto: llama.cpp se actualizó ese mismo día, Atomic Chat el 15 de diciembre, AnythingLLM el 11, Google AI Edge Gallery el 8, Open WebUI el 7, Ollama el 5, KoboldCpp el 4, PocketPal AI el 2 y Jan el 28 de octubre. La última versión de GPT4All sigue siendo la 3.10.0, del 25 de febrero de 2025, así que puede que los modelos más nuevos no funcionen en ella. LM Studio y Msty no publican sus versiones en GitHub.

## IA sin internet: qué significa de verdad

Un chatbot sin internet ejecuta el modelo de IA en tu propio dispositivo. Tus mensajes los procesa tu ordenador o tu móvil en lugar del servidor de una empresa, y por eso sigue funcionando en un avión o con el wifi apagado.

Eso no quiere decir que nunca toque internet. El modelo es un archivo de unos pocos gigas, así que la primera descarga necesita conexión; después se queda en tu dispositivo. Algunas funciones también salen a internet cuando las usas: buscar actualizaciones, buscar modelos nuevos, modelos en la nube y búsqueda web. En la mayoría de estas apps esas partes son opcionales y puedes quedarte totalmente en local.

Y "local" no siempre significa que la app no recoja nada. Tus chats se quedan en tu dispositivo, pero algunas apps envían datos de uso anónimos sobre la propia app, y de eso va la siguiente tabla.

## Qué dice cada app que sale a internet

Esto sale de la página de privacidad o la documentación de cada app, resumido con sus palabras. No hemos revisado su tráfico de red nosotros.

| App | Qué dicen sus propias páginas |
| --- | --- |
| LM Studio | Con los modelos en local, "nunca se transmiten tus mensajes, historiales de chat ni documentos"; la app "no incluye telemetría". Buscar actualizaciones y buscar y descargar modelos sí sale a internet. Los modelos en la nube y la búsqueda web son extras de pago que eliges tú ([privacidad](https://lmstudio.ai/app-privacy)). |
| Jan | No recoge información que te identifique; las conversaciones "se guardan en local y nunca salen de tu ordenador". Si conectas una IA en la nube (OpenAI, Anthropic y otras), tus mensajes van a esa empresa ([privacidad](https://jan.ai/docs/privacy)). La primera vez que la abres te pregunta si puede contar el uso de la app de forma anónima ([detalles](https://www.jan.ai/docs/desktop/privacy)). |
| [GreenCube](https://greencube.app/es/) | "Nunca recibimos tus chats, archivos, recuerdos ni imágenes." Inicias sesión una vez para activarla, descarga la IA y sus actualizaciones, y si activas la búsqueda Online envía los términos de búsqueda a buscadores. Online empieza apagado cada vez que abres la app. Si conectas tu correo o Google, llega a ellos directamente desde tu PC, nunca a través de nosotros. |
| Ollama | En local, Ollama no ve tus mensajes; "puede recoger metadatos limitados del dispositivo y de uso (como la versión de la app y el número de peticiones)". Los modelos en la nube funcionan en los servidores de Ollama ([privacidad](https://ollama.com/privacy)). |
| GPT4All | "Ningún dato sale de tu máquina"; compartir chats con la comunidad de GPT4All es opcional y viene desactivado ([ajustes](https://docs.gpt4all.io/gpt4all_desktop/settings.html)). Su última versión salió el 25 de febrero de 2025 ([versiones](https://github.com/nomic-ai/gpt4all/releases)). |
| AnythingLLM | Los mensajes, chats y documentos se quedan en tu dispositivo; la app tiene telemetría de uso anónima que puedes desactivar en los ajustes ([privacidad](https://docs.anythingllm.com/installation-desktop/privacy)). |
| Msty | Dice que no recoge analíticas de producto, telemetría de uso ni informes de errores; solo sale a internet para funciones que eliges tú, como descargar modelos, modelos en la nube y actualizaciones ([privacidad](https://msty.ai/privacy/)). |
| Atomic Chat | Las conversaciones "nunca salen de tu máquina". Su política de privacidad (actualizada en noviembre de 2026) dice en una sección que la app no recoge telemetría, y en otra que sus apps recogen estadísticas de uso anónimas mediante PostHog ([privacidad](https://atomic.chat/privacy)). |
| KoboldCpp, llama.cpp | Sus páginas no mencionan telemetría. llama.cpp tiene una opción sin conexión que bloquea el acceso a la red ([documentación](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)). KoboldCpp avisa de que koboldcpp.com es una web falsa, no el proyecto. |
| Open WebUI | "Hecho para funcionar totalmente sin conexión"; la búsqueda web y los servicios de IA externos necesitan internet ([fuente](https://github.com/open-webui/open-webui)). |
| PocketPal AI | Etiqueta de la App Store: "No se recopilan datos". La app no tiene herramientas de analítica ni de informes de errores; los comentarios y los resultados de benchmarks que decidas enviar sí salen ([privacidad](https://pocketpal.dev/privacy-policy)). |

## ¿Cuál encaja contigo?

### Usas Windows y no quieres elegir modelos

Esta es la persona para la que está hecho [GreenCube](https://greencube.app/es/). Mira tu tarjeta gráfica y tu memoria y descarga la IA que encaja, así que no hay nada que elegir. Lee PDF y fotos, hace tarjetas y guías de estudio, y genera imágenes, por 19,99 € una vez. Si prefieres no pagar y no te importa elegir un modelo de una lista, LM Studio, Jan y [GPT4All](https://blog.greencube.app/blog/gpt4all-alternatives) son apps de escritorio gratuitas. Hay más sobre [lo que necesita un PC con Windows](https://blog.greencube.app/blog/local-ai-chatbot-windows).

### Usas Mac

LM Studio (solo chips de Apple, macOS 14+), Jan, Ollama, GPT4All, Msty y Atomic Chat tienen versión para Mac, igual que Locally AI. [GreenCube](https://greencube.app/es/) es solo para Windows.

### La quieres en el móvil

Los móviles ya pueden con modelos pequeños y, una vez descargado el modelo, funcionan sin nada de cobertura. Estas seis apps ejecutan el modelo en el propio teléfono. Los precios y las versiones del sistema salen de la App Store y de la web de cada app, leídas el 16 de diciembre de 2026.

| App | Móviles | Precio | A tener en cuenta |
| --- | --- | --- | --- |
| Google AI Edge Gallery ([fuente](https://github.com/google-ai-edge/gallery)) | Android 12 o superior, iPhone (iOS 17 o superior) | Gratis | La app de la propia Google para Gemma y otros modelos abiertos |
| PocketPal AI ([web](https://pocketpal.dev)) | Android, iPhone (iOS 15.1 o superior) | Gratis, código abierto (MIT) | Puede leer las respuestas en voz alta con voces que funcionan en el propio móvil |
| Atomic Chat ([web](https://atomic.chat/offline-ai)) | Android, iPhone | Gratis, código abierto (Apache 2.0) | También para Windows, Mac y Linux |
| Locally AI ([web](https://locallyai.app)) | iPhone, iPad (iOS 18.1 o superior), Mac | Gratis | Solo chips de Apple; en la App Store se llama "Locally AI by LM Studio" |
| Enclave ([precios](https://enclaveai.app/pricing)) | iPhone, iPad (iOS 27 o superior), Mac | Gratis con los modelos del propio móvil; una suscripción Pro añade modelos en la nube | Lo que va a la nube pasa por Enclave y OpenRouter |
| Private LLM ([web](https://privatellm.app/en)) | iPhone, iPad (iOS 17 o superior), Mac | 4,99 $ una vez en la App Store de EE. UU., compartible con hasta seis familiares | Sin suscripción y sin cuenta |

AnythingLLM también tiene app para Android.

En un móvil caben modelos mucho más pequeños que en un PC gaming, así que cuenta con respuestas más sencillas y menos espacio para documentos largos. Además, gasta bastante batería mientras escribe. [GreenCube](https://greencube.app/es/) no funciona en móviles: para el teléfono, elige una de estas.

### ¿Atomic Chat, LM Studio u Ollama?

Estas tres se comparan mucho. Atomic Chat es gratis, de código abierto, y está en el ordenador y en el móvil. Su licencia menciona a Menlo Research, la empresa de Jan ([fuente](https://github.com/AtomicBot-ai/atomic-chat)). LM Studio es una app de escritorio muy completa y también gratis, pero de código cerrado. Ollama es ante todo un motor: es la que encaja si quieres una API local o la línea de comandos, con una ventana de chat sencilla en Windows y Mac.

### Programas, o quieres un servidor

Ollama y llama.cpp son motores de línea de comandos con una API local, y KoboldCpp es un solo .exe con chat en el navegador. Para una página de chat compartida que usen varias personas, [Open WebUI](https://blog.greencube.app/blog/openwebui-alternatives) o la versión Docker de AnythingLLM se montan encima de un motor.

## ¿Qué velocidad tiene una IA sin internet?

La velocidad depende mucho más de tu ordenador que de la app, porque el modelo funciona en tu tarjeta gráfica o tu procesador. La tabla de abajo es solo [GreenCube](https://greencube.app/es/), cronometrado en 10 PCs reales. También probamos GreenCube, Ollama y LM Studio a la vez en un portátil de 16 GB con gráficos Intel, con los mismos archivos de modelo y las mismas tareas; los resultados, tarea por tarea, están en [Ollama vs GreenCube](https://blog.greencube.app/blog/es/ollama-vs-greencube) y [LM Studio vs GreenCube](https://blog.greencube.app/blog/es/lm-studio-vs-greencube).

| Tu PC | Escribe | Una imagen |
| --- | --- | --- |
| Portátil de 8 GB, sin tarjeta gráfica | **5–7** tokens/s, más o menos a la velocidad a la que lees | no puede |
| Portátil de 16 GB, sin tarjeta gráfica | **14–18** tokens/s | **2–2,5 min** |
| PC gaming con tarjeta de 6 GB o más | **37–76** tokens/s en la mayoría de tarjetas | **8–89 s** |

Un token son más o menos tres cuartos de una palabra en inglés, así que 37 tokens por segundo es mucho más rápido de lo que nadie lee. Tu tarjeta exacta, con sus propios números, está en [¿Puede mi PC ejecutar IA?](https://blog.greencube.app/blog/can-my-pc-run-ai#checker)

## Lo que no puede hacer un chatbot sin internet

No sabe las noticias de hoy. Un modelo solo sabe lo que aprendió antes de salir, a menos que la app pueda buscar en la web, y entonces esa parte sí va por internet.

También es más pequeño que ChatGPT o Gemini. Los modelos que caben en un PC normal se manejan bien con preguntas del día a día y de estudio, pero las IAs en la nube más grandes siguen siendo mejores en los problemas más difíciles. Todas se equivocan, así que comprueba los datos que importan.

Y el trabajo lo hace tu dispositivo. En un portátil de 8 GB escribe más o menos a la velocidad a la que lees; en un PC gaming va mucho más rápido. En cualquier caso usa tu batería y tu memoria mientras escribe. Volvemos a leer las páginas de cada app todos los meses y actualizamos la fecha de arriba cuando algo cambia.

## FAQ

### ¿Cuál es el mejor chatbot de IA sin internet?

No hay uno mejor para todos. Gratis en el ordenador, eligiendo tú el modelo: LM Studio, Jan, Ollama o GPT4All. En el móvil: Google AI Edge Gallery, PocketPal AI o Atomic Chat. Para programadores: Ollama, llama.cpp o KoboldCpp. GreenCube (Windows, 19,99 € una vez) elige sola la IA que encaja con tu PC y además crea imágenes.

### ¿De verdad funcionan sin internet?

Sí, una vez descargado el modelo. Necesitas internet para esa primera descarga (normalmente unos pocos GB), y algunas cosas siguen saliendo a internet si las usas: buscar actualizaciones, buscar modelos nuevos, modelos en la nube opcionales y la búsqueda web.

### ¿Hay alguna IA sin internet gratis?

Sí. LM Studio, Jan, Ollama, GPT4All, AnythingLLM, Atomic Chat, KoboldCpp, llama.cpp y PocketPal AI son gratis, y Msty tiene un plan gratuito. De las 12 que comprobamos, solo GreenCube no tiene versión gratis (19,99 € una vez).

### ¿Puede una IA sin internet leer mis PDF?

Muchas sí: GreenCube, LM Studio, Jan, Ollama, GPT4All, AnythingLLM, Msty, Atomic Chat y Open WebUI dicen que aceptan PDF o documentos, y la lectura se hace en tu ordenador.

### ¿Hay un chatbot de IA sin internet para Android?

Sí: Google AI Edge Gallery (la app gratuita de la propia Google, Android 12 o superior), PocketPal AI, Atomic Chat y la app de AnythingLLM para Android. Un móvil es más lento que un PC gaming y solo admite modelos más pequeños.

### ¿Hay un chatbot de IA sin internet para iPhone?

Sí: PocketPal AI, Google AI Edge Gallery (iOS 17 o superior), Atomic Chat, Locally AI, Enclave y Private LLM (4,99 $ una vez) ejecutan el modelo en el propio iPhone. GreenCube es solo para Windows.
