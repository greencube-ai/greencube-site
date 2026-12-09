# Requisitos de Qwen3.8-27B: ¿puede tu PC ejecutarlo? (VRAM y velocidad por tarjeta)

> Requisitos de Qwen3.8-27B: tamaño de la descarga, cuánta VRAM necesita y las velocidades que publican sus dueños en RTX 3090, RTX 4090 y tarjetas de 16 GB, con y sin predicción de varios tokens.

Canonical: https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b  
Published: 2026-12-09  
Author: Hector Gras

- Qwen3.8-27B (Alibaba, 14 de agosto de 2026) saca un 20 en el Intelligence Index de Artificial Analysis y es uno de los modelos locales más descargados de 2026.
- Quiere estar en la tarjeta gráfica: el archivo de 4 bits de Unsloth ocupa unos 16,4 GB, así que con 24 GB de VRAM va holgado y con 16 GB funciona con ajustes finos.
- Sus dueños publican unos 38–49 tokens por segundo en una RTX 3090 o 4090 a 4 bits, y hasta unos 66 con predicción de varios tokens.
- Con una tarjeta de 8 o 12 GB, elige mejor [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b): puntúa más y funciona en tarjetas más pequeñas.

Qwen3.8-27B salió el 14 de agosto de 2026 y se convirtió en el modelo "grande pero local" de referencia para quien tiene una tarjeta de 24 GB: solo la versión de Unsloth suma unos 9 millones de descargas en Hugging Face. Aquí tienes qué necesita tu PC y lo que consiguen de verdad sus dueños.

## Requisitos de Qwen3.8-27B de un vistazo

| Tu PC | ¿Funciona? | Velocidad que publican sus dueños |
| --- | --- | --- |
| Portátil de 8 GB sin tarjeta gráfica | No | – |
| Tarjeta de 8–12 GB | Solo con casi todo en la RAM | menos de 6 tokens por segundo |
| Tarjeta de 16 GB | Sí, 4 bits con ajustes finos | **unos 26**; hasta 42–64 con trucos de velocidad |
| RTX 3090 (24 GB) | Sí, 4 bits con margen para conversaciones largas | **38–41**; unos 66 con predicción de varios tokens |
| RTX 4090 (24 GB) | Sí | **unos 49** |

Un token es más o menos tres cuartos de palabra; la mayoría leemos unos 5 por segundo. Las fuentes de cada fila están en la tabla de más abajo.

## Por qué necesita una tarjeta gráfica grande

Qwen3.8-27B no es una "mezcla de expertos" como Qwen4 35B-A3B, donde solo trabajan unos pocos miles de millones de pesos en cada palabra y el resto puede esperar en la RAM. Aquí cada palabra pasa por los 27.000 millones de pesos, así que hay que leer el modelo entero de la memoria en cada palabra. Desde la tarjeta gráfica eso es rápido; desde la RAM es varias veces más lento, y por eso quien lo reparte entre tarjeta y RAM publica menos de 6 tokens por segundo ([hilo de Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/36)). Más sobre esto en [cuánta VRAM necesitas](https://blog.greencube.app/blog/es/cuanta-vram-para-ia).

## Lo que publican sus dueños

| PC | Configuración | Escribe (tokens/s) | Fuente |
| --- | --- | --- | --- |
| RTX 4090 (24 GB) | 4 bits (Q4_K_M), llama.cpp | **48,9** | [DEV](https://dev.to/tps_bench_ff02724955399bc/qwen38-27b-q4km-on-an-rtx-4090-489-toks-and-our-first-scored-run-4j4d) |
| RTX 3090 (24 GB) | 4 bits, llama.cpp, contexto corto | **41**; **66** con predicción de varios tokens | [OpenClaw](https://openclawdc.com/blog/qwen-3-8-27b-rtx-3090/) |
| RTX 3090 (24 GB) | 4 bits, llama.cpp | **38,4** | [llamaperf](https://llamaperf.com/model/qwen3-8) |
| Tarjeta de 16 GB | llama.cpp, contexto de 8K | **25,7**; 63,7 con decodificación especulativa | [GitHub](https://github.com/arczhi/5060ti-qwen3.8-27b) |
| RX 9070 XT (16 GB) | llama.cpp, contexto de 64K, predicción de varios tokens | **unos 42** | [Hugging Face](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/discussions/70) |
| Tarjeta + RAM DDR4, repartido | parte del modelo en la RAM | **menos de 6** | [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/36) |

La "predicción de varios tokens" y la "decodificación especulativa" son trucos que adivinan varias palabras a la vez y las comprueban de golpe. Ayudan sobre todo con texto predecible como el código, y menos con la escritura libre. Las cifras sin trucos son las justas para comparar.

## Tamaño de la descarga

El archivo de 4 bits de Unsloth (UD-Q4_K_XL) ocupa unos 16,4 GB ([Unsloth](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF)). Encima va la memoria del contexto, que crece con la longitud de la conversación: unos cuantos GB para una charla larga o un documento grande. Por eso con 24 GB va holgado y con 16 GB hacen falta contextos más cortos o un archivo más pequeño.

## Lo listo que es

Saca un 20 en el Intelligence Index de Artificial Analysis, igual que Inkling 2 Mini y por detrás del más reciente Qwen4 35B-A3B, con 24,7. Tiene licencia Apache 2.0, así que se puede usar comercialmente. Todos los modelos abiertos que caben en un PC doméstico, con su nota y su tamaño, están en el [Local AI Index](https://greencube.app/local-ai-index/models).

## ¿Qwen3.8-27B, Qwen4 35B-A3B o Inkling 2 Mini?

| Tu PC | El que mejor encaja |
| --- | --- |
| Tarjeta de 8 GB + 32 GB de RAM | [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b): unos 30 tokens por segundo |
| Tarjeta de 12 GB | Qwen4 35B-A3B, o [Inkling 2 Mini](https://blog.greencube.app/blog/es/requisitos-inkling-2-mini) a 2 bits |
| Tarjeta de 16 GB | Cualquiera de los tres; Qwen3.8-27B con ajustes finos |
| Tarjeta de 24 GB | Qwen3.8-27B a 4 bits, con margen para conversaciones largas |

Qué tarjeta gráfica es la más rápida para IA local, con velocidades de 185 tarjetas y chips, está en [la mejor tarjeta gráfica para IA local](https://blog.greencube.app/blog/es/tarjeta-grafica-para-ia-local).

## FAQ

### ¿Cuánta VRAM necesita Qwen3.8-27B?

Cuenta con 24 GB para el archivo habitual de 4 bits con margen para conversaciones largas. El archivo de 4 bits de Unsloth (UD-Q4_K_XL) ocupa unos 16,4 GB, así que también se mete en tarjetas de 16 GB con ajustes finos y contextos más cortos. Por debajo de 16 GB casi todo acaba en la RAM y va lento.

### ¿Qué velocidad tiene Qwen3.8-27B en una RTX 3090?

Sus dueños publican unos 38 a 41 tokens por segundo a 4 bits en llama.cpp, y unos 66 con la predicción de varios tokens activada y contexto corto.

### ¿Funciona Qwen3.8-27B en una tarjeta de 8 o 12 GB?

No bien. Casi todo el modelo iría a la RAM, y así se publican menos de 6 tokens por segundo. En esas tarjetas es mejor Qwen4 35B-A3B: sus dueños lo ejecutan a unos 30 tokens por segundo con una tarjeta de 8 GB y 32 GB de RAM.

### ¿Se puede usar Qwen3.8-27B comercialmente?

Sí. Qwen3.8-27B tiene licencia Apache 2.0. Su hermano mayor, Qwen3.8 Flash Next, usa otra licencia, la Qwen Community License.

### ¿Qwen3.8-27B o Qwen4 35B-A3B?

Qwen4 35B-A3B puntúa más en el Intelligence Index de Artificial Analysis (24,7 frente a 20) y funciona en tarjetas más pequeñas, porque solo trabajan 3.000 millones de sus pesos en cada palabra. Qwen3.8-27B necesita una tarjeta de 16 a 24 GB, pero está muy probado y hay muchas configuraciones afinadas.
