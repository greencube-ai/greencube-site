# Can ChatGPT work offline? No. What works without internet (December 2026)

> ChatGPT, its phone app and its Windows desktop app all need internet, and there is no offline installer. What does work with Wi-Fi off: OpenAI's own gpt-oss models or a local AI app, what your PC needs, and measured speeds.

Canonical: https://blog.greencube.app/blog/chatgpt-offline  
Published: 2026-10-23 · Updated: 2026-12-11  
Author: Hector Gras

- ChatGPT can't work offline: every message goes to OpenAI's servers.
- An AI that runs on your own PC does work with no internet: on a plane, somewhere remote, or when the Wi-Fi drops.
- Prefer free? LM Studio, Jan and Ollama run offline if you set up a model yourself.
- And with nothing to set up? [GreenCube](https://greencube.app/) picks the AI that fits your Windows PC, then chats, makes slides and reads your PDFs with the Wi-Fi off.

## Why ChatGPT needs internet

The ChatGPT apps are a window onto OpenAI's servers, not a copy of the AI. The model is far too big for a laptop, so with no connection there is nothing to answer you. Store apps with "ChatGPT offline" in the name aren't from OpenAI: if one works offline, it runs a different, smaller model.

## Does the ChatGPT desktop app work offline?

No, and this is where most people get caught out. Since July 2026 the ChatGPT app for Windows has Chat, Work and Codex in one window, on every plan including Free, and it looks like a program installed on your PC. It isn't the AI itself: every message still goes to OpenAI's servers. OpenAI's [help page for the Windows app](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app) lists what it needs (Windows 10 or later) and no offline mode. The Mac app and the phone apps work the same way.

The same goes for "ChatGPT offline installer" downloads you find around the web. OpenAI doesn't make one, and fake installers for popular AI apps are a known way to spread malware ([Kaspersky](https://www.kaspersky.com/blog/trojans-disguised-as-deepseek-grok-clients/53116/) found them for DeepSeek and Grok). If a download promises ChatGPT with no internet, it's either running a different model or it's not what it says.

## Your options for AI without internet

### GreenCube

[GreenCube](https://greencube.app/) is for people who want an offline AI without any setup. You install it, it picks the right AI for your PC, and from then on it works with the Wi-Fi off: chat, slides, flashcards, quizzes, images, and your PDFs and photos. Your chats stay on your computer. It's for Windows and costs €19.99 once; you sign in once to activate it.

### Free local AI apps

**LM Studio**, **Jan**, **Ollama** and **[GPT4All](https://blog.greencube.app/blog/gpt4all-alternatives)** are free. You pick a model, download it and chat offline. They're great if you like trying models; expect some reading first. More in [12 offline AI apps compared](https://blog.greencube.app/blog/best-offline-ai-chatbot).

### OpenAI's open model, gpt-oss-20b

If you searched for a "GPT offline model", this is the closest thing OpenAI makes. In August 2025 it released two open-weight models, gpt-oss-20b and gpt-oss-120b, under the Apache 2.0 licence ([OpenAI's announcement](https://openai.com/index/introducing-gpt-oss/)). The 20b one runs on a computer with about 16 GB of memory through [Ollama or LM Studio](https://blog.greencube.app/blog/ollama-vs-lm-studio); the 120b one needs a single 80 GB graphics card, which no ordinary PC has.

They're made by OpenAI, but they aren't ChatGPT: they don't know your ChatGPT account or chats, and they're smaller than the models behind ChatGPT. We haven't timed gpt-oss-20b on our PCs yet.

### Which one fits you

|  | GreenCube | LM Studio, Jan, Ollama | gpt-oss-20b (in one of those apps) |
| --- | --- | --- | --- |
| Setup | Install, it picks the model for your PC | You pick and download a model | One model download; needs about 16 GB of memory |
| Beyond chat | Slides, flashcards, quizzes, pictures, your PDFs and photos | Chat and documents; more with add-ons | Chat |
| Works with Wi-Fi off | Yes, after the first download | Yes, after the model download | Yes |
| Computers | Windows | Windows, Mac, Linux | Windows, Mac, Linux |
| Price | €19.99 once | Free | Free |

## Will it run on your computer?

How fast [GreenCube](https://greencube.app/) writes on 10 real PCs we tested. Reading speed is about 5 tokens a second.

| Your PC | Writes | Feels like |
| --- | --- | --- |
| 8 GB laptop, no graphics card | **5–7** tokens/s | about reading speed |
| 16 GB laptop, no graphics card | **14–18** tokens/s | faster than you read |
| Gaming PC with a 6 GB+ card | **37–76** tokens/s on most cards | many times faster than you read |

Check your exact graphics card with [Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai#checker)

## What do you give up compared with ChatGPT?

An AI on your laptop is smaller than ChatGPT's, so it's weaker on the hardest maths, tricky code and niche facts, and it doesn't know today's news. In return it works anywhere, has no daily caps ([ChatGPT's free limits](https://blog.greencube.app/blog/chatgpt-free-limits)) and keeps your chats on your PC.

|  | ChatGPT | AI on your PC |
| --- | --- | --- |
| Works with no internet | No | Yes, after one download |
| Hardest problems | Stronger | Good for study, writing and everyday questions |
| Today's news | Yes, with search | No |
| Where your chats are kept | OpenAI's servers | Your PC |
| Price | Free, or $20 a month for Plus | Free apps, or [GreenCube](https://greencube.app/) €19.99 once |

Plenty of people use both: ChatGPT when they're online, and an offline AI on the train or for notes they'd rather keep to themselves.

## FAQ

### Can you use ChatGPT offline?

No. ChatGPT runs on OpenAI's servers, so the website, the phone app and the Windows and Mac apps all need internet. OpenAI has no offline mode or offline installer.

### Does the ChatGPT desktop app work offline?

No. The ChatGPT app for Windows (Chat, Work and Codex) and the Mac app send every message to OpenAI's servers. OpenAI's help page for the Windows app lists no offline mode, so with no connection it can't answer.

### Is there a ChatGPT offline installer?

No. OpenAI doesn't offer one. Downloads called 'ChatGPT offline installer' come from other people, and fake installers for popular AI apps are a known way to spread malware, so don't run them.

### Is there an official offline version of ChatGPT?

Not of ChatGPT itself. The closest from OpenAI is gpt-oss-20b, an open-weight model under Apache 2.0 that runs on a computer with about 16 GB of memory through apps like Ollama or LM Studio, but it isn't the same model as ChatGPT.

### What is the best offline alternative to ChatGPT?

An app that runs the AI on your own PC. LM Studio, Jan, Ollama and GPT4All are free and you choose the model; GreenCube is €19.99 once and picks it for your PC. After the first download, they all work with Wi-Fi off.

### How fast is an offline ChatGPT alternative?

It depends on your PC. In our tests GreenCube wrote 5 to 7 tokens a second on an 8 GB laptop (about reading speed), 14 to 18 on a 16 GB laptop, and 37 to 76 on most gaming PCs with a 6 GB or bigger graphics card.

### Are 'ChatGPT offline' apps in app stores real?

Not from OpenAI. Apps using the ChatGPT name for offline use run some other model on your device, so check who makes it and which model it runs.
