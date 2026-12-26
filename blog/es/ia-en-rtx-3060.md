# ¿Puede una RTX 3060 ejecutar IA? Medido: 53–55 tokens por segundo

> Prueba real: Cube 4B (Gemma 4 E4B) escribía 53–55 tokens por segundo en un sobremesa con una NVIDIA RTX 3060 (12 GB) y 32 GB de RAM. Qué significa para chatear, estudiar e imágenes.

Canonical: https://blog.greencube.app/blog/es/ia-en-rtx-3060  
Published: 2026-10-06 · Updated: 2026-12-17  
Author: Hector Gras

- **Sí.** En un sobremesa con una NVIDIA RTX 3060 (12 GB) y 32 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 53–55 tokens por segundo. Más rápido de lo que lees.
- ¿Puede una RTX 3060 crear imágenes con IA? Sí. Una imagen (512×512) tardó 28 s con la tarjeta gráfica.
- ¿Puede una RTX 3060 ejecutar Gemma 4 12B? Sí. Cube 12B (Gemma 4 12B) ocupa 6,4 GB y esta tarjeta tiene 12, así que queda sitio también para una conversación larga. Nosotros aún no la hemos probado con esta tarjeta, pero otras personas sí: Gemma 4 12B escribió 38 tokens por segundo en 3 pruebas.
- [GreenCube](https://greencube.app/es/) usa estos modelos: mira tu PC y elige el que le va, así que no tienes que adivinar.

- **53–55** tokens por segundo con Cube 4B (Gemma 4 E4B)
- **7,5×** más rápido en la tarjeta que en el procesador
- **28 s** para crear una imagen

## Qué significa en la práctica

| Tarea | Tiempo en este PC |
| --- | --- |
| Escribir una respuesta normal (400 tokens, media página) | **7–8 s** |
| Leer un documento largo que le das (5.000 tokens, unas 6 páginas) | **4–5 s** |
| Crear una imagen (512×512) | **28 s** |

Calculado a partir de las velocidades medidas en este PC: el tiempo es la longitud dividida entre la velocidad, y una respuesta real tarda además un momento en arrancar. Para hacerte una idea, una persona lee unas 4 palabras por segundo ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), así que solo leer una respuesta de 400 tokens te lleva más de un minuto.

## Lo que medimos

**Escribir** es la velocidad a la que la IA teclea su respuesta, en tokens por segundo; un token es un trozo de palabra, y en español cada palabra suele ocupar uno o dos. **Leer** es lo rápido que asimila lo que le das: tu pregunta, un texto pegado o un PDF. Leer siempre es mucho más rápido que escribir, porque la IA puede leer muchos tokens a la vez pero tiene que escribirlos de uno en uno.

| Qué | Dónde | Resultado | Medido |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **52,6–55,3** tokens por segundo escribiendo · 1.044–1.362 leyendo | 6 de octubre de 2026 [1] |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **49,6–55,4** tokens por segundo escribiendo | 6 de octubre de 2026 [2] |
| Cube 4B (Gemma 4 E4B) | solo procesador | **6,7–7,3** tokens por segundo escribiendo | 6 de octubre de 2026 [2] |
| Imagen (512×512) | tarjeta gráfica | **28 s** | 3 de octubre de 2026 [3] |

Cómo se midió cada número: [Más sobre cómo medimos](https://blog.greencube.app/blog/es/como-medimos-la-velocidad-de-la-ia)

1. Chats reales en [GreenCube](https://greencube.app/es/) 0.1.42–0.1.43: la velocidad de cada respuesta de 100 tokens o más, sacada del registro de la app. El rango deja fuera la décima parte más lenta y la más rápida.
2. La prueba de velocidad de [GreenCube](https://greencube.app/es/) 0.1.42–0.1.43, que hace al arrancar para elegir entre la tarjeta gráfica y el procesador: una respuesta corta escrita una vez en cada uno.
3. El motor de imágenes de [GreenCube](https://greencube.app/es/) (Z-Image Turbo), 512×512 píxeles y 8 pasos, cronometrado desde el clic hasta la imagen terminada.

Cuando tenemos varias pruebas damos el rango: la velocidad varía un poco entre pruebas en el mismo PC.

## Qué significa

### La tarjeta gráfica hace el trabajo

Mismo PC, misma IA (Cube 4B (Gemma 4 E4B)): 6,7–7,3 tokens por segundo solo con el procesador y 49,6–55,4 con la tarjeta gráfica, unas **7,5 veces más rápido**. Una gráfica está hecha para hacer miles de cuentas pequeñas a la vez para los juegos, y una IA es sobre todo ese mismo tipo de cálculo. [GreenCube](https://greencube.app/es/) cronometra las dos al arrancar y usa la más rápida.

### La IA entera cabe en la tarjeta

Cube 4B (Gemma 4 E4B) ocupa 4,2 GB y la tarjeta tiene 12 GB de memoria propia (VRAM). Cabe entera, con sitio de sobra para la conversación, así que la tarjeta nunca espera a la memoria más lenta del resto del PC. Esa es la razón principal de que vaya tan rápido.

### La más grande, Cube 12B (Gemma 4 12B)

Sí. Cube 12B (Gemma 4 12B) ocupa 6,4 GB y esta tarjeta tiene 12, así que queda sitio también para una conversación larga. Nosotros aún no la hemos probado con esta tarjeta, pero otras personas sí: Gemma 4 12B escribió 38 tokens por segundo en 3 pruebas.

### Imágenes

Sí. Una imagen (512×512) tardó 28 s con la tarjeta gráfica. Una imagen usa su propia IA, de unos 6 GB, y muchas más cuentas que una respuesta de chat, así que aquí los gráficos importan todavía más.

## Cómo se compara

De los 8 PCs que medimos con Cube 4B (Gemma 4 E4B), este es el **número 4** en velocidad de escritura. La [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060) escribe 56 (prueba de arranque), un 5% más rápido. La [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600) escribe 42–44, así que este va un 25% más rápido.

## Qué dicen otras pruebas

Los números de arriba vienen de un solo PC. Estos vienen de los PCs de otras personas, reunidos en el [GreenCube Local AI Index](https://greencube.app/local-ai-index), para que puedas contrastar los nuestros.

En la prueba compartida de llama.cpp (Llama 2 7B en 4 bits, un modelo más grande que los de arriba), la RTX 3060 escribe **76 tokens por segundo** (Vulkan 76, CUDA 76). Eso la coloca en el puesto 75 de las 185 tarjetas y chips gráficos del [Index](https://greencube.app/local-ai-index/hardware).

Justo por encima: RTX 3070 (79). Justo por debajo: Intel B580 (74).

En la encuesta de hardware de Steam de noviembre de 2026, un 3,7% de los PCs gaming tenía la RTX 3060: puesto 2 de 96 en esa lista. En julio era un 3,9%.

## Todos los modelos que otras personas han probado en la RTX 3060

Arriba está lo que medimos con [GreenCube](https://greencube.app/es/). Otras personas han probado 15 modelos en la RTX 3060, en 65 pruebas en total, reunidas en el [GreenCube Local AI Index](https://greencube.app/local-ai-index). Cada velocidad es el resultado del medio, con el más bajo y el más alto entre paréntesis.

- **El más listo:** Inkling 2 Mini, con 83 puntos, escribe 29 tokens por segundo.
- **Listo y rápido:** Qwen3.6 35B A3B saca 77 puntos y aun así escribe 41 tokens por segundo. Necesita 23 GB y la tarjeta tiene 12, así que una parte espera en la RAM. Sigue siendo rápido porque en cada palabra solo trabaja una pequeña parte del modelo.
- **El más rápido:** Llama 3.2 1B escribe 188 tokens por segundo, pero solo saca 21 puntos. La velocidad sola no hace útil a un modelo.

| Modelo | Puntos | Memoria que necesita | Tokens por segundo | Pruebas | Quién lo midió |
| --- | --- | --- | --- | --- | --- |
| Inkling 2 Mini | 83 | 16,6 GB (parte en la RAM) | **29** (22–35) | 2 | [GitHub: jakejharris/jjh-inkling-2-mini-12gb](https://github.com/jakejharris/jjh-inkling-2-mini-12gb), [Hugging Face posts](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/discussions/7) |
| Qwen3.6 35B A3B | 77 | 22,7 GB (parte en la RAM) | **41** (32–41) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Gemma 4 26B A4B | 72 | 16,9 GB (parte en la RAM) | **40** (35–41) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3.5 9B | 66 | 5,7 GB | **55** (54–55) | 2 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Mistral Small 4 119B (2603) | 65 | 73,8 GB (parte en la RAM) | **12** (5–19) | 4 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |
| Gemma 4 12B | 63 | 7,1 GB | **38** (33–40) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks), [Hugging Face posts](https://huggingface.co/superkuh/gemma-4-12b-Q4_K_M-GGUF) |
| gpt-oss 20B | 61 | 12,1 GB (parte en la RAM) | **50** (32–58) | 4 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 14B | 61 | 9 GB | **31** | 1 | [Hardware Corner](https://www.hardware-corner.net/gpu-llm-benchmarks/rtx-3060-12gb/) |
| Qwen3.5 4B | 59 | 2,7 GB | **84** (83–85) | 2 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 Coder 30B A3B | 56 | 18,6 GB (parte en la RAM) | **43** (35–46) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 8B | 56 | 5 GB | **55** | 1 | [Hardware Corner](https://www.hardware-corner.net/gpu-llm-benchmarks/rtx-3060-12gb/) |
| Qwen2.5 14B | 40 | 9 GB | **25** | 1 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 3.1 8B | 29 | 4,9 GB | **44** (37–50) | 2 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 3.2 1B | 21 | 0,8 GB | **188** | 1 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 2 7B | – | 3,8 GB | **68** (10–76) | 33 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |

Puntos: el porcentaje de preguntas que un modelo acierta en seis pruebas públicas (ciencia, matemáticas, cultura general, programación, uso de herramientas y seguir instrucciones), sobre 100. [Cómo puntúa el Index](https://greencube.app/local-ai-index/models).

**Por qué [GreenCube](https://greencube.app/es/) propone Cube 12B (Gemma 4 12B) con esta tarjeta:** las pruebas públicas dan más puntos a Qwen3.5 9B (66 frente a 63), pero las seis son en inglés. En [nuestra propia prueba a ciegas](https://greencube.app/local-ai-index) (30 preguntas en inglés, español y catalán, sin modo de razonamiento en ningún modelo, con los ajustes del motor de GreenCube en una tarjeta gráfica en la nube), Gemma 4 12B sacó 45 de 60 y Qwen3.5 9B 31. En español fueron 15 frente a 7 de 18. Y desde la versión 0.1.54 también puedes usar tu propio archivo de modelo .gguf.

## Lo que cuesta la IA en electricidad con la RTX 3060

Mientras escribe, un PC entero con la RTX 3060 gasta como mucho unos 229 W: [Jeff Geerling midió entre 202 y 229 W](https://github.com/geerlingguy/ai-benchmarks/issues/40) en el pico (diciembre de 2025). La tarjeta sola tiene una potencia de [170 W](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3060-3060ti/). Con 229 W y los 7,4 s que tardó este PC en una respuesta normal (400 tokens), la electricidad cuesta:

| Dónde | Precio por kWh | Una hora escribiendo sin parar | 1.000 respuestas |
| --- | --- | --- | --- |
| España | 0,25 € | **0,06 €** | 0,12 € |
| La UE (media) | 0,28 € | **0,06 €** | 0,13 € |
| Portugal | 0,24 € | **0,05 €** | 0,11 € |
| Francia | 0,25 € | **0,06 €** | 0,12 € |
| Italia | 0,31 € | **0,07 €** | 0,15 € |
| Alemania | 0,36 € | **0,08 €** | 0,17 € |
| EE. UU. | 0,18 US$ | **0,04 US$** | 0,09 US$ |

**En España, 23 €, lo que cuesta un mes de [ChatGPT Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), paga la electricidad de unas 190.000 respuestas en este PC.**

Son límites máximos: la tarjeta solo trabaja así de fuerte mientras escribe, y casi todo el tiempo está esperándote. Precios para hogares, con todos los impuestos: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), primer semestre de 2026, hogares que gastan de 2.500 a 4.999 kWh al año; EE. UU.: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), septiembre de 2026.

## El PC de la prueba

El PC de un tester real, usado como lo usa siempre, no una máquina de laboratorio:

- Sobremesa
- **Gráfica:** NVIDIA RTX 3060
- **Memoria gráfica (VRAM):** 12 GB
- **RAM:** 32 GB
- **Procesador:** 12 hilos

## Mira tu propio PC

¿No sabes qué tiene tu PC? Se mira en 30 segundos:

1. Pulsa **Ctrl + Mayús + Esc** para abrir el Administrador de tareas.
2. Ve a **Rendimiento**.
3. Pulsa **Memoria**: el número de arriba a la derecha es tu RAM.
4. Pulsa **GPU**: el nombre de arriba a la derecha es tu tarjeta, y **Memoria de GPU dedicada** es tu VRAM. ¿Solo ves gráficos Intel o AMD sin memoria dedicada? Entonces no tienes tarjeta aparte.

Después busca la tarjeta más parecida en [la tabla completa](https://blog.greencube.app/blog/es/ia-en-mi-pc). La misma tarjeta con más VRAM puede con una IA más grande; una tarjeta más nueva del mismo tamaño suele ir más rápido.

## Otros PCs que medimos

- [RTX 2080 Ti](https://blog.greencube.app/blog/es/ia-en-rtx-2080-ti): 65–71 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RX 5700 XT](https://blog.greencube.app/blog/es/ia-en-rx-5700-xt): 63–72 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060): 56 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/es/ia-en-gtx-1660-super): 37–38 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650): unos 20 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Core Ultra 5](https://blog.greencube.app/blog/es/ia-en-portatil-intel-core-ultra-5): 14–18 tokens por segundo (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Iris Xe](https://blog.greencube.app/blog/es/ia-en-portatil-intel-iris-xe): 5–7 tokens por segundo (Cube 2B (Gemma 4 E2B))

[¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc) Los 10 PCs en una tabla, y cómo irá el tuyo.

## FAQ

### ¿Puede una RTX 3060 ejecutar IA en local?

Sí. En un sobremesa con una NVIDIA RTX 3060 (12 GB) y 32 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 53–55 tokens por segundo. Más rápido de lo que lees.

### ¿Puede una RTX 3060 crear imágenes con IA?

Sí. Una imagen (512×512) tardó 28 s con la tarjeta gráfica.

### ¿La IA va más rápido en la RTX 3060 o en el procesador?

En la tarjeta, de largo: 49,6–55,4 tokens por segundo frente a 6,7–7,3 en el procesador, unas 7,5 veces más rápido.

### ¿Puede una RTX 3060 ejecutar Gemma 4 12B?

Sí. Cube 12B (Gemma 4 12B) ocupa 6,4 GB y esta tarjeta tiene 12, así que queda sitio también para una conversación larga. Nosotros aún no la hemos probado con esta tarjeta, pero otras personas sí: Gemma 4 12B escribió 38 tokens por segundo en 3 pruebas.

### ¿Cuánta electricidad gasta la IA con una RTX 3060?

Como mucho unos 229 W todo el PC mientras escribe. Eso son unos 0,06 € por una hora escribiendo sin parar y 0,12 € por cada 1.000 respuestas en España, y 0,06 € y 0,13 € en la UE (media).
