# Can I ask without an AI account? How many free answers do I get?

## Entry for the Help page

Yes, on a site that offers free answers. You get 3 answers in 24 hours on each site, with nothing to install and no sign in. The chat shows how many you have left.

After that, sign in with TensorPass for 5 free answers a week. Those 5 are counted across every site and come back on Monday at 00:00 UTC. You can also connect your own AI account at any time.

Free answers come from AI providers that may use your question to train their models. Do not write anything personal or confidential in them.

If the chat says "Free answers are not available here", the site may not offer them, or you may be on a VPN or a proxy. Turn it off and try again, or sign in.

<!-- covers: free-privacy, nothing-to-install -->
## Why this one

<!-- BEGIN why -->
**26 people** raise it and its **harm is 3**: number 1 of 7.

- **Can the person end up with no answer at all?** After the third question there is no answer until the visitor signs in or connects an account.
- **Can they pay or spend more than they need to?** Someone with no AI account reads about a new account or a monthly plan, and not about the free answers.
- **Does a page or a screen tell them something else today?** The home page tells a visitor to install AI Wallet and connect an account first ([#1536](https://github.com/tensorpass/aiconnect/issues/1536)).

It also answers: Who reads my question when the answer is free, and can it be used to train an AI? Do I have to install something, or can I sign in on the site?

<details><summary>The 26 messages</summary>

- [#870](https://github.com/tensorpass/aiconnect/issues/870) Free answer limit exhausted after the first question without receiving a response
- [#954](https://github.com/tensorpass/aiconnect/issues/954) Free answers: a page left open keeps saying they are used after their time is over, until the visitor reloads it
- [#984](https://github.com/tensorpass/aiconnect/issues/984) WordPress chat promises free answers with no sign in, then says "Free answers are not available here" on the first question
- [#990](https://github.com/tensorpass/aiconnect/issues/990) Clarify free answer availability in the README FAQ
- [#1035](https://github.com/tensorpass/aiconnect/issues/1035) Demo: a held-back answer still uses up a free answer
- [#1091](https://github.com/tensorpass/aiconnect/issues/1091) UX feedback on the chat widget (tensorpass.app): free-answer limit, sign-in card, panel overlap
- [#1160](https://github.com/tensorpass/aiconnect/issues/1160) Design proposal: sign-in invitation after free answers run out
- [#1167](https://github.com/tensorpass/aiconnect/issues/1167) Homepage: highlight 3 free no-install answers and WordPress/Shopify in the "Try it" flow
- [#1258](https://github.com/tensorpass/aiconnect/issues/1258) AI Wallet first run: suggested questions, the screen after connecting, and the account list
- [#1292](https://github.com/tensorpass/aiconnect/issues/1292) Help: explain the two free-answer allowances and what happens when they run out
- [#1300](https://github.com/tensorpass/aiconnect/issues/1300) Search bar: free answers that end after a tool ran show only the refusal, with no way to sign in and a Try again that sends nothing
- [#1322](https://github.com/tensorpass/aiconnect/issues/1322) First-time visitor: free-answer limit is not stated upfront, and question box stays active after limit
- [#1395](https://github.com/tensorpass/aiconnect/issues/1395) Free chat does not disclose provider/training use before first question
- [#1413](https://github.com/tensorpass/aiconnect/issues/1413) Let a site show its own contact link when free answers end or an answer fails
- [#1428](https://github.com/tensorpass/aiconnect/issues/1428) Free answers: one consistent model and message across every surface (collects 9 related issues)
- [#1493](https://github.com/tensorpass/aiconnect/issues/1493) Search bar: no count of the free answers left, and a used up week reads "Your TensorPass account has no plan yet"
- [#1518](https://github.com/tensorpass/aiconnect/issues/1518) README: some sections don't mention free answers
- [#1536](https://github.com/tensorpass/aiconnect/issues/1536) Homepage "Try it" section and install FAQ don't mention the free answers — visitors reading before opening the chat may think install comes first
- [#1608](https://github.com/tensorpass/aiconnect/issues/1608) Free answers not working when integrated
- [#1643](https://github.com/tensorpass/aiconnect/issues/1643) Add a plain language visitor recovery guide for AI Connect connection failures
- [#1660](https://github.com/tensorpass/aiconnect/issues/1660) Feature request: "Before you tap", a story-led cost and privacy card
- [#1674](https://github.com/tensorpass/aiconnect/issues/1674) Support: one Help/FAQ page with draft macros for common visitor questions
- [#1739](https://github.com/tensorpass/aiconnect/issues/1739) Docs: Mention the 3 free answers option in "Try it in one minute"
- [#1744](https://github.com/tensorpass/aiconnect/issues/1744) The sign-in card reads as 5 free answers per site, but the 5 are shared across all sites
- [#1752](https://github.com/tensorpass/aiconnect/issues/1752) A count of free answers left that a page keeps has no end, so a visitor back after the 24 hours reads the count of an earlier day
- [#1872](https://github.com/tensorpass/aiconnect/issues/1872) Chat held back a valid docs question after reading both docs pages, and still used one of the 2 free answers

</details>
<!-- END why -->

## Where each part comes from

| What it says | Source |
| --- | --- |
| 3 answers in 24 hours on each site, 5 a week across every site from Monday 00:00 UTC | [Docs, Free answers](https://tensorpass.app/docs/quickstart/site-key#free-answers) |
| The provider may train on the question; write nothing personal | [Security model, Free answers](https://tensorpass.app/docs/security#free-answers) and the [privacy policy](https://tensorpass.app/privacy#free-answers-title) |
| An address of a VPN, a proxy, Tor or a data center gets no free answers | [Privacy policy](https://tensorpass.app/privacy#free-answers-title) |
| The words of the message | [`webAccountMessages.ts`](https://github.com/tensorpass/aiconnect/blob/main/packages/react/src/webAccountMessages.ts) |

## To confirm before publishing

- Does an answer that is held back or fails count against the 3? [#1035](https://github.com/tensorpass/aiconnect/issues/1035) and [#1872](https://github.com/tensorpass/aiconnect/issues/1872) saw it counted. If it does, the entry should say so.

## Who asked for it first

[#1292](https://github.com/tensorpass/aiconnect/issues/1292) asked for this entry on the Help page, and [#1428](https://github.com/tensorpass/aiconnect/issues/1428) collects nine related issues.
