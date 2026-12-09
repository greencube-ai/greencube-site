# Inkling 2 Mini requirements: can your PC run it? (VRAM, RAM, speeds)

> Inkling 2 Mini requirements: download sizes, how much VRAM and RAM it needs, which llama.cpp build runs it, and the speeds owners report on RTX 3060, RX 9070 XT and Mac.

Canonical: https://blog.greencube.app/blog/inkling-2-mini-requirements  
Published: 2026-12-09  
Author: Hector Gras

- Inkling 2 Mini, from Mira Murati's Thinking Machines Lab (20 November 2026), scores 20 on the Artificial Analysis Intelligence Index, level with Qwen3.8-27B.
- The usual 4-bit file is 17.6 GB: it fits fully on a 24 GB graphics card. LM Studio lists 18 GB as the minimum.
- On a 12 GB card like the RTX 3060, owners run the 2-bit file (8.5 GB) at about 41 tokens a second, or a 4-bit setup with part in RAM at about 22.
- You need llama.cpp build b12611 or newer. It writes long answers, so the wait per answer is longer than the speed suggests.

Inkling 2 Mini is the second open model from Thinking Machines Lab, the company Mira Murati founded after leaving OpenAI. It came out on 20 November 2026 and has been one of the most downloaded models on Hugging Face since: Unsloth's files alone show more than 6.5 million downloads. Below: what it is, what your PC needs, and the speeds real owners post.

## Inkling 2 Mini requirements at a glance

| Your PC | Will it run? | Speed owners report |
| --- | --- | --- |
| 8 GB laptop, no graphics card | No | – |
| 6 GB graphics card + RAM | Yes, with most of it in RAM | **12–19** tokens a second |
| 12 GB graphics card (RTX 3060) | Yes: 2-bit fully on the card, or 4-bit split with RAM | **about 41** (2-bit) · **22.5** (4-bit, split) |
| 16 GB graphics card | Yes, 3-bit fully on the card | **about 21** (RX 9070 XT, launch-week build) |
| 24 GB graphics card | Yes, 4-bit fully on the card | 27–30 at launch on an RX 7900 XTX |
| 16 GB Mac (M4) | Yes, 2-bit | **about 18** |

A token is about three quarters of a word, and most people read about 5 a second, so everything from about 10 up feels usable. Sources for each row are in the tables further down.

## What Inkling 2 Mini is

On paper it's a 26.4B-parameter "mixture of experts": each layer picks 8 of its 128 expert blocks for every word, so only 3.4B parameters work at a time. The twist is that its middle layers (6 to 17) run **three times** for every word, with the same weights. Its makers say the real work per word is higher than the active count suggests, closer to a 5.4B-active model ([Hugging Face page](https://huggingface.co/thinkingmachines/Inkling-2-Mini)).

It reads text and images, handles up to 1 million tokens of context and is released under Apache 2.0, so you can use it commercially ([model card](https://thinkingmachines.ai/model-card/inkling-2-mini/)).

## How smart it is

Artificial Analysis scores it 20 on its Intelligence Index, level with Qwen3.8-27B, second of 16 models in its size class ([Artificial Analysis](https://artificialanalysis.ai/models/inkling-2-mini)). Its biggest leads are in coding, tool use and reading long documents. In its makers' tests it also invents answers far less often than Gemma 4 31B (63% of the time it avoids making something up, against 15%).

Its makers are open about the weak spots: it's "not the strongest small model for multi-turn chat or for instructions with many constraints", its language support is described as "general multilingual", and it can get stuck in long reasoning loops ([model card](https://thinkingmachines.ai/model-card/inkling-2-mini/)). It's also wordy: Artificial Analysis measured about 38% more output than Qwen3.8-27B for the same tasks.

How it compares with every other open model that fits a home PC is in the [Local AI Index](https://greencube.app/local-ai-index/models).

## What owners report

| PC | Version | Writes (tokens/s) | Source |
| --- | --- | --- | --- |
| RTX 3060 (12 GB) | 2-bit, Unsloth, 8.5 GB, all on the card, 262K context | **about 41** (reads about 170) | [X](https://x.com/DogukanUrker/status/2124072810431537504) |
| RTX 3060 (12 GB), Windows | llama.cpp recipe, 16K context, images on | **22.5** (reads 306) | [GitHub](https://github.com/jakejharris/jjh-inkling-2-mini-12gb) |
| RTX 3060 (6 GB) | compact file, partly in RAM | **12–19** (slower at long context) | [GitHub](https://github.com/StarredJockey/Inkling-2-Mini-3060-6GB) |
| RX 9070 XT (16 GB), Windows | 3-bit (IQ3_XXS), 10.9 GB, all on the card | **about 21** (Qwen3.8-27B: 25.6) | [llama.cpp issue](https://github.com/ggml-org/llama.cpp/issues/32707) |
| Mac M4 (16 GB) | 2-bit (IQ2), 8.5 GB | **about 18** | [Hack-Log](https://note.com/hacklog_stealth/n/n7ac9f6a29a90?hl=en) |
| Mac M1 Max (64 GB) | 4-bit / 8-bit | **18–20** | [Hacker News](https://news.ycombinator.com/item?id=50581260) |

Most of these are one person's run, on builds from the first weeks after launch, and speed in llama.cpp is still improving. Compare the version and context length before you compare the numbers.

## Download sizes

| File | Size | Where |
| --- | --- | --- |
| 8-bit (Q8_0) | 27.8 GB | [ggml-org](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF) |
| 4-bit (IQ4_NL) | 17.6 GB | ggml-org |
| Image add-on | 346–642 MB | ggml-org |
| 2-bit | 8.5 GB | [Unsloth](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) |
| Smallest (1-bit) to largest | 7.8 to 22.9 GB | Unsloth |

The smaller the file, the more quality it loses. 2-bit is the price of fitting the whole model on a 12 GB card.

## Why it needs more memory than the file size

Two things sit on top of the file. The usual one is the context memory, which grows with the length of the conversation. The unusual one is a scratch buffer llama.cpp needs while it reads your prompt: for this model it grows fast with context. Unsloth measured about 6.5 GB of it at 64,000 tokens of context in mainline llama.cpp ([Unsloth](https://github.com/unslothai/llama.cpp/pull/392)). Keep the context modest (16K to 32K) on a 12 or 16 GB card and it stays manageable.

## How to run it

- **llama.cpp:** build b12611 or newer. Support arrived in b12600 (20 November) and a fix for wrong output in some files landed in b12611. Older builds stop with "unknown architecture".
- **Apps that bundle llama.cpp** (Ollama, LM Studio and others): they need an update that includes that build. Check the app's release notes before you download 17 GB.
- **Files:** ggml-org's files run on standard llama.cpp. Unsloth has the widest range of sizes; use the ones its page marks for mainline llama.cpp.

## Which setup for your PC?

| Your PC | What to try |
| --- | --- |
| 8 GB laptop | Not this model; a small one like [Gemma 4 E2B](https://blog.greencube.app/blog/gemma-4-requirements) |
| 6–8 GB graphics card + 32 GB RAM | A compact file with most of it in RAM: 12–19 tokens a second reported. [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements) reports more on the same cards. |
| 12 GB graphics card | 2-bit fully on the card (about 41), or 4-bit split with RAM (about 22) for better quality |
| 16 GB graphics card | 3-bit fully on the card |
| 24 GB graphics card or 32 GB Mac | 4-bit, the setup its makers recommend |

How much VRAM models need in general is in [how much VRAM you need for AI](https://blog.greencube.app/blog/how-much-vram-for-ai), and how fast 185 graphics cards and chips run AI is in the [Local AI Index](https://greencube.app/local-ai-index/hardware).

## FAQ

### What are the minimum requirements for Inkling 2 Mini?

Thinking Machines recommends 32 GB of VRAM or a 32 GB Mac for the full model, and LM Studio lists 18 GB as the minimum for 4-bit. Owners go lower with smaller files: Unsloth's 2-bit file is 8.5 GB and runs entirely on a 12 GB RTX 3060 at about 41 tokens a second, at some cost in quality.

### How much VRAM does Inkling 2 Mini need?

The 4-bit file from ggml-org is 17.6 GB, so it fits fully on a 24 GB card. On 12 and 16 GB cards owners use 2-bit or 3-bit files (8.5 to 11 GB) or keep part of the model in system RAM. Long contexts add several GB on top in llama.cpp.

### Which llama.cpp version runs Inkling 2 Mini?

Support arrived in build b12600 on 20 November 2026, and a fix for wrong output in some files landed in b12611. Use b12611 or newer. Older builds stop with 'unknown architecture'.

### Why is Inkling 2 Mini slower than its 3.4B active parameters suggest?

Its middle 12 layers run three times for every word. Thinking Machines says the work per word is higher than the active count alone suggests; it is closer to a 5.4B-active model. It also writes long answers: Artificial Analysis measured about 38% more output than Qwen3.8-27B for the same tasks.

### Is Inkling 2 Mini free?

Yes. It is released under Apache 2.0, which allows commercial use. Thinking Machines adds an acceptable use policy on top.
