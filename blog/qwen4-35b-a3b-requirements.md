# Qwen4 35B-A3B requirements: can your PC run it?

> Qwen4 35B-A3B requirements: download sizes, how much RAM and VRAM it needs, and the speeds owners report on 8 GB and 16 GB graphics cards and on Radeon built-in graphics.

Canonical: https://blog.greencube.app/blog/qwen4-35b-a3b-requirements  
Published: 2026-12-08 · Updated: 2026-12-09  
Author: Hector Gras

- Qwen4 35B-A3B is the smartest open model that fits a home PC: 24.7 on the Artificial Analysis Intelligence Index, ahead of [Qwen3.8-27B](https://blog.greencube.app/blog/qwen3-8-27b-requirements) and [Inkling 2 Mini](https://blog.greencube.app/blog/inkling-2-mini-requirements) at 20.
- You don't need a big graphics card. Only 3B of its 35B weights work on each word, so owners run it on an 8 GB card with 32 GB of RAM at about 30 tokens a second.
- The 4-bit download is about 33 GB. Plan on 32 GB of RAM plus a graphics card, or 64 GB with strong built-in graphics.
- With 16 GB of RAM or less it's a stretch: Unsloth's smallest figure is 18 GB of RAM, using its own app.

Qwen4 35B-A3B is the new mid-size model from Alibaba's Qwen team, released in early December 2026. Its official page lists 35B parameters with 3B active on each word, plus a 20B lookup table (an "n-gram embedding") and a 2B part that speeds up writing. It reads up to 1,048,576 tokens at once, understands pictures as well as text, thinks before it answers by default, and is free under the Apache 2.0 licence.

We haven't run it on our own PCs yet. The speeds below are what owners posted about their own computers, each one linked and read in the original on 8 December 2026. Settings differ from post to post, so treat each row as one person's result, not a lab test.

## Qwen4 35B-A3B requirements at a glance

| Your PC | Will it run? | Speed owners report |
| --- | --- | --- |
| 8 GB laptop | No | – |
| 16 GB of RAM, no graphics card | A stretch: Unsloth's smallest figure is 18 GB of RAM | No reports yet |
| 8 GB graphics card + 32 GB of RAM | Yes, 4-bit | **about 30** tokens a second (35 at peak) |
| 16 GB graphics card | Yes, 4-bit | **37** tokens a second |
| Radeon 780M built-in graphics + 64 GB | Yes | **about 15** tokens a second |

A token is about three quarters of a word, and most people read about 5 a second, so all of these write faster than you can read.

## Why an 8 GB card is enough

Most models have to sit entirely on the graphics card to run well: spill out of it and they get several times slower (there's more on that in [how much VRAM you need](https://blog.greencube.app/blog/how-much-vram-for-ai)). Qwen4 35B-A3B is different. It's a "mixture of experts": its official page lists 256 small expert blocks, and only 8 of them, plus one shared block, work on each word. That's the 3B active parameters.

So the graphics card can hold the parts that work on every word, and the experts can wait in normal RAM. The giant lookup table doesn't even need RAM: ggml-org's page says llama.cpp reads it from disk when it needs it. That's how an 8 GB card with 32 GB of RAM gets about 30 tokens a second from a model whose download is 33 GB.

## What owners report

| PC | Version | App | Writes (tokens/s) | Post |
| --- | --- | --- | --- | --- |
| RTX 5060 Ti (16 GB) | 4-bit (UD-Q4_K_M) | llama.cpp | **37.3** (one run, 131,000-token prompt) | [X](https://x.com/AIPracticalNote/status/2130272968446226876) |
| RTX 5060 (8 GB) + 32 GB RAM | 4-bit (Q4_K_M), a community fine-tune | llama.cpp | **30 steady, 35 peak** (128K context) | [X](https://x.com/hiwise_aigc/status/2130294794169807320) |
| Radeon 780M built-in graphics, Ryzen 9, 64 GB | not stated | Ollama | **about 15** | [X](https://x.com/7genblogger/status/2130263129858969685) |
| RTX 4050 (6 GB) | Qwen 4, size not stated, 2-bit (UD-IQ2_M) | llama.cpp | **about 25** | [X](https://x.com/davideca88/status/2130355037889065428) |
| RTX 3050 | Qwen 4, size not stated, 3-bit (UD-IQ3_XXS) | llama.cpp | **about 20** (reads about 250) | [X](https://x.com/dodecagonism/status/2130361998906921470) |

The last two posts don't say which Qwen4 they ran, so they may be a smaller version.

## What engine makers report

Some teams that make their own engines posted Qwen4 35B-A3B speeds. Their headline numbers are their own claims about their own product. The useful part is the plain llama.cpp number Atomic compares against, because that's what you get with the free standard engine.

| Graphics card | Their baseline | Their engine's claim | Post |
| --- | --- | --- | --- |
| RTX 4060 (8 GB) | 16 (plain llama.cpp) | 41.5 (Atomic Engine, 3-bit) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 3060 (12 GB) | 24.9 (plain llama.cpp) | 77.8 (Atomic Engine, 3-bit) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 4060 Ti (8 GB) | 28 (plain llama.cpp) | 74 (Atomic Engine, 3-bit) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 4070 (12 GB) | 39.1 (plain llama.cpp) | 117.3 (Atomic Engine, 3-bit) | [X](https://x.com/KOF97AI/status/2130273959417716832) |
| RTX 3060 (12 GB) + 32 GB RAM | 46 (their previous version) | 77 (Magnitude 0.3.20, 4-bit) | [X](https://x.com/tomgreenwald/status/2130096388117795168) |

## Download sizes

| Version | File size | From |
| --- | --- | --- |
| 2-bit (Q2_K) | 27.9 GB | [ggml-org](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) |
| 4-bit (Q4_K_M) | 32.9 GB | ggml-org |
| 8-bit (Q8_0) | 49 GB | ggml-org |
| Smallest, 1-bit (UD-IQ1_S) | 21.3 GB | [Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| 4-bit (UD-Q4_K_M) | 35.2 GB | Unsloth |

You need that much free disk space, but not that much memory: the lookup table inside each file is read from disk when it's needed. Unsloth says its own app runs the 3-bit version on 18 GB of RAM this way.

## How smart it is

| Open model that fits a home PC | Intelligence Index v5.0.1 |
| --- | --- |
| Qwen4 35B-A3B | **24.7** |
| Qwen3.8-27B | 20 |
| Inkling 2 Mini | 20 |
| Muse Glimmer 30B | 6.3 |

Scores from [Artificial Analysis](https://artificialanalysis.ai/models/open-source), read 8 December 2026; they only compare within the same version of the index. The scoreboard for every open model that fits a PC is in the [Local AI Index](https://greencube.app/local-ai-index/models).

## How to run it

- **llama.cpp**: it needs a recent build with Qwen4 support (ggml-org links the change that added it). Then `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M`.
- **Ollama**: `ollama run hf.co/ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M`
- **LM Studio**: search for Qwen4-35B-A3B and pick a version that fits your memory.

It thinks before answering by default. The official page lists four levels of thinking, from "xhigh" to "off"; turning it off gets you answers sooner, because the model writes far less before it starts.

## Which Qwen4 setup for your PC?

| Your PC | What to try |
| --- | --- |
| 8 GB laptop | Not this model; a small one like [Gemma 4 E2B](https://blog.greencube.app/blog/gemma-4-requirements) |
| 16 GB, no graphics card | A smaller model; Qwen4 35B-A3B only through Unsloth's disk trick, and slowly |
| 32 GB + a 6–8 GB graphics card | 4-bit, experts in RAM: about 30 tokens a second reported |
| 16 GB graphics card | 4-bit: 37 tokens a second reported |
| 64 GB with Radeon 780M-class graphics | Ollama: about 15 tokens a second reported |

How fast 185 graphics cards and chips run AI on llama.cpp's standard test, and what owners report for the cards the tests miss, is in the [Local AI Index](https://greencube.app/local-ai-index/hardware).

## FAQ

### What are the minimum requirements for Qwen4 35B-A3B?

Qwen publishes no minimum. Owners run the 4-bit version on an 8 GB graphics card with 32 GB of RAM at about 30 tokens a second, because only 3B of its weights work on each word and the rest can sit in system memory. Unsloth says its 3-bit version runs on 18 GB of RAM with its own app.

### How much VRAM does Qwen4 35B-A3B need?

It doesn't have to fit on the card. Owners report about 30 tokens a second on an 8 GB RTX 5060 with 32 GB of RAM and 37 on a 16 GB RTX 5060 Ti, both at 4-bit, with the rest of the model in system memory.

### How big is the Qwen4 35B-A3B download?

The 4-bit file (Q4_K_M) is 32.9 GB on ggml-org's page, the 2-bit one 27.9 GB and the 8-bit one 49 GB. Part of each file is a large lookup table that llama.cpp reads from disk when it needs it, so the model uses less memory than the file size.

### Can Qwen4 35B-A3B run without a graphics card?

On strong built-in graphics, yes: an owner with a Radeon 780M and 64 GB of memory reports about 15 tokens a second in Ollama. We have no reports yet from PCs with only a processor.

### Is Qwen4 35B-A3B free?

Yes. Qwen released it under the Apache 2.0 licence, which allows commercial use.
