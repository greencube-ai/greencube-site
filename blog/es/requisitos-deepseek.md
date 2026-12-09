# Requisitos de DeepSeek: ¿puedes ejecutarlo en tu PC? (V4, V4.1 Flash y R1)

> ¿Puedes ejecutar DeepSeek en tu propio PC? Lo que ocupan DeepSeek V4 Flash, V4.1 Flash y los modelos R1 pequeños, cuánta memoria necesita cada uno y las velocidades que publican sus dueños.

Canonical: https://blog.greencube.app/blog/es/requisitos-deepseek  
Published: 2026-12-09  
Author: Hector Gras

- Los DeepSeek V4 de verdad son enormes: hasta el archivo más pequeño de V4 Flash ocupa 82,5 GB, y V4 Pro (1,6 billones de pesos) no cabe en ningún PC doméstico.
- V4 Flash funciona en máquinas de 128 GB: sus dueños publican unos 15–36 tokens por segundo en Mac de 128 GB y AMD Strix Halo, y unos 7–14 en una RTX 3090 con 128 GB de RAM.
- En un PC normal, el "DeepSeek" que se usa es DeepSeek R1 8B: una descarga de 5,2 GB que cabe en una tarjeta de 8 GB. Es Qwen3 8B entrenado con el razonamiento de DeepSeek, no V4.
- En Ollama, deepseek-v4.1-flash y deepseek-v4-pro solo existen en la nube: funcionan en los servidores de Ollama, no en tu PC.

DeepSeek es uno de los modelos de IA de código abierto más conocidos, y "¿puedo usarlo en casa?" tiene dos respuestas honestas: los DeepSeek pequeños funcionan en casi cualquier PC, y los V4 de verdad necesitan una máquina que casi nadie tiene. Aquí tienes qué DeepSeek cabe en tu PC, lo que ocupa cada uno y lo que consiguen de verdad sus dueños.

## Requisitos de DeepSeek de un vistazo

| Tu PC | Qué DeepSeek funciona | Velocidad publicada |
| --- | --- | --- |
| Portátil de 8 GB sin tarjeta gráfica | R1 1.5B (1,1 GB); el 8B cabe con 16 GB de RAM, despacio | – |
| Tarjeta de 8–12 GB | R1 8B (5,2 GB) | ver más abajo |
| Tarjeta de 16–24 GB | R1 14B (9 GB); R1 32B (20 GB) con 24 GB | – |
| Tarjeta de 24 GB + 128 GB de RAM | V4 Flash a 2–3 bits | **unos 7–14** tokens por segundo |
| Mac de 128 GB, AMD Strix Halo o DGX Spark | V4 Flash a 2–3 bits | **unos 15–36** |
| Mac de 256 GB o más | V4.1 Flash | **40–73** (M3 y M5 Ultra) |
| Cualquier PC doméstico | V4 Pro: no (1,6 billones de pesos) | – |

Un token es más o menos tres cuartos de palabra; la mayoría leemos unos 5 por segundo. Las fuentes de cada velocidad están en las tablas de más abajo.

## Cuál es cada DeepSeek

| Modelo | Salió | Tamaño | Descarga más pequeña |
| --- | --- | --- | --- |
| DeepSeek V4 Pro | abril de 2026 | 1,6 billones de pesos, 49.000 millones trabajando en cada palabra | solo servidores |
| DeepSeek V4.1 Flash | septiembre de 2026 | 552.000 millones + 196.000 millones de memoria "Engram", 16.000 millones trabajando en cada palabra; también lee imágenes | unos 231 GB |
| DeepSeek V4 Flash | abril de 2026 | 284.000 millones de pesos, 13.000 millones trabajando en cada palabra | 82,5 GB |
| DeepSeek R1 8B (y de 1.5B a 70B) | 2025 | modelos Qwen y Llama entrenados con el razonamiento de R1 | 1,1–5,2 GB |

Todos tienen licencia MIT, así que se pueden usar comercialmente. Fuentes: las páginas de [V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro), [V4.1 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) y [V4 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash), la [ficha de NVIDIA](https://build.nvidia.com/deepseek-ai/deepseek-v4.1-flash/modelcard) para la fecha de V4.1 Flash y [Ollama](https://ollama.com/library/deepseek-r1) para R1.

## El DeepSeek pequeño: R1 8B en un PC normal

Escribe `ollama run deepseek-r1` y te llega la versión 8B, una descarga de 5,2 GB con 128K de contexto. No es DeepSeek V4 en pequeño: es Qwen3 8B, que DeepSeek entrenó con el razonamiento paso a paso de su gran modelo R1. Según DeepSeek, saca 86,0 en el examen de matemáticas AIME 2024 frente a 76,0 del Qwen3 8B original, y más o menos lo mismo en las preguntas de ciencias GPQA (61,1 frente a 62,0) ([DeepSeek](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B)). Piensa en voz alta antes de responder, así que brilla en matemáticas y lógica y tarda más en contestar que un modelo que responde directamente.

| Versión en Ollama | Descarga | Cabe en |
| --- | --- | --- |
| deepseek-r1:1.5b | 1,1 GB | casi cualquier PC |
| deepseek-r1:7b | 4,7 GB | tarjeta de 8 GB, o 16 GB de RAM |
| deepseek-r1:8b (la de por defecto) | 5,2 GB | tarjeta de 8 GB, o 16 GB de RAM |
| deepseek-r1:14b | 9,0 GB | tarjeta de 12–16 GB |
| deepseek-r1:32b | 20 GB | tarjeta de 24 GB |
| deepseek-r1:70b | 43 GB | dos tarjetas grandes, o un Mac de 64 GB o más |
| deepseek-r1:671b (el R1 de verdad) | 404 GB | un servidor |

Tamaños de [Ollama](https://ollama.com/library/deepseek-r1). Hay pocos datos de dueños del 8B en tarjetas de gaming, pero para hacerte una idea: en la prueba estándar de llama.cpp (Llama 2 7B a 4 bits, un archivo más pequeño que este), una RTX 3060 escribe unos 76 tokens por segundo, una RTX 4060 Ti unos 64 y una RTX 3060 de portátil unos 49. El archivo de DeepSeek es más grande, así que cuenta con algo menos. La velocidad de 185 tarjetas y chips está en el [Local AI Index](https://greencube.app/local-ai-index/hardware).

## El DeepSeek de verdad: V4 Flash

V4 Flash tiene 284.000 millones de pesos, pero solo trabajan 13.000 millones en cada palabra, así que casi todo el modelo puede esperar en la RAM mientras la tarjeta gráfica hace el resto. Eso es lo que lo hace posible en casa. El problema es el tamaño: los archivos de Unsloth van de 82,5 GB (1 bit) a 90,9 GB (2 bits), 103–129 GB (3 bits) y 155 GB (4 bits) ([Unsloth](https://huggingface.co/unsloth/DeepSeek-V4-Flash-GGUF)). Súmale unos GB para la conversación, y 128 GB de memoria es el mínimo práctico.

| PC | Configuración | Escribe (tokens/s) | Fuente |
| --- | --- | --- | --- |
| Apple M5 Max, 128 GB | oMLX, unos 2,4 bits | **36,1** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| Apple M4 Max, 128 GB | 2 bits | **31,7** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| AMD Strix Halo, 128 GB | varias cuantizaciones y motores | **15,4–28,9** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| NVIDIA DGX Spark, 128 GB | parte en la memoria del sistema | **20,6** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| RTX 3090 (24 GB) + 128 GB DDR5 | 3 bits (UD-IQ3_S), llama.cpp, expertos en la RAM | **12,5** | [post de Reddit, vía KenAshe](https://kenashe.ai/blog/2026-08-02-deepseek-v4-flash-on-a-3090-shifts-the-bottleneck-to-ddr5/) |
| RTX 3090 + RAM del sistema | cinco informes más, 3 y 4 bits | **6,6–13,9** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash/rtx-3090) |
| Ocho RTX 3090 (192 GB de VRAM) | 8 bits, llama.cpp, contexto corto | **31,6** | [LYTH](https://www.lyth.de/en/deepseek-v4-flash-on-8x3090/) |

Con una sola tarjeta gráfica, la velocidad la marca sobre todo lo rápida que es la RAM del sistema, no la tarjeta, porque casi todo el modelo se lee desde la RAM en cada palabra. Por eso los informes con la misma tarjeta van de unos 7 a 14. Más sobre esto en [cuánta VRAM necesitas](https://blog.greencube.app/blog/es/cuanta-vram-para-ia).

## DeepSeek V4.1 Flash: todavía más grande

V4.1 Flash (septiembre de 2026, actualizado en octubre) lee imágenes además de texto y añade 196.000 millones de memoria "Engram" a sus 552.000 millones de pesos. El archivo más pequeño que hemos encontrado es el de 1,75 bits de ISTA-DASLab, de unos 231 GB, y el de 2 bits que recomiendan ocupa unos 249 GB. Necesita llama.cpp b11870 (25 de octubre de 2026) o posterior ([ISTA-DASLab](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF)).

| PC | Configuración | Escribe (tokens/s) |
| --- | --- | --- |
| Apple M5 Ultra, 256 GB | 3 bits | **73,4** |
| Apple M3 Ultra, 256 GB | 3 bits | **40,0** |
| Apple M5 Max, 128 GB | 2 bits, parte en la memoria del sistema (2 pruebas) | **27,2** |
| RTX 3090 + 126 GB DDR5 | motores de la comunidad (Strata, maya-ds4), 1–2 bits | **19,5–26,4**; 7,9 sin las copias en RAM |
| NVIDIA DGX Spark, 128 GB | llama.cpp, pesos leídos desde el SSD | **14,6** |

Todo de [llamaperf](https://llamaperf.com/model/deepseek-v4-1-flash), consultado el 9 de diciembre de 2026. Los datos de la RTX 3090 usan motores experimentales hechos para este modelo, no llama.cpp ni Ollama tal cual.

## El DeepSeek V4 de Ollama: en sus servidores, no en tu PC

Ollama tiene deepseek-v4.1-flash y deepseek-v4-pro, pero solo como modelos en la nube: el comando acaba en `:cloud`, no hay tamaño de descarga y el modelo funciona en el servicio en la nube de Ollama, con una cuenta de Ollama ([Ollama](https://ollama.com/library/deepseek-v4.1-flash), [documentación de Ollama](https://docs.ollama.com/cloud)). Ollama dice que no entrena con lo que le envías en la nube, pero tu conversación sí sale de tu PC. La app y la web de DeepSeek también son en la nube, y DeepSeek entrena con lo que escribes por defecto salvo que lo desactives: cómo lo hace cada IA está en [qué IA no entrena con tus conversaciones](https://blog.greencube.app/blog/es/ia-que-no-entrena-con-tus-datos).

## Qué usar en su lugar

| Tu PC | Lo que mejor encaja |
| --- | --- |
| Tarjeta de 8 GB + 32 GB de RAM | DeepSeek R1 8B para matemáticas y lógica; [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b) para todo lo demás (se publican unos 30 tokens por segundo) |
| Tarjeta de 16–24 GB | [Qwen3.8-27B](https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b) o [Inkling 2 Mini](https://blog.greencube.app/blog/es/requisitos-inkling-2-mini) |
| Máquina de 128 GB | DeepSeek V4 Flash, o [Qwen3.8 Flash Next](https://blog.greencube.app/blog/es/requisitos-qwen3-8-flash-next) |

Todos los modelos abiertos que caben en un PC doméstico, con lo listos que son y la memoria que necesitan, están en el [Local AI Index](https://greencube.app/local-ai-index/models). Qué tarjeta gráfica es la más rápida para IA local está en [la mejor tarjeta gráfica para IA local](https://blog.greencube.app/blog/es/tarjeta-grafica-para-ia-local).

## FAQ

### ¿Puedo ejecutar DeepSeek en mi PC?

Los modelos pequeños de DeepSeek R1, sí: el de 8B es una descarga de 5,2 GB y cabe en una tarjeta gráfica de 8 GB o en 16 GB de RAM. Los DeepSeek V4 de verdad son mucho más grandes: el archivo más pequeño de V4 Flash ocupa 82,5 GB, así que necesita unos 128 GB de memoria, y V4 Pro (1,6 billones de pesos) no cabe en ningún PC doméstico.

### ¿El deepseek-r1 de Ollama es el DeepSeek de verdad?

Solo la versión 671b. Las versiones 1.5b, 7b, 8b, 14b, 32b y 70b son modelos Qwen y Llama que DeepSeek entrenó con el razonamiento de R1. La 8b, la de por defecto, es DeepSeek-R1-0528-Qwen3-8B, que según DeepSeek supera al Qwen3-8B original en el examen de matemáticas AIME (86,0 frente a 76,0).

### ¿Cuánta RAM necesita DeepSeek V4?

Para V4 Flash, el archivo más pequeño (el de 1 bit de Unsloth) ocupa 82,5 GB y el de 4 bits, 155 GB. Sus dueños lo ejecutan en máquinas de 128 GB (Mac, AMD Strix Halo, DGX Spark) o en una tarjeta de 24 GB con 128 GB de RAM. V4.1 Flash es todavía más grande: unos 231 GB a 1,75 bits.

### ¿Puede una RTX 4090 ejecutar DeepSeek V4?

Sola, no: 24 GB no bastan ni para el archivo de 82,5 GB. Con 128 GB de RAM detrás de una tarjeta de 24 GB, los dueños de una RTX 3090 publican unos 7 a 14 tokens por segundo con V4 Flash, porque casi todo el modelo se lee desde la RAM.

### ¿Es privado ejecutar DeepSeek en local?

Sí, si el modelo funciona en tu propio PC: nada de lo que escribes sale de él. La app y la web de DeepSeek son otra cosa: DeepSeek entrena con lo que escribes por defecto, salvo que lo desactives. En Ollama, deepseek-v4.1-flash y deepseek-v4-pro solo existen en la nube: funcionan en los servidores de Ollama y piden una cuenta de Ollama.
