# Local AI Index

> Can I run AI locally? Pick your graphics card, Mac or laptop and see which local LLM to run. Benchmark scores and 8,847 speed tests for 703 open models. Free data.

Published by GreenCube. Updated 2026-12-31. Web page: https://greencube.app/local-ai-index. Data: https://greencube.app/local-ai-index/data/local-ai-index-2026-12-all.csv and https://github.com/greencube-ai/Local-AI-Index. Free to quote with a link to the web page.

## Quick answers

### Can I run AI locally on my PC?

Yes, if it has 8 GB of RAM or more. How good the AI is depends on your memory. With 8 GB of RAM and no graphics card you can run Gemma 4 E2B, which gets 34% of test questions right and writes about as fast as you read. An 8 GB graphics card runs Qwen3.5 9B, which gets 66%. A 24 GB card runs Muse Glimmer 1.5 30B, which gets 89%. Choose your computer at the top of this page to see every model it can run.

### What is the best local LLM for a home PC?

Of the models that fit on a 24 GB card, Muse Glimmer 1.5 30B gets the most right, 89% on average over six public tests. Qwen4 35B A3B follows with 86% and Qwen3.8 27B with 83%. Of those that fit on an 8 GB card, Qwen3.5 9B is first with 66%. Gemma 4 26B A4B gets 72% and still writes 38 tokens a second on an RTX 4060, because it only uses a small part of itself for each word.

### What is the best open-source model?

Kimi K3.1 Pro comes first. It gets 92% of questions right over six public tests. DeepSeek V4.1 Flash (1214) gets the same, too close for the score alone to separate them. Put side by side on tests run by outsiders, each of them does better in 2 of 5, and Kimi K3.1 Pro does better than GLM 5.3 in all 16. Epoch AI’s own index of models puts it first too. But it needs about 1.7 TB of memory, so no home PC runs it.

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

With an app that downloads and runs the model for you. Ollama, LM Studio and Jan are free and work on Windows, Mac and Linux. GreenCube, made by the team behind this Index, sets each model up for your PC by itself; it is open source and runs on Windows and Linux.

## The best open models

Score: share of questions right, averaged over six public tests: GPQA Diamond (science), OTIS Mock AIME (maths), MMLU-Pro (general knowledge), SWE-bench Verified (coding), BFCL (using tools) and IFBench (following instructions). A model is ranked once two testers other than its maker have tested it, or one has and that tester’s results alone pin the score to within 5 points.

| # | Model | Maker | Score | Give or take | Memory at 4-bit |
|---|---|---|---|---|---|
| 1 | Kimi K3.1 Pro | Moonshot AI | 92% | 1 | 1,669 GB |
| 2 | DeepSeek V4.1 Flash (1214) | DeepSeek | 92% | 2 | 502 GB |
| 3 | Mistral 5 Flash (Preview) | Mistral | 91% | 2 | 241 GB |
| 4 | DeepSeek V4.1 Flash (1017) | DeepSeek | 91% | 2 | 502 GB |
| 5 | Hy4 | Tencent | 91% | 2 | 466 GB |
| 6 | MiMo V2.6 Pro | Xiaomi | 90% | 2 | 555 GB |
| 7 | Kimi K3 | Moonshot AI | 90% | 2 | 1,510 GB |
| 8 | Inkling 2 Small | Thinking Machines | 90% | 2 | 370 GB |
| 9 | Mistral 5 Nano (Preview) | Mistral | 89% | 2 | 54 GB |
| 10 | Ergo | Amazon | 89% | 2 | 623 GB |
| 11 | MiniMax M3.1 Flash | MiniMax | 89% | 2 | 250 GB |
| 12 | Step 5 Preview | StepFun | 89% | 2 | 364 GB |
| 13 | Muse Glimmer 1.5 30B | Meta | 89% | 2 | 17 GB |
| 14 | DeepSeek V4 Pro (0813) | DeepSeek | 89% | 2 | 851 GB |
| 15 | DeepSeek V4.1 Flash | DeepSeek | 89% | 2 | 502 GB |
| 16 | MiMo V2.6 Flash | Xiaomi | 89% | 2 | 168 GB |
| 17 | Hy4 Preview | Tencent | 89% | 2 | 418 GB |
| 18 | GLM 5.4 | Z.ai | 88% | 2 | 429 GB |
| 19 | Qwen3.8 2.4T A95B | Alibaba | 88% | 2 | 1,469 GB |
| 20 | GLM 5.3 | Z.ai | 88% | 2 | 468 GB |
| 21 | Muse Spark Open 816B | Meta | 88% | 2 | 506 GB |
| 22 | Mistral Large 4 | Mistral | 87% | 2 | 606 GB |
| 23 | Qwen3.8 Flash Next | Alibaba | 87% | 2 | 112 GB |
| 24 | GLM 5.3 Flash | Z.ai | 87% | 2 | 201 GB |
| 25 | DeepSeek V4 Flash (0731) | DeepSeek | 87% | 2 | 156 GB |
| 26 | Hy4 Flash | Tencent | 87% | 3 | 143 GB |
| 27 | Qwen4 35B A3B | Alibaba | 86% | 2 | 24 GB |
| 28 | Kimi K2.6 | Moonshot AI | 85% | 2 | 585 GB |
| 29 | GLM 5.2 | Z.ai | 85% | 2 | 467 GB |
| 30 | Beam 1.0 501B A23B | Reflection | 84% | 2 | 308 GB |
| 31 | Kimi K2.7 Code | Moonshot AI | 84% | 2 | 585 GB |
| 32 | DeepSeek V4 Pro | DeepSeek | 84% | 2 | 960 GB |
| 33 | Nex N2 Pro | Nex AGI | 83% | 2 | 252 GB |
| 34 | Qwen3.8 27B | Alibaba | 83% | 2 | 18 GB |
| 35 | Inkling 2 Mini | Thinking Machines | 83% | 2 | 18 GB |
| 36 | GLM 5.1 | Z.ai | 83% | 2 | 466 GB |
| 37 | Inkling Small | Thinking Machines | 82% | 2 | 164 GB |
| 38 | MiMo V2.5 | Xiaomi | 82% | 3 | 192 GB |
| 39 | Inkling | Thinking Machines | 81% | 2 | 588 GB |
| 40 | Ornith 1.5 35B A3B | Ornith AI | 80% | 3 | 23 GB |
| 41 | DeepSeek V4 Flash | DeepSeek | 80% | 3 | 156 GB |
| 42 | Qwen3.5 397B A17B | Alibaba | 80% | 2 | 245 GB |
| 43 | Kimi K2.5 | Moonshot AI | 80% | 2 | 622 GB |
| 44 | Intern S1 Pro | Shanghai AI Lab | 80% | 5 | 551 GB |
| 45 | Ring 2.6 1T | Ant Group | 79% | 3 | 616 GB |
| 46 | DeepSeek V3.2 Speciale | DeepSeek | 79% | 4 | 406 GB |
| 47 | MiniMax M3 | MiniMax | 79% | 2 | 266 GB |
| 48 | Qwen3.6 27B | Alibaba | 79% | 2 | 18 GB |
| 49 | Qwen3.5 122B A10B | Alibaba | 78% | 2 | 78 GB |
| 50 | Gemma 4 31B | Google | 78% | 2 | 19 GB |
| 51 | GLM 5 | Z.ai | 78% | 2 | 457 GB |
| 52 | Step 3.5 Flash | StepFun | 78% | 2 | 121 GB |
| 53 | Muse Glimmer 30B | Meta | 78% | 3 | 17 GB |
| 54 | Nemotron 3 Ultra 550B A55B | NVIDIA | 78% | 2 | 360 GB |
| 55 | GLM 4.7 | Z.ai | 77% | 2 | 218 GB |
| 56 | MiniMax M2.7 | MiniMax | 77% | 3 | 141 GB |
| 57 | Qwen3.6 35B A3B | Alibaba | 77% | 2 | 24 GB |
| 58 | Qwen3.5 27B | Alibaba | 77% | 3 | 18 GB |
| 59 | Nemotron 3.5 Super VL 120B A12B | NVIDIA | 76% | 3 | 73 GB |
| 60 | Kimi K2 Thinking | Moonshot AI | 76% | 2 | 622 GB |

## Every computer, and the model to run on it

| Computer | Model | Score | Tokens a second |
|---|---|---|---|
| RTX 4060 (8 GB card) | Qwen4 35B A3B | 86% | ~30 |
| RTX 3060 (12 GB card) | Qwen4 35B A3B | 86% | ~37 |
| RTX 5070 Ti (16 GB card) | Qwen4 35B A3B | 86% | ~48 |
| RTX 4090 (24 GB card) | Muse Glimmer 1.5 30B | 89% | ~46 |
| RTX 5090 (32 GB card) | Muse Glimmer 1.5 30B | 89% | ~66 |
| RTX 4060 laptop (8 GB card) | Gemma 4 26B A4B | 72% | ~31 |
| Intel Core Ultra laptop (16 GB) | Qwen3.5 4B | 59% | ~16 |
| M4 Mac (24 GB) | Inkling 2 Mini | 83% | ~14 |
| M5 Max Mac (48 GB) | Muse Glimmer 1.5 30B | 89% | ~27 |
| Ryzen AI Max+ (128 GB) | Mistral 5 Nano (Preview) | 89% | 20 |
| DGX Spark (128 GB) | Mistral 5 Nano (Preview) | 89% | ~27 |
| 2 DGX Sparks, linked (256 GB) | Mistral 5 Nano (Preview) | 89% | ~27 |
| M5 Ultra Mac (512 GB) | Inkling 2 Small | 90% | ~38 |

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

## Models that need special software

No 4-bit file for home apps, so no memory, speed or score.

- A.X K1 (SK Telecom): No GGUF yet. Runs with its maker’s versions of vLLM or SGLang, on servers.
- ALoDLM 8B (Amazon): Runs with its maker’s own code.
- Agnes 3.1 Pro (Agnes AI): No GGUF yet. Runs with vLLM, on servers.
- Aria 25B (Rhymes AI): No GGUF yet. Runs with vLLM or Transformers.
- Aya Vision 8B (Cohere): No GGUF yet. Runs with Transformers, a Python toolkit.
- BAGEL 7B (ByteDance): Runs with its maker’s own code.
- Basil 1B (Rhine AI Lab): No GGUF yet. Runs with its maker’s own code.
- BerryLM OS 18B (RWB): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- BitNet b1.58 2B (Microsoft): Runs with bitnet.cpp, Microsoft’s own program, on a normal processor.
- Chroma 4B (FlashLabs): No GGUF yet. Runs with Transformers, a Python toolkit.
- DeepSeek VL2 (DeepSeek): No GGUF yet. Runs with its maker’s own code.
- DiffusionGemma 26B A4B (Google): A GGUF exists, but it needs a special version of llama.cpp. Also runs with Transformers.
- Dolphin (document reader) (ByteDance): No GGUF yet. Runs with Transformers, a Python toolkit.
- ERNIE 4.5 VL 28B A3B Thinking (Baidu): Runs with vLLM or Transformers. Nobody has made a 4-bit GGUF yet.
- FLUNG 8B (Black Forest Labs): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- FastVLM 0.5B (Apple): Runs with Apple’s own code or Transformers.
- Fuyu 8B (Adept): No GGUF yet. Runs with Transformers, a Python toolkit.
- Gemma 4 E2B Skyfall (KamilPyc): Runs only on Macs with an Apple chip and macOS 27, with LiteRT-LM, Google’s own program.
- GigaEdge 129M (Sber): Runs only with its maker’s own kit for smart homes.
- GroundAnything VLM (GroundingPI): Runs with its maker’s version of SGLang, on servers.
- HRM Text 1B (Sapient Intelligence): Runs with Transformers, a Python toolkit. Nobody has made a 4-bit GGUF yet.
- HY Embodied 0.5 2B (Tencent): No GGUF yet. Runs with Transformers, a Python toolkit.
- Huginn 3.5B (University of Maryland): Runs with Transformers, a Python toolkit. Normal llama.cpp doesn’t know it.
- Hunyuan Large 389B A52B (Tencent): No GGUF yet. Runs with vLLM, on servers.
- Hy3 Preview (Tencent): No GGUF yet. Runs with vLLM or SGLang, on servers.
- IQuest Coder V1 40B Loop (IQuest Lab): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- Idefics2 8B (Hugging Face): No GGUF yet. Runs with Transformers, a Python toolkit.
- Interfaze 1.1 Lite (Interfaze): No GGUF yet. Runs with vLLM or Transformers.
- Janus 1.3B (DeepSeek): No GGUF yet. Runs with its maker’s own code.
- KLM 1.6 Chat 99M (Minima Labs): No GGUF yet. Runs with Transformers, a Python toolkit.
- Kimi VL A3B Thinking (April 2025) (Moonshot AI): No GGUF of this version. Runs with vLLM or Transformers.
- LLaDA 2.0 Uni (Ant Group): No GGUF yet. Runs with its maker’s own code.
- LLaDA 3.0 Air (Preview) (Ant Group): No GGUF yet. Runs with its maker’s version of SGLang, on servers.
- LLaDA 8B (GSAI, Renmin University): A GGUF exists, but only a special llama.cpp program opens it. The usual apps don’t.
- LLaVA OneVision 2.5 4B (LMMs Lab): No GGUF yet. Runs with vLLM or Transformers.
- Lance (ByteDance): Runs with its maker’s own code, on a very big graphics card.
- LingSante 3.1 flash (Ant Group): Runs with vLLM or SGLang, on servers. The only GGUF so far is a very big 8-bit one.
- Llama 3.1 Nemotron Nano VL 8B (NVIDIA): No GGUF yet. Runs with Transformers, a Python toolkit.
- Llama 3.2 90B Vision (Meta): Runs with Transformers, a Python toolkit. Normal llama.cpp can’t open its GGUF.
- LocateAnything 3B (NVIDIA): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- LongCat Flash Lite (Meituan): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with SGLang.
- LongCat Next (Meituan): No GGUF yet. Runs with Transformers or SGLang, on several big graphics cards.
- Loyal Puli 1.5 30B (Loyal AI): Runs with its maker’s own code on a Mac or an NVIDIA card. Its small GGUF needs a changed version of llama.cpp, and the normal GGUF is bigger.
- Loyal Puli 30B (Loyal AI): Runs with its maker’s own code, or with vLLM after unpacking it. The normal GGUF is much bigger than the original.
- Marin Mochi 535B A23B (Marin): No GGUF yet. Runs with its maker’s version of vLLM, on servers.
- Ming Flash Omni 2.0 (Ant Group): No GGUF yet. Runs with its maker’s own code.
- MiniCPM SALA 9B (OpenBMB): No GGUF yet. Runs with Transformers or its maker’s version of SGLang.
- MiniMax M1 80k (MiniMax): No GGUF yet. Runs with vLLM, on servers.
- MiniMax Text 01 (MiniMax): No GGUF yet. Runs with vLLM, on servers.
- Mirage (Cactus Compute): No GGUF yet. Runs only with Cactus, its maker’s own engine.
- Molmo 72B (Ai2): No GGUF yet. Runs with vLLM or Transformers.
- Molmo 7B D (Ai2): No GGUF yet. Runs with vLLM or Transformers.
- Molmo3 8B (Ai2): No GGUF yet. Runs with vLLM or Transformers.
- Moondream 1 (Moondream): Runs with Transformers, a Python toolkit.
- Moondream 3 Preview (Moondream): No GGUF yet. Runs with Transformers, a Python toolkit.
- NVLM D 72B (NVIDIA): No GGUF yet. Runs with Transformers, a Python toolkit.
- Naive N0.5 Flash (Naive AI): Runs with Transformers, on servers. Normal llama.cpp doesn’t know it.
- Needle 2 (Cactus Compute): No GGUF yet. Runs only with Cactus, its maker’s own engine.
- Needle 3 (Cactus Compute): No GGUF yet. Runs only with Cactus, its maker’s own engine.
- Nemotron Labs Diffusion 14B (NVIDIA): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- Nemotron Labs Diffusion 3B (NVIDIA): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- Nemotron Labs Diffusion 8B (NVIDIA): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- Nemotron Labs Dory 1.0 4B (NVIDIA): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with a changed vLLM.
- North Micro Vision 2.4B (Cohere): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with vLLM or Transformers.
- Nous Hermes 2 Vision Alpha (Nous Research): Runs with its maker’s own code. Its GGUF was made for an old, changed llama.cpp.
- OLMo 7B (Ai2): No GGUF yet. Runs with Transformers, a Python toolkit.
- OrbitLM 1.8B Thinking (Sber): No GGUF yet. Runs with Transformers, or with vLLM and its maker’s own add-on.
- Ovis 2.5 9B (Alibaba): No GGUF yet. Runs with vLLM or Transformers.
- Ovis 2.6 30B A3B (Alibaba): No GGUF yet. Runs with vLLM or Transformers.
- Pack of Pups 35B (Loyal AI): Runs with vLLM after unpacking it with its maker’s code, on servers. The GGUF is much bigger than the original.
- PaliGemma 3B (Google): No GGUF yet. Runs with Transformers, a Python toolkit.
- Patram 1.5 7B (BharatGen): No GGUF yet. Runs with Transformers, a Python toolkit.
- Phi-3 Vision (Microsoft): Runs with Transformers, a Python toolkit. Normal llama.cpp doesn’t know it.
- Phi-3.5 Vision (Microsoft): Runs with Transformers, a Python toolkit. Normal llama.cpp doesn’t know it.
- Realtime Venus 9B (Ant Group): No GGUF yet. Runs with its maker’s own code.
- Ring 2.5 1T (Ant Group): No GGUF yet. Runs with its maker’s version of SGLang, on servers.
- Sage NCP Preview 9B Agent (Shanghai AI Lab): No GGUF yet. Runs with LMDeploy or vLLM.
- SenseNova Loop 9B Preview (SenseTime): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with Transformers.
- SenseNova U1 8B (SenseTime): Runs with its maker’s own code. The usual apps can’t make its pictures.
- SenseNova U1.5 8B (SenseTime): Runs with its maker’s own code. The usual apps can’t make its pictures.
- SherryOmni 1.0 (Valendra): No GGUF yet. Runs with special versions of vLLM or SGLang.
- Snowflake Arctic (Snowflake): Runs with vLLM or Transformers, on servers. The only GGUF so far is a 2-bit one.
- SpatialLM Llama 1B (Manycore): No GGUF yet. Runs with its maker’s own code.
- StarVector 8B (StarVector): Runs with Transformers, a Python toolkit. Normal llama.cpp doesn’t know it.
- Superintelligence 1 (Plasmova): A GGUF exists, but it needs its maker’s own version of llama.cpp.
- VLX Seek 1.5 10B (Om AI Lab): Runs only with its maker’s own code. Normal llama.cpp doesn’t know it.
- Velvet 2 12B A2.7B (Almawave): No GGUF yet. Runs with Transformers, a Python toolkit.
- Viridian 1 8B Preview (Sber): No GGUF yet. Runs with vLLM and its maker’s own add-on.
- Viridian 1 8B Preview Flash (Sber): No GGUF yet. Runs with vLLM and its maker’s own add-on.
- WeDLM 8B (Tencent): A GGUF exists, but it needs a changed version of llama.cpp. Also runs with its maker’s own code.
- Xing 4.1 Flash (China Telecom): Runs with its maker’s add-on for vLLM or a new version of SGLang, on servers. The only GGUF so far is a 3-bit one that needs a changed app.
- Youtu Parsing Omni (Tencent): No GGUF yet. Runs with vLLM or Transformers.
- ZDTaichu 5.0 9B (Zidong Taichu): Runs with vLLM or Transformers. A GGUF exists, but not from its maker.
- ZDTaichu 5.1 4B (Zidong Taichu): No GGUF yet. Runs with vLLM or Transformers.

## Who ran the speed tests

- oMLX users: 3,492 tests, https://omlx.ai/benchmarks
- llama.cpp community tests: 1,372 tests, https://github.com/ggml-org/llama.cpp/discussions/15013
- Local AI Registry: 1,043 tests, https://github.com/0xSero/local-ai-registry
- LocalScore: 513 tests, https://www.localscore.ai
- LocalLLMAdvisor: 431 tests, https://huggingface.co/datasets/LocalLLMAdvisor/local-llm-advisor-benchmarks
- john-rocky: 353 tests, https://github.com/john-rocky/apple-silicon-llm-bench
- Hardware Corner: 301 tests, https://www.hardware-corner.net/gpu-llm-benchmarks/
- localmaxxing.com: 271 tests, https://www.localmaxxing.com/en/runs/cmrxhw662007do401l63khn34
- Nitish Goud: 164 tests, https://huggingface.co/datasets/Nitish-Goud/local-llm-8gb-vram-benchmark
- Hugging Face posts: 106 tests, https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Khadim Hussain: 76 tests, https://huggingface.co/datasets/khadim-hussain/llama-bench-consumer-gpus
- GitHub: weklund/mlx-coding-bench: 65 tests, https://github.com/weklund/mlx-coding-bench

## About GreenCube

GreenCube runs AI models on your Windows or Linux PC. It reads your PC and adapts every model to it, so each one runs the best way it can: the models it suggests, or a model file you bring. 100% private, works offline.

- Why GreenCube: https://blog.greencube.app/blog/why-greencube
- Download: https://greencube.app/download
- Methodology: https://greencube.app/local-ai-index/methods
