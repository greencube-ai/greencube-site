# Requisitos de Inkling 2 Mini: ¿puede tu PC ejecutarlo? (VRAM, RAM, velocidades)

> Requisitos de Inkling 2 Mini: tamaño de la descarga, cuánta VRAM y RAM necesita, qué versión de llama.cpp lo ejecuta y las velocidades que publican sus dueños en RTX 3060, RX 9070 XT y Mac.

Canonical: https://blog.greencube.app/blog/es/requisitos-inkling-2-mini  
Published: 2026-12-09  
Author: Hector Gras

- Inkling 2 Mini, de Thinking Machines Lab, la empresa de Mira Murati (20 de noviembre de 2026), saca un 20 en el Intelligence Index de Artificial Analysis, igual que Qwen3.8-27B.
- El archivo habitual de 4 bits ocupa 17,6 GB: cabe entero en una tarjeta gráfica de 24 GB. LM Studio indica 18 GB como mínimo.
- En una tarjeta de 12 GB como la RTX 3060, sus dueños ejecutan el archivo de 2 bits (8,5 GB) a unos 41 tokens por segundo, o uno de 4 bits repartido con la RAM a unos 22.
- Necesitas la build b12611 de llama.cpp o una posterior. Escribe respuestas largas, así que cada respuesta tarda más de lo que sugiere la velocidad.

Inkling 2 Mini es el segundo modelo abierto de Thinking Machines Lab, la empresa que fundó Mira Murati tras dejar OpenAI. Salió el 20 de noviembre de 2026 y desde entonces es uno de los modelos más descargados de Hugging Face: solo los archivos de Unsloth superan los 6,5 millones de descargas. Aquí tienes qué es, qué necesita tu PC y las velocidades que publican sus dueños.

## Requisitos de Inkling 2 Mini de un vistazo

| Tu PC | ¿Funciona? | Velocidad que publican sus dueños |
| --- | --- | --- |
| Portátil de 8 GB sin tarjeta gráfica | No | – |
| Tarjeta gráfica de 6 GB + RAM | Sí, con casi todo en la RAM | **12–19** tokens por segundo |
| Tarjeta de 12 GB (RTX 3060) | Sí: 2 bits entero en la tarjeta, o 4 bits repartido con la RAM | **unos 41** (2 bits) · **22,5** (4 bits, repartido) |
| Tarjeta de 16 GB | Sí, 3 bits entero en la tarjeta | **unos 21** (RX 9070 XT, build de la semana del lanzamiento) |
| Tarjeta de 24 GB | Sí, 4 bits entero en la tarjeta | 27–30 en el lanzamiento con una RX 7900 XTX |
| Mac de 16 GB (M4) | Sí, 2 bits | **unos 18** |

Un token es más o menos tres cuartos de palabra y la mayoría leemos unos 5 por segundo, así que a partir de unos 10 ya se usa con comodidad. Las fuentes de cada fila están en las tablas de más abajo.

## Qué es Inkling 2 Mini

Sobre el papel es una "mezcla de expertos" de 26.400 millones de parámetros: cada capa elige 8 de sus 128 bloques expertos para cada palabra, así que solo trabajan 3.400 millones a la vez. La novedad es que sus capas centrales (de la 6 a la 17) se ejecutan **tres veces** por palabra, con los mismos pesos. Sus creadores dicen que el trabajo real por palabra es mayor de lo que sugiere esa cifra, más cerca de un modelo de 5.400 millones activos ([página de Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini)).

Lee texto e imágenes, admite hasta un millón de tokens de contexto y se publica con licencia Apache 2.0, así que se puede usar comercialmente ([ficha del modelo](https://thinkingmachines.ai/model-card/inkling-2-mini/)).

## Lo listo que es

Artificial Analysis le da un 20 en su Intelligence Index, igual que Qwen3.8-27B, segundo de 16 modelos de su tamaño ([Artificial Analysis](https://artificialanalysis.ai/models/inkling-2-mini)). Donde más destaca es en programación, uso de herramientas y lectura de documentos largos. En las pruebas de sus creadores también se inventa respuestas mucho menos que Gemma 4 31B (evita inventar el 63 % de las veces, frente al 15 %).

Sus creadores dicen claramente dónde flojea: "no es el modelo pequeño más fuerte en conversaciones de varios turnos ni con instrucciones de muchas reglas", describen su soporte de idiomas como "multilingüe general" y avisan de que puede quedarse atascado en razonamientos largos ([ficha del modelo](https://thinkingmachines.ai/model-card/inkling-2-mini/)). Además es muy hablador: Artificial Analysis midió un 38 % más de texto que Qwen3.8-27B para las mismas tareas.

Cómo se compara con todos los modelos abiertos que caben en un PC doméstico está en el [Local AI Index](https://greencube.app/local-ai-index/models).

## Lo que publican sus dueños

| PC | Versión | Escribe (tokens/s) | Fuente |
| --- | --- | --- | --- |
| RTX 3060 (12 GB) | 2 bits, Unsloth, 8,5 GB, todo en la tarjeta, contexto de 262K | **unos 41** (lee unos 170) | [X](https://x.com/DogukanUrker/status/2124072810431537504) |
| RTX 3060 (12 GB), Windows | receta de llama.cpp, contexto de 16K, imágenes activadas | **22,5** (lee 306) | [GitHub](https://github.com/jakejharris/jjh-inkling-2-mini-12gb) |
| RTX 3060 (6 GB) | archivo compacto, en parte en la RAM | **12–19** (más lento con contexto largo) | [GitHub](https://github.com/StarredJockey/Inkling-2-Mini-3060-6GB) |
| RX 9070 XT (16 GB), Windows | 3 bits (IQ3_XXS), 10,9 GB, todo en la tarjeta | **unos 21** (Qwen3.8-27B: 25,6) | [llama.cpp](https://github.com/ggml-org/llama.cpp/issues/32707) |
| Mac M4 (16 GB) | 2 bits (IQ2), 8,5 GB | **unos 18** | [Hack-Log](https://note.com/hacklog_stealth/n/n7ac9f6a29a90?hl=en) |
| Mac M1 Max (64 GB) | 4 bits / 8 bits | **18–20** | [Hacker News](https://news.ycombinator.com/item?id=50581260) |

Casi todas son pruebas de una sola persona, con builds de las primeras semanas, y la velocidad en llama.cpp sigue mejorando. Mira la versión y el contexto antes de comparar cifras.

## Tamaño de la descarga

| Archivo | Tamaño | Dónde |
| --- | --- | --- |
| 8 bits (Q8_0) | 27,8 GB | [ggml-org](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF) |
| 4 bits (IQ4_NL) | 17,6 GB | ggml-org |
| Complemento para imágenes | 346–642 MB | ggml-org |
| 2 bits | 8,5 GB | [Unsloth](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) |
| Del más pequeño (1 bit) al más grande | de 7,8 a 22,9 GB | Unsloth |

Cuanto más pequeño el archivo, más calidad pierde. Los 2 bits son el precio de meter el modelo entero en una tarjeta de 12 GB.

## Por qué necesita más memoria que lo que ocupa el archivo

Encima del archivo van dos cosas. La normal es la memoria del contexto, que crece con la longitud de la conversación. La rara es un búfer de trabajo que llama.cpp necesita mientras lee tu mensaje: en este modelo crece deprisa con el contexto. Unsloth midió unos 6,5 GB con 64.000 tokens de contexto en llama.cpp estándar ([Unsloth](https://github.com/unslothai/llama.cpp/pull/392)). Con un contexto moderado (de 16K a 32K) en una tarjeta de 12 o 16 GB se mantiene a raya.

## Cómo ejecutarlo

- **llama.cpp:** build b12611 o posterior. El soporte llegó en la b12600 (20 de noviembre) y una corrección para la salida errónea de algunos archivos, en la b12611. Las anteriores se paran con "unknown architecture".
- **Apps que llevan llama.cpp dentro** (Ollama, LM Studio y otras): necesitan una actualización que incluya esa build. Mira sus notas de versión antes de descargar 17 GB.
- **Archivos:** los de ggml-org funcionan en llama.cpp estándar. Unsloth tiene más tamaños; usa los que su página marca para llama.cpp estándar.

## ¿Qué configuración para tu PC?

| Tu PC | Qué probar |
| --- | --- |
| Portátil de 8 GB | Este modelo no; uno pequeño como [Gemma 4 E2B](https://blog.greencube.app/blog/es/requisitos-gemma-4) |
| Tarjeta de 6–8 GB + 32 GB de RAM | Un archivo compacto con casi todo en la RAM: 12–19 tokens por segundo. [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b) da más en las mismas tarjetas. |
| Tarjeta de 12 GB | 2 bits entero en la tarjeta (unos 41), o 4 bits repartido con la RAM (unos 22) para más calidad |
| Tarjeta de 16 GB | 3 bits entero en la tarjeta |
| Tarjeta de 24 GB o Mac de 32 GB | 4 bits, lo que recomiendan sus creadores |

Cuánta VRAM necesitan los modelos en general está en [cuánta VRAM necesitas para la IA](https://blog.greencube.app/blog/es/cuanta-vram-para-ia), y lo rápido que ejecutan IA 185 tarjetas gráficas y chips, en el [Local AI Index](https://greencube.app/local-ai-index/hardware).

## FAQ

### ¿Cuáles son los requisitos mínimos de Inkling 2 Mini?

Thinking Machines recomienda 32 GB de VRAM o un Mac de 32 GB para el modelo completo, y LM Studio indica 18 GB como mínimo para la versión de 4 bits. Con archivos más pequeños se puede bajar: el archivo de 2 bits de Unsloth ocupa 8,5 GB y cabe entero en una RTX 3060 de 12 GB, a unos 41 tokens por segundo, con algo menos de calidad.

### ¿Cuánta VRAM necesita Inkling 2 Mini?

El archivo de 4 bits de ggml-org ocupa 17,6 GB, así que cabe entero en una tarjeta de 24 GB. En tarjetas de 12 y 16 GB se usan archivos de 2 o 3 bits (de 8,5 a 11 GB) o se deja parte del modelo en la RAM. Los contextos largos suman varios GB más en llama.cpp.

### ¿Qué versión de llama.cpp ejecuta Inkling 2 Mini?

El soporte llegó en la build b12600, el 20 de noviembre de 2026, y una corrección para la salida errónea de algunos archivos llegó en la b12611. Usa la b12611 o una posterior. Las anteriores se paran con 'unknown architecture'.

### ¿Por qué Inkling 2 Mini es más lento de lo que sugieren sus 3.400 millones de parámetros activos?

Sus 12 capas centrales se ejecutan tres veces por cada palabra. Thinking Machines dice que el trabajo por palabra es mayor de lo que indica el número de parámetros activos, más cerca de un modelo de 5.400 millones. Además escribe respuestas largas: Artificial Analysis midió un 38 % más de texto que Qwen3.8-27B para las mismas tareas.

### ¿Inkling 2 Mini es gratis?

Sí. Se publicó con la licencia Apache 2.0, que permite el uso comercial. Thinking Machines añade además una política de uso aceptable.
