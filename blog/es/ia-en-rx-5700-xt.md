# ¿Puede una RX 5700 XT ejecutar IA? Medido: 63–72 tokens por segundo

> Prueba real: Cube 4B (Gemma 4 E4B) escribía 63–72 tokens por segundo en un sobremesa con una AMD RX 5700 XT (8 GB) y 48 GB de RAM. Qué significa para chatear, estudiar e imágenes.

Canonical: https://blog.greencube.app/blog/es/ia-en-rx-5700-xt  
Published: 2026-09-22 · Updated: 2026-12-17  
Author: Hector Gras

- **Sí.** En un sobremesa con una AMD RX 5700 XT (8 GB) y 48 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 63–72 tokens por segundo. Más rápido de lo que lees.
- ¿Puede una RX 5700 XT crear imágenes con IA? Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí.
- ¿Puede una RX 5700 XT ejecutar Gemma 4 12B? Solo para chats cortos. La más grande, Cube 12B (Gemma 4 12B) (6,4 GB), escribía 20–36 tokens por segundo con una pregunta corta, pero cuando el chat llegó a 8.192 tokens (una conversación larga) se colgó, con la tarjeta casi llena. Por eso [GreenCube](https://greencube.app/es/) solo propone la 12B con tarjetas de 10 GB o más.
- [GreenCube](https://greencube.app/es/) usa estos modelos: mira tu PC y elige el que le va, así que no tienes que adivinar.

- **63–72** tokens por segundo con Cube 4B (Gemma 4 E4B)
- **14×** más rápido en la tarjeta que en el procesador
- **20–36** con Cube 12B (Gemma 4 12B) (solo chats cortos)

## Qué significa en la práctica

| Tarea | Tiempo en este PC |
| --- | --- |
| Escribir una respuesta normal (400 tokens, media página) | **6 s** |
| Leer un documento largo que le das (5.000 tokens, unas 6 páginas) | **8 s** |

Calculado a partir de las velocidades medidas en este PC: el tiempo es la longitud dividida entre la velocidad, y una respuesta real tarda además un momento en arrancar. Para hacerte una idea, una persona lee unas 4 palabras por segundo ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), así que solo leer una respuesta de 400 tokens te lleva más de un minuto.

## Lo que medimos

**Escribir** es la velocidad a la que la IA teclea su respuesta, en tokens por segundo; un token es un trozo de palabra, y en español cada palabra suele ocupar uno o dos. **Leer** es lo rápido que asimila lo que le das: tu pregunta, un texto pegado o un PDF. Leer siempre es mucho más rápido que escribir, porque la IA puede leer muchos tokens a la vez pero tiene que escribirlos de uno en uno.

| Qué | Dónde | Resultado | Medido |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **63–72** tokens por segundo escribiendo · 594–609 leyendo | 22 de septiembre de 2026 |
| Cube 4B (Gemma 4 E4B) | solo procesador | **5** tokens por segundo escribiendo · 357 leyendo | 22 de septiembre de 2026 |
| Cube 12B (Gemma 4 12B) | tarjeta gráfica | **20–36** tokens por segundo escribiendo · 108–113 leyendo | 22 de septiembre de 2026 |

Cómo se midió cada número: [Más sobre cómo medimos](https://blog.greencube.app/blog/es/como-medimos-la-velocidad-de-la-ia)

1. La prueba de velocidad de llama.cpp (llama-bench), el motor sobre el que funciona [GreenCube](https://greencube.app/es/), con los mismos archivos de IA: escribe 128 tokens y lee un texto de 512.

Cuando tenemos varias pruebas damos el rango: la velocidad varía un poco entre pruebas en el mismo PC.

## Qué significa

### La tarjeta gráfica hace el trabajo

Mismo PC, misma IA (Cube 4B (Gemma 4 E4B)): 5 tokens por segundo solo con el procesador y 63–72 con la tarjeta gráfica, unas **14 veces más rápido**. Una gráfica está hecha para hacer miles de cuentas pequeñas a la vez para los juegos, y una IA es sobre todo ese mismo tipo de cálculo. [GreenCube](https://greencube.app/es/) cronometra las dos al arrancar y usa la más rápida.

### La IA entera cabe en la tarjeta

Cube 4B (Gemma 4 E4B) ocupa 4,2 GB y la tarjeta tiene 8 GB de memoria propia (VRAM). Cabe entera, con sitio de sobra para la conversación, así que la tarjeta nunca espera a la memoria más lenta del resto del PC. Esa es la razón principal de que vaya tan rápido.

### La más grande, Cube 12B (Gemma 4 12B)

Solo para chats cortos. La más grande, Cube 12B (Gemma 4 12B) (6,4 GB), escribía 20–36 tokens por segundo con una pregunta corta, pero cuando el chat llegó a 8.192 tokens (una conversación larga) se colgó, con la tarjeta casi llena. Por eso [GreenCube](https://greencube.app/es/) solo propone la 12B con tarjetas de 10 GB o más.

### Imágenes

Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí. Una imagen usa su propia IA, de unos 6 GB, y muchas más cuentas que una respuesta de chat, así que aquí los gráficos importan todavía más.

## Cómo se compara

De los 8 PCs que medimos con Cube 4B (Gemma 4 E4B), este es el **número 2** en velocidad de escritura. La [RTX 2080 Ti](https://blog.greencube.app/blog/es/ia-en-rtx-2080-ti) escribe 65–71, más o menos lo mismo. La [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060) escribe 56 (prueba de arranque), así que este va un 20% más rápido.

Medimos 4 tarjetas de 8 GB, y hay mucha diferencia entre ellas:

- **RX 5700 XT**: 63–72 tokens por segundo
- [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060): 56 tokens por segundo (prueba de arranque)
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo

La memoria decide qué IA cabe. Lo nueva que sea la tarjeta decide lo rápido que va.

## Qué dicen otras pruebas

Los números de arriba vienen de un solo PC. Estos vienen de los PCs de otras personas, reunidos en el [GreenCube Local AI Index](https://greencube.app/local-ai-index), para que puedas contrastar los nuestros.

En la prueba compartida de llama.cpp (Llama 2 7B en 4 bits, un modelo más grande que los de arriba), la RX 5700 XT escribe **71 tokens por segundo** (Vulkan 71, ROCm 68). Eso la coloca en el puesto 80 de las 185 tarjetas y chips gráficos del [Index](https://greencube.app/local-ai-index/hardware).

Justo por encima: RX 9060 XT (71). Justo por debajo: Intel Arc B580 (70).

En la encuesta de hardware de Steam de noviembre de 2026, un 0,6% de los PCs gaming tenía la RX 5700 XT: puesto 51 de 96 en esa lista. En julio era un 0,6%.

## Todos los modelos que otras personas han probado en la RX 5700 XT

Arriba está lo que medimos con [GreenCube](https://greencube.app/es/). Otras personas han probado 9 modelos en la RX 5700 XT, en 24 pruebas en total, reunidas en el [GreenCube Local AI Index](https://greencube.app/local-ai-index). Cada velocidad es el resultado del medio, con el más bajo y el más alto entre paréntesis.

- **El más listo:** Qwen3.5 9B, con 66 puntos, escribe 53 tokens por segundo.
- **El más rápido:** LFM3 1.7B escribe 175 tokens por segundo, pero solo saca 43 puntos. La velocidad sola no hace útil a un modelo.

| Modelo | Puntos | Memoria que necesita | Tokens por segundo | Pruebas | Quién lo midió |
| --- | --- | --- | --- | --- | --- |
| Qwen3.5 9B | 66 | 5,7 GB | **53** (52–53) | 2 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/issues/30039), [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Qwen3.5 4B | 59 | 2,7 GB | **84** (82–85) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| LFM3 1.7B | 43 | 1,1 GB | **175** (172–178) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Phi 4 mini | 33 | 2,5 GB | **98** (91–104) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| DeepSeek R1 Distill Qwen 7B | 32 | 4,7 GB | **66** (63–68) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Gemma 3 4B | 29 | 2,5 GB | **92** (89–95) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Llama 3.1 8B | 29 | 4,9 GB | **60** (57–64) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Mistral 7B v0.3 | 21 | 4,4 GB | **64** (61–68) | 2 | [Kextcache](https://kextcache.com/local-llm-benchmarks/) |
| Llama 2 7B | – | 3,8 GB | **70** (62–74) | 8 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |

Puntos: el porcentaje de preguntas que un modelo acierta en seis pruebas públicas (ciencia, matemáticas, cultura general, programación, uso de herramientas y seguir instrucciones), sobre 100. [Cómo puntúa el Index](https://greencube.app/local-ai-index/models).

Y desde la versión 0.1.54 también puedes usar tu propio archivo de modelo .gguf.

## Lo que cuesta la IA en electricidad con la RX 5700 XT

Mientras escribe, esta tarjeta sola gasta unos 187–199 W: [lo midió Kextcache](https://kextcache.com/rx-5700-xt-local-llm-review/) con el sensor de la propia tarjeta (diciembre de 2026). El resto del PC no está contado, así que el coste real es algo mayor. Con 199 W y los 5,9 s que tardó este PC en una respuesta normal (400 tokens), la electricidad de la tarjeta cuesta como mínimo:

| Dónde | Precio por kWh | Una hora escribiendo sin parar | 1.000 respuestas |
| --- | --- | --- | --- |
| España | 0,25 € | **0,05 €** | 0,08 € |
| La UE (media) | 0,28 € | **0,06 €** | 0,09 € |
| Portugal | 0,24 € | **0,05 €** | 0,08 € |
| Francia | 0,25 € | **0,05 €** | 0,08 € |
| Italia | 0,31 € | **0,06 €** | 0,10 € |
| Alemania | 0,36 € | **0,07 €** | 0,12 € |
| EE. UU. | 0,18 US$ | **0,04 US$** | 0,06 US$ |

Precios para hogares, con todos los impuestos: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), primer semestre de 2026, hogares que gastan de 2.500 a 4.999 kWh al año; EE. UU.: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), septiembre de 2026.

## El PC de la prueba

El PC de un tester real, usado como lo usa siempre, no una máquina de laboratorio:

- Sobremesa
- **Gráfica:** AMD RX 5700 XT
- **Memoria gráfica (VRAM):** 8 GB
- **RAM:** 48 GB
- **Procesador:** Intel Core i7-9700, 8 hilos

## Mira tu propio PC

¿No sabes qué tiene tu PC? Se mira en 30 segundos:

1. Pulsa **Ctrl + Mayús + Esc** para abrir el Administrador de tareas.
2. Ve a **Rendimiento**.
3. Pulsa **Memoria**: el número de arriba a la derecha es tu RAM.
4. Pulsa **GPU**: el nombre de arriba a la derecha es tu tarjeta, y **Memoria de GPU dedicada** es tu VRAM. ¿Solo ves gráficos Intel o AMD sin memoria dedicada? Entonces no tienes tarjeta aparte.

Después busca la tarjeta más parecida en [la tabla completa](https://blog.greencube.app/blog/es/ia-en-mi-pc). La misma tarjeta con más VRAM puede con una IA más grande; una tarjeta más nueva del mismo tamaño suele ir más rápido.

## Otros PCs que medimos

- [RTX 2080 Ti](https://blog.greencube.app/blog/es/ia-en-rtx-2080-ti): 65–71 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060): 56 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060): 53–55 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/es/ia-en-gtx-1660-super): 37–38 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650): unos 20 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Core Ultra 5](https://blog.greencube.app/blog/es/ia-en-portatil-intel-core-ultra-5): 14–18 tokens por segundo (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Iris Xe](https://blog.greencube.app/blog/es/ia-en-portatil-intel-iris-xe): 5–7 tokens por segundo (Cube 2B (Gemma 4 E2B))

[¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc) Los 10 PCs en una tabla, y cómo irá el tuyo.

## FAQ

### ¿Puede una RX 5700 XT ejecutar IA en local?

Sí. En un sobremesa con una AMD RX 5700 XT (8 GB) y 48 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 63–72 tokens por segundo. Más rápido de lo que lees.

### ¿Puede una RX 5700 XT crear imágenes con IA?

Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí.

### ¿La IA va más rápido en la RX 5700 XT o en el procesador?

En la tarjeta, de largo: 63–72 tokens por segundo frente a 5 en el procesador, unas 14 veces más rápido.

### ¿Puede una RX 5700 XT ejecutar Gemma 4 12B?

Solo para chats cortos. La más grande, Cube 12B (Gemma 4 12B) (6,4 GB), escribía 20–36 tokens por segundo con una pregunta corta, pero cuando el chat llegó a 8.192 tokens (una conversación larga) se colgó, con la tarjeta casi llena. Por eso GreenCube solo propone la 12B con tarjetas de 10 GB o más.

### ¿Cuánta electricidad gasta la IA con una RX 5700 XT?

La tarjeta sola gasta unos 199 W mientras escribe: como mínimo 0,05 € por una hora escribiendo sin parar y 0,08 € por cada 1.000 respuestas en España (0,06 € y 0,09 € en la UE (media)). El resto del PC suma un poco más.
