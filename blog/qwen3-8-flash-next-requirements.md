# Qwen3.8 Flash Next requirements: can your PC run it? (RAM, file sizes, speeds)

> Qwen3.8 Flash Next requirements: why it needs about 128 GB of memory, the download sizes from 72 to 192 GB, and the speeds owners report on AMD Strix Halo machines.

Canonical: https://blog.greencube.app/blog/qwen3-8-flash-next-requirements  
Published: 2026-12-09  
Author: Hector Gras

- Qwen3.8 Flash Next is Alibaba's big open model from late August 2026: 125B parameters, 6B working on each word, about 180B on disk with its lookup table.
- It needs about 128 GB of memory. The smallest file is 72.5 GB and the 4-bit one 111 GB, so a normal gaming PC can't run it.
- On 128 GB AMD Strix Halo machines, owners report about 30–58 tokens a second with speed-up tricks.
- With a gaming PC, look at [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements) or [Qwen3.8-27B](https://blog.greencube.app/blog/qwen3-8-27b-requirements) instead.

Qwen3.8 Flash Next is one of the most downloaded open models on Hugging Face (Unsloth's and ISTA-DASLab's versions together show over 15 million downloads), and plenty of people downloading it hope it runs on their PC. The honest answer: only on a machine with a lot of memory. Here's why, and what owners of those machines report.

## Qwen3.8 Flash Next requirements at a glance

| Your PC | Will it run? |
| --- | --- |
| 8–32 GB laptop or desktop | No |
| Gaming PC, 16–24 GB card + 64 GB RAM | No reports, and even the smallest file (72.5 GB) is bigger than the memory |
| 128 GB AMD Strix Halo mini PC | Yes: **30–58** tokens a second reported with speed-up tricks |
| 128 GB Mac | Yes, but few measured numbers so far |

## What it is

It's a "mixture of experts" with 512 expert blocks: each word goes through 10 of them plus one shared block, so only about 6B of its 125B parameters work at a time. On top of that it has a 51B "n-gram" lookup table and a 4B layer that predicts several words ahead. Counted together that's about 180B parameters on disk, which is why sites quote 125B, 177B or 180B for the same model.

It handles 262,144 tokens of context natively, up to 1 million with scaling. Its licence is the Qwen Community License 1.0, not the Apache 2.0 of [Qwen3.8-27B](https://blog.greencube.app/blog/qwen3-8-27b-requirements).

## Download sizes

| File | Size |
| --- | --- |
| 8-bit (Q8_0) | 192 GB |
| 4-bit (UD-Q4_K_XL) | 111 GB |
| 2-bit (UD-Q2_K_XL) | 78.9 GB |
| 1-bit (UD-IQ1_S), the smallest | 72.5 GB |

Sizes from [Unsloth's page](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF). Part of every file is the lookup table, which llama.cpp can leave on the SSD and read when it needs it. That trims the memory a little, but not enough to fit a 64 GB PC.

## What owners report

| Machine | Setup | Writes (tokens/s) | Source |
| --- | --- | --- | --- |
| AMD Strix Halo, 128 GB | Vulkan, with a draft head | **30–58** | [GitHub](https://github.com/drluoto/flash-next-strix-halo) |
| AMD Strix Halo, 128 GB | 91 GB file, 262K context | **56** | [GitHub](https://github.com/julianmb/haloq38flash) |
| AMD Strix Halo, 128 GB | community engine | **about 47** on code, 36 on prose | [wpnews](https://wpnews.pro/news/looped-qwen3-8-flash-next-running-on-strix-halo-gfx1151-with-strata-47-tok-s) |
| AMD Strix Halo, 128 GB | EngramHalo.cpp | **38** | [Sleeping Robots](https://sleepingrobots.com/dreams/engramhalo-qwen38-flash-next-strix-halo/) |

The top numbers come from tricks that guess several words ahead (draft heads, multi-token prediction). They help most on predictable text such as code. Without them, about 17 tokens a second has been reported on the same machines.

## What to run instead on a normal PC

| Your PC | Try |
| --- | --- |
| 8 GB graphics card + 32 GB RAM | [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements): about 30 tokens a second reported |
| 12 GB graphics card | Qwen4 35B-A3B, or [Inkling 2 Mini](https://blog.greencube.app/blog/inkling-2-mini-requirements) at 2-bit |
| 16–24 GB graphics card | [Qwen3.8-27B](https://blog.greencube.app/blog/qwen3-8-27b-requirements) |
| 8–16 GB laptop | A small model like [Gemma 4](https://blog.greencube.app/blog/gemma-4-requirements) |

Every open model that fits a home PC, with how smart it is and how much memory it needs, is in the [Local AI Index](https://greencube.app/local-ai-index/models).

## FAQ

### How much RAM does Qwen3.8 Flash Next need?

In practice about 128 GB. Even the smallest file (1-bit, UD-IQ1_S) is 72.5 GB and the 4-bit one is 111 GB, so owners run it on 128 GB machines like AMD Strix Halo mini PCs or 128 GB Macs.

### Can Qwen3.8 Flash Next run on a gaming PC?

Not on a typical one. A gaming PC with a 16 or 24 GB graphics card and 32 to 64 GB of RAM can't hold even the smallest file. For those PCs, Qwen4 35B-A3B or Qwen3.8-27B are the realistic choices.

### How fast is Qwen3.8 Flash Next on Strix Halo?

Owners report about 30 to 58 tokens a second on 128 GB Strix Halo machines, using speed-up tricks like draft heads and multi-token prediction. Without them, about 17 tokens a second has been reported.

### How many parameters does Qwen3.8 Flash Next have?

Its card lists 125B parameters with 6B active per word, plus a 51B lookup table and a 4B prediction layer: about 180B on disk. Each word uses 10 of its 512 experts plus one shared expert.

### Is Qwen3.8 Flash Next free for commercial use?

It's released under the Qwen Community License 1.0, not Apache 2.0 like Qwen3.8-27B. Read the licence before using it in a product.
