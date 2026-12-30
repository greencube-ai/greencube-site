# Límite de DeepSeek gratis: la cuota diaria, el tope de 40.000 caracteres y la regla de los 7 días

> El chat gratis de DeepSeek tiene sus primeros límites desde noviembre de 2026: una cuota diaria que nadie ha publicado, un tope de unos 40.000 caracteres por mensaje y chats largos que se bloquean a los 7 días. Qué significa cada uno, cuándo se reinicia y qué hacer.

Canonical: https://blog.greencube.app/blog/es/limite-deepseek-gratis  
Published: 2026-12-09  
Author: Hector Gras

- El chat de DeepSeek sigue siendo gratis, pero desde el 15-16 de noviembre de 2026 los usuarios chocan con una cuota diaria. DeepSeek no ha publicado de cuánto es ni ha dicho si la quitará.
- A la vez llegaron dos reglas más: un mensaje no puede pasar de unos 40.000 caracteres, y los chats largos que llevan 7 días parados ya no se pueden continuar.
- No hay plan de pago para quitar la cuota. La única vía de pago es la API de DeepSeek, que se cobra por uso.
- ¿Otra vez bloqueado hasta mañana? Un modelo de DeepSeek en tu propio PC no tiene cuota: el pequeño R1 cabe en una tarjeta gráfica de 8 GB. [GreenCube](https://greencube.app/es/) ejecuta modelos de IA en tu propio PC de la misma forma.

[IA sin límites: cuál no limita mensajes, archivos ni imágenes](https://blog.greencube.app/blog/es/ia-sin-limites)

DeepSeek no ha anunciado ninguno de estos límites, así que esta página junta lo que han contado los usuarios y la prensa, lo que dicen las propias páginas de DeepSeek y una prueba de una web independiente. Todo se consultó el 9 de diciembre de 2026 y está enlazado donde se usa.

## Los tres límites que llegaron en noviembre

El fin de semana del 15-16 de noviembre de 2026, quienes usan la app y la web de DeepSeek empezaron a chocar con tres muros a la vez. Según [Sixth Tone](https://www.sixthtone.com/news/1019284), era la primera vez que DeepSeek limitaba su chat gratis desde su lanzamiento en enero de 2025.

| Límite | Lo que ven los usuarios | ¿Lo ha publicado DeepSeek? |
| --- | --- | --- |
| Cuota diaria | "Servidor ocupado, cuota de uso alcanzada", con la hora de reinicio del día siguiente. Se bloquea toda la cuenta, también los chats nuevos | No. Nadie sabe la cifra |
| Largo del mensaje | Un error cuando un mensaje pasa de unos 40.000 caracteres chinos | No |
| Chats antiguos | Los chats largos que llevan 7 días parados (72 horas para algunos usuarios) no se pueden continuar: empieza uno nuevo o expórtalo | Solo como aviso dentro de la app |

La cuota se reinicia a la 01:00 hora de Pekín, según las capturas que han publicado los usuarios ([AFeng Blog](https://afengblog.com/en/blog/deepseek-compute-shortage-chat-quota-kv-cache.html)). Son las 17:00 UTC: las 18:00 en España en invierno. No se sabe cuánto puedes usar antes de que se bloquee: algunos usuarios cuentan que la agotaron en menos de dos horas.

La web independiente [OneHuman](https://onehuman.io/news/deepseek-free-chat-daily-limit-december-2026) revisó las páginas de DeepSeek el 2 de diciembre: sus Condiciones de uso (actualizadas el 27 de marzo de 2026) no mencionan ninguna cuota, ningún tope de longitud ni ninguna regla de caducidad, y DeepSeek no ha hecho ninguna declaración. En la misma prueba, la web aceptó un mensaje en inglés de 46.000 caracteres y convirtió un texto chino de 45.000 en un archivo adjunto, así que el tope no se aplica igual en todos los casos.

## Por qué lo ha hecho DeepSeek

Los avisos culpan a la capacidad de cálculo: los servidores están ocupados, o "no hay suficiente capacidad". Los datos lo respaldan. La página de estado de DeepSeek registraba 57 caídas o ralentizaciones en 2026 a mediados de noviembre, con caídas globales largas más frecuentes desde octubre ([Sixth Tone](https://www.sixthtone.com/news/1019284)), y uno de sus modelos era el más usado en OpenRouter, una web que los desarrolladores usan para acceder a muchos modelos de IA, la semana antes de que llegaran los límites.

La regla de los 7 días tiene una razón técnica. Para responder rápido en un chat largo, DeepSeek guarda una copia de trabajo de la conversación. [AFeng Blog](https://afengblog.com/en/blog/deepseek-compute-shortage-chat-quota-kv-cache.html) encontró que las notas técnicas de DeepSeek borran esa copia a los 7 días en los chats y a las 72 horas en los agentes, las mismas dos cifras con las que se han encontrado los usuarios. Pasado ese tiempo, seguir el chat obliga a releerlo entero desde cero, y eso es justo lo que la nueva regla impide.

## ¿Se puede pagar para tener más?

Como particular, no. DeepSeek no tiene plan de pago para su app de chat, así que cuando llegas a la cuota no hay nada que comprar ([Sixth Tone](https://www.sixthtone.com/news/1019284)). El 14 de noviembre unos desarrolladores encontraron referencias a un "Coding Plan" en el código de la web, pero DeepSeek no lo ha anunciado.

La única vía de pago es la API, la versión de pago por uso para desarrolladores. Necesitas una app que acepte una clave de API, y pagas por cada palabra que el modelo lee y escribe. Estos son los precios de DeepSeek por millón de tokens (un token es más o menos tres cuartos de palabra):

|  | V4.1 Flash, hora punta | V4.1 Flash, fuera de punta | V4 Pro, hora punta | V4 Pro, fuera de punta |
| --- | --- | --- | --- | --- |
| Leer tu mensaje | 0,30 $ | 0,15 $ | 1,32 $ | 0,66 $ |
| Escribir la respuesta | 1,20 $ | 0,60 $ | 3,96 $ | 1,98 $ |

Las horas punta son de 01:00 a 04:00 y de 06:00 a 10:00 UTC entre semana (de 2 a 5 y de 7 a 11 de la mañana en España en invierno); el resto, fines de semana incluidos, cuesta la mitad. La primera fila es el precio cuando el texto es nuevo para el modelo; el texto que ha leído hace poco cuesta solo un 2-3 % de eso. Fuente: [la página de precios de DeepSeek](https://api-docs.deepseek.com/quick_start/pricing), consultada el 9 de diciembre de 2026. Para hacerte una idea con esos precios, mil preguntas y respuestas con Flash en hora punta (unos 2.000 tokens leídos y 1.000 escritos cada una) cuestan menos de 2 dólares. DeepSeek no publica ninguna cuota diaria para la API, solo un límite de cuántas peticiones van a la vez.

## Qué hace DeepSeek con tus chats gratis

En la app y la web gratis, DeepSeek puede usar tus mensajes para mejorar sus modelos salvo que desactives "Improve the model for everyone" (Mejorar el modelo para todos) en los ajustes ([Condiciones de uso, apartado 4.3](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html)). Su política de privacidad dice que recoge, procesa y guarda tus datos personales en la República Popular China ([Política de privacidad](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html), actualizada el 10 de febrero de 2026). Cómo lo hacen los otros grandes chatbots está en [qué IA no entrena con tus conversaciones](https://blog.greencube.app/blog/es/ia-que-no-entrena-con-tus-datos).

## Qué hacer con cada límite

**El tope de 40.000 caracteres.** Divide los textos largos en partes, o adjúntalos como archivo en vez de pegarlos: en la prueba del 2 de diciembre, la web aceptó un texto largo cuando se convirtió en adjunto.

**La regla de los 7 días.** Si un chat largo te importa, síguelo dentro de la semana o expórtalo. El propio aviso sugiere exportar el historial y empezar un chat nuevo. Pega en el nuevo un resumen corto del antiguo, no el chat entero, o chocarás con el tope de longitud.

**La cuota diaria.** Los chats largos y los textos grandes son lo que más gasta, así que empieza un chat nuevo cuando cambies de tema. Si te quedas sin cuota a menudo y quieres seguir con los modelos de DeepSeek, la API es la salida de pago.

**O usa DeepSeek en tu propio PC.** Un modelo en tu ordenador no tiene cuota, ni tope de longitud, ni caducidad, porque nadie paga servidores por cada mensaje. El pequeño DeepSeek R1 8B es una descarga de 5,2 GB que cabe en una tarjeta gráfica de 8 GB o en 16 GB de RAM; los V4 de verdad necesitan unos 128 GB de memoria. Cuál cabe en tu PC y a qué velocidad va está en [requisitos de DeepSeek](https://blog.greencube.app/blog/es/requisitos-deepseek). [GreenCube](https://greencube.app/es/) parte de la misma idea: ejecuta modelos de IA en tu propio PC, sin cuota en chats, PDF ni imágenes, y funciona sin internet después de una descarga. Lo que pierdes, dicho claro: un modelo que cabe en un PC normal es mucho más pequeño que el DeepSeek de la app, así que no llegará a su nivel en las preguntas más difíciles. Más opciones sin límites en [IA sin límites](https://blog.greencube.app/blog/es/ia-sin-limites).

DeepSeek no es el único. [ChatGPT gratis](https://blog.greencube.app/blog/es/limite-chatgpt-gratis) limita archivos e imágenes, [Gemini](https://blog.greencube.app/blog/es/limite-gemini-gratis) tiene un contador de 5 horas y un tope semanal, y Claude se reinicia cada 5 horas, también con tope semanal. Lo que distingue a DeepSeek es que no publica ninguno de sus límites y no tiene ningún plan que puedas pagar cuando llegas a ellos.

## FAQ

### ¿DeepSeek tiene un límite diario?

Sí, desde el 15-16 de noviembre de 2026. Quienes usan gratis la app y la web de DeepSeek ven un mensaje que dice que los servidores están ocupados y que se ha alcanzado la cuota de uso. DeepSeek no ha publicado de cuánto es la cuota; algunos usuarios cuentan que la agotaron en menos de dos horas.

### ¿Cuándo se reinicia el límite de DeepSeek?

Según las capturas que han publicado los usuarios, a la 01:00 hora de Pekín, que son las 17:00 UTC: las 18:00 en España en invierno. Hasta entonces se bloquea toda la cuenta, también los chats nuevos.

### ¿Cuánto puede ocupar un mensaje en DeepSeek?

Los usuarios cuentan un tope de unos 40.000 caracteres chinos por mensaje en la app y la web gratis. En una prueba del 2 de diciembre pasó un mensaje en inglés de 46.000 caracteres, y la web convirtió un texto chino largo en un archivo adjunto y lo aceptó, así que adjuntar el texto como archivo puede servir para saltárselo.

### ¿Por qué no puedo seguir un chat antiguo de DeepSeek?

Desde mediados de noviembre, los chats largos que llevan 7 días sin tocarse no se pueden continuar: DeepSeek muestra un aviso que dice que, por falta de capacidad de cálculo, empieces un chat nuevo o exportes tu historial. Algunos usuarios cuentan lo mismo con solo 72 horas.

### ¿Puedo pagar para usar más DeepSeek?

Como particular, no. DeepSeek no tiene plan de pago para su app de chat. La única opción de pago es su API, que se cobra por uso: necesitas una app que acepte una clave de API, y con DeepSeek V4.1 Flash cuesta 0,30 dólares por millón de tokens leídos (unas 750.000 palabras) en horas punta.

### ¿Hay algún DeepSeek sin límites?

Sí, el que funciona en tu propio PC. El pequeño DeepSeek R1 8B es una descarga de 5,2 GB que cabe en una tarjeta gráfica de 8 GB, y nadie cuenta tus mensajes. GreenCube ejecuta modelos de IA en tu propio PC de la misma forma: sin cuota y sin internet. La pega: los modelos que caben en un PC normal son mucho más pequeños que el DeepSeek de la app.
