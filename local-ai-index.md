# GreenCube Local AI Index (December 2026 edition)

> Independent numbers on local AI: how fast AI runs on 185 graphics cards and chips and on 10 real home PCs, how smart the open models that fit a home PC are, picture times, energy, and what PCs people own.

Published by GreenCube on 8 December 2026. Web page: https://greencube.app/local-ai-index. Data: https://greencube.app/local-ai-index/data/local-ai-index-2026-12.csv (CSV, 34 rows). Free to quote and republish under CC BY 4.0 with a link to the web page.

## Key findings

- **Fastest graphics cards**: RTX 5090: 290 tokens a second. RTX PRO 6000 Blackwell 274, on llama.cpp’s standard test. The RTX 3060, one of the two most common cards, does 76.
- **Smartest open model for a home PC**: Qwen4 35B-A3B: 24.7 on the Intelligence Index, released 4 December. Owners run it at 15 to 37 tokens a second on 8 to 16 GB graphics cards, with the rest in system memory.
- **No graphics card**: 14–18 tokens a second on a 16 GB laptop with a 2B model: about three times faster than you read.

## Quick answers

### How fast does a local AI model run on a gaming PC?

On llama.cpp’s standard test (Llama 2 7B at 4-bit), an RTX 3060 writes 76 tokens a second, an RTX 4070 92, an RTX 4090 188 and an RTX 5090 290. In real chats on our own RTX 3060 PC, a 4B model wrote 52.6–55.3 tokens a second. People read about 5 tokens a second, so all of these write faster than you read.

### Can I run AI on a laptop with no graphics card?

Yes. A 16 GB laptop with an Intel Core Ultra 5 125U ran a 2B model (Gemma 4 E2B) at 14–18 tokens a second on the processor alone, about three times faster than people read. An 8 GB laptop managed 5.3–7.3 tokens a second: usable, but slow.

### How much VRAM do I need to run AI locally?

A 4B model takes about 4.2 GB and fit every graphics card we measured from 6 GB up; on a 4 GB card it split between card and processor and fell to about 20 tokens a second. A 12B model (6.4 GB) ran on an 8 GB card. On Steam in November 2026, the most common amounts were 8 GB (35% of PCs) and 12 GB (21%).

### What is the smartest open-source model that runs on a home PC?

On the Artificial Analysis Intelligence Index v5.0.1, Qwen4 35B-A3B scores 24.7, the highest of the open models that fit a home PC (read 8 December 2026). It doesn’t need a big graphics card: only 3B of its weights work on each word, and owners report about 30 tokens a second on an 8 GB card with 32 GB of RAM. Qwen3.8-27B and Inkling 2 Mini follow at 20. [Can your PC run Qwen4 35B-A3B?](https://blog.greencube.app/blog/qwen4-35b-a3b-requirements)

### How long does a PC take to make an AI picture?

One 512 × 512 picture with Z-Image Turbo (8 steps) took 8–9 seconds on an RTX 2080 Ti, 28 on an RTX 3060, 59 on an RX 6600 and 89 on a GTX 1660 Super. A 16 GB laptop with no graphics card took 122–158 seconds on its built-in graphics, and 687–812 on the processor alone.

### How much electricity does running AI at home use?

Very little. Writing a million tokens, about 750,000 words, costs 5 to 15 US cents of electricity on a home graphics card at 18.2¢ per kWh, from XDA Developers’ wall measurements and the FH Aachen study.

### What is the easiest way to run AI on my own PC?

Model runners such as Ollama, LM Studio and Jan let you choose, download and run models yourself, and suit people who like to pick and tune. GreenCube is a local AI assistant for Windows: it reads your PC, sets itself up for it, and does real jobs such as writing your emails, tidying your files and making PowerPoints, with nothing to set up, for €19.99 once. [Why GreenCube](https://blog.greencube.app/blog/why-greencube).

## Speed by graphics card (llama.cpp's standard test, Llama 2 7B at 4-bit, tokens per second writing the answer)

| Graphics card or chip | Kind | Tokens/s | Backend |
|---|---|---|---|
| RTX 5090 | Desktop card | 290 | CUDA |
| RTX PRO 6000 Blackwell | Workstation / datacenter | 274 | CUDA |
| H100 80 GB | Workstation / datacenter | 268 | CUDA |
| Instinct MI300X | Workstation / datacenter | 233 | ROCm |
| A100 80 GB | Workstation / datacenter | 191 | CUDA |
| RTX 4090 D | Desktop card | 189 | CUDA |
| RTX 4090 | Desktop card | 188 | Vulkan |
| RTX 5080 | Desktop card | 185 | Vulkan |
| RX 7900 XTX | Desktop card | 183 | Vulkan |
| Apple M5 Ultra | Apple | 179 | Metal |
| RTX 5070 Ti | Desktop card | 177 | CUDA |
| RTX 6000 Ada | Workstation / datacenter | 176 | CUDA |
| RTX 3090 Ti | Desktop card | 171 | CUDA |
| RTX 3090 | Desktop card | 164 | Vulkan |
| A100 | Workstation / datacenter | 161 | Vulkan |
| RTX 5090 Laptop | Laptop card | 156 | CUDA |
| RTX 5090 Mobile | Laptop card | 154 | Vulkan |
| L40 | Workstation / datacenter | 152 | CUDA |
| RTX 4080 Super | Desktop card | 148 | CUDA |
| AI Pro R9700 | Workstation / datacenter | 146 | Vulkan |
| RTX 4080 | Desktop card | 142 | CUDA |
| RTX A5000 | Workstation / datacenter | 140 | Vulkan |
| RTX 3080 | Desktop card | 140 | CUDA |
| RTX A6000 | Workstation / datacenter | 139 | CUDA |
| RX 9070 XT | Desktop card | 137 | Vulkan |
| RTX 4070 Ti Super | Desktop card | 132 | CUDA |
| RTX PRO 4000 Blackwell | Workstation / datacenter | 132 | CUDA |
| Tesla V100 | Workstation / datacenter | 130 | Vulkan |
| RTX 5070 | Desktop card | 128 | CUDA |
| A30 | Workstation / datacenter | 125 | CUDA |
| Instinct MI210 | Workstation / datacenter | 125 | ROCm |
| A40 | Workstation / datacenter | 124 | CUDA |
| RX 7900 XT | Desktop card | 123 | Vulkan |
| Pro W7900 | Workstation / datacenter | 121 | ROCm |
| Apple M5 Max | Apple | 120 | Metal |
| RX 9070 | Desktop card | 120 | Vulkan |
| RX 7800 XT | Desktop card | 118 | Vulkan |
| RX 7900 GRE | Desktop card | 116 | Vulkan |
| Apple M3 Ultra | Apple | 116 | Vulkan |
| Intel Arc Pro B70 | Workstation / datacenter | 114 | Vulkan |
| RTX 4070 Ti | Desktop card | 111 | Vulkan |
| Instinct MI100 | Workstation / datacenter | 110 | ROCm |
| Titan V | Workstation / datacenter | 109 | CUDA |
| RTX 4070 Super | Desktop card | 109 | Vulkan |
| Instinct MI50 | Workstation / datacenter | 109 | Vulkan |
| RX 6900 XT | Desktop card | 108 | Vulkan |
| RTX 2080 Ti | Desktop card | 108 | CUDA |
| Intel B70 | Desktop card | 107 | SYCL |
| Radeon Pro VII | Workstation / datacenter | 106 | Vulkan |
| Quadro RTX 6000 | Workstation / datacenter | 103 | CUDA |
| Quadro RTX 8000 | Workstation / datacenter | 103 | CUDA |
| RX 6800 | Desktop card | 101 | Vulkan |
| Radeon VII | Desktop card | 101 | Vulkan |
| RX 6800 XT | Desktop card | 100 | Vulkan |
| RTX A4500 | Workstation / datacenter | 97 | CUDA |
| Pro W6800X Duo | Workstation / datacenter | 95 | Vulkan |
| Apple M2 Ultra | Apple | 94 | Metal |
| AI PRO R9700 | Workstation / datacenter | 94 | ROCm |
| RTX 5060 Ti | Desktop card | 94 | Vulkan |
| RTX 4070 | Desktop card | 92 | Vulkan |
| Instinct MI60 | Workstation / datacenter | 91 | ROCm |
| RTX 2070 Super | Desktop card | 88 | CUDA |
| RTX 3060 Ti | Desktop card | 87 | Vulkan |
| Pro W6800X | Workstation / datacenter | 86 | Vulkan |
| RX 6700 XT | Desktop card | 84 | Vulkan |
| RTX A4000 | Workstation / datacenter | 84 | CUDA |
| Apple M1 Ultra | Apple | 84 | Metal |
| Intel B580 LE | Desktop card | 84 | SYCL |
| Apple M4 Max | Apple | 83 | Metal |
| RX 6750 XT | Desktop card | 82 | Vulkan |
| Pro V620 | Desktop card | 82 | Vulkan |
| Intel B60 | Desktop card | 80 | SYCL |
| RTX 3070 | Desktop card | 79 | Vulkan |
| Titan Xp | Workstation / datacenter | 76 | CUDA |
| RTX 3060 | Desktop card | 76 | Vulkan |
| Tesla T10 | Workstation / datacenter | 75 | Vulkan |
| Intel B580 | Desktop card | 74 | SYCL |
| Intel B570 | Desktop card | 73 | SYCL |
| RX 9060 XT | Desktop card | 71 | Vulkan |
| RX 5700 XT | Desktop card | 71 | Vulkan |
| Intel Arc B580 | Desktop card | 70 | Vulkan |
| Pro V540 | Desktop card | 70 | Vulkan |
| Intel Arc A770 | Desktop card | 69 | SYCL |
| Pro W5700 | Workstation / datacenter | 69 | Vulkan |
| GTX 1080 Ti | Desktop card | 68 | Vulkan |
| Apple M5 Pro | Apple | 68 | Metal |
| Apple M3 Max | Apple | 66 | Metal |
| Apple M2 Max | Apple | 66 | Metal |
| Quadro RTX 4000 | Workstation / datacenter | 66 | CUDA |
| Intel Arc Pro B60 | Workstation / datacenter | 65 | Vulkan |
| Instinct MI25 | Workstation / datacenter | 64 | ROCm |
| RTX 4060 Ti | Desktop card | 64 | CUDA |
| RTX 3070 Mobile | Laptop card | 64 | Vulkan |
| RX Vega 64 | Desktop card | 63 | Vulkan |
| Tesla P100 | Workstation / datacenter | 63 | Vulkan |
| P102-100 | Desktop card | 63 | Vulkan |
| BC-250 | Desktop card | 62 | Vulkan |
| RX 6650 XT | Desktop card | 62 | Vulkan |
| RTX A4000 Ada | Workstation / datacenter | 62 | CUDA |
| Apple M1 Max | Apple | 61 | Metal |
| RTX 2060 Super | Desktop card | 60 | CUDA |
| RTX 4060 Mobile | Laptop card | 60 | Vulkan |
| Tesla P40 | Workstation / datacenter | 59 | Vulkan |
| GB10 | Desktop card | 59 | Vulkan |
| RX 7600 | Desktop card | 58 | Vulkan |
| DGX Spark | Workstation / datacenter | 57 | CUDA |
| GTX 1660 Ti Mobile | Laptop card | 57 | Vulkan |
| RX 6600 XT | Desktop card | 54 | Vulkan |
| RX 7600 XT | Desktop card | 53 | Vulkan |
| Ryzen AI Max+ 300 Series | Built-in graphics | 52 | Vulkan |
| Apple M4 Pro | Apple | 51 | Metal |
| RTX 2000 Ada | Workstation / datacenter | 51 | CUDA |
| RX 6600 | Desktop card | 51 | Vulkan |
| RX Vega 56 | Desktop card | 50 | Vulkan |
| AI Max+ 395 | Desktop card | 50 | ROCm |
| Intel Arc B570 | Desktop card | 50 | Vulkan |
| RTX 3060 Mobile | Laptop card | 49 | Vulkan |
| RX 6800M | Laptop card | 49 | Vulkan |
| RX 6600M | Laptop card | 48 | Vulkan |
| Radeon 8060S | Built-in graphics | 48 | ROCm |
| Intel Arc A770M | Laptop card | 48 | Vulkan |
| Tesla T4 | Workstation / datacenter | 46 | CUDA |
| Intel Arc Pro B50 | Workstation / datacenter | 46 | Vulkan |
| P104-100 | Desktop card | 46 | Vulkan |
| RTX A2000 | Workstation / datacenter | 46 | Vulkan |
| RX 7600M XT | Laptop card | 45 | Vulkan |
| Pro V340 | Desktop card | 45 | Vulkan |
| GTX 1070 Ti | Desktop card | 43 | Vulkan |
| Intel Arc A750 | Desktop card | 43 | Vulkan |
| GTX 1070 | Desktop card | 41 | Vulkan |
| GTX 1660 | Desktop card | 41 | CUDA |
| RX 470 | Desktop card | 40 | Vulkan |
| Tesla M40 | Workstation / datacenter | 39 | Vulkan |
| RX 580 | Desktop card | 39 | Vulkan |
| Apple M2 Pro | Apple | 39 | Metal |
| RX 570 | Desktop card | 37 | Vulkan |
| Pro W5500 | Workstation / datacenter | 37 | Vulkan |
| Apple M1 Pro | Apple | 36 | Metal |
| Apple M6 | Apple | 36 | Metal |
| RX 480 | Desktop card | 35 | Vulkan |
| GTX 980 | Desktop card | 34 | Vulkan |
| Jetson AGX Orin | Workstation / datacenter | 34 | CUDA |
| Tesla P4 | Workstation / datacenter | 33 | CUDA |
| Apple M5 | Apple | 32 | Metal |
| Apple M3 Pro | Apple | 31 | Metal |
| P106-100 | Desktop card | 30 | CUDA |
| FirePro W8100 | Workstation / datacenter | 30 | Vulkan |
| Quadro T1000 | Workstation / datacenter | 28 | CUDA |
| RX 6500 XT | Desktop card | 28 | Vulkan |
| GTX 1060 | Desktop card | 28 | CUDA |
| Apple M3 | Apple | 26 | Vulkan |
| FirePro S10000 | Desktop card | 25 | Vulkan |
| Intel Arc Graphics (iGPU) | Built-in graphics | 25 | SYCL |
| Intel Core Ultra 300 Series | Built-in graphics | 24 | Vulkan |
| Intel Core Ultra 200 Series | Built-in graphics | 24 | Vulkan |
| Apple M4 | Apple | 24 | Metal |
| Intel Arc A380 | Desktop card | 24 | SYCL |
| Quadro P2000 | Workstation / datacenter | 24 | CUDA |
| Ryzen AI 300 Series | Built-in graphics | 22 | Vulkan |
| Apple M2 | Apple | 22 | Metal |
| Ryzen 6000 Series | Built-in graphics | 21 | Vulkan |
| GTX 1050 Ti | Desktop card | 21 | Vulkan |
| Ryzen 7000 Series | Built-in graphics | 20 | Vulkan |
| Ryzen 8000 Series | Built-in graphics | 20 | Vulkan |
| Ryzen Z1 Extreme | Built-in graphics | 19 | Vulkan |
| Ryzen AI 400 Series | Built-in graphics | 18 | Vulkan |
| Steam Deck | Built-in graphics | 18 | Vulkan |
| FirePro D700 | Desktop card | 17 | Vulkan |
| Pro WX 4100 | Desktop card | 16 | Vulkan |
| Apple M1 | Apple | 14 | Metal |
| Quadro P1000 | Workstation / datacenter | 14 | CUDA |
| Tesla K80 | Workstation / datacenter | 14 | CUDA |
| Radeon 880M | Built-in graphics | 13 | ROCm |
| Ryzen 5000 Series | Built-in graphics | 11 | Vulkan |
| Intel Core 1100 Series | Desktop card | 10 | Vulkan |
| RX 550 | Desktop card | 10 | Vulkan |
| Ryzen 4000 Series | Built-in graphics | 10 | Vulkan |
| Tesla K40 | Workstation / datacenter | 9 | Vulkan |
| MediaTek Dimensity 9400 | Desktop card | 9 | Vulkan |
| Ryzen 3000 Series | Built-in graphics | 8 | Vulkan |
| Intel Core Ultra 100 Series | Built-in graphics | 8 | Vulkan |
| CIX CD8180 | Desktop card | 6 | Vulkan |
| Intel Core 1000 Series | Desktop card | 4 | Vulkan |
| Intel Core 8000 Series | Desktop card | 3 | Vulkan |
| Intel N150 | Desktop card | 3 | Vulkan |

Source: the llama.cpp community scoreboards on GitHub (https://github.com/ggml-org/llama.cpp/discussions/15013, https://github.com/ggml-org/llama.cpp/discussions/10879, https://github.com/ggml-org/llama.cpp/discussions/15021, https://github.com/ggml-org/llama.cpp/discussions/4167, https://github.com/ggml-org/llama.cpp/discussions/23313).

## Our measurements on 10 everyday PCs (tokens per second)

| PC | Hardware | Model | Ran on | Tokens/s | Method | Date |
|---|---|---|---|---|---|---|
| RX 5700 XT | 8 GB graphics card · 48 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 63–72 | fixed benchmark prompt | 2026-09-22 |
| RTX 2080 Ti | 11 GB graphics card · 128 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 65–71 | real chats (app log) | 2026-10-14 |
| RTX 5060 | 8 GB graphics card · 32 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 55.9 | the app's speed test | 2026-10-01 |
| RTX 3060 | 12 GB graphics card · 32 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 52.6–55.3 | real chats (app log) | 2026-10-06 |
| RX 6600 | 8 GB graphics card · 16 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 42.3–44.3 | real chats (app log) | 2026-10-09 |
| GTX 1660 Super | 6 GB graphics card · 16 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 37–38.4 | real chats (app log) | 2026-10-01 |
| GTX 1650 | 4 GB graphics card · 16 GB RAM | Cube 4B (Gemma 4 E4B) | card + processor | 20 | real chats (app log) | 2026-09-23 |
| 16 GB laptop | Intel Core Ultra 5 125U, no graphics card | Cube 2B (Gemma 4 E2B) | processor only | 14–18 | fixed benchmark prompt | 2026-09-28 |
| RX 580 | 8 GB graphics card · 16 GB RAM | Cube 4B (Gemma 4 E4B) | graphics card | 10.5–10.7 | real chats (app log) | 2026-10-01 |
| 8 GB laptop | Intel processor with Iris Xe graphics, no graphics card | Cube 2B (Gemma 4 E2B) | processor only | 5.3–7.3 | real chats (app log) | 2026-10-04 |

## Intelligence of open models that fit a home PC

Artificial Analysis Intelligence Index v5.0.1 (https://artificialanalysis.ai/models/open-source), higher is better. Scores only compare within one index version.

| Model | Maker and size | Score |
|---|---|---|
| Qwen4 35B-A3B | Alibaba · 35B, 3B active | 24.7 |
| Qwen3.8-27B | Alibaba · 27B | 20 |
| Inkling 2 Mini | Thinking Machines · 26.4B | 20 |
| Muse Glimmer 30B | Meta · 30B | 6.3 |
| LFM3-1.7B | Liquid AI · 1.7B | 6 |
| Gemma 4 E4B | Google · 8B | 5 |
| Gemma 4 31B | Google · 31B | 4.4 |

## Time to make one picture (512 × 512, Z-Image Turbo, 8 steps)

| PC | Seconds |
|---|---|
| RTX 2080 Ti | 8–9 |
| RTX 3060 | 28 |
| RX 6600 | 59 |
| GTX 1660 Super | 89 |
| 16 GB laptop (built-in graphics) | 122–158 |
| 16 GB laptop (processor only) | 687–812 |

## Cite

GreenCube Local AI Index, December 2026 edition. GreenCube, 2026. https://greencube.app/local-ai-index

## About GreenCube

GreenCube is a private local AI assistant for Windows 10 and 11. It runs on your own PC, sets itself up for your hardware, and writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.

- Why GreenCube: https://blog.greencube.app/blog/why-greencube
- Price: https://greencube.app/buy
- Methodology: https://greencube.app/local-ai-index/methods
