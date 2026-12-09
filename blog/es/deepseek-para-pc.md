# ¿Hay una app de DeepSeek para PC? Lo que ofrece DeepSeek en Windows y Mac (2026)

> La app de chat de DeepSeek solo existe para el móvil. En el PC se chatea en el navegador, y la única descarga para escritorio en la web de DeepSeek es DeepSeek Harness, una app de agentes que necesita una clave de API de pago. Qué hace cada opción, cómo evitar instaladores falsos y cómo usar DeepSeek sin internet en tu propio PC.

Canonical: https://blog.greencube.app/blog/es/deepseek-para-pc  
Published: 2026-12-09  
Author: Hector Gras

- La app de chat de DeepSeek solo existe para el móvil (iPhone y Android). En un PC con Windows o en un Mac, se chatea en el navegador, en chat.deepseek.com.
- La única descarga para escritorio en la web de DeepSeek es DeepSeek Harness, una app de agentes de código abierto para Windows y Mac con chip de Apple. Necesita una clave de la API de DeepSeek, que se cobra por uso.
- Han circulado instaladores falsos de "DeepSeek para Windows" con malware. Descarga solo desde deepseek.com y el GitHub de DeepSeek.
- ¿Quieres DeepSeek en tu PC, sin internet y sin cuota? El pequeño DeepSeek R1 funciona con una tarjeta gráfica de 8 GB. [GreenCube](https://greencube.app/es/) es un asistente de IA local que ejecuta la IA en tu propio PC de la misma forma.

Todo lo que cuenta esta página sobre las apps de DeepSeek sale de su página de descargas, su página de DeepSeek Harness y la guía de Harness, consultadas el 9 de diciembre de 2026.

## Lo que ofrece DeepSeek en cada dispositivo

| Opción | Dónde funciona | Precio | Para qué sirve |
| --- | --- | --- | --- |
| App de DeepSeek | Solo iPhone y Android | Gratis | Chatear, en el móvil |
| chat.deepseek.com | Cualquier navegador, en cualquier PC o Mac | Gratis, con cuota diaria desde noviembre de 2026 | Chatear, en el ordenador |
| DeepSeek Harness | Windows (64 bits) y Mac con chip de Apple (macOS 13 o posterior) | Descarga gratis; pagas la API que usa | Un agente que trabaja con tus archivos, documentos, datos y código |
| API de DeepSeek | Dentro de otras apps, con una clave | Pago por uso | Desarrolladores, y apps que aceptan una clave de API |

Fuentes: [la página de descargas de DeepSeek](https://www.deepseek.com/en/download/) y [la de DeepSeek Harness](https://www.deepseek.com/en/harness/). Así que si buscas "DeepSeek para PC" y quieres el chat que conoces del móvil, la respuesta es la web, no una descarga. Los límites de la web (una cuota diaria, un tope para los mensajes largos y una regla de 7 días para los chats antiguos) están en [límite de DeepSeek gratis](https://blog.greencube.app/blog/es/limite-deepseek-gratis).

## DeepSeek Harness, la única app de escritorio

DeepSeek Harness es de código abierto y está en versión preliminar. DeepSeek lo presenta como un agente que puede ordenar archivos, analizar datos, redactar documentos y crear presentaciones, explorar código, arreglar errores y pasar pruebas, buscar datos y citar fuentes, y ejecutar scripts en segundo plano. Le das una carpeta para trabajar, te pide permiso antes de las acciones que lo necesitan y los plugins le añaden funciones. Funciona como app de escritorio o como una página web que se arranca desde la línea de comandos ([DeepSeek](https://www.deepseek.com/en/harness/)).

La pega es cómo se paga la IA. Harness no trae un modelo gratis: en sus ajustes pones una clave de la API de DeepSeek, y su guía dice que también funciona con otros proveedores y con cualquier servicio compatible ([guía de Harness](https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart)). Con una clave de DeepSeek, cada palabra que el modelo lee y escribe se cobra a precio de API: 0,30 dólares por millón de tokens leídos y 1,20 por millón escritos con V4.1 Flash en hora punta, la mitad fuera de punta ([precios de DeepSeek](https://api-docs.deepseek.com/quick_start/pricing), consultados el 9 de diciembre de 2026). Los agentes leen mucho, archivos incluidos, así que una tarea larga cuesta más que un chat.

Dos cosas más. El modelo funciona en los servidores de DeepSeek, así que Harness necesita internet, y cuando lee uno de tus archivos, su contenido va a esos servidores. Y es una versión preliminar: DeepSeek dice que publica novedades a menudo, así que cuenta con cambios.

## Cuidado con los instaladores falsos de DeepSeek

La fama de DeepSeek, y la falta de una app de chat para Windows, les dieron una oportunidad a los delincuentes. En marzo de 2025, Kaspersky describió webs falsas de DeepSeek, promocionadas con publicaciones en X, cuyos botones de "descarga" instalaban malware que abría el PC a los atacantes en vez de instalar un cliente de DeepSeek ([Kaspersky](https://www.kaspersky.com/blog/trojans-disguised-as-deepseek-grok-clients/53116/)).

Las fuentes seguras son pocas: deepseek.com, cuyos instaladores de escritorio y de Android salen de download.deepseek.com; el código de DeepSeek en github.com/deepseek-ai; y las apps del móvil en la App Store de Apple y en Google Play, publicadas por la propia DeepSeek. Cualquier otra cosa que se llame "DeepSeek para Windows" o "cliente de escritorio de DeepSeek" no es oficial, por muy oficial que parezca.

## DeepSeek en tu propio PC, sin internet

Hay una forma de tener DeepSeek de verdad en tu ordenador: sus modelos son abiertos y con licencia MIT, así que puedes descargar uno y ejecutarlo en local. Una vez descargado funciona sin internet, nada de lo que escribes sale de tu PC y no hay cuota, porque nadie está pagando servidores.

Lo que cabe depende de tu PC. El pequeño DeepSeek R1 8B es una descarga de 5,2 GB que cabe en una tarjeta gráfica de 8 GB o en 16 GB de RAM; piensa en voz alta antes de responder y brilla en matemáticas y lógica. Los DeepSeek V4 completos son mucho más grandes y necesitan unos 128 GB de memoria. Los tamaños, y las velocidades que publican sus dueños, están en [requisitos de DeepSeek](https://blog.greencube.app/blog/es/requisitos-deepseek).

Para ejecutarlo necesitas una app que ejecute modelos en local. Ollama y LM Studio son gratis y te dejan elegir DeepSeek R1 de una lista. [GreenCube](https://greencube.app/es/) es un asistente de IA local que lo configura por ti: elige el modelo que cabe en tu PC, funciona sin internet después de una descarga y cuesta 19,99 € una vez. En todos los casos lo que pierdes es lo mismo, dicho claro: un modelo que cabe en un PC normal es mucho más pequeño que el DeepSeek de la web, así que no llegará a su nivel en las preguntas más difíciles. Más opciones sin límites en [IA sin límites](https://blog.greencube.app/blog/es/ia-sin-limites).

## ¿Cuál te conviene?

Para el chat de DeepSeek que conoces del móvil, en el ordenador, usa la web y ten en cuenta su cuota diaria. Si quieres un asistente que trabaje con tus archivos y no te importa pagar por uso, DeepSeek Harness es la opción oficial de escritorio. Si lo que quieres es una IA que viva en tu PC, funcione sin internet y deje tus chats para ti, ejecuta un modelo en local.

La privacidad también cuenta. En la web y la app del móvil gratis, DeepSeek puede usar tus chats para mejorar sus modelos salvo que desactives "Improve the model for everyone" (Mejorar el modelo para todos), y guarda los datos personales en China ([Condiciones de uso](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html), [Política de privacidad](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)). Un modelo en tu propio PC no tiene nada que desactivar.

## FAQ

### ¿Hay una app de DeepSeek para Windows?

Para chatear, no. La app de chat de DeepSeek solo existe para iPhone y Android; en un PC con Windows se chatea en chat.deepseek.com, desde el navegador. La única descarga para Windows en la web de DeepSeek es DeepSeek Harness, una app de agentes de código abierto, en versión preliminar, que necesita una clave de la API de DeepSeek, que se cobra por uso.

### ¿Qué es DeepSeek Harness?

Una app de agentes de código abierto de DeepSeek para Windows (64 bits) y Mac con chip de Apple. Puede ordenar y editar archivos de una carpeta que elijas, analizar datos, redactar documentos y presentaciones, ejecutar comandos y trabajar con código, y se amplía con plugins. No es gratis de usar: le pones una clave de la API de DeepSeek, o de otro proveedor de IA, y pagas por lo que el modelo lee y escribe.

### ¿La app de escritorio de DeepSeek es gratis?

La descarga es gratis, pero DeepSeek Harness funciona con una clave de la API de DeepSeek, y la API se cobra por uso. La forma gratis de usar DeepSeek en un PC es la web, que desde noviembre de 2026 tiene una cuota diaria.

### ¿Cómo distingo una app falsa de DeepSeek?

Descarga solo desde deepseek.com, cuyos instaladores salen de download.deepseek.com, y desde el GitHub de DeepSeek (github.com/deepseek-ai). En 2025, Kaspersky encontró webs falsas de DeepSeek que ofrecían un cliente para Windows y en su lugar instalaban malware.

### ¿Puedo usar DeepSeek sin internet en mi PC?

Sí, con sus modelos abiertos. El pequeño DeepSeek R1 8B es una descarga de 5,2 GB que cabe en una tarjeta gráfica de 8 GB o en 16 GB de RAM, y una vez descargado no necesita internet. Los DeepSeek V4 completos necesitan unos 128 GB de memoria. Apps como Ollama y LM Studio los ejecutan; GreenCube es un asistente de IA local que ejecuta la IA en tu propio PC sin nada que configurar.
