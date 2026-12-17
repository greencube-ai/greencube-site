# ¿Puede una RX 6600 ejecutar IA? Medido: 42–44 tokens por segundo

> Prueba real: Cube 4B (Gemma 4 E4B) escribía 42–44 tokens por segundo en un sobremesa con una AMD RX 6600 (8 GB) y 16 GB de RAM. Qué significa para chatear, estudiar e imágenes.

Canonical: https://blog.greencube.app/blog/es/ia-en-rx-6600  
Published: 2026-10-09 · Updated: 2026-12-17  
Author: Hector Gras

- **Sí.** En un sobremesa con una AMD RX 6600 (8 GB) y 16 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 42–44 tokens por segundo. Más rápido de lo que lees.
- ¿Puede una RX 6600 crear imágenes con IA? Sí. Una imagen (512×512) tardó 59 s con la tarjeta gráfica.
- ¿Puede una RX 6600 ejecutar Gemma 4 12B? No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.
- [GreenCube](https://greencube.app/es/) usa estos modelos: mira tu PC y elige el que le va, así que no tienes que adivinar.

- **42–44** tokens por segundo con Cube 4B (Gemma 4 E4B)
- **6,1×** más rápido en la tarjeta que en el procesador
- **59 s** para crear una imagen

## Qué significa en la práctica

| Tarea | Tiempo en este PC |
| --- | --- |
| Escribir una respuesta normal (400 tokens, media página) | **9 s** |
| Leer un documento largo que le das (5.000 tokens, unas 6 páginas) | **7–11 s** |
| Crear una imagen (512×512) | **59 s** |

Calculado a partir de las velocidades medidas en este PC: el tiempo es la longitud dividida entre la velocidad, y una respuesta real tarda además un momento en arrancar. Para hacerte una idea, una persona lee unas 4 palabras por segundo ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), así que solo leer una respuesta de 400 tokens te lleva más de un minuto.

## Lo que medimos

**Escribir** es la velocidad a la que la IA teclea su respuesta, en tokens por segundo; un token es un trozo de palabra, y en español cada palabra suele ocupar uno o dos. **Leer** es lo rápido que asimila lo que le das: tu pregunta, un texto pegado o un PDF. Leer siempre es mucho más rápido que escribir, porque la IA puede leer muchos tokens a la vez pero tiene que escribirlos de uno en uno.

| Qué | Dónde | Resultado | Medido |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **42,3–44,3** tokens por segundo escribiendo · 467–688 leyendo | 9 de octubre de 2026 [1] |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **39,3–42,5** tokens por segundo escribiendo | 9 de octubre de 2026 [2] |
| Cube 4B (Gemma 4 E4B) | solo procesador | **5,9–7,5** tokens por segundo escribiendo | 9 de octubre de 2026 [2] |
| Imagen (512×512) | tarjeta gráfica | **59 s** | 1 de octubre de 2026 [3] |

Cómo se midió cada número: [Más sobre cómo medimos](https://blog.greencube.app/blog/es/como-medimos-la-velocidad-de-la-ia)

1. Chats reales en [GreenCube](https://greencube.app/es/) 0.1.42–0.1.44: la velocidad de cada respuesta de 100 tokens o más, sacada del registro de la app. El rango deja fuera la décima parte más lenta y la más rápida.
2. La prueba de velocidad de [GreenCube](https://greencube.app/es/) 0.1.42–0.1.44, que hace al arrancar para elegir entre la tarjeta gráfica y el procesador: una respuesta corta escrita una vez en cada uno.
3. El motor de imágenes de [GreenCube](https://greencube.app/es/) (Z-Image Turbo), 512×512 píxeles y 8 pasos, cronometrado desde el clic hasta la imagen terminada.

Cuando tenemos varias pruebas damos el rango: la velocidad varía un poco entre pruebas en el mismo PC.

## Qué significa

### La tarjeta gráfica hace el trabajo

Mismo PC, misma IA (Cube 4B (Gemma 4 E4B)): 5,9–7,5 tokens por segundo solo con el procesador y 39,3–42,5 con la tarjeta gráfica, unas **6,1 veces más rápido**. Una gráfica está hecha para hacer miles de cuentas pequeñas a la vez para los juegos, y una IA es sobre todo ese mismo tipo de cálculo. [GreenCube](https://greencube.app/es/) cronometra las dos al arrancar y usa la más rápida.

### La IA entera cabe en la tarjeta

Cube 4B (Gemma 4 E4B) ocupa 4,2 GB y la tarjeta tiene 8 GB de memoria propia (VRAM). Cabe entera, con sitio de sobra para la conversación, así que la tarjeta nunca espera a la memoria más lenta del resto del PC. Esa es la razón principal de que vaya tan rápido.

### La más grande, Cube 12B (Gemma 4 12B)

No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.

### Imágenes

Sí. Una imagen (512×512) tardó 59 s con la tarjeta gráfica. Una imagen usa su propia IA, de unos 6 GB, y muchas más cuentas que una respuesta de chat, así que aquí los gráficos importan todavía más.

## Cómo se compara

De los 8 PCs que medimos con Cube 4B (Gemma 4 E4B), este es el **número 5** en velocidad de escritura. La [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060) escribe 53–55, un 25% más rápido. La [GTX 1660 Super](https://blog.greencube.app/blog/es/ia-en-gtx-1660-super) escribe 37–38, así que este va un 15% más rápido.

Medimos 4 tarjetas de 8 GB, y hay mucha diferencia entre ellas:

- [RX 5700 XT](https://blog.greencube.app/blog/es/ia-en-rx-5700-xt): 63–72 tokens por segundo
- [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060): 56 tokens por segundo (prueba de arranque)
- **RX 6600**: 42–44 tokens por segundo
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo

La memoria decide qué IA cabe. Lo nueva que sea la tarjeta decide lo rápido que va.

## Qué dicen otras pruebas

Los números de arriba vienen de un solo PC. Estos vienen de los PCs de otras personas, reunidos en el [GreenCube Local AI Index](https://greencube.app/local-ai-index), para que puedas contrastar los nuestros.

En la prueba compartida de llama.cpp (Llama 2 7B en 4 bits, un modelo más grande que los de arriba), la RX 6600 escribe **51 tokens por segundo** (Vulkan 51). Eso la coloca en el puesto 113 de las 185 tarjetas y chips gráficos del [Index](https://greencube.app/local-ai-index/hardware).

Justo por encima: RX 7600 XT (53). Justo por debajo: RX Vega 56 (50).

En la encuesta de hardware de Steam de noviembre de 2026, un 0,8% de los PCs gaming tenía la RX 6600: puesto 34 de 96 en esa lista. En julio era un 0,8%.

## Todos los modelos que otras personas han probado en la RX 6600

Arriba está lo que medimos con [GreenCube](https://greencube.app/es/). Otras personas han probado 3 modelos en la RX 6600, en 14 pruebas en total, reunidas en el [GreenCube Local AI Index](https://greencube.app/local-ai-index). Cada velocidad es el resultado del medio, con el más bajo y el más alto entre paréntesis.

- **El más listo:** Llama 3.1 8B, con 29 puntos, escribe 10 tokens por segundo.
- **Listo y rápido:** Llama 3.2 1B saca 21 puntos y aun así escribe 53 tokens por segundo.

| Modelo | Puntos | Memoria que necesita | Tokens por segundo | Pruebas | Quién lo midió |
| --- | --- | --- | --- | --- | --- |
| Llama 3.1 8B | 29 | 4,9 GB | **10** | 1 | [LocalScore](https://www.localscore.ai/accelerator/1078) |
| Llama 3.2 1B | 21 | 0,8 GB | **53** | 1 | [LocalScore](https://www.localscore.ai/accelerator/1078) |
| Llama 2 7B | – | 3,8 GB | **48** (12–52) | 12 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |

Puntos: el porcentaje de preguntas que un modelo acierta en seis pruebas públicas (ciencia, matemáticas, cultura general, programación, uso de herramientas y seguir instrucciones), sobre 100. [Cómo puntúa el Index](https://greencube.app/local-ai-index/models).

Y desde la versión 0.1.54 también puedes usar tu propio archivo de modelo .gguf.

## El PC de la prueba

El PC de un tester real, usado como lo usa siempre, no una máquina de laboratorio:

- Sobremesa
- **Gráfica:** AMD RX 6600
- **Memoria gráfica (VRAM):** 8 GB
- **RAM:** 16 GB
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
- [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060): 53–55 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/es/ia-en-gtx-1660-super): 37–38 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650): unos 20 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Core Ultra 5](https://blog.greencube.app/blog/es/ia-en-portatil-intel-core-ultra-5): 14–18 tokens por segundo (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Iris Xe](https://blog.greencube.app/blog/es/ia-en-portatil-intel-iris-xe): 5–7 tokens por segundo (Cube 2B (Gemma 4 E2B))

[¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc) Los 10 PCs en una tabla, y cómo irá el tuyo.

## FAQ

### ¿Puede una RX 6600 ejecutar IA en local?

Sí. En un sobremesa con una AMD RX 6600 (8 GB) y 16 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 42–44 tokens por segundo. Más rápido de lo que lees.

### ¿Puede una RX 6600 crear imágenes con IA?

Sí. Una imagen (512×512) tardó 59 s con la tarjeta gráfica.

### ¿La IA va más rápido en la RX 6600 o en el procesador?

En la tarjeta, de largo: 39,3–42,5 tokens por segundo frente a 5,9–7,5 en el procesador, unas 6,1 veces más rápido.

### ¿Puede una RX 6600 ejecutar Gemma 4 12B?

No con holgura. GreenCube solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.
