# Can an RTX 3060 run AI? Measured: 53–55 tokens a second

> Real test: Cube 4B (Gemma 4 E4B) wrote 53–55 tokens a second on a desktop with an NVIDIA RTX 3060 (12 GB) and 32 GB of RAM. What it means for chat, study and pictures.

Canonical: https://blog.greencube.app/blog/ai-on-rtx-3060  
Published: 2026-10-06 · Updated: 2026-12-17  
Author: Hector Gras

- **Yes.** On a desktop with an NVIDIA RTX 3060 (12 GB) and 32 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 53–55 tokens a second. You read about 5, so answers come out faster than you can read them.
- Can an RTX 3060 make AI pictures? Yes. One picture (512×512) took 28 s on the graphics card.
- Can an RTX 3060 run Gemma 4 12B? Yes. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 12 GB, which leaves room for a long conversation too. We haven't run it on this card ourselves, but other people have: Gemma 4 12B wrote 38 tokens a second in 3 tests.
- [GreenCube](https://greencube.app/) runs these models: it checks your PC and picks the one that fits, so you don't have to guess.

- **53–55** tokens a second with Cube 4B (Gemma 4 E4B)
- **7.5×** faster on the card than on the processor
- **28 s** to make a picture

## What that means in practice

| Task | Time on this PC |
| --- | --- |
| Write a normal answer (400 tokens, about 300 words) | **7–8 s** |
| Read a long document you give it (5,000 tokens, about 7 pages) | **4–5 s** |
| Make a picture (512×512) | **28 s** |

Worked out from the speeds measured on this PC: time is length divided by speed, and a real answer also spends a moment getting started. For scale, most people read about 4 words a second ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), so a 400-token answer takes you over a minute just to read.

## What we measured

**Writing** is how fast the AI types its answer, in tokens a second; a token is about three quarters of an English word. **Reading** is how fast it takes in what you give it: your question, a pasted text or a PDF. Reading is always much faster than writing, because the AI can read many tokens at once but has to write them one by one.

| What | Ran on | Result | Measured |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | graphics card | **52.6–55.3** tokens a second writing · 1,044–1,362 reading | 6 October 2026 [1] |
| Cube 4B (Gemma 4 E4B) | graphics card | **49.6–55.4** tokens a second writing | 6 October 2026 [2] |
| Cube 4B (Gemma 4 E4B) | processor only | **6.7–7.3** tokens a second writing | 6 October 2026 [2] |
| Picture (512×512) | graphics card | **28 s** | 3 October 2026 [3] |

How each number was measured: [More on how we measure](https://blog.greencube.app/blog/how-we-measure-ai-speed)

1. Real chats in [GreenCube](https://greencube.app/) 0.1.42–0.1.43: the speed of every answer of 100 tokens or more, read from the app's log. The range leaves out the slowest and the fastest tenth.
2. [GreenCube](https://greencube.app/) 0.1.42–0.1.43's own speed test, which it runs at startup to choose between the graphics card and the processor: a short answer written once on each.
3. [GreenCube](https://greencube.app/)'s picture engine (Z-Image Turbo), 512×512 pixels, 8 steps, timed from the click to the finished picture.

Where we have several runs we show the range: speeds move a little between runs on the same PC.

## What it means

### The graphics card does the work

Same PC, same AI (Cube 4B (Gemma 4 E4B)): 6.7–7.3 tokens a second on the processor alone, 49.6–55.4 on the graphics card, about **7.5 times faster**. A graphics card is built to do thousands of small sums at once for games, and running an AI is mostly that same kind of maths. [GreenCube](https://greencube.app/) times both when it starts and uses the faster one.

### The whole AI fits on the card

Cube 4B (Gemma 4 E4B) is a 4.2 GB file and the card has 12 GB of its own memory (VRAM). All of it fits, with room left for the conversation, so the card never waits for the slower memory in the rest of the PC. That is the biggest reason it runs this fast.

### The bigger Cube 12B (Gemma 4 12B)

Yes. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 12 GB, which leaves room for a long conversation too. We haven't run it on this card ourselves, but other people have: Gemma 4 12B wrote 38 tokens a second in 3 tests.

### Pictures

Yes. One picture (512×512) took 28 s on the graphics card. A picture uses its own AI of about 6 GB and far more maths than a chat answer, so the graphics matter even more here.

## How it compares

Of the 8 PCs we measured with Cube 4B (Gemma 4 E4B), this one is **number 4** for writing speed. The [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060) writes 56 (startup test), about 5% faster. The [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600) writes 42–44, so this one is about 25% faster.

## What other tests say

Our numbers above come from one PC. These come from other people's PCs, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index), so you can check ours against them.

On llama.cpp's shared test (Llama 2 7B at 4-bit, a bigger model than the ones above), the RTX 3060 writes **76 tokens a second** (Vulkan 76, CUDA 76). That puts it at number 75 of the 185 graphics cards and chips in the [Index](https://greencube.app/local-ai-index/hardware).

Just above it: RTX 3070 (79). Just below it: Intel B580 (74).

In Steam's November 2026 hardware survey, 3.7% of gaming PCs had the RTX 3060: number 2 of the 96 graphics chips on that list. In July it was 3.9%.

## Every model other people ran on the RTX 3060

We measured [GreenCube](https://greencube.app/) above. Other people have run 15 models on the RTX 3060, in 65 tests in all, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index). Each speed is the middle result, with the lowest and highest in brackets.

- **The smartest:** Inkling 2 Mini, with a score of 83, writes 29 tokens a second.
- **Smart and fast:** Qwen3.6 35B A3B scores 77 and still writes 41 tokens a second. It needs 23 GB and the card has 12, so part of it waits in RAM. It stays fast because only a small part of the model works on each word.
- **The fastest:** Llama 3.2 1B writes 188 tokens a second, but scores only 21. Speed alone doesn't make a model useful.

| Model | Score | Memory it needs | Tokens a second | Tests | Who measured it |
| --- | --- | --- | --- | --- | --- |
| Inkling 2 Mini | 83 | 16.6 GB (part in RAM) | **29** (22–35) | 2 | [GitHub: jakejharris/jjh-inkling-2-mini-12gb](https://github.com/jakejharris/jjh-inkling-2-mini-12gb), [Hugging Face posts](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/discussions/7) |
| Qwen3.6 35B A3B | 77 | 22.7 GB (part in RAM) | **41** (32–41) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Gemma 4 26B A4B | 72 | 16.9 GB (part in RAM) | **40** (35–41) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3.5 9B | 66 | 5.7 GB | **55** (54–55) | 2 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Mistral Small 4 119B (2603) | 65 | 73.8 GB (part in RAM) | **12** (5–19) | 4 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |
| Gemma 4 12B | 63 | 7.1 GB | **38** (33–40) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks), [Hugging Face posts](https://huggingface.co/superkuh/gemma-4-12b-Q4_K_M-GGUF) |
| gpt-oss 20B | 61 | 12.1 GB (part in RAM) | **50** (32–58) | 4 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 14B | 61 | 9 GB | **31** | 1 | [Hardware Corner](https://www.hardware-corner.net/gpu-llm-benchmarks/rtx-3060-12gb/) |
| Qwen3.5 4B | 59 | 2.7 GB | **84** (83–85) | 2 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 Coder 30B A3B | 56 | 18.6 GB (part in RAM) | **43** (35–46) | 3 | [LocalLLMAdvisor](https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks) |
| Qwen3 8B | 56 | 5 GB | **55** | 1 | [Hardware Corner](https://www.hardware-corner.net/gpu-llm-benchmarks/rtx-3060-12gb/) |
| Qwen2.5 14B | 40 | 9 GB | **25** | 1 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 3.1 8B | 29 | 4.9 GB | **44** (37–50) | 2 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 3.2 1B | 21 | 0.8 GB | **188** | 1 | [LocalScore](https://www.localscore.ai/accelerator/43) |
| Llama 2 7B | – | 3.8 GB | **68** (10–76) | 33 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |

Score: the share of questions a model gets right on six public tests (science, maths, general knowledge, coding, using tools and following instructions), out of 100. [How the Index scores models](https://greencube.app/local-ai-index/models).

**Why [GreenCube](https://greencube.app/) suggests Cube 12B (Gemma 4 12B) on this card:** public tests score Qwen3.5 9B higher (66 against 63), but all six are in English. In [our own blind test](https://greencube.app/local-ai-index) (30 questions in English, Spanish and Catalan, thinking off for every model, run with GreenCube's engine settings on a cloud graphics card), Gemma 4 12B scored 45 of 60 and Qwen3.5 9B 31. In Spanish it was 15 against 7 of 18. And since version 0.1.54 you can also bring your own .gguf model file.

## What AI costs in electricity on the RTX 3060

While it writes, a whole PC with the RTX 3060 draws at most about 229 W: [Jeff Geerling measured 202–229 W](https://github.com/geerlingguy/ai-benchmarks/issues/40) at its peak (December 2025). The card itself is rated at [170 W](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3060-3060ti/). With 229 W, and the 7.4 s this PC took for a normal answer (400 tokens), the electricity costs:

| Where | Price per kWh | One hour of non-stop writing | 1,000 answers |
| --- | --- | --- | --- |
| The USA | $0.18 | **$0.04** | $0.09 |
| The EU (average) | €0.28 | **€0.06** | €0.13 |
| Germany | €0.36 | **€0.08** | €0.17 |
| Ireland | €0.39 | **€0.09** | €0.18 |
| Italy | €0.31 | **€0.07** | €0.15 |
| France | €0.25 | **€0.06** | €0.12 |
| Spain | €0.25 | **€0.06** | €0.12 |
| The Netherlands | €0.24 | **€0.06** | €0.12 |

**In the USA, $20, one month of [ChatGPT Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), pays for the electricity of about 230,000 answers on this PC.**

These are upper limits: the card only works this hard while it writes, and most of the time it waits for you. Prices for homes, all taxes included: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), first half of 2026, homes using 2,500–4,999 kWh a year; the USA: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), September 2026.

## The test PC

A real tester's own PC, used the way they normally use it, not a lab machine:

- Desktop
- **Graphics:** NVIDIA RTX 3060
- **Graphics memory (VRAM):** 12 GB
- **RAM:** 32 GB
- **Processor:** 12 threads

## Check your own PC

Not sure what your PC has? It takes 30 seconds:

1. Press **Ctrl + Shift + Esc** to open Task Manager.
2. Go to **Performance**.
3. Click **Memory**: the number at the top right is your RAM.
4. Click **GPU**: the name at the top right is your card, and **Dedicated GPU memory** is your VRAM. Only see Intel or AMD graphics with no dedicated memory? Then you have no separate card.

Then find the closest card in [the full table](https://blog.greencube.app/blog/can-my-pc-run-ai). The same card with more VRAM can fit a bigger AI; a newer card of the same size is usually faster.

## Other PCs we measured

- [RTX 2080 Ti](https://blog.greencube.app/blog/ai-on-rtx-2080-ti): 65–71 tokens a second (Cube 4B (Gemma 4 E4B))
- [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt): 63–72 tokens a second (Cube 4B (Gemma 4 E4B))
- [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060): 56 tokens a second (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600): 42–44 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super): 37–38 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650): about 20 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Core Ultra 5 laptop](https://blog.greencube.app/blog/ai-on-intel-core-ultra-5-laptop): 14–18 tokens a second (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/ai-on-rx-580): 10–11 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Iris Xe laptop](https://blog.greencube.app/blog/ai-on-intel-iris-xe-laptop): 5–7 tokens a second (Cube 2B (Gemma 4 E2B))

[Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) All 10 PCs in one table, and what your PC will feel like.

## FAQ

### Can an RTX 3060 run AI locally?

Yes. On a desktop with an NVIDIA RTX 3060 (12 GB) and 32 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 53–55 tokens a second. You read about 5, so answers come out faster than you can read them.

### Can an RTX 3060 make AI pictures?

Yes. One picture (512×512) took 28 s on the graphics card.

### Is AI faster on the RTX 3060 or on the processor?

On the card, by far: 49.6–55.4 tokens a second against 6.7–7.3 on the processor, about 7.5 times faster.

### Can an RTX 3060 run Gemma 4 12B?

Yes. Cube 12B (Gemma 4 12B) is a 6.4 GB file and this card has 12 GB, which leaves room for a long conversation too. We haven't run it on this card ourselves, but other people have: Gemma 4 12B wrote 38 tokens a second in 3 tests.

### How much electricity does AI use on an RTX 3060?

At most about 229 W for the whole PC while it writes. That is about $0.04 for an hour of non-stop writing and $0.09 for 1,000 answers in the USA, and €0.06 and €0.13 in the EU (average).
