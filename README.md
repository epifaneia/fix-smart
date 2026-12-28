# What should the Help page say next?

People's questions change, and so does [TensorPass](https://tensorpass.app). This is a way to keep finding which fixes need attention first: an answer its [Help page](https://tensorpass.app/help) is missing, or a bug to report.

**[See it on one page](https://epifaneia.dev/help-gaps/)**, and get as close as you like.

[Guía en español](README.es.md) · [Every decision, why, and what it improves](DECISIONS.md)

## The wheel

| Step | In a sentence | Where |
| --- | --- | --- |
| 1. Listen | What people write, what we try ourselves, and what was fixed in only one language. | [Research](1-research/README.md) · [Bugs](1-research/bugs/README.md) |
| 2. Group | We put the same questions together, even when the words are different. | [Search](2-search/README.md) |
| 3. Choose | It happens a lot, and it really hurts: both at once. | [Priority](3-priority/README.md) |
| 4. Who is missing | Some people never write. They count too. | [Priority](3-priority/README.md#people-who-never-write-count-too) |
| 5. Answer | Short, in plain words, and checked by a person. If it is really a bug, we report it. | [Answers](4-answers/README.md) |
| 6. Start again | Something changes, and round we go. | [Below](#how-it-keeps-turning) |

Every page starts in plain words. The numbers, the formula and the chart are folded at the end, for whoever wants them.

## How it keeps turning

A program looks for new messages and for changes on the Help page. It suggests where each message goes, counts again and rebuilds every page. It also asks the chat's filter again about the questions it used to refuse. A person, with the help of AI, decides how much a new problem hurts, writes and approves each answer, and tries and reports each bug.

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

## What it found the first time

<!-- BEGIN result -->
| Answer | Why it is here |
| --- | --- |
| [I removed an account. Can a site still use my AI?](4-answers/remove-account.md) | The site can go on using another of your accounts. |
| [Can I ask without an AI account? How many free answers do I get?](4-answers/free-answers.md) | It is what people ask most. |
| [I signed in on the site, without AI Wallet. Who can read my sign in?](4-answers/direct-sign-in.md) | The site you visit can read your sign in. |
| [I forgot my password, or I lost my recovery words](4-answers/forgot-password.md) | You can lose your wallet for good. |
| [Does a free account work, or do I need a paid plan?](4-answers/which-plan.md) | You may pay for a plan you do not need. |
<!-- END result -->

## What it cannot tell you

- **Who writes on GitHub is not who visits a site.** Many of these messages come from people trying the product, some of them for a job application. They show what confuses a newcomer, and not how many visitors get stuck. Step 3 corrects a part of that.
- **Pain is a judgement.** Each point has its reason in [one file](3-priority/ratings.json), so it can be discussed and changed.
- **The entries come from TensorPass's public docs.** The steps were not tried one by one in the wallet. What the docs leave open is listed in each entry, under "To confirm before publishing".

## How it was made

Daniel Martín ([epifaneia](https://epifaneia.dev)) designed the four steps, the score and the automatic update. Two models helped:

- Claude Opus 5.6, in Claude Code: wrote the code, sorted the messages, rated the questions, drafted the entries, and wrote and translated the questions for the filter.
- mxbai-embed-large, on a local computer: compares the meaning of the messages.

This repository keeps the number, title, date and link of each message. It keeps no names and no text of the messages. The code is under the [Apache 2.0 licence](LICENSE).
