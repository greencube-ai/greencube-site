# ¿ChatGPT funciona sin internet? No. Qué IA sí funciona sin conexión (diciembre 2026)

> ChatGPT, su app del móvil y su app de escritorio para Windows necesitan internet, y no hay instalador sin conexión. Qué sí funciona con el wifi apagado: los modelos gpt-oss de OpenAI o una app de IA local, qué necesita tu PC y velocidades medidas.

Canonical: https://blog.greencube.app/blog/es/chatgpt-sin-internet  
Published: 2026-10-23 · Updated: 2026-12-11  
Author: Hector Gras

- ChatGPT no funciona sin internet: cada mensaje va a los servidores de OpenAI.
- Una IA que funciona en tu propio PC sí va sin internet: en un avión, en un sitio sin cobertura o cuando se cae el wifi.
- ¿Prefieres algo gratis? LM Studio, Jan y Ollama funcionan sin conexión si configuras tú un modelo.
- ¿Y sin configurar nada? [GreenCube](https://greencube.app/es/) elige la IA que le va a tu PC y chatea, hace presentaciones y lee tus PDF con el wifi apagado.

## Por qué ChatGPT necesita internet

Las apps de ChatGPT son una ventana a los servidores de OpenAI, no una copia de la IA. El modelo es demasiado grande para un portátil, así que sin conexión no hay nada que te conteste. Las apps de las tiendas con "ChatGPT sin internet" en el nombre no son de OpenAI: si alguna funciona sin conexión, usa otro modelo más pequeño.

## ¿Y la app de escritorio de ChatGPT?

Tampoco funciona sin conexión, y aquí es donde más gente se confunde. Desde julio de 2026 la app de ChatGPT para Windows junta Chat, Work y Codex en una sola ventana, en todos los planes, también el gratuito, y parece un programa instalado en tu PC. Pero no es la IA en sí: cada mensaje sigue yendo a los servidores de OpenAI. La [página de ayuda de la app de Windows](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app) dice qué necesita (Windows 10 o posterior) y no menciona ningún modo sin conexión. La app de Mac y las del móvil funcionan igual.

Lo mismo pasa con las descargas de "ChatGPT offline" o "ChatGPT sin conexión" que encuentras por internet. OpenAI no hace ninguna, y los instaladores falsos de apps de IA conocidas son una forma habitual de colar malware ([Kaspersky](https://www.kaspersky.com/blog/trojans-disguised-as-deepseek-grok-clients/53116/) los encontró de DeepSeek y de Grok). Si una descarga promete ChatGPT sin internet, o usa otro modelo o no es lo que dice.

## Tus opciones para usar IA sin internet

### GreenCube

[GreenCube](https://greencube.app/es/) es para quien quiere una IA sin internet sin configurar nada. La instalas, elige la IA que le va bien a tu PC y a partir de ahí funciona con el wifi apagado: chat, presentaciones, tarjetas de estudio, tests, imágenes, y tus PDF y fotos. Tus chats se quedan en tu ordenador. Es para Windows y cuesta 19,99 € una vez; inicias sesión una vez para activarla.

### Apps de IA local gratuitas

**LM Studio**, **Jan**, **Ollama** y **[GPT4All](https://blog.greencube.app/blog/es/alternativas-a-gpt4all)** son gratis. Eliges un modelo, lo descargas y chateas sin conexión. Están muy bien si te gusta probar modelos; cuenta con leer un poco antes. Hay una lista más larga en [12 apps de IA sin internet comparadas](https://blog.greencube.app/blog/es/mejor-chatbot-ia-sin-internet).

### El modelo abierto de OpenAI, gpt-oss-20b

Es lo más parecido a un "ChatGPT sin conexión" que hace OpenAI. En agosto de 2025 publicó dos modelos de pesos abiertos, gpt-oss-20b y gpt-oss-120b, con licencia Apache 2.0 ([anuncio de OpenAI](https://openai.com/index/introducing-gpt-oss/)). El de 20b funciona en un ordenador con unos 16 GB de memoria con [Ollama o LM Studio](https://blog.greencube.app/blog/es/ollama-vs-lm-studio); el de 120b necesita una tarjeta gráfica de 80 GB, que ningún PC normal tiene.

Los hace OpenAI, pero no son ChatGPT: no conocen tu cuenta ni tus chats de ChatGPT, y son más pequeños que los modelos que hay detrás de ChatGPT. Todavía no hemos cronometrado gpt-oss-20b en nuestros PCs.

### Cuál te va mejor

|  | GreenCube | LM Studio, Jan, Ollama | gpt-oss-20b (en una de esas apps) |
| --- | --- | --- | --- |
| Instalación | La instalas y elige el modelo para tu PC | Eliges y descargas tú un modelo | Una descarga del modelo; necesita unos 16 GB de memoria |
| Además de chatear | Presentaciones, tarjetas, tests, imágenes, tus PDF y fotos | Chat y documentos; más con complementos | Chat |
| Funciona con el wifi apagado | Sí, tras la primera descarga | Sí, tras descargar el modelo | Sí |
| Ordenadores | Windows | Windows, Mac, Linux | Windows, Mac, Linux |
| Precio | 19,99 € una vez | Gratis | Gratis |

## ¿Funcionará en tu ordenador?

La velocidad a la que escribe [GreenCube](https://greencube.app/es/) en 10 PCs reales que probamos. Leemos a unos 5 tokens por segundo.

| Tu PC | Escribe | Se nota como |
| --- | --- | --- |
| Portátil de 8 GB, sin tarjeta gráfica | **5–7** tokens/s | más o menos a la velocidad a la que lees |
| Portátil de 16 GB, sin tarjeta gráfica | **14–18** tokens/s | más rápido de lo que lees |
| PC gaming con tarjeta de 6 GB o más | **37–76** tokens/s en la mayoría de tarjetas | muchas veces más rápido de lo que lees |

Comprueba tu tarjeta gráfica exacta con [¿Puede mi PC ejecutar IA?](https://blog.greencube.app/blog/es/ia-en-mi-pc#checker)

## ¿Qué pierdes frente a ChatGPT?

Una IA en tu portátil es más pequeña que la de ChatGPT, así que flojea en las matemáticas más difíciles, el código enrevesado y los datos muy de nicho, y no sabe las noticias de hoy. A cambio funciona en cualquier sitio, no tiene topes diarios ([los límites de ChatGPT gratis](https://blog.greencube.app/blog/es/limite-chatgpt-gratis)) y tus chats se quedan en tu PC.

|  | ChatGPT | IA en tu PC |
| --- | --- | --- |
| Funciona sin internet | No | Sí, tras una descarga |
| Problemas más difíciles | Más fuerte | Buena para estudiar, escribir y dudas del día a día |
| Noticias de hoy | Sí, con búsqueda | No |
| Dónde se guardan tus chats | En los servidores de OpenAI | En tu PC |
| Precio | Gratis, o 20 $ al mes con Plus | Apps gratis, o [GreenCube](https://greencube.app/es/) 19,99 € una vez |

Mucha gente usa las dos: ChatGPT cuando tiene conexión, y una IA sin internet en el tren o para los apuntes que prefiere guardarse.

## FAQ

### ¿ChatGPT funciona sin internet?

No. ChatGPT funciona en los servidores de OpenAI, así que la web, la app del móvil y las apps de escritorio para Windows y Mac necesitan conexión. OpenAI no ofrece modo sin conexión ni instalador offline.

### ¿La app de escritorio de ChatGPT funciona sin conexión?

No. La app de ChatGPT para Windows (Chat, Work y Codex) y la de Mac envían cada mensaje a los servidores de OpenAI. La página de ayuda de OpenAI sobre la app de Windows no menciona ningún modo sin conexión, así que sin internet no puede contestar.

### ¿Existe un instalador de ChatGPT sin conexión?

No. OpenAI no ofrece ninguno. Las descargas que se anuncian como 'ChatGPT offline' son de otras personas, y los instaladores falsos de apps de IA conocidas son una forma habitual de colar malware, así que no los ejecutes.

### ¿Hay una versión oficial de ChatGPT sin internet?

De ChatGPT en sí, no. Lo más parecido de OpenAI es gpt-oss-20b, un modelo de pesos abiertos con licencia Apache 2.0 que funciona en un ordenador con unos 16 GB de memoria, con apps como Ollama o LM Studio. No es el mismo modelo que ChatGPT.

### ¿Cuál es la mejor alternativa a ChatGPT sin internet?

Una app que ejecute un modelo de IA en tu propio PC: LM Studio, Jan, Ollama y GPT4All son gratis (eliges tú el modelo); GreenCube cuesta 19,99 € una vez y elige el modelo para tu PC. Tras la primera descarga funcionan con el wifi apagado.

### ¿Cómo de rápida es una alternativa a ChatGPT sin internet?

Depende de tu PC. En nuestras pruebas GreenCube escribía de 5 a 7 tokens por segundo en un portátil de 8 GB (más o menos a la velocidad a la que lees), de 14 a 18 en uno de 16 GB, y de 37 a 76 en la mayoría de PCs gaming con tarjeta gráfica de 6 GB o más.

### ¿Son de verdad las apps 'ChatGPT sin internet' de las tiendas?

Cuidado: las apps que usan el nombre de ChatGPT para funcionar sin conexión no son de OpenAI. Si una funciona sin internet, ejecuta otro modelo en tu dispositivo; mira quién la hace y qué modelo usa.
