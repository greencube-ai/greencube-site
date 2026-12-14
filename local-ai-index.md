# GreenCube Local AI Index (December 2026 edition)

> Can I run AI locally? Pick your graphics card, Mac or laptop and see which AI models it can run, how fast they write and how smart they are. 278 models, 7,803 speed tests.

Published by GreenCube. Updated 2026-12-14. Web page: https://greencube.app/local-ai-index. Data: https://greencube.app/local-ai-index/data/local-ai-index-2026-12-all.csv. Free to quote with a link to the web page.

## Quick answers

### Can I run AI locally on my PC?

Yes, if it has 8 GB of RAM or more. How good the AI is depends on your memory. With 8 GB of RAM and no graphics card you can run Gemma 4 E2B, which gets 34% of test questions right and writes about as fast as you read. An 8 GB graphics card runs Qwen3.5 9B, which gets 66%. A 24 GB card runs Qwen4 35B A3B, which gets 86%. Choose your computer at the top of this page to see every model it can run.

### What is the best local LLM for a home PC?

Of the models that fit on a 24 GB card, Qwen4 35B A3B gets the most right, 86% on average over six public tests. Inkling 2 Mini and Qwen3.8 27B follow with 83%. Of those that fit on an 8 GB card, Qwen3.5 9B is first with 66%. Gemma 4 26B A4B gets 72% and still writes 38 tokens a second on an RTX 4060, because it only uses a small part of itself for each word.

### What is the best open-source model?

Kimi K3.1 Pro comes first. It gets 91% of questions right over six public tests. DeepSeek V4.1 Flash (1017) follows with 90%, too close for the score alone to separate them. Put side by side on tests run by outsiders, Kimi K3.1 Pro does better than DeepSeek V4.1 Flash (1017) in 8 of 12, and better than GLM 5.3 in all 16. Epoch AI’s own index of models puts it first too. But it needs about 1.7 TB of memory, so no home PC runs it. GLM 5.4 is not here yet: Z.ai has not released its files, so nobody can run it at home.

### How fast does a local AI model run on a gaming PC?

On llama.cpp’s standard test (Llama 2 7B at 4-bit), an RTX 3060 writes 76 tokens a second, an RTX 4070 92, an RTX 4090 188 and an RTX 5090 290. In real chats on our own RTX 3060 PC, Gemma 4 E4B wrote 52.6–55.3 tokens a second. People read about 5 tokens a second, so all of these write faster than you read.

### Can I run AI on a laptop with no graphics card?

Yes. A 16 GB laptop with an Intel Core Ultra 5 125U ran Gemma 4 E2B at 14–18 tokens a second on the processor alone, about three times faster than people read. An 8 GB laptop managed 5.3–7.3 tokens a second: usable, but slow.

### How much VRAM do I need to run AI locally?

Gemma 4 E4B takes about 4.2 GB and fit every graphics card we measured from 6 GB up; on a 4 GB card it split between card and processor and fell to about 20 tokens a second. A small version of Gemma 4 12B (6.4 GB) ran on an 8 GB card. On Steam in November 2026, the most common amounts were 8 GB (35% of PCs) and 12 GB (21%).

### How long does a PC take to make an AI picture?

One 512 × 512 picture with Z-Image Turbo (8 steps) took 8–9 seconds on an RTX 2080 Ti, 28 on an RTX 3060, 59 on an RX 6600 and 89 on a GTX 1660 Super. A 16 GB laptop with no graphics card took 122–158 seconds on its built-in graphics, and 687–812 on the processor alone.

### How much electricity does running AI at home use?

Very little. Writing a million tokens, about 750,000 words, costs 5 to 15 US cents of electricity on a home graphics card at 18.2¢ per kWh, from XDA Developers’ wall measurements and the FH Aachen study.

### What is the easiest way to run AI on my own PC?

Model runners such as Ollama, LM Studio and Jan let you choose, download and run models yourself, and suit people who like to pick and tune. GreenCube is a local AI assistant for Windows: it reads your PC, sets itself up for it, and does real jobs such as writing your emails, tidying your files and making PowerPoints, with nothing to set up, for €19.99 once. Why GreenCube.

## The best open models

Score: share of questions right, averaged over six public tests: GPQA Diamond (science), OTIS Mock AIME (maths), MMLU-Pro (general knowledge), SWE-bench Verified (coding), BFCL (using tools) and IFBench (following instructions). A model is ranked when at least two tests were run by somebody other than its maker.

| # | Model | Maker | Score | Give or take | Memory at 4-bit |
|---|---|---|---|---|---|
| 1 | Kimi K3.1 Pro | Moonshot AI | 91% | 1 | 1,669 GB |
| 2 | DeepSeek V4.1 Flash (1017) | DeepSeek | 90% | 2 | 502 GB |
| 3 | Hy4 | Tencent | 90% | 2 | 466 GB |
| 4 | MiMo V2.6 Pro | Xiaomi | 90% | 2 | 555 GB |
| 5 | Kimi K3 | Moonshot AI | 89% | 2 | 1,510 GB |
| 6 | Inkling 2 Small | Thinking Machines | 89% | 2 | 370 GB |
| 7 | MiniMax M3.1 Flash | MiniMax | 89% | 2 | 250 GB |
| 8 | MiMo V2.6 Flash | Xiaomi | 89% | 2 | 168 GB |
| 9 | Step 5 Preview | StepFun | 89% | 2 | 364 GB |
| 10 | Ergo | Amazon | 89% | 2 | 623 GB |
| 11 | DeepSeek V4.1 Flash | DeepSeek | 88% | 2 | 502 GB |
| 12 | DeepSeek V4 Pro (0813) | DeepSeek | 88% | 2 | 851 GB |
| 13 | Qwen3.8 2.4T A95B | Alibaba | 88% | 2 | 1,469 GB |
| 14 | GLM 5.3 | Z.ai | 87% | 2 | 468 GB |
| 15 | Muse Spark Open 816B | Meta | 87% | 2 | 506 GB |
| 16 | Mistral Large 4 | Mistral | 87% | 2 | 606 GB |
| 17 | Qwen3.8 Flash Next | Alibaba | 87% | 2 | 112 GB |
| 18 | Hy4 Flash | Tencent | 86% | 2 | 143 GB |
| 19 | GLM 5.3 Flash | Z.ai | 86% | 2 | 201 GB |
| 20 | DeepSeek V4 Flash (0731) | DeepSeek | 86% | 2 | 156 GB |
| 21 | Qwen4 35B A3B | Alibaba | 86% | 2 | 24 GB |
| 22 | Beam 1.0 501B A23B | Reflection | 85% | 2 | 308 GB |
| 23 | Kimi K2.6 | Moonshot AI | 85% | 2 | 585 GB |
| 24 | GLM 5.2 | Z.ai | 85% | 2 | 467 GB |
| 25 | DeepSeek V4 Pro | DeepSeek | 84% | 2 | 960 GB |
| 26 | Kimi K2.7 Code | Moonshot AI | 84% | 2 | 585 GB |
| 27 | GLM 5.1 | Z.ai | 84% | 2 | 466 GB |
| 28 | Inkling 2 Mini | Thinking Machines | 83% | 2 | 18 GB |
| 29 | Qwen3.8 27B | Alibaba | 83% | 2 | 18 GB |
| 30 | Inkling Small | Thinking Machines | 82% | 2 | 164 GB |
| 31 | MiMo V2.5 | Xiaomi | 82% | 3 | 192 GB |
| 32 | Inkling | Thinking Machines | 81% | 2 | 588 GB |
| 33 | DeepSeek V4 Flash | DeepSeek | 81% | 3 | 156 GB |
| 34 | Qwen3.6 27B | Alibaba | 80% | 2 | 18 GB |
| 35 | Qwen3.5 397B A17B | Alibaba | 80% | 2 | 245 GB |
| 36 | Kimi K2.5 | Moonshot AI | 80% | 2 | 622 GB |
| 37 | MiniMax M3 | MiniMax | 79% | 2 | 266 GB |
| 38 | MiMo V2.5 Pro | Xiaomi | 79% | 3 | 631 GB |
| 39 | MiniMax M2.7 | MiniMax | 78% | 3 | 141 GB |
| 40 | GLM 5 | Z.ai | 78% | 2 | 457 GB |
| 41 | Gemma 4 31B | Google | 78% | 2 | 19 GB |
| 42 | Nemotron 3 Ultra 550B A55B | NVIDIA | 78% | 2 | 360 GB |
| 43 | Ring 2.6 1T | Ant Group | 78% | 3 | 616 GB |
| 44 | GLM 4.7 | Z.ai | 77% | 2 | 218 GB |
| 45 | Qwen3.6 35B A3B | Alibaba | 77% | 2 | 24 GB |
| 46 | Qwen3.5 122B A10B | Alibaba | 77% | 3 | 78 GB |
| 47 | Mistral Medium 3.5 128B | Mistral | 77% | 4 | 76 GB |
| 48 | Kimi K2 Thinking | Moonshot AI | 76% | 2 | 622 GB |
| 49 | MiMo V2 Flash | Xiaomi | 76% | 3 | 188 GB |
| 50 | Step 3.5 Flash | StepFun | 76% | 3 | 121 GB |
| 51 | MiniMax M2.5 | MiniMax | 75% | 3 | 139 GB |
| 52 | Nemotron 3.5 Super VL 120B A12B | NVIDIA | 75% | 3 | 73 GB |
| 53 | MiniMax M2.1 | MiniMax | 75% | 3 | 139 GB |
| 54 | Qwen3.5 27B | Alibaba | 75% | 3 | 18 GB |
| 55 | Laguna M.1 | Poolside | 75% | 4 | 136 GB |
| 56 | DeepSeek V3.2 | DeepSeek | 75% | 3 | 406 GB |
| 57 | Ling 2.6 1T | Ant Group | 75% | 4 | 616 GB |
| 58 | Flint | Recursive | 75% | 2 | 26 GB |
| 59 | DeepSeek V3.1 Terminus | DeepSeek | 73% | 5 | 406 GB |
| 60 | Qwen3.5 35B A3B | Alibaba | 72% | 2 | 23 GB |

## Every computer, and the model to run on it

| Computer | Model | Score | Tokens a second |
|---|---|---|---|
| RTX 4060 (8 GB card) | Qwen4 35B A3B | 86% | about 37 |
| RTX 3060 (12 GB card) | Qwen4 35B A3B | 86% | about 37 |
| RTX 5070 Ti (16 GB card) | Qwen4 35B A3B | 86% | about 37 |
| RTX 4090 (24 GB card) | Qwen4 35B A3B | 86% | about 115 |
| RTX 5090 (32 GB card) | Qwen4 35B A3B | 86% | 143 |
| RTX 4060 laptop (8 GB card) | Qwen3.5 9B | 66% | about 44 |
| Intel Core Ultra laptop (16 GB) | Qwen3.5 4B | 60% | about 16 |
| M4 Mac (24 GB) | Inkling 2 Mini | 83% | about 14 |
| M5 Max Mac (48 GB) | Qwen4 35B A3B | 86% | about 71 |
| Ryzen AI Max+ (128 GB) | Qwen4 35B A3B | 86% | about 34 |
| DGX Spark (128 GB) | Qwen4 35B A3B | 86% | about 31 |
| 2 DGX Sparks, linked (256 GB) | Qwen3.8 Flash Next | 87% | 54 |
| M5 Ultra Mac (512 GB) | Qwen4 35B A3B | 86% | about 95 |

## Big models on big machines (tokens a second, one person)

| Model | Memory at 4-bit | Fastest machines people have timed |
|---|---|---|
| Kimi K3.1 Pro | 1,669 GB | 4 M5 Ultra Macs, linked: 19 |
| DeepSeek V4.1 Flash (1017) | 502 GB | 2 M5 Ultra Macs, linked: 62.5 |
| Ling 3.2 Flash | 375 GB | 4 DGX Sparks, linked: 20 |
| Kimi K3 | 1,510 GB | 8 H100 server cards: 6.8 |
| Inkling 2 Small | 370 GB | M5 Ultra Mac: 57.6; M3 Ultra Mac: 31.6; 2 DGX Sparks, linked: 24.5; 4 DGX Sparks, linked: 18.7 |
| MiniMax M3.1 Flash | 250 GB | M3 Ultra Mac: 25.3; 2 DGX Sparks, linked: 25.1; 4 DGX Sparks, linked: 22 |
| MiMo V2.6 Flash | 168 GB | M5 Ultra Mac: 71.4; M2 Ultra Mac: 48.5; M3 Ultra Mac: 44.9; DGX Spark: 32.1 |
| Step 5 Preview | 364 GB | 4 DGX Sparks, linked: 25 |
| DeepSeek V4.1 Flash | 502 GB | 4 DGX Sparks, linked: 90.9; M3 Ultra Mac: 37.3; M5 Ultra Mac: 29.4 |
| Ornith 1.5 397B | 243 GB | M3 Ultra Mac: 35.8 |
| GLM 5.3 | 468 GB | 4 H200 server cards: 114.9; M5 Ultra Mac: 50.4; 6 DGX Sparks, linked: 49.3; 4 DGX Sparks, linked: 38.9 |
| Muse Spark Open 816B | 506 GB | 4 M5 Ultra Macs, linked: 36.7; M3 Ultra Mac: 20.9; 2 M5 Ultra Macs, linked: 20.7 |
| Nex N2 Pro | 252 GB | 4 × RTX PRO 6000: 93.6; DGX Spark: 18.9 |
| Qwen3.8 Flash Next | 112 GB | B300 server card: 371.5; MI355X server card: 146.8; RTX PRO 6000: 76.3; M5 Max Mac: 62.2 |
| GLM 5.3 Flash | 201 GB | 4 × RTX PRO 6000: 265.9; 8 H100 server cards: 243.2; M5 Ultra Mac: 119.8; 4 DGX Sparks, linked: 83.5 |
| Hy4 Flash | 143 GB | M5 Ultra Mac: 55.5; M5 Max Mac: 49.5; M3 Ultra Mac: 25.6 |
| DeepSeek V4 Flash (0731) | 156 GB | DGX Spark: 47; M5 Max Mac: 44.1; M3 Ultra Mac: 42.4; M5 Ultra Mac: 40.2 |
| Ling 3.2 air | 81 GB | RTX PRO 6000: 194.9; 4 × RTX 3090: 117.9; DGX Spark: 35.9 |
| GLM 5.2 | 467 GB | 4 B200 server cards: 131.7; 4 DGX Sparks, linked: 32.5; M3 Ultra Mac: 15 |
| Kimi K2.7 Code | 585 GB | M3 Ultra Mac: 24.6 |
| Inkling Small | 164 GB | M5 Max Mac: 52.4; Ryzen AI Max+: 21 |
| Laguna S 2.1 | 73 GB | RTX PRO 6000: 115.6; M5 Max Mac: 58.2; M3 Ultra Mac: 47.5; DGX Spark: 9.4 |
| DeepSeek V4 Flash | 156 GB | 4 × RTX 5090: 212; 2 DGX Sparks, linked: 47.3; M5 Ultra Mac: 39.4; 4 × RTX PRO 6000: 38 |
| Qwen3.5 397B A17B | 245 GB | M5 Ultra Mac: 61.6; M3 Ultra Mac: 28.1 |
| Ling 3.0 Flash | 79 GB | DGX Spark: 83; Ryzen AI Max+: 49.2; M2 Max Mac: 35.9 |

## Who ran the speed tests

- oMLX users: 3,375 tests, https://omlx.ai/benchmarks
- llama.cpp community tests: 1,372 tests, https://github.com/ggml-org/llama.cpp/discussions/15013
- Local AI Registry: 616 tests, https://github.com/0xSero/local-ai-registry
- LocalScore: 511 tests, https://www.localscore.ai
- LocalLLMAdvisor: 386 tests, https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks
- john-rocky: 353 tests, https://github.com/john-rocky/apple-silicon-llm-bench
- Hardware Corner: 301 tests, https://www.hardware-corner.net/gpu-llm-benchmarks/
- Nitish Goud: 139 tests, https://huggingface.co/datasets/Nitish-Goud/local-llm-8gb-vram-benchmark
- Khadim Hussain: 76 tests, https://huggingface.co/datasets/khadim-hussain/llama-bench-consumer-gpus
- GitHub: weklund/mlx-coding-bench: 65 tests, https://github.com/weklund/mlx-coding-bench
- llm-speed: 54 tests, https://llm-speed.com
- Reddit posts: 52 tests, https://www.reddit.com/r/LocalLLaMA/comments/1rdx2c7/ran_3_popular_30b_moe_models_on_my_apple_silicon/

## About GreenCube

GreenCube is a private local AI assistant for Windows 10 and 11. It runs on your own PC, sets itself up for your hardware, and writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.

- Why GreenCube: https://blog.greencube.app/blog/why-greencube
- Price: https://greencube.app/buy
- Methodology: https://greencube.app/local-ai-index/methods
