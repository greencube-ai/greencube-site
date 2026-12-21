# ¿Puede una GTX 1660 Super ejecutar IA? Medido: 37–38 tokens por segundo

> Prueba real: Cube 4B (Gemma 4 E4B) escribía 37–38 tokens por segundo en un sobremesa con una NVIDIA GTX 1660 Super (6 GB) y 16 GB de RAM. Qué significa para chatear, estudiar e imágenes.

Canonical: https://blog.greencube.app/blog/es/ia-en-gtx-1660-super  
Published: 2026-10-14 · Updated: 2026-12-17  
Author: Hector Gras

- **Sí.** En un sobremesa con una NVIDIA GTX 1660 Super (6 GB) y 16 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 37–38 tokens por segundo. Más rápido de lo que lees.
- ¿Puede una GTX 1660 Super crear imágenes con IA? Sí. Una imagen (512×512) tardó 89 s con la tarjeta gráfica.
- ¿Puede una GTX 1660 Super ejecutar Gemma 4 12B? No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 6. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.
- [GreenCube](https://greencube.app/es/) usa estos modelos: mira tu PC y elige el que le va, así que no tienes que adivinar.

- **37–38** tokens por segundo con Cube 4B (Gemma 4 E4B)
- **5,7×** más rápido en la tarjeta que en el procesador
- **89 s** para crear una imagen

## Qué significa en la práctica

| Tarea | Tiempo en este PC |
| --- | --- |
| Escribir una respuesta normal (400 tokens, media página) | **10–11 s** |
| Leer un documento largo que le das (5.000 tokens, unas 6 páginas) | **14–20 s** |
| Crear una imagen (512×512) | **89 s** |

Calculado a partir de las velocidades medidas en este PC: el tiempo es la longitud dividida entre la velocidad, y una respuesta real tarda además un momento en arrancar. Para hacerte una idea, una persona lee unas 4 palabras por segundo ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), así que solo leer una respuesta de 400 tokens te lleva más de un minuto.

## Lo que medimos

**Escribir** es la velocidad a la que la IA teclea su respuesta, en tokens por segundo; un token es un trozo de palabra, y en español cada palabra suele ocupar uno o dos. **Leer** es lo rápido que asimila lo que le das: tu pregunta, un texto pegado o un PDF. Leer siempre es mucho más rápido que escribir, porque la IA puede leer muchos tokens a la vez pero tiene que escribirlos de uno en uno.

| Qué | Dónde | Resultado | Medido |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **37–38,4** tokens por segundo escribiendo · 252–362 leyendo | 1 de octubre de 2026 [1] |
| Cube 4B (Gemma 4 E4B) | tarjeta gráfica | **46,1** tokens por segundo escribiendo | 4 de octubre de 2026 [2] |
| Cube 4B (Gemma 4 E4B) | solo procesador | **8,1** tokens por segundo escribiendo | 4 de octubre de 2026 [2] |
| Cube 2B (Gemma 4 E2B) (segundo PC) | tarjeta gráfica | **41,8–70,3** tokens por segundo escribiendo · 945–1.101 leyendo | 14 de octubre de 2026 [1] |
| Imagen (512×512) | tarjeta gráfica | **89 s** | 1 de octubre de 2026 [3] |

Cómo se midió cada número: [Más sobre cómo medimos](https://blog.greencube.app/blog/es/como-medimos-la-velocidad-de-la-ia)

1. Chats reales en [GreenCube](https://greencube.app/es/) 0.1.42 y 0.1.42–0.1.45: la velocidad de cada respuesta de 100 tokens o más, sacada del registro de la app. El rango deja fuera la décima parte más lenta y la más rápida.
2. La prueba de velocidad de [GreenCube](https://greencube.app/es/) 0.1.42, que hace al arrancar para elegir entre la tarjeta gráfica y el procesador: una respuesta corta escrita una vez en cada uno.
3. El motor de imágenes de [GreenCube](https://greencube.app/es/) (Z-Image Turbo), 512×512 píxeles y 8 pasos, cronometrado desde el clic hasta la imagen terminada.

Cuando tenemos varias pruebas damos el rango: la velocidad varía un poco entre pruebas en el mismo PC.

## Qué significa

### La tarjeta gráfica hace el trabajo

Mismo PC, misma IA (Cube 4B (Gemma 4 E4B)): 8,1 tokens por segundo solo con el procesador y 46,1 con la tarjeta gráfica, unas **5,7 veces más rápido**. Una gráfica está hecha para hacer miles de cuentas pequeñas a la vez para los juegos, y una IA es sobre todo ese mismo tipo de cálculo. [GreenCube](https://greencube.app/es/) cronometra las dos al arrancar y usa la más rápida.

### La IA entera cabe en la tarjeta

Cube 4B (Gemma 4 E4B) ocupa 4,2 GB y la tarjeta tiene 6 GB de memoria propia (VRAM). Cabe entera, con sitio de sobra para la conversación, así que la tarjeta nunca espera a la memoria más lenta del resto del PC. Esa es la razón principal de que vaya tan rápido.

### Un segundo PC con la misma tarjeta

La GTX 1660 Super de otro tester usó Cube 2B (Gemma 4 E2B) en [GreenCube](https://greencube.app/es/) 0.1.42–0.1.45: escribía 41,8–70,3 tokens por segundo y leía a 945–1.101.

### La más grande, Cube 12B (Gemma 4 12B)

No con holgura. [GreenCube](https://greencube.app/es/) solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 6. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.

### Imágenes

Sí. Una imagen (512×512) tardó 89 s con la tarjeta gráfica. Una imagen usa su propia IA, de unos 6 GB, y muchas más cuentas que una respuesta de chat, así que aquí los gráficos importan todavía más.

## Cómo se compara

De los 8 PCs que medimos con Cube 4B (Gemma 4 E4B), este es el **número 6** en velocidad de escritura. La [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600) escribe 42–44, un 15% más rápido. La [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650) escribe unos 20, así que este va un 90% más rápido.

## Qué dicen otras pruebas

Los números de arriba vienen de un solo PC. Estos vienen de los PCs de otras personas, reunidos en el [GreenCube Local AI Index](https://greencube.app/local-ai-index), para que puedas contrastar los nuestros.

La prueba compartida de llama.cpp aún no tiene resultado para la GTX 1660 Super.

En la encuesta de hardware de Steam de noviembre de 2026, un 1,4% de los PCs gaming tenía la GTX 1660 Super: puesto 25 de 96 en esa lista. En julio era un 1,5%.

Qué publicaron otros usuarios con su propio PC:

- GTX 1660 Super (6 GB): Llama 3.1 8B, llama.cpp, custom build, a 49.9 tokens por segundo, [su publicación](https://x.com/Cavemtech/status/2127824645915050297), 1 de diciembre de 2026.

## Lo que cuesta la IA en electricidad con la GTX 1660 Super

Mientras escribe, esta tarjeta sola gasta unos 93–116 W: [lo midió Cavemanmining](https://gist.github.com/Cavemanmining/ec39cc29b95909b529c5740d15d53b1e) con el sensor de la propia tarjeta (diciembre de 2026). El resto del PC no está contado, así que el coste real es algo mayor. Con 116 W y los 10,6 s que tardó este PC en una respuesta normal (400 tokens), la electricidad de la tarjeta cuesta como mínimo:

| Dónde | Precio por kWh | Una hora escribiendo sin parar | 1.000 respuestas |
| --- | --- | --- | --- |
| España | 0,25 € | **0,03 €** | 0,09 € |
| La UE (media) | 0,28 € | **0,03 €** | 0,10 € |
| Portugal | 0,24 € | **0,03 €** | 0,08 € |
| Francia | 0,25 € | **0,03 €** | 0,08 € |
| Italia | 0,31 € | **0,04 €** | 0,11 € |
| Alemania | 0,36 € | **0,04 €** | 0,12 € |
| EE. UU. | 0,18 US$ | **0,02 US$** | 0,06 US$ |

Precios para hogares, con todos los impuestos: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), primer semestre de 2026, hogares que gastan de 2.500 a 4.999 kWh al año; EE. UU.: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), septiembre de 2026.

## El PC de la prueba

El PC de un tester real, usado como lo usa siempre, no una máquina de laboratorio:

- Sobremesa
- **Gráfica:** NVIDIA GTX 1660 Super
- **Memoria gráfica (VRAM):** 6 GB
- **RAM:** 16 GB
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
- [RTX 5060](https://blog.greencube.app/blog/es/ia-en-rtx-5060): 56 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RTX 3060](https://blog.greencube.app/blog/es/ia-en-rtx-3060): 53–55 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/es/ia-en-rx-6600): 42–44 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/es/ia-en-gtx-1650): unos 20 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Core Ultra 5](https://blog.greencube.app/blog/es/ia-en-portatil-intel-core-ultra-5): 14–18 tokens por segundo (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/es/ia-en-rx-580): 10–11 tokens por segundo (Cube 4B (Gemma 4 E4B))
- [portátil con Intel Iris Xe](https://blog.greencube.app/blog/es/ia-en-portatil-intel-iris-xe): 5–7 tokens por segundo (Cube 2B (Gemma 4 E2B))

[¿Puedo usar IA en mi PC?](https://blog.greencube.app/blog/es/ia-en-mi-pc) Los 10 PCs en una tabla, y cómo irá el tuyo.

## FAQ

### ¿Puede una GTX 1660 Super ejecutar IA en local?

Sí. En un sobremesa con una NVIDIA GTX 1660 Super (6 GB) y 16 GB de RAM, Cube 4B (Gemma 4 E4B) escribía 37–38 tokens por segundo. Más rápido de lo que lees.

### ¿Puede una GTX 1660 Super crear imágenes con IA?

Sí. Una imagen (512×512) tardó 89 s con la tarjeta gráfica.

### ¿La IA va más rápido en la GTX 1660 Super o en el procesador?

En la tarjeta, de largo: 46,1 tokens por segundo frente a 8,1 en el procesador, unas 5,7 veces más rápido.

### ¿Puede una GTX 1660 Super ejecutar Gemma 4 12B?

No con holgura. GreenCube solo propone la más grande, Cube 12B (Gemma 4 12B), con tarjetas de 10 GB de VRAM o más, y esta tiene 6. En una AMD RX 5700 XT de 8 GB respondió preguntas cortas y luego se colgó en un chat largo.

### ¿Cuánta electricidad gasta la IA con una GTX 1660 Super?

La tarjeta sola gasta unos 116 W mientras escribe: como mínimo 0,03 € por una hora escribiendo sin parar y 0,09 € por cada 1.000 respuestas en España (0,03 € y 0,10 € en la UE (media)). El resto del PC suma un poco más.
