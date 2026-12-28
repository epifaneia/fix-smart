# Help gaps

People keep asking TensorPass the same things. These are the answers that its [Help page](https://tensorpass.app/help) needs most.

<!-- BEGIN result -->
| Answer | Why it is here |
| --- | --- |
| [I removed an account. Can a site still use my AI?](4-answers/remove-account.md) | The site can go on using another of your accounts. |
| [Can I ask without an AI account? How many free answers do I get?](4-answers/free-answers.md) | It is what people ask most. |
| [I signed in on the site, without AI Wallet. Who can read my sign in?](4-answers/direct-sign-in.md) | The site you visit can read your sign in. |
| [I forgot my password, or I lost my recovery words](4-answers/forgot-password.md) | You can lose your wallet for good. |
| [Does a free account work, or do I need a paid plan?](4-answers/which-plan.md) | You may pay for a plan you do not need. |
<!-- END result -->

**[See the whole story on one page](https://epifaneia.dev/help-gaps/).** It starts with six sentences, and you can get as close as you like.

[Guía en español](README.es.md) · [Every decision, why, and what it improves](DECISIONS.md)

## How we got there

| Step | In a sentence |
| --- | --- |
| [1. Research](1-research/README.md) | We start from what people already wrote. |
| [2. Search](2-search/README.md) | We put together the people with the same doubt, even when they use other words. |
| [3. Priority](3-priority/README.md) | First, what hurts most and happens most. People who never write count too. |
| [4. Answers](4-answers/README.md) | We answer the ones that matter most, and no more. |

Every step starts in plain words. The numbers, the formula and the chart are folded at the end, for whoever wants them.

## How it stays up to date

Each fact lives in one place, and every page takes it from there. A program looks for new messages and for changes on the Help page. It suggests, and a person decides.

<details><summary><b>Under the hood</b></summary>

```
python update.py            rebuilds everything from the data in this repository
python update.py --fetch    first brings the new messages and the current Help page
```

- On every change, [a check](.github/workflows/check.yml) rebuilds everything and fails if a page here no longer matches its data.
- Once a day, [another one](.github/workflows/refresh.yml) brings the new messages. It suggests a question for each and leaves them for a person to review.
- When the Help page starts to answer a question, or drops a sentence quoted here, it appears in this list:

<!-- BEGIN state -->
Data up to message [#1885](https://github.com/tensorpass/aiconnect/issues/1885) of 2026-12-28, and the [Help page](https://tensorpass.app/help) as updated on 17 December 2026. Claude Opus 5.6 sorted the messages, and each one is linked so that anyone can check it. Daniel Martín designed the score and approved the entries on 2026-12-28.

- 4 messages newer than #1878 wait in the [list to review](2-search/new.md).
<!-- END state -->

</details>

## What it cannot tell you

- **Who writes on GitHub is not who visits a site.** Many of these messages come from people trying the product, some of them for a job application. They show what confuses a newcomer, and not how many visitors get stuck. Step 3 corrects a part of that.
- **Pain is a judgement.** Each point has its reason in [one file](3-priority/ratings.json), so it can be discussed and changed.
- **The entries come from TensorPass's public docs.** The steps were not tried one by one in the wallet. What the docs leave open is listed in each entry, under "To confirm before publishing".

## How it was made

Daniel Martín ([epifaneia](https://epifaneia.dev)) designed the four steps, the score and the automatic update. Two models helped:

- Claude Opus 5.6, in Claude Code: wrote the code, sorted the messages, rated the questions and drafted the entries.
- mxbai-embed-large, on a local computer: compares the meaning of the messages.

This repository keeps the number, title, date and link of each message. It keeps no names and no text of the messages. The code is under the [Apache 2.0 licence](LICENSE).
