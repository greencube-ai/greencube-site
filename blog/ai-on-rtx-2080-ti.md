# Can an RTX 2080 Ti run AI? Measured: 65–71 tokens a second

> Real test: Cube 4B (Gemma 4 E4B) wrote 65–71 tokens a second on a desktop with an NVIDIA RTX 2080 Ti (11 GB) and 128 GB of RAM. What it means for chat, study and pictures.

Canonical: https://blog.greencube.app/blog/ai-on-rtx-2080-ti  
Published: 2026-10-14 · Updated: 2026-12-16  
Author: Hector Gras

- **Yes.** On a desktop with an NVIDIA RTX 2080 Ti (11 GB) and 128 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 65–71 tokens a second. You read about 5, so answers come out faster than you can read them.
- Can an RTX 2080 Ti make AI pictures? Yes. One picture (512×512) took 8–9 s on the graphics card (the first took 83 s while it loaded).
- Can an RTX 2080 Ti run Gemma 4 12B? It should. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 11 GB, which leaves room for a long conversation too. We haven't measured it on this card yet.
- [GreenCube](https://greencube.app/) runs these models: it checks your PC and picks the one that fits, so you don't have to guess.

- **65–71** tokens a second with Cube 4B (Gemma 4 E4B)
- **5.6×** faster on the card than on the processor
- **8–9 s** to make a picture

## What that means in practice

| Task | Time on this PC |
| --- | --- |
| Write a normal answer (400 tokens, about 300 words) | **6 s** |
| Read a long document you give it (5,000 tokens, about 7 pages) | **3–4 s** |
| Make a picture (512×512) | **8–9 s (first: 83 s)** |

Worked out from the speeds measured on this PC: time is length divided by speed, and a real answer also spends a moment getting started. For scale, most people read about 4 words a second ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), so a 400-token answer takes you over a minute just to read.

## What we measured

**Writing** is how fast the AI types its answer, in tokens a second; a token is about three quarters of an English word. **Reading** is how fast it takes in what you give it: your question, a pasted text or a PDF. Reading is always much faster than writing, because the AI can read many tokens at once but has to write them one by one.

| What | Ran on | Result | Measured |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | graphics card | **65–71** tokens a second writing · 1,380–1,800 reading | 14 October 2026 [1] |
| Cube 4B (Gemma 4 E4B) | graphics card | **75.6** tokens a second writing | 14 October 2026 [2] |
| Cube 4B (Gemma 4 E4B) | processor only | **13.5** tokens a second writing | 14 October 2026 [2] |
| Picture (512×512) | graphics card | **8–9 s** (the first took 83 s while it loaded) | 12 October 2026 [3] |

How each number was measured: [More on how we measure](https://blog.greencube.app/blog/how-we-measure-ai-speed)

1. Real chats in [GreenCube](https://greencube.app/) 0.1.44: the speed of every answer of 100 tokens or more, read from the app's log. The range leaves out the slowest and the fastest tenth.
2. [GreenCube](https://greencube.app/) 0.1.44's own speed test, which it runs at startup to choose between the graphics card and the processor: a short answer written once on each.
3. [GreenCube](https://greencube.app/)'s picture engine (Z-Image Turbo), 512×512 pixels, 8 steps, timed from the click to the finished picture.

Where we have several runs we show the range: speeds move a little between runs on the same PC.

## What it means

### The graphics card does the work

Same PC, same AI (Cube 4B (Gemma 4 E4B)): 13.5 tokens a second on the processor alone, 75.6 on the graphics card, about **5.6 times faster**. A graphics card is built to do thousands of small sums at once for games, and running an AI is mostly that same kind of maths. [GreenCube](https://greencube.app/) times both when it starts and uses the faster one.

### The whole AI fits on the card

Cube 4B (Gemma 4 E4B) is a 4.2 GB file and the card has 11 GB of its own memory (VRAM). All of it fits, with room left for the conversation, so the card never waits for the slower memory in the rest of the PC. That is the biggest reason it runs this fast.

### The bigger Cube 12B (Gemma 4 12B)

It should. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 11 GB, which leaves room for a long conversation too. We haven't measured it on this card yet.

### Pictures

Yes. One picture (512×512) took 8–9 s on the graphics card (the first took 83 s while it loaded). A picture uses its own AI of about 6 GB and far more maths than a chat answer, so the graphics matter even more here.

## How it compares

Of the 8 PCs we measured with Cube 4B (Gemma 4 E4B), this one is **number 1** for writing speed. The [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt) writes 63–72, so this one is about as fast.

## What other tests say

Our numbers above come from one PC. These come from other people's PCs, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index), so you can check ours against them.

On llama.cpp's shared test (Llama 2 7B at 4-bit, a bigger model than the ones above), the RTX 2080 Ti writes **108 tokens a second** (CUDA 108, Vulkan 98). That puts it at number 47 of the 185 graphics cards and chips in the [Index](https://greencube.app/local-ai-index/hardware).

Just above it: RX 6900 XT (108). Just below it: Intel B70 (107).

In Steam's November 2026 hardware survey, 0.2% of gaming PCs had the RTX 2080 Ti: number 85 of the 96 graphics chips on that list. In July it was 0.2%.

## Every model other people ran on the RTX 2080 Ti

We measured [GreenCube](https://greencube.app/) above. Other people have run 14 models on the RTX 2080 Ti, in 60 tests in all, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index). Each speed is the middle result, with the lowest and highest in brackets.

- **The smartest:** Qwen4 35B A3B, with a score of 86, writes 63 tokens a second.
- **The fastest:** Llama 3.2 1B writes 222 tokens a second, but scores only 21. Speed alone doesn't make a model useful.

| Model | Score | Memory it needs | Tokens a second | Tests | Who measured it |
| --- | --- | --- | --- | --- | --- |
| Qwen4 35B A3B | 86 | 23 GB (part in RAM) | **63** (61–64) | 4 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Laguna S 2.1 | 81 | 71.8 GB (part in RAM) | **18** (18–19) | 2 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Ornith 1.5 35B A3B | 80 | 21.9 GB (part in RAM) | **57** (47–78) | 10 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Flint v1.1 | 79 | 23.4 GB (part in RAM) | **56** (52–58) | 4 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Qwen3.6 35B A3B | 77 | 22.7 GB (part in RAM) | **70** (57–72) | 14 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Qwen3 Coder Next | 70 | 48.5 GB (part in RAM) | **41** | 3 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Qwen3.5 9B | 66 | 5.7 GB | **82** (79–127) | 9 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Nemotron 3.5 Lightning 30B A3B | 55 | 18.9 GB (part in RAM) | **62** (58–65) | 2 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Gemma 4 E4B | 42 | 5 GB | **72** (68–76) | 2 | our test |
| Qwen2.5 14B | 36 | 9 GB | **40** | 1 | [LocalScore](https://www.localscore.ai/accelerator/112) |
| Llama 3.1 8B | 29 | 4.9 GB | **73** | 1 | [LocalScore](https://www.localscore.ai/accelerator/112) |
| Llama 3.2 1B | 21 | 0.8 GB | **222** | 1 | [LocalScore](https://www.localscore.ai/accelerator/112) |
| Ornith 1.5 122B | – | 79.7 GB (part in RAM) | **19** (18–19) | 3 | [Elvatis](https://huggingface.co/datasets/elvatis-com/rtx-2080-ti-llm-speeds) |
| Llama 2 7B | – | 3.8 GB | **104** (98–109) | 4 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/10879#discussioncomment-14234638) |

Score: the share of questions a model gets right on six public tests (science, maths, general knowledge, coding, using tools and following instructions), out of 100. [How the Index scores models](https://greencube.app/local-ai-index/models).

**Why [GreenCube](https://greencube.app/) suggests Cube 12B (Gemma 4 12B) on this card:** public tests score Qwen3.5 9B higher (66 against 59), but all six are in English. In [our own blind test](https://greencube.app/local-ai-index) (30 questions in English, Spanish and Catalan, thinking off for every model, run with GreenCube's engine settings on a cloud graphics card), Gemma 4 12B scored 45 of 60 and Qwen3.5 9B 31. In Spanish it was 15 against 7 of 18. And since version 0.1.54 you can also bring your own .gguf model file.

## What AI costs in electricity on the RTX 2080 Ti

While it writes, a whole PC with the RTX 2080 Ti draws at most about 308 W: [Jeff Geerling measured 258–308 W](https://github.com/geerlingguy/ai-benchmarks/issues/46) at its peak (December 2025). The card itself is rated at [250 W](https://web.archive.org/web/2020/https://www.nvidia.com/en-us/geforce/graphics-cards/rtx-2080-ti/). With 308 W, and the 5.9 s this PC took for a normal answer (400 tokens), the electricity costs:

| Where | Price per kWh | One hour of non-stop writing | 1,000 answers |
| --- | --- | --- | --- |
| The USA | $0.18 | **$0.06** | $0.09 |
| The EU (average) | €0.28 | **€0.09** | €0.14 |
| Germany | €0.36 | **€0.11** | €0.18 |
| Ireland | €0.39 | **€0.12** | €0.19 |
| Italy | €0.31 | **€0.10** | €0.16 |
| France | €0.25 | **€0.08** | €0.13 |
| Spain | €0.25 | **€0.08** | €0.13 |
| The Netherlands | €0.24 | **€0.08** | €0.12 |

**In the USA, $20, one month of [ChatGPT Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), pays for the electricity of about 220,000 answers on this PC.**

These are upper limits: the card only works this hard while it writes, and most of the time it waits for you. Prices for homes, all taxes included: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), first half of 2026, homes using 2,500–4,999 kWh a year; the USA: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), September 2026.

## The test PC

A real tester's own PC, used the way they normally use it, not a lab machine:

- Desktop
- **Graphics:** NVIDIA RTX 2080 Ti
- **Graphics memory (VRAM):** 11 GB
- **RAM:** 128 GB
- **Processor:** 32 threads

## Check your own PC

Not sure what your PC has? It takes 30 seconds:

1. Press **Ctrl + Shift + Esc** to open Task Manager.
2. Go to **Performance**.
3. Click **Memory**: the number at the top right is your RAM.
4. Click **GPU**: the name at the top right is your card, and **Dedicated GPU memory** is your VRAM. Only see Intel or AMD graphics with no dedicated memory? Then you have no separate card.

Then find the closest card in [the full table](https://blog.greencube.app/blog/can-my-pc-run-ai). The same card with more VRAM can fit a bigger AI; a newer card of the same size is usually faster.

## Other PCs we measured

- [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt): 63–72 tokens a second (Cube 4B (Gemma 4 E4B))
- [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060): 56 tokens a second (Cube 4B (Gemma 4 E4B))
- [RTX 3060](https://blog.greencube.app/blog/ai-on-rtx-3060): 53–55 tokens a second (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600): 42–44 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super): 37–38 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650): about 20 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Core Ultra 5 laptop](https://blog.greencube.app/blog/ai-on-intel-core-ultra-5-laptop): 14–18 tokens a second (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/ai-on-rx-580): 10–11 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Iris Xe laptop](https://blog.greencube.app/blog/ai-on-intel-iris-xe-laptop): 5–7 tokens a second (Cube 2B (Gemma 4 E2B))

[Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) All 10 PCs in one table, and what your PC will feel like.

## FAQ

### Can an RTX 2080 Ti run AI locally?

Yes. On a desktop with an NVIDIA RTX 2080 Ti (11 GB) and 128 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 65–71 tokens a second. You read about 5, so answers come out faster than you can read them.

### Can an RTX 2080 Ti make AI pictures?

Yes. One picture (512×512) took 8–9 s on the graphics card (the first took 83 s while it loaded).

### Is AI faster on the RTX 2080 Ti or on the processor?

On the card, by far: 75.6 tokens a second against 13.5 on the processor, about 5.6 times faster.

### Can an RTX 2080 Ti run Gemma 4 12B?

It should. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 11 GB, which leaves room for a long conversation too. We haven't measured it on this card yet.

### How much electricity does AI use on an RTX 2080 Ti?

At most about 308 W for the whole PC while it writes. That is about $0.06 for an hour of non-stop writing and $0.09 for 1,000 answers in the USA, and €0.09 and €0.14 in the EU (average).
