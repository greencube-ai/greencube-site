# Gemini free limits: how many images and files you can upload

> How many photos, PDFs and files you can upload to Gemini for free, how many pictures it makes, and when the limit resets. From Google's own help pages.

Canonical: https://blog.greencube.app/blog/gemini-free-limits  
Published: 2026-12-07 · Updated: 2026-12-13  
Author: Hector Gras

- There's no fixed prompt count anymore: since May 2026, Gemini Free measures how much computing each prompt takes.
- Your allowance refreshes every 5 hours, up to a weekly cap. Long chats, big PDFs, Deep Research and pictures use it up fastest.
- You can upload up to 10 files or photos per prompt, 100 MB each. Pictures it creates have no fixed number: each one uses a lot of your allowance.
- Keep hitting the weekly cap? An AI that runs on your own PC has no meter at all, because nothing is computed on Google's servers. [GreenCube](https://greencube.app/) is one.

**No limits on your own PC** GreenCube runs AI on your computer, so nothing counts your chats, files or pictures.

[Download ↓](https://greencube.app/download)

[Unlimited AI: which has no limits on messages, files and pictures?](https://blog.greencube.app/blog/unlimited-ai)

Everything about Gemini below comes from Google's own help pages, read on 13 December 2026 and linked where it's used.

## What changed in May 2026

Until May 2026, people quoted simple daily prompt counts for each Gemini model. At I/O that month, Google replaced them with compute-based limits ([9to5Google](https://9to5google.com/2026/05/19/google-ai-ultra-100/)). Its help page now says the limits *"factor in the complexity of your prompt, the models and features you use, and the length of your chat. Your limit refreshes every 5 hours until you reach your weekly limit."* ([Gemini Apps Help](https://support.google.com/gemini/answer/16275805)).

So the honest answer to "how many prompts" is: it depends on what you ask. Google ranks the cost of different requests like this:

| What you ask | How much it uses (Google's words) |
| --- | --- |
| A short question, no follow-ups | Very low |
| A long, ongoing chat | Medium, and it grows as the chat gets longer |
| Analysing a long document or spreadsheet | Medium |
| Deep Research | High |
| Pictures, music and video | High; video uses the most |

Long chats cost more because Gemini re-reads the whole conversation before every reply. Google's own tip is to start a new chat when you change topic.

## How many pictures, photos and files does Gemini Free allow?

**Pictures it creates.** Google gives no daily number. You create them free with [Nano Banana 3](https://support.google.com/gemini/answer/14286560?hl=en), up to 4 in one prompt (10 on Google AI Pro), but each picture uses far more of your allowance than a text prompt, so you reach the 5-hour limit sooner. Nano Banana 3 is for over-18s; younger users get an older model. Making videos is paid.

**Photos and files you upload.** Up to 10 per prompt, any mix of documents, photos and videos, each up to 100 MB (videos up to 2 GB and 5 minutes in total). There's also a rolling limit on how much you can upload, which refills over time, according to [Google's help page on files](https://support.google.com/gemini/answer/14903178). And the free plan only reads about 50 pages at a time.

**Prompts.** No fixed number either: it depends on how much computing each one takes, as explained above.

## What you get on Gemini Free, and what you pay for

|  | Gemini Free | Google AI Plus | Google AI Pro | AI on your own PC (GreenCube) |
| --- | --- | --- | --- | --- |
| Usage | "Standard limits", 5-hour and weekly | 2x the free limits | 4x the free limits | No limits |
| How much it reads at once | 32,000 tokens, about 50 pages | 128,000 tokens | 1 million tokens, about 1,500 pages | Less than Gemini; set by your PC's memory |
| Files | Up to 10 per prompt, 100 MB each, plus a rolling limit | Higher limits | Higher limits | No cap |
| Deep Research | Yes, but may be unavailable at busy times | Yes | Yes | No |
| Making pictures | Yes ([Nano Banana 3](https://support.google.com/gemini/answer/14286560?hl=en)), up to 4 per prompt; uses a lot of your allowance | Yes, up to 4 per prompt, 2K downloads | Yes, up to 10 per prompt, 2K downloads | No cap (needs 12 GB of RAM; 28 s to 2.5 min per picture in our tests) |
| Making videos | No | Yes | Yes | No |
| Works with no internet | No | No | No | Yes, after one download |
| Price | Free | $4.99 a month in the US | $19.99 a month in the US | Nothing |

Limits, reading capacity and features are from Google's [limits and feature availability](https://support.google.com/gemini/answer/16275805) page; file rules are from its [attach and analyse files](https://support.google.com/gemini/answer/14903178) page, both checked on 13 December 2026. US prices: AI Pro from [9to5Google](https://9to5google.com/2026/04/11/google-ai-pro-ultra-features/), AI Plus after its June 2026 price cut from [Engadget](https://engadget.com/2190039/google-cuts-the-price-of-its-ai-plus-plan-and-doubles-the-storage); prices differ by country. Google says limits "may change without notice", and Settings > Usage limits in Gemini shows where you are.

## Why the free limits are where they are

Reading a 100-page PDF, running a Deep Research report or drawing a picture takes a cloud AI far more computing than a one-line answer, and on a free plan Google pays for all of it. That's why it meters by computing rather than by message, and why it says that when demand spikes, people without a paid plan are limited first and features like Deep Research can be switched off for them.

An AI on your own PC doesn't have that problem. Your graphics card or processor does the work, so there's nothing to ration and nobody counting. The catch is that it's only as fast as your PC ([we measured 10 PCs here](https://blog.greencube.app/blog/can-my-pc-run-ai)).

## So what should you use?

If you mostly ask short questions, Gemini Free goes a long way. Start a new chat for each topic and keep Deep Research for the questions that really need it, and the weekly cap rarely bites.

Google AI Pro makes sense if you live in Google's apps, need to feed it very long documents (the 1 million token window is its real advantage), or want video generation, and $19.99 a month doesn't bother you.

An AI on your own PC suits people who work through stacks of PDFs and notes, want pictures without a meter, often have bad Wi-Fi, or don't want another subscription. [GreenCube](https://greencube.app/) is one: no caps on chats, files or pictures, and it works offline after the first download. It won't match Gemini's biggest models on hard questions, and it doesn't do deep research reports. There are free apps that run AI on your PC too, listed in [which AIs have no limits at all](https://blog.greencube.app/blog/unlimited-ai).

The same trade-off applies to the other big chatbots: [ChatGPT Free](https://blog.greencube.app/blog/chatgpt-free-limits) now has unlimited text but caps files and pictures, and [Claude](https://blog.greencube.app/blog/claude-usage-limit) also works on 5-hour and weekly limits.

What catches people out is the weekly cap, not the 5-hour one. A heavy Sunday of Deep Research and long PDFs can leave you waiting days. If you know a big session is coming, spread it over the week or keep a tool without a meter for the heavy part.

## FAQ

### How many prompts do you get on Gemini for free?

Google no longer publishes a number. Since May 2026 the Gemini app uses compute-based limits: a short question costs very little, while long chats, big files, Deep Research and pictures use much more. Your allowance refreshes every 5 hours until you reach a weekly limit.

### When does the Gemini limit reset?

Every 5 hours, until you hit the weekly limit; after that you wait for the weekly reset or upgrade. When you reach a limit, Gemini tells you when it refreshes, and Settings > Usage limits shows how much you have left.

### How many files and photos can I upload to Gemini for free?

Up to 10 in one prompt, any mix of documents, photos and videos, each up to 100 MB (videos up to 2 GB and 5 minutes in total). There's also a rolling limit on chats with files, and the free plan reads only 32,000 tokens at a time, around 50 pages.

### How many images can I make with Gemini for free?

Google gives no daily number. You can make them with Nano Banana 3, up to 4 per prompt, but pictures use up a lot of your allowance. Video generation and scheduled actions need a paid Google AI plan.

### How much does Google AI Pro cost?

$19.99 a month in the US, with limits 4x the free plan and a 1 million token context window. Google AI Plus is $4.99 a month in the US, with 2x the free limits. Prices are different in other countries.

### Is there an AI with no usage limits?

Yes, an AI that runs on your own PC, because nobody pays for servers per message. GreenCube is one: no caps on chats, PDFs or pictures, works without internet. The catch is that its speed depends on your PC and its models are smaller than Gemini's.
