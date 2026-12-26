# How to find all your subscriptions (2026): from your email, your bank, or an AI on your PC

> Three ways to find what you pay for every month: your email receipts, your bank statement, and your phone's app store. Plus how an AI can read the receipts for you and open the cancel page, without linking your bank account.

Canonical: https://blog.greencube.app/blog/find-subscriptions-in-email  
Published: 2026-11-25  
Author: Hector Gras

- To find all your subscriptions, check three places: the receipts in your email, the repeating charges on your bank or card statement, and your phone's app store subscriptions page.
- By hand it takes about half an hour.
- Or link your bank to an app like Rocket Money, which then sees your transactions.
- Rather not hand your bank or inbox to another company? An AI on your own PC can read the receipts for you. [GreenCube](https://greencube.app/) does that, then opens the page to cancel the ones you don't want.

Subscriptions are designed to be forgotten. A free trial turns into €9.99 a month, an app you used once renews every year, and the price creeps up by a euro without anyone telling you. The only fix is to look at all of them in one place, every few months.

## Where do subscriptions hide?

### 1. Your email receipts

Almost every service emails a receipt or a renewal notice. Search your inbox for "receipt", "renewal", "subscription", "your plan" or "invoice", and look at the last two months. This is the best single source, because the receipt names the service and the price. Its weak spot: a charge that never sends an email (some card payments, some old services) won't show up.

### 2. Your bank or card statement

Look for the same amount on roughly the same date each month. Many banking apps now have a "recurring payments" view that does this for you. The weak spot here is the names: charges often show up as a payment company or a short code, not the service you'd recognise.

### 3. Your phone's app store

Anything you subscribed to inside an app is usually billed by Apple or Google, not the service itself, and can only be cancelled there. On an iPhone it's in Settings, under your name, then Subscriptions. On Android, open the Play Store, tap your profile, then Payments and subscriptions.

## How GreenCube finds them in your email

The email search above is exactly the kind of job an AI should do for you. In [GreenCube](https://greencube.app/) you connect your Gmail, iCloud or Yahoo inbox and ask, in any words: "what am I paying for every month?", "how much do I pay Adobe a year?", or "cuánto pago en suscripciones".

It reads the receipts in your inbox and lists each service with:

- what it costs and how often;
- when it last charged you and when it charges next;
- where it's billed: the service itself, Apple, Google Play or PayPal;
- and your total per month.

One design choice I care about: the numbers come from the app's own code reading the receipts, not from the AI. AI models are bad at copying exact prices and dates, and a made-up price is worse than no list at all. So the AI understands what you asked, and plain code does the counting.

Then say "stop paying for Netflix" (or "I want to drop Spotify") and [GreenCube](https://greencube.app/) opens that service's own cancel page, or Apple's or Google Play's page when that's where it's billed, and tells you what you were last charged. You press the final Cancel yourself. GreenCube never signs in to your accounts and never cancels or pays for anything on its own. For a few services it can only open their website, not a cancel page, and it says so.

All of it happens on your PC. Your receipts are read there, and none of your data goes to us.

## Apps that read your bank account

Rocket Money is the best-known one. You link your bank accounts (through Plaid), and it scans your transactions for repeating charges. Tracking is free; if you want Rocket Money's team to cancel subscriptions for you, that's Premium, where you pay what you think is fair, typically $7 to $14 a month, and the team usually takes 2 to 10 days to cancel ([Rocket Money](https://www.rocketmoney.com/learn/personal-finance/how-much-does-rocket-money-cost)).

Bank-based apps catch charges that never send an email, which is a real advantage. The trade-off is that you give a company ongoing access to your bank transactions, and some are mainly built for the US.

## By hand vs bank apps vs GreenCube

|  | By hand | Bank-linked app (Rocket Money) | GreenCube |
| --- | --- | --- | --- |
| Reads | Whatever you look at | Your bank transactions | Your email receipts |
| Finds charges with no email | Yes, from your statement | Yes | No |
| Links your bank | No | Yes | No |
| Cancelling | You do it | Their team (Premium) | Opens the cancel page, you press |
| Where your data goes | Nowhere | Their servers | Stays with you; nothing to us |
| Cost | Half an hour | Free to track, $7 to $14 a month to cancel | Nothing for personal use |

## What GreenCube doesn't do

[GreenCube](https://greencube.app/) only finds what has a receipt in an inbox you connected, so a subscription paid by card with no email, or one whose receipts go to another address, won't be on the list. It works with Gmail, iCloud and Yahoo, not yet with Outlook or Hotmail. And it doesn't negotiate bills or switch you to cheaper plans. For a full picture, run it once and then glance at your bank statement for anything missing.

You can try [GreenCube](https://greencube.app/) right here on this page.

## FAQ

### How do I find all my subscriptions?

Check three places: the receipts in your email (search for words like receipt, renewal or subscription), your bank or card statement for repeating charges, and the subscriptions page of your phone's app store (Apple or Google Play). Anything billed through the app store has to be cancelled there.

### Can an AI find my subscriptions in my email?

Yes. GreenCube reads the receipts in your connected Gmail, iCloud or Yahoo inbox on your own PC and lists each service, what it costs, when it charges next, where it's billed and your monthly total.

### Can GreenCube cancel a subscription for me?

It opens the right page: the service's own cancel page, or Apple's or Google Play's page when it's billed there. You press the final Cancel yourself. GreenCube never signs in to your accounts.

### Do I need to link my bank account to find subscriptions?

No. Apps like Rocket Money work from your bank account. Reading your email receipts finds most subscriptions without linking a bank, though a charge with no email receipt won't show up that way.
