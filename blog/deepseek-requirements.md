# DeepSeek requirements: can you run it on your PC? (V4, V4.1 Flash and R1)

> Can you run DeepSeek on your own PC? The download sizes of DeepSeek V4 Flash, V4.1 Flash and the small R1 models, how much memory each needs, and the speeds owners report.

Canonical: https://blog.greencube.app/blog/deepseek-requirements  
Published: 2026-12-09  
Author: Hector Gras

- The real DeepSeek V4 models are huge: even the smallest V4 Flash file is 82.5 GB, and V4 Pro (1.6 trillion weights) doesn't fit any home PC.
- V4 Flash runs on 128 GB machines: owners report about 15–36 tokens a second on 128 GB Macs and AMD Strix Halo, and about 7–14 on an RTX 3090 with 128 GB of RAM.
- On a normal PC, the "DeepSeek" people run is DeepSeek R1 8B: a 5.2 GB download that fits an 8 GB graphics card. It's Qwen3 8B trained on DeepSeek's reasoning, not V4.
- In Ollama, deepseek-v4.1-flash and deepseek-v4-pro are cloud-only: they run on Ollama's servers, not your PC.

DeepSeek is one of the best-known open-source AI models, and "can I run it at home?" has two honest answers: the small DeepSeek models run on almost any PC, and the real V4 models need a machine most people don't have. Here's which DeepSeek fits your PC, the download sizes, and what owners actually get.

## DeepSeek requirements at a glance

| Your PC | Which DeepSeek runs | Speed reported |
| --- | --- | --- |
| 8 GB laptop, no graphics card | R1 1.5B (1.1 GB); the 8B fits with 16 GB of RAM, slowly | – |
| 8–12 GB graphics card | R1 8B (5.2 GB) | see below |
| 16–24 GB graphics card | R1 14B (9 GB); R1 32B (20 GB) on 24 GB | – |
| 24 GB card + 128 GB of RAM | V4 Flash at 2–3 bits | **about 7–14** tokens a second |
| 128 GB Mac, AMD Strix Halo or DGX Spark | V4 Flash at 2–3 bits | **about 15–36** |
| Mac with 256 GB or more | V4.1 Flash | **40–73** (M3 and M5 Ultra) |
| Any home PC | V4 Pro: no (1.6 trillion weights) | – |

A token is about three quarters of a word; most people read about 5 a second. Sources for every speed are in the tables below.

## Which DeepSeek is which

| Model | Released | Size | Smallest download |
| --- | --- | --- | --- |
| DeepSeek V4 Pro | April 2026 | 1.6T weights, 49B working per word | server only |
| DeepSeek V4.1 Flash | September 2026 | 552B + 196B of "Engram" memory, 16B working per word; reads images too | about 231 GB |
| DeepSeek V4 Flash | April 2026 | 284B weights, 13B working per word | 82.5 GB |
| DeepSeek R1 8B (and 1.5B–70B) | 2025 | Qwen and Llama models trained on R1's reasoning | 1.1–5.2 GB |

All of them are MIT-licensed, so you can use them commercially. Sources: the model pages for [V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro), [V4.1 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) and [V4 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash), [NVIDIA's model card](https://build.nvidia.com/deepseek-ai/deepseek-v4.1-flash/modelcard) for the V4.1 Flash release date, and [Ollama](https://ollama.com/library/deepseek-r1) for R1.

## The small DeepSeek: R1 8B on a normal PC

Type `ollama run deepseek-r1` and you get the 8B version, a 5.2 GB download with a 128K context. It isn't DeepSeek V4 shrunk down: it's Qwen3 8B that DeepSeek trained on the step-by-step reasoning of its big R1 model. DeepSeek says it scores 86.0 on the AIME 2024 maths test against 76.0 for the original Qwen3 8B, and about the same on GPQA science questions (61.1 against 62.0) ([DeepSeek](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B)). It thinks out loud before answering, so it's at its best on maths and logic and slower to reply than a model that answers straight away.

| Ollama version | Download | Fits |
| --- | --- | --- |
| deepseek-r1:1.5b | 1.1 GB | almost any PC |
| deepseek-r1:7b | 4.7 GB | 8 GB graphics card, or 16 GB of RAM |
| deepseek-r1:8b (the default) | 5.2 GB | 8 GB graphics card, or 16 GB of RAM |
| deepseek-r1:14b | 9.0 GB | 12–16 GB graphics card |
| deepseek-r1:32b | 20 GB | 24 GB graphics card |
| deepseek-r1:70b | 43 GB | two big cards, or a 64 GB+ Mac |
| deepseek-r1:671b (the real R1) | 404 GB | a server |

Sizes from [Ollama](https://ollama.com/library/deepseek-r1). There's little owner data for the 8B on gaming cards, but for a feel of speed: on llama.cpp's standard test (Llama 2 7B at 4-bit, a smaller file than this one), an RTX 3060 writes about 76 tokens a second, an RTX 4060 Ti about 64 and an RTX 3060 laptop about 49. The DeepSeek file is bigger, so expect somewhat less. Speeds for 185 cards and chips are in the [Local AI Index](https://greencube.app/local-ai-index/hardware).

## The real DeepSeek: V4 Flash

V4 Flash has 284B weights but only 13B work on each word, so most of the model can sit in system RAM while the graphics card does the rest. That's what makes it possible at home at all. The catch is the size: Unsloth's files run from 82.5 GB (1-bit) through 90.9 GB (2-bit) and 103–129 GB (3-bit) to 155 GB (4-bit) ([Unsloth](https://huggingface.co/unsloth/DeepSeek-V4-Flash-GGUF)). Add a few GB for the conversation, and 128 GB of memory is the practical floor.

| PC | Setup | Writes (tokens/s) | Source |
| --- | --- | --- | --- |
| Apple M5 Max, 128 GB | oMLX, about 2.4 bits | **36.1** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| Apple M4 Max, 128 GB | 2-bit | **31.7** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| AMD Strix Halo, 128 GB | several quants and engines | **15.4–28.9** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| NVIDIA DGX Spark, 128 GB | part in system memory | **20.6** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash) |
| RTX 3090 (24 GB) + 128 GB DDR5 | 3-bit (UD-IQ3_S), llama.cpp, experts in RAM | **12.5** | [Reddit post, via KenAshe](https://kenashe.ai/blog/2026-08-02-deepseek-v4-flash-on-a-3090-shifts-the-bottleneck-to-ddr5/) |
| RTX 3090 + system RAM | five more reports, 3- and 4-bit | **6.6–13.9** | [llamaperf](https://llamaperf.com/model/deepseek-v4-flash/rtx-3090) |
| Eight RTX 3090s (192 GB of VRAM) | 8-bit, llama.cpp, short context | **31.6** | [LYTH](https://www.lyth.de/en/deepseek-v4-flash-on-8x3090/) |

With a single graphics card, the speed is set mostly by how fast your system RAM is, not by the card, because most of the model is read from RAM on every word. That's why reports for the same card range from about 7 to 14. More on this in [how much VRAM you need](https://blog.greencube.app/blog/how-much-vram-for-ai).

## DeepSeek V4.1 Flash: bigger again

V4.1 Flash (September 2026, updated in October) reads images as well as text and adds 196B of "Engram" memory on top of its 552B weights. The smallest file we found is ISTA-DASLab's 1.75-bit build at about 231 GB, and their recommended 2-bit build is about 249 GB. It needs llama.cpp b11870 (25 October 2026) or newer ([ISTA-DASLab](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF)).

| PC | Setup | Writes (tokens/s) |
| --- | --- | --- |
| Apple M5 Ultra, 256 GB | 3-bit | **73.4** |
| Apple M3 Ultra, 256 GB | 3-bit | **40.0** |
| Apple M5 Max, 128 GB | 2-bit, part in system memory (2 runs) | **27.2** |
| RTX 3090 + 126 GB DDR5 | community engines (Strata, maya-ds4), 1–2 bits | **19.5–26.4**; 7.9 without the RAM copies |
| NVIDIA DGX Spark, 128 GB | llama.cpp, weights streamed from the SSD | **14.6** |

All from [llamaperf](https://llamaperf.com/model/deepseek-v4-1-flash), read 9 December 2026. The RTX 3090 numbers use experimental engines built for this model, not plain llama.cpp or Ollama.

## Ollama's DeepSeek V4: on their servers, not your PC

Ollama lists deepseek-v4.1-flash and deepseek-v4-pro, but only as cloud models: the run command ends in `:cloud`, there's no download size, and "inference runs on Ollama's cloud service" with an Ollama account ([Ollama](https://ollama.com/library/deepseek-v4.1-flash), [Ollama docs](https://docs.ollama.com/cloud)). Ollama says it doesn't train on cloud prompts, but your chat does leave your PC. The DeepSeek app and website are cloud too, and DeepSeek trains on what you type by default unless you switch it off: how each AI handles that is in [which AI doesn't train on your chats](https://blog.greencube.app/blog/ai-that-doesnt-train-on-your-data).

## What to run instead

| Your PC | Best fit |
| --- | --- |
| 8 GB graphics card + 32 GB of RAM | DeepSeek R1 8B for maths and logic; [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements) for everything else (about 30 tokens a second reported) |
| 16–24 GB graphics card | [Qwen3.8-27B](https://blog.greencube.app/blog/qwen3-8-27b-requirements) or [Inkling 2 Mini](https://blog.greencube.app/blog/inkling-2-mini-requirements) |
| 128 GB machine | DeepSeek V4 Flash, or [Qwen3.8 Flash Next](https://blog.greencube.app/blog/qwen3-8-flash-next-requirements) |

Every open model that fits a home PC, with how smart it is and how much memory it needs, is in the [Local AI Index](https://greencube.app/local-ai-index/models). Which graphics card is fastest for local AI is in [the best graphics card for local AI](https://blog.greencube.app/blog/gpu-for-local-ai).

## FAQ

### Can I run DeepSeek on my PC?

The small DeepSeek R1 models, yes: the 8B one is a 5.2 GB download and fits an 8 GB graphics card or 16 GB of RAM. The real DeepSeek V4 models are far bigger: the smallest V4 Flash file is 82.5 GB, so it needs about 128 GB of memory, and V4 Pro (1.6 trillion weights) doesn't fit any home PC.

### Is deepseek-r1 in Ollama the real DeepSeek?

Only the 671b version is. The 1.5b, 7b, 8b, 14b, 32b and 70b versions are Qwen and Llama models that DeepSeek trained on R1's reasoning. The default 8b is DeepSeek-R1-0528-Qwen3-8B, which DeepSeek says beats the original Qwen3-8B on the AIME maths test (86.0 against 76.0).

### How much RAM does DeepSeek V4 need?

For V4 Flash, the smallest file (Unsloth's 1-bit) is 82.5 GB and the 4-bit one is 155 GB. Owners run it on 128 GB machines (Macs, AMD Strix Halo, DGX Spark) or on a 24 GB graphics card plus 128 GB of system RAM. V4.1 Flash is bigger again: about 231 GB at 1.75 bits.

### Can an RTX 4090 run DeepSeek V4?

Not on its own: 24 GB can't hold even the 82.5 GB file. With 128 GB of system RAM behind a 24 GB card, RTX 3090 owners report about 7 to 14 tokens a second for V4 Flash, because most of the model is read from RAM.

### Is running DeepSeek locally private?

Yes, if the model runs on your own PC: nothing you type leaves it. The DeepSeek app and website are different: DeepSeek trains on what you type by default unless you turn it off. In Ollama, deepseek-v4.1-flash and deepseek-v4-pro are cloud-only: they run on Ollama's servers and need an Ollama account.
