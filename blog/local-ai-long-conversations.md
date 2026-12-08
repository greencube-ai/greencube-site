# Can a Local AI Hold a Long Conversation? What We Measured on a Laptop (2026)

> Local AI on a normal laptop gets a small working memory, so long chats drift. What we measured in 81 messages on a 16 GB laptop with no graphics card, what we fixed in the app, and what still goes wrong.

Canonical: https://blog.greencube.app/blog/local-ai-long-conversations  
Published: 2026-12-08  
Author: Hector Gras

- On a normal 16 GB laptop with no graphics card, a local AI gets a small working memory: about 4,096 tokens, so long chats drift.
- We fixed most of the drift in the app, not in the AI. It now brings back the right parts of your notes, your first answer and facts it can check.
- In six long test chats (81 messages), mistakes caused by the app fell from about 16 to about 6 in one day.
- The AI itself still gets some facts wrong. The mistakes we found are listed below too.

Lab notes, 7 December 2026. I make [GreenCube](https://greencube.app/), and these are our own tests on our own app. We wrote the test chats ourselves; an independent set is next.

## Why long chats drift on a laptop

An AI model can only read so much at once. That limit is its context window, counted in tokens (a token is roughly three quarters of a word). Your messages, its replies and any notes you pasted all have to fit inside it.

On a laptop with no graphics card, the AI shares memory with everything else that's open. On our 16 GB test laptop, the AI gets a window of 4,096 tokens, which leaves room for about 2,000 tokens of conversation. By about the tenth message, only the last exchange still fits word for word. Ask about something from the start and, on its own, the AI simply can't see it.

A common answer is "use a bigger window". On this kind of laptop that costs memory you don't have, and every reply takes longer to start. So we tried the other way: put the right things in the small window.

## What the app does now

- **Your notes, cut to what matters.** If you pasted notes earlier and ask a new question, the app brings back the parts that are relevant to that question, not the whole thing.
- **Documents only when they're the subject.** A document you shared comes back when the question is about it, and stays out of the way when it isn't.
- **Your first answer, when you point back.** When you refer back to something from the start of the chat, the app finds that first answer and gives it to the AI.
- **Facts the app can check.** Some things don't need an AI's guess. For example, whether a number really solves an equation: the app works it out and hands the result to the AI.

None of this adds instructions to ordinary messages, so normal replies don't get slower.

## How we tested it

We wrote six long chats, 81 messages in all, of the kind people really have:

- planning a trip, then changing the budget halfway;
- maths revision in Spanish;
- editing an essay through 12 rounds of changes;
- fixing code over 11 turns;
- biology revision in Catalan;
- a chat that mixes several jobs.

The app ran each chat on the 16 GB laptop with a 4B model (Qwen 3.5 4B). We read every answer in full, from the saved chats and the app's log, not from a summary score. Each mistake was marked as the app's fault (it gave the AI the wrong things or showed the answer badly) or the AI's (it had what it needed and still got it wrong).

## What we found

|  | Before | After one day of fixes |
| --- | --- | --- |
| Mistakes caused by the app (6 chats, 81 messages) | about 16 | about 6 |
| Extra instructions on ordinary messages | none added, so no extra wait |  |

Later builds fixed more of the remaining ones. We also ran the chats on our smallest engine, Cube 2B (Gemma 4 E2B). It kept answering in Catalan for 12 turns, carried a piece of code through 11 changes and still named the original bug at the end, and explained one question of a quiz it had made when asked casually.

## What still goes wrong

- **Factual slips by the AI.** A small model sometimes states something false with confidence, like a wrong claim about how a Python function behaves or an ingredient that isn't there.
- **The smallest engine sometimes ignores what the app hands it.** The app gives it the right fact and it answers from memory anyway. A fix is in progress.
- **Our test set is ours.** We wrote it, so we may have missed the ways other people chat. An independent set is next, and we'll publish those results too, good or bad.

## What this means if you use a local AI

Whatever app you use, a small model on a laptop holds a long chat much better when the app chooses what it reads. If your local AI loses track, try starting a new chat for a new topic, and paste only the part of your notes you're asking about. In [GreenCube](https://greencube.app/) the app does that part for you.

More from our tests: speeds on 10 real PCs in [Can my PC run AI?](https://blog.greencube.app/blog/can-my-pc-run-ai#checker), and how [GreenCube](https://greencube.app/) compares with other apps in [Ollama vs GreenCube](https://blog.greencube.app/blog/ollama-vs-greencube). The overview is on [Why GreenCube](https://blog.greencube.app/blog/why-greencube).

## FAQ

### Can a local AI hold a long conversation?

Yes, with help from the app. On a 16 GB laptop with no graphics card the AI gets a working memory of about 4,096 tokens, so by around the tenth message only the last exchange fits word for word. In our tests, an app that brings back the right parts of the chat kept a small model on track for 12 to 15 turns; it still makes some factual mistakes.

### Why do local AI models forget earlier messages?

Because everything the model reads at once has to fit in its context window, and on a laptop that shares memory with the graphics chip the window is small. When the chat outgrows it, the oldest messages fall out unless the app keeps the important parts.

### What is a context window?

The amount of text, counted in tokens, that an AI model can read at once: your messages, its replies and any notes or documents. A token is roughly three quarters of an English word.

### Does a bigger context window fix it?

It helps, but a bigger window needs more memory and makes every reply slower to start on a laptop. Choosing what goes into the window matters as much as its size.
