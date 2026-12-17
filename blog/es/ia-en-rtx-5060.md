# ¿Puede una RTX 5060 ejecutar IA? Medido: 56 tokens por segundo

> Prueba real: Cube 4B (Gemma 4 E4B) escribía 56 tokens por segundo en un sobremesa con una NVIDIA RTX 5060 (8 GB) y 32 GB de RAM. Qué significa para chatear, estudiar e imágenes.

Canonical: https://blog.greencube.app/blog/es/ia-en-rtx-5060  
Published: 2026-10-01 · Updated: 2026-12-16  
Author: Hector Gras

- **Sí.** En un sobremesa con una NVIDIA RTX 5060 (8 GB) y 32 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 56 tokens por segundo. Más rápido de lo que lees.
- ¿Puede una RTX 5060 crear imágenes con IA? Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí.
- ¿Puede una RTX 5060 ejecutar Gemma 4 12B? No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.
- [GreenCube](https://greencube.app/es/) usa estos modelos: mira tu PC y elige el que le va, así que no tienes que adivinar.

- **56** tokens por segundo con Cube 4B (Gemma 4 E4B)
- **4,6×** más rápido en la tarjeta que en el procesador

## Qué significa en la práctica

| Tarea | Tiempo en este PC |
| --- | --- |
| Escribir una respuesta normal (400 tokens, media página) | **7 s** |

Calculado a partir de las velocidades medidas en este PC: el tiempo es la longitud dividida entre la velocidad, y una respuesta real tarda además un momento en arrancar. Para hacerte una idea, una persona lee unas 4 palabras por segundo ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), así que solo leer una respuesta de 400 tokens te lleva más de un minuto.

## Lo que medimos

**Escribir** es la velocidad a la que la IA teclea su respuesta, en tokens por segundo; un token es un trozo de palabra, y en español cada palabra suele ocupar uno o dos. **Leer** es lo rápido que asimila lo que le das: tu pregunta, un texto pegado o un PDF. Leer siempre es mucho más rápido que escribir, porque la IA puede leer muchos tokens a la vez pero tiene que escribirlos de uno en uno.

| Qué | Dónde | Resultado | Medido |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **55,9** tokens por segundo escribiendo | 1 de octubre de 2026 |
| Cube 4B (Gemma 4 E4B) | solo procesador | **12,1** tokens por segundo escribiendo | 1 de octubre de 2026 |

Cómo se midió cada número: [Más sobre cómo medimos](https://blog.greencube.app/blog/es/como-medimos-la-velocidad-de-la-ia)

1. La prueba de velocidad de [GreenCube](https://greencube.app/es/) 0.1.42, que hace al arrancar para elegir entre la tarjeta gráfica y el procesador: una respuesta corta escrita una vez en cada uno.

Cuando tenemos varias pruebas damos el rango: la velocidad varía un poco entre pruebas en el mismo PC.

## Qué significa

### La tarjeta gráfica hace el trabajo

Mismo PC, misma IA (Cube 4B (Gemma 4 E4B)): 12,1 tokens por segundo solo con el procesador y 55,9 con la tarjeta gráfica, unas **4,6 veces más rápido**. Una gráfica está hecha para hacer miles de cuentas pequeñas a la vez para los juegos, y una IA es sobre todo ese mismo tipo de cálculo. [GreenCube](https://greencube.app/es/) cronometra las dos al arrancar y usa la más rápida.

### La IA entera cabe en la tarjeta

Cube 4B (Gemma 4 E4B) ocupa 4,2 GB y la tarjeta tiene 8 GB de memoria propia (VRAM). Cabe entera, con sitio de sobra para la conversación, así que la tarjeta nunca espera a la memoria más lenta del resto del PC. Esa es la razón principal de que vaya tan rápido.

### La más grande, Cube 12B (Gemma 4 12B)

No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.

### Imágenes

Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí. Una imagen usa su propia IA, de unos 6 GB, y muchas más cuentas que una respuesta de chat, así que aquí los gráficos importan todavía más.

## Cómo se compara

De los 8 PCs que medimos con Cube 4B (Gemma 4 E4B), este es el **número 3** en velocidad de escritura. La [RX 5700 XT](https://blog.greencube.app/blog/es/ia-en-rx-5700-xt) escribe 63–72, un 20% más rápido. La [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060) escribe 53–55, así que este va un 5% más rápido.

Medimos 4 tarjetas de 8 GB, y hay mucha diferencia entre ellas:

- [RX 5700 XT](https://blog.greencube.app/blog/es/ia-en-rx-5700-xt): 63–72 tokens por segundo
- **RTX 5060**: 56 tokens por segundo (prueba de arranque)
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo

La memoria decide qué IA cabe. Lo nueva que sea la tarjeta decide lo rápido que va.

## Qué dicen otras pruebas

Los números de arriba vienen de un solo PC. Estos vienen de los PCs de otras personas, reunidos en el [GreenCube Local AI Index](https://greencube.app/local-ai-index), para que puedas contrastar los nuestros.

La prueba compartida de llama.cpp aún no tiene resultado para la RTX 5060.

En la encuesta de hardware de Steam de noviembre de 2026, un 3,2% de los PCs gaming tenía la RTX 5060: puesto 6 de 96 en esa lista. En julio era un 3,0%.

Qué publicaron otros usuarios con su propio PC:

- RTX 5060 (8 GB) + 32 GB RAM: Qwen4 35B-A3B (community fine-tune), Q4_K_M, llama.cpp, a 30 steady, 35 peak tokens por segundo, [su publicación](https://x.com/hiwise_aigc/status/2130294794169807320), 8 de diciembre de 2026.

## Todos los modelos que otras personas han probado en la RTX 5060

Arriba está lo que medimos con [GreenCube](https://greencube.app/es/). Otras personas han probado 3 modelos en la RTX 5060, en 4 pruebas en total, reunidas en el [GreenCube Local AI Index](https://greencube.app/local-ai-index). Cada velocidad es el resultado del medio, con el más bajo y el más alto entre paréntesis.

- **El más listo:** Qwen4 35B A3B, con 86 puntos, escribe 30 tokens por segundo.
- **El más rápido:** Llama 3.2 1B escribe 185 tokens por segundo, pero solo saca 21 puntos. La velocidad sola no hace útil a un modelo.

| Modelo | Puntos | Memoria que necesita | Tokens por segundo | Pruebas | Quién lo midió |
| --- | --- | --- | --- | --- | --- |
| Qwen4 35B A3B | 86 | 23 GB (parte en la RAM) | **30** | 1 | [Posts on X](https://x.com/hiwise_aigc/status/2130294794169807320) |
| Llama 3.2 1B | 21 | 0,8 GB | **185** | 1 | [LocalScore](https://www.localscore.ai/accelerator/3653) |
| Llama 2 7B | – | 3,8 GB | **99** (97–101) | 2 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013#discussioncomment-17364014) |

Puntos: el porcentaje de preguntas que un modelo acierta en seis pruebas públicas (ciencia, matemáticas, cultura general, programación, uso de herramientas y seguir instrucciones), sobre 100. [Cómo puntúa el Index](https://greencube.app/local-ai-index/models).

Y desde la versión 0.1.54 también puedes usar tu propio archivo de modelo .gguf.

## El PC de la prueba

El PC de un tester real, usado como lo usa siempre, no una máquina de laboratorio:

- Sobremesa
- **Gráfica:** NVIDIA RTX 5060
- **Memoria gráfica (VRAM):** 8 GB
- **RAM:** 32 GB
- **Procesador:** 16 hilos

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
- [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060): 53–55 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/es/ia-en-gtx-1660-super): 37–38 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650): unos 20 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Core Ultra 5](https://blog.greencube.app/blog/es/ia-en-portatil-intel-core-ultra-5): 14–18 tokens por segundo (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Iris Xe](https://blog.greencube.app/blog/es/ia-en-portatil-intel-iris-xe): 5–7 tokens por segundo (Cube 2B (Gemma 4 E2B))

[¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc) Los 10 PCs en una tabla, y cómo irá el tuyo.

## FAQ

### ¿Puede una RTX 5060 ejecutar IA en local?

Sí. En un sobremesa con una NVIDIA RTX 5060 (8 GB) y 32 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 56 tokens por segundo. Más rápido de lo que lees.

### ¿Puede una RTX 5060 crear imágenes con IA?

Muy probablemente, pero aún no hemos cronometrado una imagen con esta tarjeta. Cuando lo hagamos, el número irá aquí.

### ¿La IA va más rápido en la RTX 5060 o en el procesador?

En la tarjeta, de largo: 55,9 tokens por segundo frente a 12,1 en el procesador, unas 4,6 veces más rápido.

### ¿Puede una RTX 5060 ejecutar Gemma 4 12B?

No con holgura. GreenCube solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 8. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.
