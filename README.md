# Help gaps

What do the visitors of a site with AI Connect ask that the [Help page](https://tensorpass.app/help) does not answer yet?

**[See the whole path on one page](https://epifaneia.dev/help-gaps/)**, with the reason for every step and no technical words. This repository holds the data and the code behind it.

This small study reads the public messages of [tensorpass/aiconnect](https://github.com/tensorpass/aiconnect/issues) and ends in entries ready to paste into that page. The result first:

<!-- BEGIN result -->
|  | Entry for the Help page | Score | Pain | People who ask | On the Help page today? |
| --- | --- | --- | --- | --- | --- |
| 1 | [I removed an account. Can a site still use my AI?](4-answers/remove-account.md) | 6.6 | 8 | 14 | In part |
| 2 | [Can I ask without an AI account? How many free answers do I get?](4-answers/free-answers.md) | 6.3 | 4 | 26 | No |
| 3 | [I signed in on the site, without AI Wallet. Who can read my sign in?](4-answers/direct-sign-in.md) | 6.1 | 8 | 3 | No |
| 4 | [I forgot my password, or I lost my recovery words](4-answers/forgot-password.md) | 5.7 | 10 | 4 | In part |
| 5 | [Does a free account work, or do I need a paid plan?](4-answers/which-plan.md) | 5.5 | 6 | 13 | In part |
<!-- END result -->

[Guía en español](README.es.md) · [Every decision, why, and what it improves](DECISIONS.md)

## The guide: four steps, and why each one

| Step | What you find there | Why it is needed |
| --- | --- | --- |
| [1. Research](1-research/README.md) | The questions people raise, and what the Help page says about each one today. | A gap has to be real before anyone writes an answer. |
| [2. Search](2-search/README.md) | A small tool that finds the messages with the same doubt, by meaning. | People ask the same thing in different words, and a count by words misses some of them. |
| [3. Priority](3-priority/README.md) | One score per question: how much it hurts not to know, and how often it happens, also to people who never write. | The most repeated question is not always the one that costs people the most. |
| [4. Answers](4-answers/README.md) | One entry per chosen question, with its sources, what to confirm, and who asked for it first. | Only now is it clear what is worth writing. |

![Every question by its complaints and its pain](3-priority/priority.svg)

## How it stays up to date

Each fact lives in one place, and one command rewrites the tables, the numbers and the chart from it:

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

## What it cannot tell you

- **Who writes on GitHub is not who visits a site.** Many of these messages come from people trying the product, some of them for a job application. They show what confuses a newcomer, and not how many visitors get stuck. The floor of step 3 corrects a part of that.
- **Pain is a judgement.** Each point has its reason in [one file](3-priority/ratings.json), so it can be discussed and changed.
- **The entries come from TensorPass's public docs.** The steps were not tried one by one in the wallet. What the docs leave open is listed in each entry, under "To confirm before publishing".

## How it was made

Daniel Martín ([epifaneia](https://epifaneia.dev)) designed the four steps, the score and the automatic update. Two models helped:

- Claude Opus 5.6, in Claude Code: wrote the code, sorted the messages, rated the questions and drafted the entries.
- mxbai-embed-large, on a local computer: compares the meaning of the messages.

This repository keeps the number, title, date and link of each message. It keeps no names and no text of the messages. The code is under the [Apache 2.0 licence](LICENSE).
