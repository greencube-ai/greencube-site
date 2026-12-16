# Can an RX 580 run AI? Measured: 10–11 tokens a second

> Real test: Cube 4B (Gemma 4 E4B) wrote 10–11 tokens a second on a desktop with an AMD RX 580 (8 GB) and 16 GB of RAM. What it means for chat, study and pictures.

Canonical: https://blog.greencube.app/blog/ai-on-rx-580  
Published: 2026-10-01 · Updated: 2026-12-16  
Author: Hector Gras

- **Yes.** On a desktop with an AMD RX 580 (8 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 10–11 tokens a second. You read about 5, so answers come out faster than you can read them.
- Can an RX 580 make AI pictures? Very likely, but we haven't timed a picture on this card yet. When we do, the number goes here.
- Can an RX 580 run Gemma 4 12B? Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.
- [GreenCube](https://greencube.app/) runs these models: it checks your PC and picks the one that fits, so you don't have to guess.

- **10–11** tokens a second with Cube 4B (Gemma 4 E4B)
- **2.7×** faster on the card than on the processor

## What that means in practice

| Task | Time on this PC |
| --- | --- |
| Write a normal answer (400 tokens, about 300 words) | **37–38 s** |
| Read a long document you give it (5,000 tokens, about 7 pages) | **30–35 s** |

Worked out from the speeds measured on this PC: time is length divided by speed, and a real answer also spends a moment getting started. For scale, most people read about 4 words a second ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), so a 400-token answer takes you over a minute just to read.

## What we measured

**Writing** is how fast the AI types its answer, in tokens a second; a token is about three quarters of an English word. **Reading** is how fast it takes in what you give it: your question, a pasted text or a PDF. Reading is always much faster than writing, because the AI can read many tokens at once but has to write them one by one.

| What | Ran on | Result | Measured |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B)\* | graphics card | **10.5–10.7** tokens a second writing · 144–169 reading | 1 October 2026 [1] |
| Cube 4B (Gemma 4 E4B) | graphics card | **10.1** tokens a second writing | 1 October 2026 [2] |
| Cube 4B (Gemma 4 E4B) | processor only | **3.8** tokens a second writing | 1 October 2026 [2] |

How each number was measured: [More on how we measure](https://blog.greencube.app/blog/how-we-measure-ai-speed)

1. Real chats in [GreenCube](https://greencube.app/) 0.1.42: the speed of every answer of 100 tokens or more, read from the app's log. The range leaves out the slowest and the fastest tenth.
2. [GreenCube](https://greencube.app/) 0.1.42's own speed test, which it runs at startup to choose between the graphics card and the processor: a short answer written once on each.

Where we have several runs we show the range: speeds move a little between runs on the same PC. \* This tester mostly asked short questions, so answers under 100 tokens are counted too. Short answers measure a little slower.

## What it means

### The graphics card does the work

Same PC, same AI (Cube 4B (Gemma 4 E4B)): 3.8 tokens a second on the processor alone, 10.1 on the graphics card, about **2.7 times faster**. A graphics card is built to do thousands of small sums at once for games, and running an AI is mostly that same kind of maths. [GreenCube](https://greencube.app/) times both when it starts and uses the faster one.

### It fits, but this card is slow at AI

Cube 4B (Gemma 4 E4B) (4.2 GB) fits whole in the card's 8 GB, yet it writes only 10–11 tokens a second. Older cards are much slower at this kind of maths, and more memory does not change that. For comparison, other 8 GB cards we measured write 63–72 ([RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt)), 56 ([RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060)), 42–44 ([RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600)) with the same AI. It still writes faster than you read, so chat and study work; it just feels slower than a newer card.

### The bigger Cube 12B (Gemma 4 12B)

Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.

### Pictures

Very likely, but we haven't timed a picture on this card yet. When we do, the number goes here. A picture uses its own AI of about 6 GB and far more maths than a chat answer, so the graphics matter even more here.

## How it compares

Of the 8 PCs we measured with Cube 4B (Gemma 4 E4B), this one is **number 8** for writing speed. The [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650) writes about 20, about 90% faster.

We measured 4 cards with 8 GB, and they are far apart:

- [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt): 63–72 tokens a second
- [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060): 56 tokens a second (startup test)
- [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600): 42–44 tokens a second
- **RX 580**: 10–11 tokens a second

Memory decides which AI fits. How new the card is decides how fast it runs.

## What other tests say

Our numbers above come from one PC. These come from other people's PCs, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index), so you can check ours against them.

On llama.cpp's shared test (Llama 2 7B at 4-bit, a bigger model than the ones above), the RX 580 writes **39 tokens a second** (Vulkan 39). That puts it at number 134 of the 185 graphics cards and chips in the [Index](https://greencube.app/local-ai-index/hardware).

Just above it: RX 470 (40). Just below it: RX 570 (37).

In Steam's November 2026 hardware survey, 0.6% of gaming PCs had the RX 580: number 49 of the 96 graphics chips on that list. In July it was 0.6%.

## What AI costs in electricity on the RX 580

While it writes, this card alone draws about 160–162 W: [gradient.garden measured it](https://gradient.garden/posts/running-llms-on-an-rx-580/) with the card’s own sensor (October 2026). The rest of the PC isn’t counted, so the real cost is a bit higher than this. With 162 W, and the 37.7 s this PC took for a normal answer (400 tokens), the card’s electricity costs at least:

| Where | Price per kWh | One hour of non-stop writing | 1,000 answers |
| --- | --- | --- | --- |
| The USA | $0.18 | **$0.03** | $0.31 |
| The EU (average) | €0.28 | **€0.05** | €0.48 |
| Germany | €0.36 | **€0.06** | €0.61 |
| Ireland | €0.39 | **€0.06** | €0.66 |
| Italy | €0.31 | **€0.05** | €0.53 |
| France | €0.25 | **€0.04** | €0.42 |
| Spain | €0.25 | **€0.04** | €0.43 |
| The Netherlands | €0.24 | **€0.04** | €0.41 |

Prices for homes, all taxes included: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), first half of 2026, homes using 2,500–4,999 kWh a year; the USA: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), September 2026.

## The test PC

A real tester's own PC, used the way they normally use it, not a lab machine:

- Desktop
- **Graphics:** AMD RX 580
- **Graphics memory (VRAM):** 8 GB
- **RAM:** 16 GB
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
- [RTX 3060](https://blog.greencube.app/blog/ai-on-rtx-3060): 53–55 tokens a second (Cube 4B (Gemma 4 E4B))
- [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600): 42–44 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super): 37–38 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650): about 20 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Core Ultra 5 laptop](https://blog.greencube.app/blog/ai-on-intel-core-ultra-5-laptop): 14–18 tokens a second (Cube 2B (Gemma 4 E2B))
- [Intel Iris Xe laptop](https://blog.greencube.app/blog/ai-on-intel-iris-xe-laptop): 5–7 tokens a second (Cube 2B (Gemma 4 E2B))

[Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) All 10 PCs in one table, and what your PC will feel like.

## FAQ

### Can an RX 580 run AI locally?

Yes. On a desktop with an AMD RX 580 (8 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 10–11 tokens a second. You read about 5, so answers come out faster than you can read them.

### Can an RX 580 make AI pictures?

Very likely, but we haven't timed a picture on this card yet. When we do, the number goes here.

### Is AI faster on the RX 580 or on the processor?

On the card, by far: 10.1 tokens a second against 3.8 on the processor, about 2.7 times faster.

### Can an RX 580 run Gemma 4 12B?

Not comfortably. GreenCube suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.

### How much electricity does AI use on an RX 580?

The card alone draws about 162 W while it writes: at least $0.03 for an hour of non-stop writing and $0.31 for 1,000 answers in the USA (€0.05 and €0.48 in the EU (average)). The rest of the PC adds a little more.
