# Ollama models (December 2026): which one to run on your PC

> The most popular Ollama models right now, their download sizes, and which one fits a PC with 8 or 16 GB of RAM or a 6 to 24 GB graphics card. Plus the tags that don't run on your PC at all.

Canonical: https://blog.greencube.app/blog/ollama-models  
Published: 2026-12-11  
Author: Hector Gras

- Pick the biggest Ollama model whose download fits in your graphics card's memory with about 1.5 GB to spare. Without a graphics card, it has to fit in your RAM, and smaller runs faster.
- For most PCs that means a 4B to 8B model (2.5 to 5 GB), a 12B to 14B model on a 12 GB card, and 26B to 31B on a 24 GB card.
- Tags ending in -cloud don't run on your PC: they run on Ollama's servers.
- Don't want to compare tags and gigabytes? [GreenCube](https://greencube.app/) picks a model that fits your PC by itself, and can use the ones you already pulled with Ollama.

Every model name, size and download count below comes from [Ollama's library](https://ollama.com/library), read on 11 December 2026. Sizes are what you download, and what has to fit in memory.

## The most popular Ollama models right now

These are the top of Ollama's library, sorted by popular. Several are old favourites; among the newest are Gemma 4, Qwen 3.5 and Qwen 4.

| Model | Sizes you can pull | Good for | Downloads |
| --- | --- | --- | --- |
| llama3.1 | 8b 4.9 GB, 70b 43 GB, 405b 243 GB | General chat, tools | 121.8M |
| deepseek-r1 | 1.5b 1.1 GB, 7b 4.7 GB, 8b 5.2 GB, 14b 9.0 GB, 32b 20 GB, 70b 43 GB | Thinking step by step | 95.9M |
| llama3.2 | 1b 1.3 GB, 3b 2.0 GB | Small, older PCs | 89.5M |
| qwen2.5 | 0.5b 398 MB up to 72b 47 GB | General chat, tools | 49.9M |
| qwen3 | 0.6b 523 MB, 4b 2.5 GB, 8b 5.2 GB, 14b 9.3 GB, 30b 19 GB, 32b 20 GB | Chat, thinking, tools | 46.7M |
| gemma3 | 1b 806 MB, 4b 3.4 GB, 12b 8.2 GB, 27b 17 GB | Chat, reads pictures | 42.5M |
| mistral | 7b 4.4 GB | General chat, tools | 34.5M |
| gemma4 | e2b 4.6–7.5 GB, e4b 6.6–9.5 GB, 12b 7.7–8.0 GB, 26b 16–19 GB, 31b 19–20 GB | Chat, pictures, thinking, tools | 31M |
| qwen3.5 | 0.8b 1.2 GB up to 122b 81 GB; 9b 6.6–7.6 GB | Chat, pictures, thinking, tools | 29.2M |
| gpt-oss | 20b 14 GB, 120b 65 GB | Thinking, tools (OpenAI's open-weight model) | 16.5M |

Two more you'll see: nomic-embed-text (274 MB, 100.7M downloads) isn't a chat model at all. It turns text into numbers so an app can search your documents. And qwen4, the newest big release, comes as a 35B model of about 36–37 GB, too large for a single gaming card; our [Qwen 4 35B requirements](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements) page covers what it needs.

## Which Ollama model fits your PC

The rule from our own speed tests: the download plus about 1.5 GB for the conversation has to fit in your graphics card's memory. If part of the model spills into normal RAM, it still works, but much slower. The reasoning and our measured speeds are in [Best local AI model for your PC](https://blog.greencube.app/blog/best-local-ai-models).

| Your PC | Download size that fits | Ollama models to try |
| --- | --- | --- |
| 8 GB RAM, no graphics card | About 1–3 GB | llama3.2 (2.0 GB), qwen3:4b (2.5 GB), gemma3:1b (806 MB) on older PCs |
| 16 GB RAM, no graphics card | About 2.5–5 GB for usable speed | qwen3:4b, qwen3:8b (5.2 GB), deepseek-r1:8b (5.2 GB) |
| 6 GB graphics card | About 4.5 GB | qwen3:4b, llama3.2, mistral (4.4 GB, tight) |
| 8 GB graphics card | About 6.5 GB | qwen3:8b, deepseek-r1:8b, llama3.1 (4.9 GB), gemma4:e2b (4.6 GB version) |
| 12 GB graphics card | About 10.5 GB | gemma4:12b (7.7–8.0 GB), qwen3:14b (9.3 GB), phi4 (9.1 GB), deepseek-r1:14b (9.0 GB) |
| 16 GB graphics card | About 14.5 GB | gpt-oss:20b (14 GB, tight), gemma4:12b with room for long chats |
| 24 GB graphics card | About 22 GB | gemma4:26b (16–19 GB), gemma4:31b (19–20 GB), qwen3-coder:30b (19 GB), qwen3:30b (19 GB) |

Not sure how much memory your graphics card has? Type it into [our "Can my PC run AI?" checker](https://blog.greencube.app/blog/can-my-pc-run-ai#checker), or read [how much VRAM you need for AI](https://blog.greencube.app/blog/how-much-vram-for-ai).

Ollama itself gives one hardware line worth knowing: its gpt-oss page says the 20b model runs on systems with as little as 16 GB of memory, and the 120b model fits on a single 80 GB graphics card.

## Which Ollama model for what

- **Everyday chat and writing:** qwen3:8b or gemma4:12b, depending on your card.
- **Reading pictures and screenshots:** gemma4, gemma3 or qwen3.5. The library marks them with "vision".
- **Code:** qwen3-coder:30b on a 24 GB card. The bigger qwen3-coder (480b, 290 GB) needs at least 250 GB of memory, by Ollama's own page.
- **Working through a problem step by step:** deepseek-r1, qwen3 or gpt-oss, marked "thinking".
- **Searching your own documents:** nomic-embed-text, alongside a chat model, in an app that supports it.

## Tags that don't run on your PC

Some tags in the library end in `-cloud`, like `gpt-oss:20b-cloud` or `gemma4:31b-cloud`. Those run on Ollama's servers, not on your computer: your messages leave your PC and they stop working offline. Ollama's "popular" search page now puts many cloud models at the top, such as deepseek-v4.1-flash: its only local download is 511 GB, so in practice it runs through the cloud tag. If you chose Ollama for privacy, stick to tags with a size in gigabytes.

## How to run an Ollama model

Once Ollama is installed, open a terminal and type `ollama run` followed by the model and tag, for example `ollama run qwen3:8b`. It downloads the model the first time and then starts a chat. `ollama list` shows what you've downloaded, and `ollama rm` with a name deletes one to free space. If you'd rather click than type, [LM Studio is the app-style alternative](https://blog.greencube.app/blog/ollama-vs-lm-studio).

## If you'd rather not choose at all

Ollama is free, open-source and very good if you enjoy picking models. If you just want a private assistant that works, [GreenCube](https://greencube.app/) does the choosing: it looks at your PC, downloads a model that fits and sets it up, and it can also use the models you already pulled with Ollama, LM Studio, Jan or GPT4All. It runs on Windows, works without internet, and costs 19.99 euros once. The full comparison is in [Ollama vs GreenCube](https://blog.greencube.app/blog/ollama-vs-greencube).

## FAQ

### What is the best Ollama model?

The biggest one that fits in your graphics card's memory with about 1.5 GB to spare. On an 8 GB card that's an 8B-class model like qwen3:8b (5.2 GB); on a 12 GB card a 12B to 14B model like gemma4:12b; on a 24 GB card a 26B to 31B model like gemma4:26b.

### Which Ollama model for 8 GB of RAM?

A small one around 2 to 3 GB, like llama3.2 (2.0 GB) or qwen3:4b (2.5 GB). Without a graphics card it runs on the processor, so smaller is faster. Close other apps first.

### Which Ollama model for 16 GB of RAM?

A 4 to 8B model of about 2.5 to 5 GB runs comfortably, like qwen3:4b or qwen3:8b. Ollama says gpt-oss:20b (14 GB) runs on systems with as little as 16 GB of memory, but without a graphics card it will be slow.

### Which Ollama model is best for coding?

On a 24 GB card, qwen3-coder:30b (19 GB) is built for code. On smaller cards, a general model with tools, like qwen3:8b or gemma4:12b, handles everyday code questions.

### Do Ollama cloud models run on my PC?

No. Tags ending in -cloud, like gpt-oss:20b-cloud or gemma4:31b-cloud, run on Ollama's servers. Your messages leave your PC, and they don't work offline.

### Is there an easier way than choosing an Ollama model?

Yes. GreenCube picks a model that fits your PC by itself and sets it up, so you don't choose tags or sizes. It can also use models you already downloaded with Ollama. It costs 19.99 euros once, on Windows, while Ollama itself is free.
