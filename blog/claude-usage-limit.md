# Claude usage limits: the 5-hour and weekly limit, and when they reset

> How Claude's usage limits work in December 2026: a 5-hour limit and a weekly limit on Free, Pro and Max, only the weekly one on verified Ultra, plus Fable's own weekly cap. What uses it up, when each resets, Claude Code, and what to do when you hit it.

Canonical: https://blog.greencube.app/blog/claude-usage-limit  
Published: 2026-11-06 · Updated: 2026-12-11  
Author: Hector Gras

- Claude has two limits: one resets every 5 hours, one every week. Free, Pro and Max have both; the top Ultra plan has only the weekly one once your account is verified.
- Anthropic doesn't say how many messages you get: long chats, big files and the strongest models use the limit up faster.
- Hit it? Start a new chat, send smaller files, use a lighter model for simple questions, or wait for the reset shown in your Usage settings.
- Hit the 5-hour or weekly limit again? An AI on your own PC has no counter, because there's no server to pay for. [GreenCube](https://greencube.app/) is one, and it works even with no internet.

**No limits on your own PC** GreenCube runs AI on your computer, so nothing counts your chats, files or pictures.

[Download ↓](https://greencube.app/download)

[Unlimited AI: which has no limits on messages, files and pictures?](https://blog.greencube.app/blog/unlimited-ai)

## The limits, plan by plan

|  | Price | Every 5 hours | Every week |
| --- | --- | --- | --- |
| **Free** | $0 | Limited | Limited |
| **Pro** | $20 a month ($17 a month paid yearly) | 1x | 1x |
| **Max** | $100 a month | 5x Pro | 5x Pro, plus a separate weekly limit for the Fable model |
| **Ultra** (was Max 20x) | $200 a month | None, for verified accounts | 10x Pro |

This comes from Anthropic's [pricing page](https://claude.com/pricing) and its help pages on the [Pro](https://support.claude.com/en/articles/8325606-what-is-the-pro-plan), [Max](https://support.claude.com/en/articles/11049741-what-is-the-max-plan) and [Ultra](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan) plans, checked again on 11 December 2026 (no change since November). Prices are in US dollars, before tax. "1x" and "5x" are Anthropic's own terms: it describes the limits as multiples of Pro, never as a number of messages.

### What changed recently

Max 20x is now called Ultra, at the same $200, and subscribers moved over automatically. If "20x" turning into "10x" looks like a cut, it may not be. The old 20x described the 5-hour window, and reports of the 30 October change say the weekly allowance stayed the same ([Magica](https://magica.com/news/anthropic-removes-five-hour-limit-ultra-plan)). The new name describes what the week actually holds.

Ultra also dropped the 5-hour limit, but only once Anthropic has verified your account. Until then, "a temporary limit applies" ([Anthropic Help Center](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan)). The weekly limit stays on every plan.

## There's no daily limit

A lot of people search for Claude's daily limit, but there isn't one. There are two clocks: a session that lasts 5 hours from your first message, and a week that resets at a fixed time Anthropic assigns to your account. So waiting until tomorrow only helps if it's the 5-hour limit you hit. If it's the weekly one, the wait is until your weekly reset, whatever day that is.

The 5-hour session starts with your first message, not on the hour. Send something at 9:40 and the window runs to 14:40, however much you use in between.

## How many 5-hour sessions fit in a week?

Anthropic doesn't give a number, and it doesn't describe either limit in messages. What it does make clear is that the weekly limit sits on top of the 5-hour one: the 5-hour window keeps resetting, but the week can still run out. If you work in Claude for hours every day, the weekly limit is likely to be the one you meet.

Max and Ultra also have a separate weekly limit for the Fable model, Anthropic's strongest. You can run out of Fable for the week and still have plenty left on the other models, so switching model is often the fastest way to keep going.

## Claude Code and the limit

Claude Code doesn't get its own allowance. It shares one limit with the Claude app and Claude Desktop, so a long coding session on Monday can use up the week you were saving for chat. Coding with the top model and high effort uses the limit fastest, because every step re-reads your files and the conversation so far.

On paid plans you can turn on usage credits to keep going after the weekly limit, including Fable's weekly limit on Ultra. They're billed at API rates, so a heavy coding day can cost more than you expect.

## What uses up your limit faster

Anthropic's help page lists what counts: "the length and complexity of your conversations, the features you use, which Claude model you're chatting with, and the effort level you've selected" ([Anthropic Help Center](https://support.claude.com/en/articles/11647753-understanding-usage-and-length-limits)).

Long chats are the big one. Every new message is read together with the conversation before it, and long conversations that trigger Claude's automatic context management "consume more of your usage limit", in Anthropic's words. Big files work the same way: the longer the file you attach, the fewer messages you get. The strongest model and high effort settings also use more per message.

## When it resets

The session limit resets every five hours. The weekly limit resets "at a fixed time each week that is assigned to your account", and that time stays the same whenever you started your subscription ([Anthropic Help Center](https://support.claude.com/en/articles/8325606-what-is-the-pro-plan)). Anthropic doesn't publish the time, but you can see your own in Claude's settings, under Usage.

Anthropic also says it "may adjust usage limits at our discretion to manage capacity". So a limit you hit easily one week may feel different the next.

## What to do when you hit it

1. Wait for the reset. If it's the 5-hour limit, it's hours away. If it's the weekly one, check the day in your Usage settings.
2. Start a new chat, and copy over the two or three lines that matter instead of dragging a long conversation along.
3. Send smaller files: the chapter you need, not the whole book.
4. Use a lighter model for simple questions and save the top one for the hard ones.
5. Pay as you go. Pro, Max and Ultra can turn on usage credits to keep going past the limit. They're "billed at standard API rates" ([Anthropic Help Center](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)), so the cost depends on how much you send.
6. Upgrade, if you hit the limit every week. Max gives 5 times Pro's usage, Ultra 10 times Pro's weekly usage.

## Or move the everyday work to your own PC

Usage limits exist because every message runs on Anthropic's servers, and someone pays for those. An AI that runs on your own computer has no counter, because there's no server to pay for.

That's what [GreenCube](https://greencube.app/) does. You download it once, and it chats, reads your PDFs and makes pictures (those need 12 GB of RAM) with no 5-hour or weekly limit, even with no internet.

|  | Claude Pro | AI on your own PC (GreenCube) |
| --- | --- | --- |
| Limit every 5 hours | Yes | None |
| Limit every week | Yes | None |
| Files and PDFs | Count against the limit | No cap |
| Works with no internet | No | Yes, after one download |
| How smart | One of the strongest AIs there is | Small models (Gemma 4) that fit on a normal PC: good for studying, writing and everyday questions, weaker on hard reasoning and big code |
| Speed | Fast on any device | Depends on your PC: 5 to 7 tokens a second on an 8 GB laptop, 14 to 18 on a 16 GB laptop, 37 to 76 on most gaming PCs in our tests |
| Price | $20 a month | Nothing |

To be clear, for a hard bug in a big codebase or a long piece of careful reasoning, Claude is the stronger tool, and a small model on a laptop won't replace it. Where a local AI helps is the everyday volume that eats your limit: summarising notes, rewording, quick questions, quizzing yourself on a PDF. Move that to your PC and keep Claude's limit for the work that needs it.

Not sure your PC can run one? [Check it here](https://blog.greencube.app/blog/can-my-pc-run-ai). For the other big chat apps, see [ChatGPT's free limits](https://blog.greencube.app/blog/chatgpt-free-limits), [Gemini's](https://blog.greencube.app/blog/gemini-free-limits) and [Copilot's](https://blog.greencube.app/blog/copilot-free-limits), and for every option with no limits at all, [unlimited AI, compared](https://blog.greencube.app/blog/unlimited-ai).

## FAQ

### How many messages can I send on Claude?

Anthropic doesn't give a number for any plan. It says it depends on how long your messages are, the files you attach, how long the chat is and which model or feature you use.

### When does the Claude limit reset?

There are two limits. The session limit resets every five hours; the weekly one resets at a fixed day and time Anthropic sets for your account, no matter when you subscribed. You can see both in Claude's settings under Usage.

### Does Claude Code share the limit with the Claude app?

Yes. Anthropic says claude.ai, Claude Code and Claude Desktop all count towards the same limit.

### What is Claude Ultra?

The new name for the Max 20x plan: $200 a month, 10 times Pro's weekly usage and no five-hour limit for verified accounts. Max (the old Max 5x) is still $100 a month with both limits.

### Does Claude have a daily limit?

No. Claude's limits are a 5-hour session limit and a weekly limit, not a daily one. If you hit the weekly limit on a Tuesday, waiting until Wednesday won't help: it resets at the weekly time shown in Settings > Usage.

### How many 5-hour sessions do I get per week?

Anthropic doesn't say. The weekly limit sits on top of the 5-hour one: the 5-hour window keeps resetting, but the week can still run out. If you use Claude for hours every day, you'll likely meet the weekly limit first.

### Is there an AI with no usage limit at all?

Yes, an AI that runs on your own PC, because no server pays per message. GreenCube is one: no caps on chats, files or pictures, works without internet. The catch is that it runs smaller models than Claude, and its speed depends on your PC.
