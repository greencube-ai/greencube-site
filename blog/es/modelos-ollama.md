# Modelos de Ollama (diciembre 2026): cuál usar en tu PC

> Los modelos de Ollama más usados ahora, cuánto ocupan y cuál cabe en un PC con 8 o 16 GB de RAM o una gráfica de 6 a 24 GB. Y las etiquetas que ni siquiera funcionan en tu PC.

Canonical: https://blog.greencube.app/blog/es/modelos-ollama  
Published: 2026-12-11  
Author: Hector Gras

- Elige el modelo de Ollama más grande cuya descarga quepa en la memoria de tu tarjeta gráfica con unos 1,5 GB de margen. Sin tarjeta gráfica tiene que caber en tu RAM, y cuanto más pequeño, más rápido.
- En la mayoría de PCs eso es un modelo de 4B a 8B (2,5 a 5 GB), uno de 12B a 14B con una gráfica de 12 GB, y de 26B a 31B con una de 24 GB.
- Las etiquetas que terminan en -cloud no funcionan en tu PC: funcionan en los servidores de Ollama.
- ¿No quieres comparar etiquetas y gigas? [GreenCube](https://greencube.app/es/) elige solo un modelo que cabe en tu PC, y puede usar los que ya descargaste con Ollama.

Todos los nombres, tamaños y descargas de los modelos salen de la [biblioteca de Ollama](https://ollama.com/library), consultada el 11 de diciembre de 2026. Los tamaños son lo que descargas, y lo que tiene que caber en memoria.

## Los modelos de Ollama más usados ahora

Son los primeros de la biblioteca de Ollama ordenada por popularidad. Varios son clásicos de hace tiempo; entre los más nuevos están Gemma 4, Qwen 3.5 y Qwen 4.

| Modelo | Tamaños que puedes descargar | Para qué sirve | Descargas |
| --- | --- | --- | --- |
| llama3.1 | 8b 4,9 GB, 70b 43 GB, 405b 243 GB | Chat general, herramientas | 121,8 M |
| deepseek-r1 | 1.5b 1,1 GB, 7b 4,7 GB, 8b 5,2 GB, 14b 9,0 GB, 32b 20 GB, 70b 43 GB | Razonar paso a paso | 95,9 M |
| llama3.2 | 1b 1,3 GB, 3b 2,0 GB | Pequeño, PCs antiguos | 89,5 M |
| qwen2.5 | de 0.5b 398 MB a 72b 47 GB | Chat general, herramientas | 49,9 M |
| qwen3 | 0.6b 523 MB, 4b 2,5 GB, 8b 5,2 GB, 14b 9,3 GB, 30b 19 GB, 32b 20 GB | Chat, razonar, herramientas | 46,7 M |
| gemma3 | 1b 806 MB, 4b 3,4 GB, 12b 8,2 GB, 27b 17 GB | Chat, lee imágenes | 42,5 M |
| mistral | 7b 4,4 GB | Chat general, herramientas | 34,5 M |
| gemma4 | e2b 4,6–7,5 GB, e4b 6,6–9,5 GB, 12b 7,7–8,0 GB, 26b 16–19 GB, 31b 19–20 GB | Chat, imágenes, razonar, herramientas | 31 M |
| qwen3.5 | de 0.8b 1,2 GB a 122b 81 GB; 9b 6,6–7,6 GB | Chat, imágenes, razonar, herramientas | 29,2 M |
| gpt-oss | 20b 14 GB, 120b 65 GB | Razonar, herramientas (el modelo de pesos abiertos de OpenAI) | 16,5 M |

Hay dos más que verás. nomic-embed-text (274 MB, 100,7 M descargas) no es un modelo para chatear: convierte texto en números para que una aplicación busque en tus documentos. Y qwen4, el lanzamiento grande más reciente, viene como un modelo de 35B de unos 36–37 GB, demasiado para una sola tarjeta gráfica de gaming; en [requisitos de Qwen 4 35B](https://blog.greencube.app/blog/es/requisitos-qwen4-35b-a3b) explicamos qué necesita.

## Qué modelo de Ollama cabe en tu PC

La regla de nuestras propias pruebas de velocidad: la descarga más unos 1,5 GB para la conversación tiene que caber en la memoria de tu tarjeta gráfica. Si parte del modelo se va a la RAM normal, sigue funcionando, pero mucho más lento. El porqué y las velocidades que medimos están en [el mejor modelo de IA local para tu PC](https://blog.greencube.app/blog/es/mejor-modelo-ia-local).

| Tu PC | Tamaño de descarga que cabe | Modelos de Ollama para probar |
| --- | --- | --- |
| 8 GB de RAM, sin tarjeta gráfica | Unos 1–3 GB | llama3.2 (2,0 GB), qwen3:4b (2,5 GB), gemma3:1b (806 MB) en PCs antiguos |
| 16 GB de RAM, sin tarjeta gráfica | Unos 2,5–5 GB para que vaya fluido | qwen3:4b, qwen3:8b (5,2 GB), deepseek-r1:8b (5,2 GB) |
| Gráfica de 6 GB | Unos 4,5 GB | qwen3:4b, llama3.2, mistral (4,4 GB, justo) |
| Gráfica de 8 GB | Unos 6,5 GB | qwen3:8b, deepseek-r1:8b, llama3.1 (4,9 GB), gemma4:e2b (la versión de 4,6 GB) |
| Gráfica de 12 GB | Unos 10,5 GB | gemma4:12b (7,7–8,0 GB), qwen3:14b (9,3 GB), phi4 (9,1 GB), deepseek-r1:14b (9,0 GB) |
| Gráfica de 16 GB | Unos 14,5 GB | gpt-oss:20b (14 GB, justo), gemma4:12b con sitio para chats largos |
| Gráfica de 24 GB | Unos 22 GB | gemma4:26b (16–19 GB), gemma4:31b (19–20 GB), qwen3-coder:30b (19 GB), qwen3:30b (19 GB) |

¿No sabes cuánta memoria tiene tu gráfica? Escríbela en [nuestro comprobador "¿Puede mi PC con la IA?"](https://blog.greencube.app/blog/es/ia-en-mi-pc#checker), o lee [cuánta VRAM necesitas para la IA](https://blog.greencube.app/blog/es/cuanta-vram-para-ia).

Ollama da un dato de hardware que conviene saber: en su página de gpt-oss dice que el modelo 20b funciona en equipos con solo 16 GB de memoria, y que el 120b cabe en una sola tarjeta gráfica de 80 GB.

## Qué modelo de Ollama para cada cosa

- **Chatear y escribir:** qwen3:8b o gemma4:12b, según tu gráfica.
- **Leer imágenes y capturas de pantalla:** gemma4, gemma3 o qwen3.5. La biblioteca los marca con "vision".
- **Programar:** qwen3-coder:30b en una gráfica de 24 GB. El qwen3-coder grande (480b, 290 GB) necesita al menos 250 GB de memoria, según la propia página de Ollama.
- **Resolver un problema paso a paso:** deepseek-r1, qwen3 o gpt-oss, marcados como "thinking".
- **Buscar en tus propios documentos:** nomic-embed-text, junto a un modelo de chat, en una aplicación que lo admita.

## Etiquetas que no funcionan en tu PC

Algunas etiquetas de la biblioteca terminan en `-cloud`, como `gpt-oss:20b-cloud` o `gemma4:31b-cloud`. Esas funcionan en los servidores de Ollama, no en tu ordenador: tus mensajes salen de tu PC y dejan de funcionar sin internet. La página de búsqueda "popular" de Ollama pone ahora muchos modelos en la nube arriba del todo, como deepseek-v4.1-flash: su única descarga local ocupa 511 GB, así que en la práctica se usa con la etiqueta cloud. Si elegiste Ollama por privacidad, quédate con las etiquetas que tienen un tamaño en gigas.

## Cómo usar un modelo de Ollama

Con Ollama instalado, abre una terminal y escribe `ollama run` seguido del modelo y la etiqueta, por ejemplo `ollama run qwen3:8b`. La primera vez descarga el modelo y luego abre un chat. `ollama list` muestra lo que has descargado, y `ollama rm` con un nombre borra uno para liberar espacio. Si prefieres hacer clic en vez de escribir, [LM Studio es la alternativa con ventanas](https://blog.greencube.app/blog/es/ollama-vs-lm-studio).

## Si prefieres no elegir

Ollama es gratis, de código abierto y muy bueno si te gusta elegir modelos. Si solo quieres un asistente privado que funcione, [GreenCube](https://greencube.app/es/) elige por ti: mira tu PC, descarga un modelo que cabe y lo deja listo, y también puede usar los modelos que ya descargaste con Ollama, LM Studio, Jan o GPT4All. Funciona en Windows, sin internet, y cuesta 19,99 euros una sola vez. La comparación completa está en [Ollama vs GreenCube](https://blog.greencube.app/blog/es/ollama-vs-greencube).

## FAQ

### ¿Cuál es el mejor modelo de Ollama?

El más grande que quepa en la memoria de tu tarjeta gráfica con unos 1,5 GB de margen. En una gráfica de 8 GB, un modelo de tipo 8B como qwen3:8b (5,2 GB); en una de 12 GB, uno de 12B a 14B como gemma4:12b; en una de 24 GB, uno de 26B a 31B como gemma4:26b.

### ¿Qué modelo de Ollama para 8 GB de RAM?

Uno pequeño de unos 2 a 3 GB, como llama3.2 (2,0 GB) o qwen3:4b (2,5 GB). Sin tarjeta gráfica funciona con el procesador, así que cuanto más pequeño, más rápido. Cierra antes las demás aplicaciones.

### ¿Qué modelo de Ollama para 16 GB de RAM?

Un modelo de 4B a 8B, de unos 2,5 a 5 GB, va bien, como qwen3:4b o qwen3:8b. Ollama dice que gpt-oss:20b (14 GB) funciona en equipos con solo 16 GB de memoria, pero sin tarjeta gráfica irá lento.

### ¿Qué modelo de Ollama es mejor para programar?

En una gráfica de 24 GB, qwen3-coder:30b (19 GB) está hecho para código. En gráficas más pequeñas, un modelo general con herramientas, como qwen3:8b o gemma4:12b, resuelve las dudas de código del día a día.

### ¿Los modelos cloud de Ollama funcionan en mi PC?

No. Las etiquetas que terminan en -cloud, como gpt-oss:20b-cloud o gemma4:31b-cloud, funcionan en los servidores de Ollama. Tus mensajes salen de tu PC y no funcionan sin internet.

### ¿Hay una forma más fácil que elegir un modelo de Ollama?

Sí. GreenCube elige solo un modelo que cabe en tu PC y lo deja listo, así que no tienes que elegir etiquetas ni tamaños. También puede usar los modelos que ya descargaste con Ollama. Cuesta 19,99 euros una sola vez, en Windows, mientras que Ollama es gratis.
