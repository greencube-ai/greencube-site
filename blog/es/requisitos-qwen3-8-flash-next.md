# Requisitos de Qwen3.8 Flash Next: ¿puede tu PC ejecutarlo? (RAM, tamaños, velocidades)

> Requisitos de Qwen3.8 Flash Next: por qué necesita unos 128 GB de memoria, los tamaños de descarga de 72 a 192 GB y las velocidades que publican sus dueños en equipos AMD Strix Halo.

Canonical: https://blog.greencube.app/blog/es/requisitos-qwen3-8-flash-next  
Published: 2026-12-09  
Author: Hector Gras

- Qwen3.8 Flash Next es el gran modelo abierto de Alibaba de finales de agosto de 2026: 125.000 millones de parámetros, 6.000 millones trabajando en cada palabra y unos 180.000 millones en disco con su tabla de consulta.
- Necesita unos 128 GB de memoria. El archivo más pequeño ocupa 72,5 GB y el de 4 bits 111 GB, así que un PC gaming normal no puede ejecutarlo.
- En equipos AMD Strix Halo de 128 GB, sus dueños publican unos 30–58 tokens por segundo con trucos de velocidad.
- Con un PC gaming, mira mejor [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b) o [Qwen3.8-27B](https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b).

Qwen3.8 Flash Next es uno de los modelos abiertos más descargados de Hugging Face (las versiones de Unsloth y de ISTA-DASLab suman más de 15 millones de descargas), y mucha gente lo descarga esperando que funcione en su PC. La respuesta honesta: solo en un equipo con muchísima memoria. Aquí tienes por qué y lo que publican quienes tienen esos equipos.

## Requisitos de Qwen3.8 Flash Next de un vistazo

| Tu PC | ¿Funciona? |
| --- | --- |
| Portátil o sobremesa de 8–32 GB | No |
| PC gaming, tarjeta de 16–24 GB + 64 GB de RAM | No hay pruebas, y hasta el archivo más pequeño (72,5 GB) es más grande que la memoria |
| Mini PC AMD Strix Halo de 128 GB | Sí: **30–58** tokens por segundo con trucos de velocidad |
| Mac de 128 GB | Sí, pero todavía hay pocas cifras medidas |

## Qué es

Es una "mezcla de expertos" con 512 bloques expertos: cada palabra pasa por 10 de ellos más uno compartido, así que solo trabajan unos 6.000 de sus 125.000 millones de parámetros a la vez. Además tiene una tabla de consulta "n-gram" de 51.000 millones y una capa de 4.000 millones que predice varias palabras por adelantado. Todo junto son unos 180.000 millones de parámetros en disco, y por eso hay webs que dicen 125.000, 177.000 o 180.000 millones para el mismo modelo.

Admite 262.144 tokens de contexto de serie, hasta un millón con escalado. Su licencia es la Qwen Community License 1.0, no la Apache 2.0 de [Qwen3.8-27B](https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b).

## Tamaño de la descarga

| Archivo | Tamaño |
| --- | --- |
| 8 bits (Q8_0) | 192 GB |
| 4 bits (UD-Q4_K_XL) | 111 GB |
| 2 bits (UD-Q2_K_XL) | 78,9 GB |
| 1 bit (UD-IQ1_S), el más pequeño | 72,5 GB |

Tamaños de la [página de Unsloth](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF). Parte de cada archivo es la tabla de consulta, que llama.cpp puede dejar en el SSD y leer cuando la necesita. Eso ahorra algo de memoria, pero no lo bastante para un PC de 64 GB.

## Lo que publican sus dueños

| Equipo | Configuración | Escribe (tokens/s) | Fuente |
| --- | --- | --- | --- |
| AMD Strix Halo, 128 GB | Vulkan, con cabeza de borrador | **30–58** | [GitHub](https://github.com/drluoto/flash-next-strix-halo) |
| AMD Strix Halo, 128 GB | archivo de 91 GB, contexto de 262K | **56** | [GitHub](https://github.com/julianmb/haloq38flash) |
| AMD Strix Halo, 128 GB | motor de la comunidad | **unos 47** en código, 36 en texto | [wpnews](https://wpnews.pro/news/looped-qwen3-8-flash-next-running-on-strix-halo-gfx1151-with-strata-47-tok-s) |
| AMD Strix Halo, 128 GB | EngramHalo.cpp | **38** | [Sleeping Robots](https://sleepingrobots.com/dreams/engramhalo-qwen38-flash-next-strix-halo/) |

Las cifras más altas salen de trucos que adivinan varias palabras por adelantado (cabezas de borrador, predicción de varios tokens). Ayudan sobre todo con texto predecible como el código. Sin ellos se han publicado unos 17 tokens por segundo en los mismos equipos.

## Qué usar en un PC normal

| Tu PC | Prueba |
| --- | --- |
| Tarjeta de 8 GB + 32 GB de RAM | [Qwen4 35B-A3B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b): unos 30 tokens por segundo |
| Tarjeta de 12 GB | Qwen4 35B-A3B, o [Inkling 2 Mini](https://blog.greencube.app/blog/es/requisitos-inkling-2-mini) a 2 bits |
| Tarjeta de 16–24 GB | [Qwen3.8-27B](https://blog.greencube.app/blog/es/requisitos-qwen3-8-27b) |
| Portátil de 8–16 GB | Un modelo pequeño como [Gemma 4](https://blog.greencube.app/blog/es/requisitos-gemma-4) |

Todos los modelos abiertos que caben en un PC doméstico, con lo listos que son y la memoria que necesitan, están en el [Local AI Index](https://greencube.app/local-ai-index/models).

## FAQ

### ¿Cuánta RAM necesita Qwen3.8 Flash Next?

En la práctica, unos 128 GB. Hasta el archivo más pequeño (1 bit, UD-IQ1_S) ocupa 72,5 GB y el de 4 bits 111 GB, así que sus dueños lo ejecutan en equipos de 128 GB como los mini PC AMD Strix Halo o los Mac de 128 GB.

### ¿Funciona Qwen3.8 Flash Next en un PC gaming?

En uno normal, no. Un PC gaming con una tarjeta de 16 o 24 GB y de 32 a 64 GB de RAM no puede cargar ni el archivo más pequeño. Para esos PC, Qwen4 35B-A3B o Qwen3.8-27B son las opciones realistas.

### ¿Qué velocidad tiene Qwen3.8 Flash Next en Strix Halo?

Sus dueños publican de 30 a 58 tokens por segundo en equipos Strix Halo de 128 GB, con trucos de velocidad como cabezas de borrador y predicción de varios tokens. Sin ellos se han publicado unos 17 tokens por segundo.

### ¿Cuántos parámetros tiene Qwen3.8 Flash Next?

Su ficha indica 125.000 millones de parámetros con 6.000 millones activos por palabra, más una tabla de consulta de 51.000 millones y una capa de predicción de 4.000 millones: unos 180.000 millones en disco. Cada palabra usa 10 de sus 512 expertos más uno compartido.

### ¿Se puede usar Qwen3.8 Flash Next comercialmente?

Se publica con la Qwen Community License 1.0, no con Apache 2.0 como Qwen3.8-27B. Lee la licencia antes de usarlo en un producto.
