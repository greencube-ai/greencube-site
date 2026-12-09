# Qwen3.8-27B requirements: can your PC run it? (VRAM, speeds by graphics card)

> Qwen3.8-27B requirements: the download size, how much VRAM it needs, and the speeds owners report on RTX 3090, RTX 4090 and 16 GB cards, with and without multi-token prediction.

Canonical: https://blog.greencube.app/blog/qwen3-8-27b-requirements  
Published: 2026-12-09  
Author: Hector Gras

- Qwen3.8-27B (Alibaba, 14 August 2026) scores 20 on the Artificial Analysis Intelligence Index and is one of the most downloaded local models of 2026.
- It wants to sit on the graphics card: Unsloth's 4-bit file is about 16.4 GB, so 24 GB of VRAM is comfortable and 16 GB works with tuned settings.
- Owners report about 38–49 tokens a second on an RTX 3090 or 4090 at 4-bit, and up to about 66 with multi-token prediction.
- With an 8 or 12 GB card, pick [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements) instead: it scores higher and runs on smaller cards.

Qwen3.8-27B came out on 14 August 2026 and became the go-to "big but local" model for people with a 24 GB graphics card: Unsloth's version alone shows about 9 million downloads on Hugging Face. Here is what your PC needs, and what owners actually get.

## Qwen3.8-27B requirements at a glance

| Your PC | Will it run? | Speed owners report |
| --- | --- | --- |
| 8 GB laptop, no graphics card | No | – |
| 8–12 GB graphics card | Only with most of it in RAM | under 6 tokens a second |
| 16 GB graphics card | Yes, 4-bit with tuned settings | **about 26**; up to 42–64 with speed-up tricks |
| RTX 3090 (24 GB) | Yes, 4-bit with room for long chats | **38–41**; about 66 with multi-token prediction |
| RTX 4090 (24 GB) | Yes | **about 49** |

A token is about three quarters of a word; most people read about 5 a second. Sources for each row are in the table below.

## Why it needs a big graphics card

Qwen3.8-27B isn't a "mixture of experts" like Qwen4 35B-A3B, where only a few billion weights work on each word and the rest can wait in RAM. Here every word goes through all 27B weights, so the whole model has to be read from memory for every word. On a graphics card that's fast. From system RAM it's several times slower, which is why owners who split it between card and RAM report under 6 tokens a second ([Hugging Face thread](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/36)). More on that in [how much VRAM you need](https://blog.greencube.app/blog/how-much-vram-for-ai).

## What owners report

| PC | Setup | Writes (tokens/s) | Source |
| --- | --- | --- | --- |
| RTX 4090 (24 GB) | 4-bit (Q4_K_M), llama.cpp | **48.9** | [DEV](https://dev.to/tps_bench_ff02724955399bc/qwen38-27b-q4km-on-an-rtx-4090-489-toks-and-our-first-scored-run-4j4d) |
| RTX 3090 (24 GB) | 4-bit, llama.cpp, short context | **41**; **66** with multi-token prediction | [OpenClaw](https://openclawdc.com/blog/qwen-3-8-27b-rtx-3090/) |
| RTX 3090 (24 GB) | 4-bit, llama.cpp | **38.4** | [llamaperf](https://llamaperf.com/model/qwen3-8) |
| 16 GB card | llama.cpp, 8K context | **25.7**; 63.7 with speculative decoding | [GitHub](https://github.com/arczhi/5060ti-qwen3.8-27b) |
| RX 9070 XT (16 GB) | llama.cpp, 64K context, multi-token prediction | **about 42** | [Hugging Face](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/discussions/70) |
| Graphics card + DDR4 RAM, split | part of the model in RAM | **under 6** | [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/36) |

"Multi-token prediction" and "speculative decoding" are tricks that guess several words at once and check them in one go. They help most on predictable text like code, and less on free writing. The plain numbers are the fair ones to compare.

## Download size

Unsloth's 4-bit file (UD-Q4_K_XL) is about 16.4 GB ([Unsloth](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF)). On top of the file comes the context memory, which grows with the length of the conversation: a few GB for a long chat or a big document. That's why 24 GB is comfortable and 16 GB needs shorter contexts or a smaller file.

## How smart it is

It scores 20 on the Artificial Analysis Intelligence Index, level with Inkling 2 Mini and behind the newer Qwen4 35B-A3B at 24.7. It's released under Apache 2.0, so you can use it commercially. Every open model that fits a home PC, with its score and size, is in the [Local AI Index](https://greencube.app/local-ai-index/models).

## Qwen3.8-27B, Qwen4 35B-A3B or Inkling 2 Mini?

| Your PC | Best fit |
| --- | --- |
| 8 GB graphics card + 32 GB RAM | [Qwen4 35B-A3B](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements): about 30 tokens a second reported |
| 12 GB graphics card | Qwen4 35B-A3B, or [Inkling 2 Mini](https://blog.greencube.app/blog/inkling-2-mini-requirements) at 2-bit |
| 16 GB graphics card | Any of the three; Qwen3.8-27B with tuned settings |
| 24 GB graphics card | Qwen3.8-27B at 4-bit, with room for long chats |

Which graphics card is fastest for local AI, with speeds for 185 cards and chips, is in [the best graphics card for local AI](https://blog.greencube.app/blog/gpu-for-local-ai).

## FAQ

### How much VRAM does Qwen3.8-27B need?

Plan on 24 GB for the usual 4-bit file with room for a long conversation. Unsloth's 4-bit file (UD-Q4_K_XL) is about 16.4 GB, so owners also fit it on 16 GB cards with tuned settings and shorter contexts. Below 16 GB most of it ends up in system RAM and it gets slow.

### How fast is Qwen3.8-27B on an RTX 3090?

Owners report about 38 to 41 tokens a second at 4-bit in llama.cpp, and about 66 with multi-token prediction turned on at short context.

### Can Qwen3.8-27B run on an 8 GB or 12 GB graphics card?

Not well. Most of the model would sit in system RAM, and owners report under 6 tokens a second that way. On those cards Qwen4 35B-A3B is the better pick: owners run it at about 30 tokens a second on an 8 GB card with 32 GB of RAM.

### Is Qwen3.8-27B free for commercial use?

Yes. Qwen3.8-27B is released under Apache 2.0. Its bigger sibling Qwen3.8 Flash Next uses a different licence, the Qwen Community License.

### Qwen3.8-27B or Qwen4 35B-A3B?

Qwen4 35B-A3B scores higher on the Artificial Analysis Intelligence Index (24.7 against 20) and runs on smaller graphics cards, because only 3B of its weights work on each word. Qwen3.8-27B needs a 16 to 24 GB card but is well tested and has many tuned setups.
