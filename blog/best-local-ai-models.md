# Best local AI model for your PC, by RAM and graphics card

> The best local AI model for your PC in December 2026: picks for laptops with no graphics card and for 4, 6, 8, 12, 16 and 24 GB cards, with speeds and test scores.

Canonical: https://blog.greencube.app/blog/best-local-ai-models  
Published: 2026-08-03 · Updated: 2026-12-26  
Author: Hector Gras

- 8 GB graphics card or better and 32 GB of RAM: **Qwen4 35B A3B**, right on 85% of test questions.
- 24 GB graphics card: **Muse Glimmer 1.5 30B**, right on 88%.
- Laptop with no graphics card: **Qwen3.5 4B**.
- For your exact PC, pick it on the [Local AI Index](https://greencube.app/local-ai-index): 200 computers, free.
- Rather not do the sizing yourself? [GreenCube](https://greencube.app/) reads your graphics card and RAM and picks a model that fits with room to spare.

These are the picks of our [Local AI Index](https://greencube.app/local-ai-index) on 26 December 2026: the model that gets the most test questions right and still writes fast enough on that PC. A token is about three quarters of a word, and people read about 5 a second. A speed with ~ is an estimate.

## The best model for your PC

| Your PC | Best model | Questions right | Writes (tokens/s) |
| --- | --- | --- | --- |
| Laptop, no graphics card, 8 or 16 GB RAM | **Qwen3.5 4B** | 59% | **~7 to ~16** |
| GTX 1650 (4 GB) | **Qwen3.5 4B** | 59% | **~20** |
| GTX 1660 Super (6 GB), 16 GB RAM | **Qwen3.5 4B** | 59% | **~56** |
| RTX 4060 (8 GB), 8 GB RAM | **Qwen3.5 9B** | 66% | **45** |
| RTX 4060 (8 GB), 16 GB RAM | **Gemma 4 26B A4B** | 72% | **38** |
| RTX 5060 (8 GB), 32 GB RAM | **Qwen4 35B A3B** | 85% | **30** |
| RTX 3060 (12 GB), 16 GB RAM | **Inkling 2 Mini** | 83% | **29** |
| RTX 3060 (12 GB), 32 GB RAM | **Qwen4 35B A3B** | 85% | **~37** |
| RTX 5080 (16 GB) | **Qwen4 35B A3B** | 85% | **~48** |
| RTX 4090 (24 GB) | **Muse Glimmer 1.5 30B** | 88% | **~48** |
| RTX 5090 (32 GB) | **Muse Glimmer 1.5 30B** | 88% | **~70** |

Every card has its own page in [Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai), or you can type yours into [the checker](https://blog.greencube.app/blog/can-my-pc-run-ai#checker).

## Small models we timed ourselves

These are real chats with Gemma 4 in [GreenCube](https://greencube.app/) on 10 PCs.

| Your PC | Model size that fits | What we measured |
| --- | --- | --- |
| 8 GB laptop, no graphics card | Small, about 2–3 GB (Gemma 4 E2B, 2.6 GB) | **5–7** tokens/s in real chats; close other apps first |
| 16 GB laptop, no graphics card | Small for speed; about 4 GB works but slowly | E2B **14–18** tokens/s; E4B **8–10** |
| 4 GB graphics card | About 2–3 GB fits whole; 4 GB spills | E4B (4.2 GB, partly in RAM) about **20** tokens/s on a GTX 1650 |
| 6 GB graphics card | About 4–4.5 GB | E4B **35–38** tokens/s on a GTX 1660 Super |
| 8 GB graphics card | About 4–6 GB | E4B **56–72** on recent cards (about 11 on an old RX 580) |
| 12 GB+ graphics card | About 6–10 GB: 12B-class models | E4B **50–55** on 12 GB; 12B needs 10 GB+ for long chats |

## Why "fits" matters more than "biggest"

Most models have to fit whole on the graphics card. Mixture-of-experts models, like Qwen4 35B A3B and Gemma 4 26B A4B, are the exception: they use only a small part of the model for each word, so they still run well with part of it in RAM.

When any other model spills out of the card, it can end up slower than having no card at all. On an 8 GB RX 5700 XT, Gemma 4 12B wrote 35.6 tokens a second fully on the card, 5.9 with part of it off the card, and 4.3 with even less on it. That last number is slower than a smaller model running with no card. The whole test is in [how much VRAM you need for AI](https://blog.greencube.app/blog/how-much-vram-for-ai).

Fitting for one question isn't the same as fitting for a chat, either. The same 12B model fit on the 8 GB card for a short question, then crashed every time the conversation grew, because the conversation needs room on the card too. That's what the 1.5 GB of headroom is for.

And small is often good enough. On a 16 GB laptop, Gemma 4 E2B gave a complete study answer in 20 seconds and got 5 of 5 quick fact checks right. E4B explained things better but took 112 seconds. There's more in [E2B vs E4B, measured](https://blog.greencube.app/blog/gemma-4-e2b-vs-e4b).

## The models we measured

| Model | File size | Best on | Licence |
| --- | --- | --- | --- |
| Gemma 4 E2B | 2.6 GB | Laptops, 8–16 GB RAM | Apache 2.0 |
| Gemma 4 E4B | 4.2 GB | Graphics cards with 6 GB or more | Apache 2.0 |
| Gemma 4 12B | about 6.7 GB | Graphics cards with 10–12 GB or more | Apache 2.0 |

For any other model that isn't a mixture of experts, the same rule applies: take the file size, add about 1.5 GB, and compare that with your VRAM. The Gemma details are in [Gemma 4 requirements](https://blog.greencube.app/blog/gemma-4-requirements).

## How to check your VRAM

1. Press Ctrl + Shift + Esc to open Task Manager.
2. Go to Performance, then GPU.
3. Look at Dedicated GPU memory: that's your VRAM. If there's no dedicated memory, use a small model in RAM.

Then pick your card on the [Local AI Index](https://greencube.app/local-ai-index) to see every model that fits it.

Free apps like LM Studio, Jan and Ollama let you choose the model yourself ([12 apps compared](https://blog.greencube.app/blog/best-offline-ai-chatbot)). If you'd rather not pick at all, [GreenCube](https://greencube.app/) reads your card and RAM and chooses a model that fits with room to spare.

## FAQ

### What is the best local AI model?

On a PC with an 8 GB graphics card or better and 32 GB of RAM, Qwen4 35B A3B: it gets 85% of test questions right. On a 24 GB card, Muse Glimmer 1.5 30B gets 88%. On a laptop with no graphics card, Qwen3.5 4B.

### What is the best local AI model for a laptop without a graphics card?

Qwen3.5 4B gives the best answers among models that keep up with your reading on a laptop. For more speed, Gemma 4 E2B (2.6 GB) wrote 14 to 18 tokens a second on our 16 GB laptop and 5 to 7 on an 8 GB one.

### What is the best local AI model for an 8 GB graphics card?

With 32 GB of RAM, Qwen4 35B A3B: an RTX 5060 wrote 30 tokens a second with it. With 16 GB of RAM, Gemma 4 26B A4B, at 38 on an RTX 4060. With 8 GB of RAM, Qwen3.5 9B, at 45 on an RTX 4060.

### How do I know if a model fits my graphics card?

Add about 1.5 GB to the model file's size, for the conversation and Windows. If the total is less than your card's dedicated GPU memory (Task Manager, Performance, GPU), it fits.

### Do I need to pick a model myself?

In free apps like LM Studio, Jan or Ollama, yes. GreenCube checks your card and RAM and picks one that fits for you.
