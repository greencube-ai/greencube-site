# Can a GTX 1660 Super run AI? Measured: 37–38 tokens a second

> Real test: Cube 4B (Gemma 4 E4B) wrote 37–38 tokens a second on a desktop with an NVIDIA GTX 1660 Super (6 GB) and 16 GB of RAM. What it means for chat, study and pictures.

Canonical: https://blog.greencube.app/blog/ai-on-gtx-1660-super  
Published: 2026-10-14 · Updated: 2026-12-17  
Author: Hector Gras

- **Yes.** On a desktop with an NVIDIA GTX 1660 Super (6 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 37–38 tokens a second. You read about 5, so answers come out faster than you can read them.
- Can a GTX 1660 Super make AI pictures? Yes. One picture (512×512) took 89 s on the graphics card.
- Can a GTX 1660 Super run Gemma 4 12B? Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 6. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.
- [GreenCube](https://greencube.app/) runs these models: it checks your PC and picks the one that fits, so you don't have to guess.

- **37–38** tokens a second with Cube 4B (Gemma 4 E4B)
- **5.7×** faster on the card than on the processor
- **89 s** to make a picture

## What that means in practice

| Task | Time on this PC |
| --- | --- |
| Write a normal answer (400 tokens, about 300 words) | **10–11 s** |
| Read a long document you give it (5,000 tokens, about 7 pages) | **14–20 s** |
| Make a picture (512×512) | **89 s** |

Worked out from the speeds measured on this PC: time is length divided by speed, and a real answer also spends a moment getting started. For scale, most people read about 4 words a second ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), so a 400-token answer takes you over a minute just to read.

## What we measured

**Writing** is how fast the AI types its answer, in tokens a second; a token is about three quarters of an English word. **Reading** is how fast it takes in what you give it: your question, a pasted text or a PDF. Reading is always much faster than writing, because the AI can read many tokens at once but has to write them one by one.

| What | Ran on | Result | Measured |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | graphics card | **37–38.4** tokens a second writing · 252–362 reading | 1 October 2026 [1] |
| Cube 4B (Gemma 4 E4B) | graphics card | **46.1** tokens a second writing | 4 October 2026 [2] |
| Cube 4B (Gemma 4 E4B) | processor only | **8.1** tokens a second writing | 4 October 2026 [2] |
| Cube 2B (Gemma 4 E2B) (second PC) | graphics card | **41.8–70.3** tokens a second writing · 945–1,101 reading | 14 October 2026 [1] |
| Picture (512×512) | graphics card | **89 s** | 1 October 2026 [3] |

How each number was measured: [More on how we measure](https://blog.greencube.app/blog/how-we-measure-ai-speed)

1. Real chats in [GreenCube](https://greencube.app/) 0.1.42 and 0.1.42–0.1.45: the speed of every answer of 100 tokens or more, read from the app's log. The range leaves out the slowest and the fastest tenth.
2. [GreenCube](https://greencube.app/) 0.1.42's own speed test, which it runs at startup to choose between the graphics card and the processor: a short answer written once on each.
3. [GreenCube](https://greencube.app/)'s picture engine (Z-Image Turbo), 512×512 pixels, 8 steps, timed from the click to the finished picture.

Where we have several runs we show the range: speeds move a little between runs on the same PC.

## What it means

### The graphics card does the work

Same PC, same AI (Cube 4B (Gemma 4 E4B)): 8.1 tokens a second on the processor alone, 46.1 on the graphics card, about **5.7 times faster**. A graphics card is built to do thousands of small sums at once for games, and running an AI is mostly that same kind of maths. [GreenCube](https://greencube.app/) times both when it starts and uses the faster one.

### The whole AI fits on the card

Cube 4B (Gemma 4 E4B) is a 4.2 GB file and the card has 6 GB of its own memory (VRAM). All of it fits, with room left for the conversation, so the card never waits for the slower memory in the rest of the PC. That is the biggest reason it runs this fast.

### A second PC with the same card

Another tester's GTX 1660 Super ran Cube 2B (Gemma 4 E2B) in [GreenCube](https://greencube.app/) 0.1.42–0.1.45: it wrote 41.8–70.3 tokens a second, and read at 945–1,101.

### The bigger Cube 12B (Gemma 4 12B)

Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 6. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.

### Pictures

Yes. One picture (512×512) took 89 s on the graphics card. A picture uses its own AI of about 6 GB and far more maths than a chat answer, so the graphics matter even more here.

## How it compares

Of the 8 PCs we measured with Cube 4B (Gemma 4 E4B), this one is **number 6** for writing speed. The [RX 6600](https://blog.greencube.app/blog/ai-on-rx-6600) writes 42–44, about 15% faster. The [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650) writes about 20, so this one is about 90% faster.

## What other tests say

Our numbers above come from one PC. These come from other people's PCs, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index), so you can check ours against them.

llama.cpp's shared test has no result for the GTX 1660 Super yet.

In Steam's November 2026 hardware survey, 1.4% of gaming PCs had the GTX 1660 Super: number 25 of the 96 graphics chips on that list. In July it was 1.5%.

What owners posted about their own PCs:

- GTX 1660 Super (6 GB): Llama 3.1 8B, llama.cpp, custom build, at 49.9 tokens a second, [their post](https://x.com/Cavemtech/status/2127824645915050297), 1 December 2026.

## What AI costs in electricity on the GTX 1660 Super

While it writes, this card alone draws about 93–116 W: [Cavemanmining measured it](https://gist.github.com/Cavemanmining/ec39cc29b95909b529c5740d15d53b1e) with the card’s own sensor (December 2026). The rest of the PC isn’t counted, so the real cost is a bit higher than this. With 116 W, and the 10.6 s this PC took for a normal answer (400 tokens), the card’s electricity costs at least:

| Where | Price per kWh | One hour of non-stop writing | 1,000 answers |
| --- | --- | --- | --- |
| The USA | $0.18 | **$0.02** | $0.06 |
| The EU (average) | €0.28 | **€0.03** | €0.10 |
| Germany | €0.36 | **€0.04** | €0.12 |
| Ireland | €0.39 | **€0.04** | €0.13 |
| Italy | €0.31 | **€0.04** | €0.11 |
| France | €0.25 | **€0.03** | €0.08 |
| Spain | €0.25 | **€0.03** | €0.09 |
| The Netherlands | €0.24 | **€0.03** | €0.08 |

Prices for homes, all taxes included: [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table), first half of 2026, homes using 2,500–4,999 kWh a year; the USA: [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a), September 2026.

## The test PC

A real tester's own PC, used the way they normally use it, not a lab machine:

- Desktop
- **Graphics:** NVIDIA GTX 1660 Super
- **Graphics memory (VRAM):** 6 GB
- **RAM:** 16 GB
- **Processor:** 16 threads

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
- [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650): about 20 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Core Ultra 5 laptop](https://blog.greencube.app/blog/ai-on-intel-core-ultra-5-laptop): 14–18 tokens a second (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/ai-on-rx-580): 10–11 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Iris Xe laptop](https://blog.greencube.app/blog/ai-on-intel-iris-xe-laptop): 5–7 tokens a second (Cube 2B (Gemma 4 E2B))

[Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) All 10 PCs in one table, and what your PC will feel like.

## FAQ

### Can a GTX 1660 Super run AI locally?

Yes. On a desktop with an NVIDIA GTX 1660 Super (6 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 37–38 tokens a second. You read about 5, so answers come out faster than you can read them.

### Can a GTX 1660 Super make AI pictures?

Yes. One picture (512×512) took 89 s on the graphics card.

### Is AI faster on the GTX 1660 Super or on the processor?

On the card, by far: 46.1 tokens a second against 8.1 on the processor, about 5.7 times faster.

### Can a GTX 1660 Super run Gemma 4 12B?

Not comfortably. GreenCube suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 6. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.

### How much electricity does AI use on a GTX 1660 Super?

The card alone draws about 116 W while it writes: at least $0.02 for an hour of non-stop writing and $0.06 for 1,000 answers in the USA (€0.03 and €0.10 in the EU (average)). The rest of the PC adds a little more.
