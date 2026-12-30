# DeepSeek free limits: the daily quota, the 40,000-character cap and the 7-day rule

> DeepSeek's free chat got its first limits in November 2026: a daily quota nobody has published, a cap of about 40,000 characters per message, and long chats that lock after 7 days. What each one means, when it resets, and what to do instead.

Canonical: https://blog.greencube.app/blog/deepseek-free-limits  
Published: 2026-12-09  
Author: Hector Gras

- DeepSeek's chat is still free, but since 15-16 November 2026 users hit a daily quota. DeepSeek hasn't published how big it is or said when it might go.
- Two more rules came at the same time: one message tops out at about 40,000 characters, and long chats left alone for 7 days can't be continued.
- There's no paid plan to lift the quota. The only paid route is DeepSeek's API, billed per use.
- Locked out until tomorrow again? A DeepSeek model running on your own PC has no quota: the small R1 fits an 8 GB graphics card. [GreenCube](https://greencube.app/) runs AI models on your own PC the same way.

[Unlimited AI: which has no limits on messages, files and pictures?](https://blog.greencube.app/blog/unlimited-ai)

DeepSeek has not announced any of these limits, so this page puts together what users and the press reported, what DeepSeek's own pages say, and a test by an independent site. Everything was read on 9 December 2026 and is linked where it's used.

## The three limits that arrived in November

On the weekend of 15-16 November 2026, users of DeepSeek's app and website started hitting three walls at once. According to [Sixth Tone](https://www.sixthtone.com/news/1019284), it was the first time DeepSeek had restricted its free chat since the launch in January 2025.

| Limit | What users see | Published by DeepSeek? |
| --- | --- | --- |
| Daily quota | "Server busy, usage quota reached", with a reset time the next day. The whole account locks, new chats included | No. Nobody knows the number |
| Message length | An error once one message passes about 40,000 Chinese characters | No |
| Old chats | Long chats idle for 7 days (72 hours for some users) can't be continued: start a new chat or export it | Only as a notice inside the app |

The quota resets at 01:00 Beijing time, according to the screenshots users posted ([AFeng Blog](https://afengblog.com/en/blog/deepseek-compute-shortage-chat-quota-kv-cache.html)). That's 17:00 UTC: 6 pm in Spain and noon in New York in winter. How much you get before it locks isn't known: some users said they hit it in under two hours.

The independent tracker [OneHuman](https://onehuman.io/news/deepseek-free-chat-daily-limit-december-2026) checked DeepSeek's own pages on 2 December: its Terms of Use (last updated 27 March 2026) mention no quota, no length cap and no expiry rule, and DeepSeek has made no statement. In the same test, the website accepted a 46,000-character English message and turned a 45,000-character Chinese paste into a file attachment, so the length cap isn't applied the same way everywhere.

## Why DeepSeek did it

The notices blame computing: the servers are busy, or there's "insufficient compute". The numbers back that up. DeepSeek's status page showed 57 outages or slowdowns in 2026 by mid-November, with long global outages more frequent after October ([Sixth Tone](https://www.sixthtone.com/news/1019284)), and one of its models was the most used on OpenRouter, a site developers use to reach many AI models, the week before the limits arrived.

The 7-day rule has a technical reason. To answer quickly in a long chat, DeepSeek keeps a working copy of the conversation in storage. [AFeng Blog](https://afengblog.com/en/blog/deepseek-compute-shortage-chat-quota-kv-cache.html) found that DeepSeek's own deployment notes delete that copy after 7 days for chat traffic and 72 hours for agent traffic, the same two numbers users ran into. After that, continuing the chat means re-reading the whole thing from scratch, which is exactly what the new rule stops.

## Can you pay for more?

Not as a person. DeepSeek has no paid plan for its chat app, so when you hit the quota there's nothing to buy ([Sixth Tone](https://www.sixthtone.com/news/1019284)). Developers found references to a "Coding Plan" in the website's code on 14 November, but DeepSeek hasn't announced it.

The one paid route is the API, the pay-per-use version for developers. You need an app that accepts an API key, and you pay for every word the model reads and writes. These are DeepSeek's own prices per million tokens (a token is about three quarters of a word):

|  | V4.1 Flash, peak | V4.1 Flash, off-peak | V4 Pro, peak | V4 Pro, off-peak |
| --- | --- | --- | --- | --- |
| Reading your message | $0.30 | $0.15 | $1.32 | $0.66 |
| Writing the answer | $1.20 | $0.60 | $3.96 | $1.98 |

Peak hours are 01:00-04:00 and 06:00-10:00 UTC on weekdays; everything else, weekends included, is half price. The first row is the price when the text is new to the model; text it has read recently costs only 2-3% of that. Source: [DeepSeek's pricing page](https://api-docs.deepseek.com/quick_start/pricing), read 9 December 2026. As a rough guide from those prices, a thousand questions and answers on Flash at peak times (about 2,000 tokens read and 1,000 written each) cost under $2. DeepSeek publishes no daily quota for the API, only a limit on how many requests run at once.

## What DeepSeek does with your free chats

On the free app and website, DeepSeek may use your messages to improve its models unless you turn off "Improve the model for everyone" in the settings ([Terms of Use, section 4.3](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html)). Its privacy policy says it collects, processes and stores your personal data in the People's Republic of China ([Privacy Policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html), updated 10 February 2026). How the other big chatbots handle this is in [which AI doesn't train on your chats](https://blog.greencube.app/blog/ai-that-doesnt-train-on-your-data).

## What to do about each limit

**The 40,000-character cap.** Split long texts into parts, or attach them as a file instead of pasting them: in the 2 December test, the website accepted a long paste once it became an attachment.

**The 7-day rule.** If a long chat matters, keep it going within the week or export it. The notice itself suggests exporting your history and starting a new chat. Paste a short summary of the old chat into the new one rather than the whole thing, or you'll run into the length cap.

**The daily quota.** Long chats and big pastes are the heaviest use, so start a new chat when you change topic. If you run out often and want to stay with DeepSeek's models, the API is the paid way out.

**Or run DeepSeek on your own PC.** A model on your own computer has no quota, no length rule and no expiry, because nobody pays for servers per message. The small DeepSeek R1 8B is a 5.2 GB download that fits an 8 GB graphics card or 16 GB of RAM; the real V4 models need about 128 GB of memory. Which one fits your PC, and how fast it runs, is in [DeepSeek requirements](https://blog.greencube.app/blog/deepseek-requirements). [GreenCube](https://greencube.app/) is built on the same idea: it runs AI models on your own PC, with no quota on chats, PDFs or pictures, and it works offline after one download. The honest trade-off is that a model that fits a normal PC is much smaller than the DeepSeek in the app, so it won't match it on the hardest questions. Other apps for this are in [DeepSeek alternatives](https://blog.greencube.app/blog/deepseek-alternatives).

DeepSeek isn't alone here. [ChatGPT Free](https://blog.greencube.app/blog/chatgpt-free-limits) caps files and pictures, [Gemini](https://blog.greencube.app/blog/gemini-free-limits) has a 5-hour meter and a weekly cap, and [Claude](https://blog.greencube.app/blog/claude-usage-limit) resets every 5 hours with a weekly cap too. What makes DeepSeek different is that it publishes none of its limits and has no plan you can pay for when you hit them.

## FAQ

### Does DeepSeek have a daily limit?

Yes, since 15-16 November 2026. Free users of the DeepSeek app and website report a message saying the servers are busy and the usage quota is reached. DeepSeek has not published how big the quota is; some users report hitting it in under two hours.

### When does the DeepSeek limit reset?

The screenshots users posted say it resets at 01:00 Beijing time, which is 17:00 UTC: 6 pm in Spain and noon in New York in winter. Until then the whole account is locked, new chats included.

### How long can a DeepSeek message be?

Users report a cap of about 40,000 Chinese characters per message on the free app and website. In a test on 2 December, a 46,000-character English message went through, and the website turned a long Chinese paste into a file attachment and accepted it, so attaching a long text as a file can get around it.

### Why can't I continue an old DeepSeek chat?

Since mid-November, long chats left untouched for 7 days can't be continued: DeepSeek shows a notice saying that, because of insufficient computing, you should start a new chat or export your history. Some users report the same after only 72 hours.

### Can I pay for more DeepSeek?

Not as a person. DeepSeek has no paid plan for its chat app. The only paid option is its API, billed per use: you need an app that takes an API key, and on DeepSeek V4.1 Flash it costs $0.30 per million tokens read (about 750,000 words) at peak times.

### Is there a DeepSeek with no limits?

Yes, one that runs on your own PC. The small DeepSeek R1 8B is a 5.2 GB download that fits an 8 GB graphics card, and nothing counts your messages. GreenCube runs AI models on your own PC the same way: no quota, and it works offline. The catch: models that fit a normal PC are much smaller than the DeepSeek in the app.
