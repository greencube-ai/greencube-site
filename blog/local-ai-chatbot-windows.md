# How to run AI on your PC: a step-by-step guide for Windows

> How to run AI on your PC in 5 steps: check your RAM and graphics card, find a model that fits, install an app and chat with no internet. With real speeds from 10 Windows PCs.

Canonical: https://blog.greencube.app/blog/local-ai-chatbot-windows  
Published: 2026-08-11 · Updated: 2026-12-26  
Author: Hector Gras

- Any Windows PC with 8 GB of RAM can run an AI chatbot with no internet; 16 GB or a gaming graphics card makes it comfortable.
- You download the app and the model once; after that it works with the Wi-Fi off.
- On the 10 Windows PCs we measured, speed went from about reading speed on an 8 GB laptop to many times faster on a gaming PC.
- Free apps let you pick the model yourself. Rather not guess what your PC can run? [GreenCube](https://greencube.app/) checks it and picks the model for you.

All the speeds here are from [GreenCube](https://greencube.app/), because that's what we test with; the other apps are compared on what their own websites say.

## How to run AI on your PC, step by step

1. Press Ctrl + Shift + Esc, open Performance and write down your RAM (under Memory) and your graphics card (under GPU).
2. Pick your computer on the [Local AI Index](https://greencube.app/local-ai-index). It shows which AI models fit and how fast they write.
3. Install an app that runs AI on your PC. LM Studio, Jan and Ollama are free. [GreenCube](https://greencube.app/) picks the model for you.
4. Download the model inside the app. A small one is about 3 GB, a big one 20 GB or more.
5. Turn off your Wi-Fi and ask it something. If it answers, the AI is running on your PC.

## What your Windows PC needs

|  | Minimum | Comfortable |
| --- | --- | --- |
| Windows | Windows 10 (64-bit) | Windows 11 |
| RAM | 8 GB, with other apps closed | 16 GB or more |
| Graphics card | None needed | Any 6 GB+ card from the last few years |
| Disk space | About 3 GB for a small model | About 11 GB for a bigger model plus pictures |
| Internet | Once, to download the app and the model |  |

Not sure what your PC has? Press **Ctrl + Shift + Esc**, open **Performance**, and look at **Memory** and **GPU**. Or type your graphics card into [our checker](https://blog.greencube.app/blog/can-my-pc-run-ai#checker), which tells you what runs and how fast it ran on a real PC like yours.

## How fast it runs on real Windows PCs

Every number below comes from [GreenCube](https://greencube.app/) on a real Windows PC in September and October 2026, mostly in real chats. A token is a piece of a word, and most people read about 5 a second.

| Your Windows PC | Writes | One picture (512 by 512) |
| --- | --- | --- |
| 8 GB laptop, no graphics card | **5–7** tokens/s, about reading speed | can't (needs about 7 GB free) |
| 16 GB laptop, no graphics card | **14–18** tokens/s | **2–2.5 min** |
| Gaming PC with a 6 GB+ card | **37–76** tokens/s on most cards | **8–89 s** |

The one exception we found was an older AMD RX 580, which wrote about 11 tokens a second. That's still faster than you read. Every card we tested, each with its own page, is in [Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai)

### The graphics card does the heavy lifting

On the same Windows desktop, the same AI wrote 5 tokens a second on the processor and 72 on an RX 5700 XT. Running an AI is mostly the kind of maths a graphics card is built for, so any recent gaming card makes a big difference.

For most models, what decides how big an AI fits is the card's own memory (VRAM), not your RAM ([why the model must fit on the card](https://blog.greencube.app/blog/how-much-vram-for-ai)). Mixture-of-experts models like Qwen4 35B A3B are the exception: they can keep part of the model in RAM, so an 8 GB card runs that one in a PC with 32 GB of RAM.

### No graphics card is still fine for study and chat

A normal 16 GB laptop with only Intel graphics finished a full study answer, an explanation plus three exam questions, in about 20 seconds. An 8 GB laptop works too, more slowly, as long as other apps leave some memory free ([our 8 GB test](https://blog.greencube.app/blog/run-ai-on-8gb-ram)).

## Apps that run AI offline on Windows

This comes from each app's own website, checked on 21 October 2026. The table doesn't compare speed. We timed [GreenCube](https://greencube.app/), Ollama and LM Studio side by side on one 16 GB laptop in December: see [Ollama vs GreenCube](https://blog.greencube.app/blog/ollama-vs-greencube) and [LM Studio vs GreenCube](https://blog.greencube.app/blog/lm-studio-vs-greencube).

| App | Windows | Price | Picks the model for you? | Reads your PDFs |
| --- | --- | --- | --- | --- |
| **[GreenCube](https://greencube.app/)** | Windows and Linux | Nothing for personal use | Yes, from your card and RAM | Yes |
| **LM Studio** | Needs a processor with AVX2 | Free | No, you choose from a list | Yes |
| **Jan** | Windows 10 or newer | Free, open source | No | Yes |
| **Ollama** | Windows; chat window since July 2025 | Free on your PC | No | Yes |
| **GPT4All** | Windows (not ARM PCs) | Free, open source | No | Yes, with LocalDocs |
| **AnythingLLM** | Windows | Desktop free | No | Yes |
| **Msty** | Windows | Free plan | No | Yes |
| **KoboldCpp** | One .exe, chat in your browser | Free, open source | No | Text only |

The free apps are a good fit if you like choosing models and settings yourself. [GreenCube](https://greencube.app/) is for people who'd rather it picked for them. To see what each one sends online, plus Mac and phone apps, read [our comparison of 12 offline AI chatbots](https://blog.greencube.app/blog/best-offline-ai-chatbot). GreenCube next to each free app: [Ollama](https://blog.greencube.app/blog/ollama-vs-greencube), [LM Studio](https://blog.greencube.app/blog/lm-studio-vs-greencube) and [Jan](https://blog.greencube.app/blog/jan-vs-greencube).

## Windows 10 or Windows 11?

The AI runs the same on both, because what matters is your RAM and graphics card, not the Windows version. One thing to know: Microsoft ended support for Windows 10 on 14 October 2025, so a Windows 10 PC no longer gets security updates unless you sign up for extended updates. An offline AI keeps your chats on your PC either way, but keeping Windows itself updated is still worth it.

## How to check it really stays offline

1. After the first download, turn on airplane mode (or unplug the cable) and chat. If it answers, the AI is running on your PC.
2. Watch the network. Press **Windows + R**, type **resmon** and open the **Network** tab. "Processes with Network Activity" lists every program sending or receiving data while you chat.
3. Read what the app says goes online. [GreenCube](https://greencube.app/) downloads the AI and its updates, and its Online search (which starts off every time you open the app) sends search terms to search engines. Once a week it also sends a small anonymous count, which you can turn off. "We never receive your chats, files, memories or images."

## What offline AI on Windows can't do

It doesn't know today's news. The model only knows what it learned in training, so for anything current you need a web search, and that part goes online.

It won't beat the biggest cloud AIs at everything. Models that fit on a PC handle study, writing and everyday questions well, but the largest cloud models are still stronger at the hardest problems.

And it's only as fast as your PC. An 8 GB laptop writes about as fast as you read; a gaming PC is far faster. If you're studying with it, [what offline AI can do for students](https://blog.greencube.app/blog/offline-ai-for-students) has times for PDFs, study guides and flashcards.

## FAQ

### Can I run AI offline on Windows 11?

Yes. Apps like GreenCube, LM Studio, Jan, Ollama and GPT4All run the AI on your own PC. You need internet once to download the app and the model, then it works with Wi-Fi off.

### Does offline AI work on Windows 10?

Yes. GreenCube, Jan and Msty list Windows 10 as supported. Microsoft ended Windows 10 support on 14 October 2025, so the AI still runs, but your PC gets no security updates unless you join extended updates.

### How much RAM do I need to run AI locally on a Windows PC?

8 GB works with a small model: our 8 GB laptop wrote 5 to 7 tokens a second in real chats, about reading speed. 16 GB is comfortable: our 16 GB laptop with no graphics card wrote 14 to 18.

### Do I need a graphics card to run a local AI chatbot on Windows?

No, but it helps a lot. On gaming PCs with a 6 GB or bigger card we measured 37 to 76 tokens a second on most cards, several times faster than the same PCs on the processor alone. Pictures need at least 12 GB of RAM.

### Is there a free offline AI for Windows?

Yes: LM Studio, Jan, Ollama, GPT4All and AnythingLLM are free, and you pick and download a model yourself. GreenCube picks the model that fits your PC.
