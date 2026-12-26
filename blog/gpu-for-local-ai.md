# Best graphics card for local AI (December 2026): VRAM and speed

> Which graphics card to get for running AI on your own PC: how much VRAM you need, the speeds we measured on 8 cards, and llama.cpp results for more than 100 cards and chips.

Canonical: https://blog.greencube.app/blog/gpu-for-local-ai  
Published: 2026-12-09 · Updated: 2026-12-26  
Author: Hector Gras

- VRAM decides which AI model fits on the card; the card itself decides how fast it writes. 8 GB is enough for the small models that run comfortably at home, and 12 to 16 GB opens bigger ones.
- Fastest home cards on llama.cpp's standard test: RTX 5090 (312 tokens a second), RTX 5080 (192), RTX 4090 (190) and RTX 5070 Ti (182). AMD's fastest is the RX 7900 XTX (170).
- The two cards most people own, the RTX 5070 (128) and the RTX 3060 (76), both write many times faster than anyone reads.
- On a small budget, a used 8 to 12 GB card is enough: an RX 6600 wrote 42 to 44 tokens a second with a 4B model in our tests, and an RTX 3060 53 to 55.

This guide uses two kinds of numbers. Our own: we measured 8 graphics cards and two laptops in real chats, in September and October 2026. And the llama.cpp community scoreboards on GitHub, where owners run the same standard test (Llama 2 7B at 4-bit) on more than 100 graphics cards and chips. All of it is in the [Local AI Index](https://greencube.app/local-ai-index), where you can pick a card and see every AI model that runs on it.

## How much VRAM you need

VRAM is the graphics card's own memory. For full speed, the whole model has to fit there, with room left for the conversation and for what Windows is already using: about 1.5 GB in our tests. When it doesn't fit, it gets several times slower: on an 8 GB RX 5700 XT, a 12B model wrote 35.6 tokens a second fully on the card and 5.9 with part of it spilled out ([the full VRAM test](https://blog.greencube.app/blog/how-much-vram-for-ai)).

| Model | File size | VRAM it needs |
| --- | --- | --- |
| Gemma 4 E2B | 2.6 GB | **about 4 GB** |
| Gemma 4 E4B | 4.2 GB | **about 6 GB** |
| Gemma 4 12B | 6.4 GB | **10 GB or more** in practice: on 8 GB it crashed in long chats |
| Qwen4 35B-A3B | about 33 GB (4-bit) | **8 GB plus 32 GB of RAM**, because only 3B of its weights work on each word ([owners' speeds](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements)) |

For the best model on each card, see [the best local AI model for your PC](https://blog.greencube.app/blog/best-local-ai-models).

## Speed by graphics card

Answer speed on llama.cpp's standard test, in tokens per second (a token is about three quarters of a word; people read about 5 a second). Where owners posted several results, this is the best one, from whichever engine backend they used (CUDA, Vulkan, ROCm or SYCL).

### 16 GB or more: room for bigger models

| Graphics card | VRAM | Writes (tokens/s) |
| --- | --- | --- |
| RTX 5090 | 32 GB | **312** |
| RTX 5080 | 16 GB | **192** |
| RTX 4090 | 24 GB | **190** |
| RTX 5070 Ti | 16 GB | **182** |
| RTX 3090 Ti | 24 GB | **172** |
| RX 7900 XTX | 24 GB | **170** |
| RTX 3090 | 24 GB | **169** |
| RTX 4080 Super | 16 GB | **150** |
| RX 7900 XT | 20 GB | **138** |
| RX 9070 XT | 16 GB | **137** |
| RTX 4070 Ti Super | 16 GB | **136** |
| RX 7800 XT | 16 GB | **124** |
| RX 9070 | 16 GB | **120** |
| RX 6800 XT | 16 GB | **100** |

### 10 to 12 GB: the sweet spot for most people

| Graphics card | VRAM | Writes (tokens/s) |
| --- | --- | --- |
| RTX 3080 | 10 GB | **144** |
| RTX 5070 | 12 GB | **128** |
| RTX 4070 Ti | 12 GB | **114** |
| RTX 4070 Super | 12 GB | **112** |
| RTX 2080 Ti | 11 GB | **109** |
| RTX 4070 | 12 GB | **92** |
| RX 6700 XT | 12 GB | **88** |
| RTX 3060 | 12 GB | **76** |
| Intel Arc B580 | 12 GB | **72** |

### 8 GB: enough for small models

| Graphics card | VRAM | Writes (tokens/s) |
| --- | --- | --- |
| RTX 5060 | 8 GB | **101** |
| RTX 3060 Ti | 8 GB | **97** |
| RTX 2070 Super | 8 GB | **88** |
| RTX 3070 | 8 GB | **85** |
| RTX 4060 Ti | 8 GB | **64** |
| RX 7600 | 8 GB | **61** |
| RTX 4060 | 8 GB | **60** |
| RX 6600 XT | 8 GB | **54** |
| RX 6600 | 8 GB | **53** |

The RTX 5060 Ti (101) and RX 9060 XT (74) also have results, but the posts don't say whether it was the 8 GB or the 16 GB version. Every card, including laptop chips, Apple chips and workstation cards, is on the [Local AI Index hardware page](https://greencube.app/local-ai-index/hardware).

## The cards people actually own

These are the most common graphics cards in Steam's hardware survey for November 2026, with their speed on the same test. The GTX 1650 has no result on that test, so it shows our own chats instead.

| Graphics card | Share of Steam PCs | Writes (tokens/s) |
| --- | --- | --- |
| RTX 5070 | 3.91% | **128** |
| RTX 3060 | 3.74% | **76** |
| RTX 4060 Laptop | 3.61% | **60** |
| RTX 4060 | 3.44% | **60** |
| RTX 3050 | 3.26% | **39** |
| RTX 5060 | 3.20% | **101** |
| RTX 5060 Ti | 2.74% | **101** |
| GTX 1650 | 2.41% | **about 20** in our own chats with a 4B model, split between card and processor |

## What we measured ourselves

These are real chats with a 4B model (Gemma 4 E4B) on PCs people own, not the standard test, so the numbers are lower: the same RTX 3060 writes 76 on the standard test and 53 to 55 in our chats. A row's link opens the full test for that card.

| Graphics card | VRAM | Writes (tokens/s) | One picture |
| --- | --- | --- | --- |
| [RTX 2080 Ti](https://blog.greencube.app/blog/ai-on-rtx-2080-ti) | 11 GB | **65–71** | 8–9 s |
| [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt) | 8 GB | **63–72** | not measured |
| [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060) | 8 GB | **56** | not measured |
| [RTX 3060](https://blog.greencube.app/blog/ai-on-rtx-3060) | 12 GB | **53–55** | 28 s |
| [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600) | 8 GB | **42–44** | 59 s |
| [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super) | 6 GB | **37–38** | 89 s |
| [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650) | 4 GB | **about 20** | not measured |
| [RX 580](https://blog.greencube.app/blog/ai-on-rx-580) | 8 GB | **10–11** | not measured |

Pictures are 512 by 512. How long a picture takes on every PC we tried is in [local AI image generator speed](https://blog.greencube.app/blog/local-ai-image-generator-speed).

### VRAM is not speed

The RX 580 and the RX 5700 XT both have 8 GB. One wrote 10 to 11 tokens a second and the other 63 to 72. VRAM decides what fits; how fast it writes depends on the card, and a lot on how fast it moves data through its memory. That's not an exact rule either, which is why we measure instead of guessing.

## AMD, NVIDIA or Intel?

For chatting with a local AI, all three work. On the standard test, the RX 7900 XTX writes 170 against 190 for the RTX 4090, and in our own chats the RX 5700 XT matched the RTX 2080 Ti. Intel's Arc B580 (72) comes close to an RTX 3060 (76).

The difference is outside chat. Many picture tools and AI apps you install with Python are built first for CUDA, which only NVIDIA has. They often work on AMD and Intel too, with more steps or fewer options. If you want to tinker with those, NVIDIA is easier. If you'll use an app that handles it for you, buy whichever card is the better price.

## Laptops and PCs with no graphics card

Laptop cards are often slower than their desktop names: an RTX 3060 Laptop writes 49 on the standard test, against 76 for the desktop card. With no graphics card at all, a 16 GB laptop still wrote 14 to 18 tokens a second with a 2B model, faster than you read ([the laptop test](https://blog.greencube.app/blog/ai-on-laptop-without-gpu)).

## Check what you already have first

Before you spend money, look at your PC. Press Ctrl + Shift + Esc, open Performance, then GPU: you'll see your card's name and its "Dedicated GPU memory", which is your VRAM. Then look it up in [Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) or in the [Local AI Index](https://greencube.app/local-ai-index/hardware).

Most likely it's enough. A 6 GB card from a few years ago already writes several times faster than you read, and a 16 GB PC with no card is fine for studying and writing. Pictures are where a strong card really changes things: about 2 to 2.5 minutes on a laptop, under 30 seconds on an RTX 3060.

## FAQ

### What is the best graphics card for local AI?

For the fastest answers, the RTX 5090 (32 GB): 312 tokens a second on llama.cpp's standard test. For most people, any card with 8 to 12 GB is plenty: an RTX 3060 (12 GB) writes 76 there, and 53 to 55 in real chats with a 4B model on our own PC, about ten times faster than you read.

### How much VRAM do I need for local AI?

The model's size plus about 1.5 GB for the chat and Windows. A 4B model (4.2 GB) fits on a 6 GB card and is comfortable on 8 GB. A 12B model needs about 10 GB in practice. Mixture-of-experts models like Qwen4 35B-A3B are the exception: owners run it on 8 GB cards with 32 GB of RAM.

### Is AMD or NVIDIA better for local AI?

For chat, both work: on llama.cpp's standard test an RX 7900 XTX writes 170 tokens a second against 190 for an RTX 4090, and in our own tests an RX 5700 XT matched an RTX 2080 Ti. Many image and Python AI tools are built for NVIDIA's CUDA first, so NVIDIA is easier if you want to tinker.

### Do I need a graphics card to run AI on my PC?

No. A 16 GB laptop with no graphics card wrote 14 to 18 tokens a second with a 2B model, faster than you read. A card mostly changes speed, bigger models and pictures: one picture took about 2 to 2.5 minutes on that laptop and 28 seconds on an RTX 3060.
