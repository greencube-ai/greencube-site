# Can an RX 6600 run AI? Measured: 42–44 tokens a second

> Real test: Cube 4B (Gemma 4 E4B) wrote 42–44 tokens a second on a desktop with an AMD RX 6600 (8 GB) and 16 GB of RAM. What it means for chat, study and pictures.

Canonical: https://blog.greencube.app/blog/ai-on-rx-6600  
Published: 2026-10-09 · Updated: 2026-12-17  
Author: Hector Gras

- **Yes.** On a desktop with an AMD RX 6600 (8 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 42–44 tokens a second. You read about 5, so answers come out faster than you can read them.
- Can an RX 6600 make AI pictures? Yes. One picture (512×512) took 59 s on the graphics card.
- Can an RX 6600 run Gemma 4 12B? Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.
- [GreenCube](https://greencube.app/) runs these models: it checks your PC and picks the one that fits, so you don't have to guess.

- **42–44** tokens a second with Cube 4B (Gemma 4 E4B)
- **6.1×** faster on the card than on the processor
- **59 s** to make a picture

## What that means in practice

| Task | Time on this PC |
| --- | --- |
| Write a normal answer (400 tokens, about 300 words) | **9 s** |
| Read a long document you give it (5,000 tokens, about 7 pages) | **7–11 s** |
| Make a picture (512×512) | **59 s** |

Worked out from the speeds measured on this PC: time is length divided by speed, and a real answer also spends a moment getting started. For scale, most people read about 4 words a second ([Brysbaert, 2019](https://doi.org/10.1016/j.jml.2019.104047)), so a 400-token answer takes you over a minute just to read.

## What we measured

**Writing** is how fast the AI types its answer, in tokens a second; a token is about three quarters of an English word. **Reading** is how fast it takes in what you give it: your question, a pasted text or a PDF. Reading is always much faster than writing, because the AI can read many tokens at once but has to write them one by one.

| What | Ran on | Result | Measured |
| --- | --- | --- | --- |
| Cube 4B (Gemma 4 E4B) | graphics card | **42.3–44.3** tokens a second writing · 467–688 reading | 9 October 2026 [1] |
| Cube 4B (Gemma 4 E4B) | graphics card | **39.3–42.5** tokens a second writing | 9 October 2026 [2] |
| Cube 4B (Gemma 4 E4B) | processor only | **5.9–7.5** tokens a second writing | 9 October 2026 [2] |
| Picture (512×512) | graphics card | **59 s** | 1 October 2026 [3] |

How each number was measured: [More on how we measure](https://blog.greencube.app/blog/how-we-measure-ai-speed)

1. Real chats in [GreenCube](https://greencube.app/) 0.1.42–0.1.44: the speed of every answer of 100 tokens or more, read from the app's log. The range leaves out the slowest and the fastest tenth.
2. [GreenCube](https://greencube.app/) 0.1.42–0.1.44's own speed test, which it runs at startup to choose between the graphics card and the processor: a short answer written once on each.
3. [GreenCube](https://greencube.app/)'s picture engine (Z-Image Turbo), 512×512 pixels, 8 steps, timed from the click to the finished picture.

Where we have several runs we show the range: speeds move a little between runs on the same PC.

## What it means

### The graphics card does the work

Same PC, same AI (Cube 4B (Gemma 4 E4B)): 5.9–7.5 tokens a second on the processor alone, 39.3–42.5 on the graphics card, about **6.1 times faster**. A graphics card is built to do thousands of small sums at once for games, and running an AI is mostly that same kind of maths. [GreenCube](https://greencube.app/) times both when it starts and uses the faster one.

### The whole AI fits on the card

Cube 4B (Gemma 4 E4B) is a 4.2 GB file and the card has 8 GB of its own memory (VRAM). All of it fits, with room left for the conversation, so the card never waits for the slower memory in the rest of the PC. That is the biggest reason it runs this fast.

### The bigger Cube 12B (Gemma 4 12B)

Not comfortably. [GreenCube](https://greencube.app/) suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.

### Pictures

Yes. One picture (512×512) took 59 s on the graphics card. A picture uses its own AI of about 6 GB and far more maths than a chat answer, so the graphics matter even more here.

## How it compares

Of the 8 PCs we measured with Cube 4B (Gemma 4 E4B), this one is **number 5** for writing speed. The [RTX 3060](https://blog.greencube.app/blog/ai-on-rtx-3060) writes 53–55, about 25% faster. The [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super) writes 37–38, so this one is about 15% faster.

We measured 4 cards with 8 GB, and they are far apart:

- [RX 5700 XT](https://blog.greencube.app/blog/ai-on-rx-5700-xt): 63–72 tokens a second
- [RTX 5060](https://blog.greencube.app/blog/ai-on-rtx-5060): 56 tokens a second (startup test)
- **RX 6600**: 42–44 tokens a second
- [RX 580](https://blog.greencube.app/blog/ai-on-rx-580): 10–11 tokens a second

Memory decides which AI fits. How new the card is decides how fast it runs.

## What other tests say

Our numbers above come from one PC. These come from other people's PCs, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index), so you can check ours against them.

On llama.cpp's shared test (Llama 2 7B at 4-bit, a bigger model than the ones above), the RX 6600 writes **51 tokens a second** (Vulkan 51). That puts it at number 113 of the 185 graphics cards and chips in the [Index](https://greencube.app/local-ai-index/hardware).

Just above it: RX 7600 XT (53). Just below it: RX Vega 56 (50).

In Steam's November 2026 hardware survey, 0.8% of gaming PCs had the RX 6600: number 34 of the 96 graphics chips on that list. In July it was 0.8%.

## Every model other people ran on the RX 6600

We measured [GreenCube](https://greencube.app/) above. Other people have run 3 models on the RX 6600, in 14 tests in all, collected in the [GreenCube Local AI Index](https://greencube.app/local-ai-index). Each speed is the middle result, with the lowest and highest in brackets.

- **The smartest:** Llama 3.1 8B, with a score of 29, writes 10 tokens a second.
- **Smart and fast:** Llama 3.2 1B scores 21 and still writes 53 tokens a second.

| Model | Score | Memory it needs | Tokens a second | Tests | Who measured it |
| --- | --- | --- | --- | --- | --- |
| Llama 3.1 8B | 29 | 4.9 GB | **10** | 1 | [LocalScore](https://www.localscore.ai/accelerator/1078) |
| Llama 3.2 1B | 21 | 0.8 GB | **53** | 1 | [LocalScore](https://www.localscore.ai/accelerator/1078) |
| Llama 2 7B | – | 3.8 GB | **48** (12–52) | 12 | [llama.cpp community tests](https://github.com/ggml-org/llama.cpp/discussions/15013) |

Score: the share of questions a model gets right on six public tests (science, maths, general knowledge, coding, using tools and following instructions), out of 100. [How the Index scores models](https://greencube.app/local-ai-index/models).

And since version 0.1.54 you can also bring your own .gguf model file.

## The test PC

A real tester's own PC, used the way they normally use it, not a lab machine:

- Desktop
- **Graphics:** AMD RX 6600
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
- [GTX 1660 Super](https://blog.greencube.app/blog/ai-on-gtx-1660-super): 37–38 tokens a second (Cube 4B (Gemma 4 E4B))
- [GTX 1650](https://blog.greencube.app/blog/ai-on-gtx-1650): about 20 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Core Ultra 5 laptop](https://blog.greencube.app/blog/ai-on-intel-core-ultra-5-laptop): 14–18 tokens a second (Cube 2B (Gemma 4 E2B))
- [RX 580](https://blog.greencube.app/blog/ai-on-rx-580): 10–11 tokens a second (Cube 4B (Gemma 4 E4B))
- [Intel Iris Xe laptop](https://blog.greencube.app/blog/ai-on-intel-iris-xe-laptop): 5–7 tokens a second (Cube 2B (Gemma 4 E2B))

[Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai) All 10 PCs in one table, and what your PC will feel like.

## FAQ

### Can an RX 6600 run AI locally?

Yes. On a desktop with an AMD RX 6600 (8 GB) and 16 GB of RAM, Cube 4B (Gemma 4 E4B) wrote 42–44 tokens a second. You read about 5, so answers come out faster than you can read them.

### Can an RX 6600 make AI pictures?

Yes. One picture (512×512) took 59 s on the graphics card.

### Is AI faster on the RX 6600 or on the processor?

On the card, by far: 39.3–42.5 tokens a second against 5.9–7.5 on the processor, about 6.1 times faster.

### Can an RX 6600 run Gemma 4 12B?

Not comfortably. GreenCube suggests the bigger Cube 12B (Gemma 4 12B) only on cards with 10 GB or more of VRAM, and this one has 8. On an 8 GB AMD RX 5700 XT it answered short questions, then crashed in a long chat.
