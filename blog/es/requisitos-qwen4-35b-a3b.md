# Requisitos de Qwen4 35B-A3B: ¿puede tu PC ejecutarlo?

> Requisitos de Qwen4 35B-A3B: tamaño de la descarga, cuánta RAM y VRAM necesita y las velocidades que publican sus dueños en tarjetas gráficas de 8 y 16 GB y en gráficos integrados Radeon.

Canonical: https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b  
Published: 2026-12-08 · Updated: 2026-12-09  
Author: Hector Gras

- Qwen4 35B-A3B es el modelo abierto más inteligente que cabe en un PC de casa: 24,7 en el Intelligence Index de Artificial Analysis, por delante de [Qwen3.8-27B](https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b) e [Inkling 2 Mini](https://blog.greencube.app/blog/es/requisitos-inkling-2-mini), con 20.
- No hace falta una tarjeta gráfica grande. Solo 3B de sus 35B pesos trabajan en cada palabra, así que hay dueños que lo usan en una tarjeta de 8 GB con 32 GB de RAM a unos 30 tokens por segundo.
- La descarga de 4 bits ocupa unos 33 GB. Cuenta con 32 GB de RAM y una tarjeta gráfica, o 64 GB con unos buenos gráficos integrados.
- Con 16 GB de RAM o menos va muy justo: la cifra más baja de Unsloth es 18 GB de RAM, con su propia app.

Qwen4 35B-A3B es el nuevo modelo mediano del equipo Qwen de Alibaba, publicado a principios de diciembre de 2026. Su página oficial indica 35B parámetros, de los que 3B trabajan en cada palabra, más una tabla de consulta de 20B (un «n-gram embedding») y una parte de 2B que acelera la escritura. Lee hasta 1.048.576 tokens de una vez, entiende imágenes además de texto, piensa antes de responder por defecto y es gratis con la licencia Apache 2.0.

Todavía no lo hemos probado en nuestros PCs. Las velocidades de abajo son las que sus dueños publicaron sobre sus propios ordenadores, cada una enlazada y leída en el original el 8 de diciembre de 2026. Los ajustes cambian de una publicación a otra, así que toma cada fila como el resultado de una persona, no como una prueba de laboratorio.

## Requisitos de Qwen4 35B-A3B de un vistazo

| Tu PC | ¿Funciona? | Velocidad que publican |
| --- | --- | --- |
| Portátil de 8 GB | No | – |
| 16 GB de RAM, sin tarjeta gráfica | Muy justo: la cifra más baja de Unsloth es 18 GB de RAM | Sin datos todavía |
| Tarjeta gráfica de 8 GB + 32 GB de RAM | Sí, 4 bits | **unos 30** tokens por segundo (35 en el pico) |
| Tarjeta gráfica de 16 GB | Sí, 4 bits | **37** tokens por segundo |
| Gráficos integrados Radeon 780M + 64 GB | Sí | **unos 15** tokens por segundo |

Un token es más o menos tres cuartos de palabra, y la mayoría de la gente lee unos 5 por segundo, así que todos estos escriben más rápido de lo que lees.

## Por qué basta con una tarjeta de 8 GB

La mayoría de modelos tienen que caber enteros en la tarjeta gráfica para ir bien: si se salen, van varias veces más lentos (lo explicamos en [cuánta VRAM necesitas](https://blog.greencube.app/blog/es/cuanta-vram-para-ia)). Qwen4 35B-A3B es distinto. Es una «mezcla de expertos»: su página oficial indica 256 pequeños bloques expertos, y solo 8 de ellos, más uno compartido, trabajan en cada palabra. Esos son los 3B parámetros activos.

Así, la tarjeta gráfica puede guardar las partes que trabajan en todas las palabras, y los expertos pueden esperar en la RAM normal. La enorme tabla de consulta ni siquiera necesita RAM: la página de ggml-org dice que llama.cpp la lee del disco cuando la necesita. Por eso una tarjeta de 8 GB con 32 GB de RAM saca unos 30 tokens por segundo de un modelo cuya descarga ocupa 33 GB.

## Lo que publican sus dueños

| PC | Versión | App | Escribe (tokens/s) | Publicación |
| --- | --- | --- | --- | --- |
| RTX 5060 Ti (16 GB) | 4 bits (UD-Q4_K_M) | llama.cpp | **37,3** (una prueba, texto de 131.000 tokens) | [X](https://x.com/AIPracticalNote/status/2130272968446226876) |
| RTX 5060 (8 GB) + 32 GB de RAM | 4 bits (Q4_K_M), una versión ajustada por la comunidad | llama.cpp | **30 constante, 35 de pico** (contexto de 128K) | [X](https://x.com/hiwise_aigc/status/2130294794169807320) |
| Gráficos integrados Radeon 780M, Ryzen 9, 64 GB | no lo dice | Ollama | **unos 15** | [X](https://x.com/7genblogger/status/2130263129858969685) |
| RTX 4050 (6 GB) | Qwen 4, tamaño sin indicar, 2 bits (UD-IQ2_M) | llama.cpp | **unos 25** | [X](https://x.com/davideca88/status/2130355037889065428) |
| RTX 3050 | Qwen 4, tamaño sin indicar, 3 bits (UD-IQ3_XXS) | llama.cpp | **unos 20** (lee unos 250) | [X](https://x.com/dodecagonism/status/2130361998906921470) |

Las dos últimas publicaciones no dicen qué Qwen4 usaron, así que puede ser una versión más pequeña.

## Lo que publican los creadores de motores

Algunos equipos que hacen sus propios motores publicaron velocidades de Qwen4 35B-A3B. Sus cifras principales son lo que ellos dicen de su propio producto. Lo útil es la cifra con llama.cpp normal con la que Atomic se compara, porque es lo que consigues con el motor estándar gratuito.

| Tarjeta gráfica | Su referencia | Lo que dice su motor | Publicación |
| --- | --- | --- | --- |
| RTX 4060 (8 GB) | 16 (llama.cpp normal) | 41,5 (Atomic Engine, 3 bits) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 3060 (12 GB) | 24,9 (llama.cpp normal) | 77,8 (Atomic Engine, 3 bits) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 4060 Ti (8 GB) | 28 (llama.cpp normal) | 74 (Atomic Engine, 3 bits) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 4070 (12 GB) | 39,1 (llama.cpp normal) | 117,3 (Atomic Engine, 3 bits) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 3060 (12 GB) + 32 GB de RAM | 46 (su versión anterior) | 77 (Magnitude 0.3.20, 4 bits) | [X](https://x.com/tomgreenwald/status/2130096388117795168) |

## Tamaño de la descarga

| Versión | Tamaño del archivo | De |
| --- | --- | --- |
| 2 bits (Q2_K) | 27,9 GB | [ggml-org](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) |
| 4 bits (Q4_K_M) | 32,9 GB | ggml-org |
| 8 bits (Q8_0) | 49 GB | ggml-org |
| La más pequeña, 1 bit (UD-IQ1_S) | 21,3 GB | [Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| 4 bits (UD-Q4_K_M) | 35,2 GB | Unsloth |

Necesitas ese espacio libre en el disco, pero no esa memoria: la tabla de consulta de cada archivo se lee del disco cuando hace falta. Unsloth dice que así su propia app ejecuta la versión de 3 bits con 18 GB de RAM.

## Qué tan inteligente es

| Modelo abierto que cabe en un PC de casa | Intelligence Index v5.0.1 |
| --- | --- |
| Qwen4 35B-A3B | **24,7** |
| Qwen3.8-27B | 20 |
| Inkling 2 Mini | 20 |
| Muse Glimmer 30B | 6,3 |

Puntuaciones de [Artificial Analysis](https://artificialanalysis.ai/models/open-source), leídas el 8 de diciembre de 2026; solo se pueden comparar dentro de la misma versión del índice. La tabla con todos los modelos abiertos que caben en un PC está en el [Local AI Index](https://greencube.app/local-ai-index/models).

## Cómo ejecutarlo

- **llama.cpp**: necesita una versión reciente con soporte para Qwen4 (ggml-org enlaza el cambio que lo añadió). Después, `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M`.
- **Ollama**: `ollama run hf.co/ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M`
- **LM Studio**: busca Qwen4-35B-A3B y elige una versión que quepa en tu memoria.

Por defecto piensa antes de responder. La página oficial indica cuatro niveles de razonamiento, de «xhigh» a «off»; si lo apagas, las respuestas llegan antes, porque el modelo escribe mucho menos antes de empezar.

## ¿Qué configuración de Qwen4 para tu PC?

| Tu PC | Qué probar |
| --- | --- |
| Portátil de 8 GB | Este modelo no; uno pequeño como [Gemma 4 E2B](https://blog.greencube.app/blog/es/requisitos-gemma-4) |
| 16 GB, sin tarjeta gráfica | Un modelo más pequeño; Qwen4 35B-A3B solo con el truco del disco de Unsloth, y lento |
| 32 GB + una tarjeta gráfica de 6–8 GB | 4 bits, expertos en la RAM: unos 30 tokens por segundo publicados |
| Tarjeta gráfica de 16 GB | 4 bits: 37 tokens por segundo publicados |
| 64 GB con gráficos tipo Radeon 780M | Ollama: unos 15 tokens por segundo publicados |

Lo rápido que ejecutan IA 185 tarjetas gráficas y chips en la prueba estándar de llama.cpp, y lo que publican los dueños de las tarjetas que las pruebas no cubren, está en el [Local AI Index](https://greencube.app/local-ai-index/hardware).

## FAQ

### ¿Cuáles son los requisitos mínimos de Qwen4 35B-A3B?

Qwen no publica un mínimo. Hay dueños que ejecutan la versión de 4 bits en una tarjeta gráfica de 8 GB con 32 GB de RAM a unos 30 tokens por segundo, porque solo 3B de sus pesos trabajan en cada palabra y el resto puede quedarse en la memoria del sistema. Unsloth dice que su versión de 3 bits funciona con 18 GB de RAM usando su propia app.

### ¿Cuánta VRAM necesita Qwen4 35B-A3B?

No tiene que caber entero en la tarjeta. Sus dueños publican unos 30 tokens por segundo en una RTX 5060 de 8 GB con 32 GB de RAM y 37 en una RTX 5060 Ti de 16 GB, ambas con la versión de 4 bits y el resto del modelo en la memoria del sistema.

### ¿Cuánto ocupa la descarga de Qwen4 35B-A3B?

El archivo de 4 bits (Q4_K_M) ocupa 32,9 GB en la página de ggml-org, el de 2 bits 27,9 GB y el de 8 bits 49 GB. Parte de cada archivo es una gran tabla de consulta que llama.cpp lee del disco cuando la necesita, así que el modelo usa menos memoria de lo que ocupa el archivo.

### ¿Funciona Qwen4 35B-A3B sin tarjeta gráfica?

Con unos gráficos integrados potentes, sí: un dueño con una Radeon 780M y 64 GB de memoria publica unos 15 tokens por segundo en Ollama. Todavía no hay datos de PCs que solo usen el procesador.

### ¿Qwen4 35B-A3B es gratis?

Sí. Qwen lo publicó con la licencia Apache 2.0, que permite el uso comercial.
