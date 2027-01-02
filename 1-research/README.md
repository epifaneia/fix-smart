# 1. Research: which gaps are real?

[Guide](../README.md) · Next: [2. Search](../2-search/README.md)

An answer nobody needs is one more thing to look after. So first we look at three places:

1. **What people write.** We read it, and compared it with what the Help page already says.
2. **What we try ourselves,** as any customer would.
3. **What was fixed in one language.** We try it in the others.

This page is about the first one. The other two have [their own page](bugs/README.md), with a list to check and a list of what was found.

<!-- BEGIN numbers -->
1175 messages from 858 people were collected. 283 of them are new and still to be sorted. 20 questions came out of the rest. The Help page answers 1, answers a part of 11 and says nothing about 8.

Data up to message [#2392](https://github.com/tensorpass/aiconnect/issues/2392) of 2027-01-02, and the [Help page](https://tensorpass.app/help) as updated on 17 December 2026. Claude Opus 5.6 sorted the messages, and each one is linked so that anyone can check it. Daniel Martín designed the score and approved the entries on 2026-12-28.
<!-- END numbers -->

## All the way in

<details><summary><b>The 20 questions, and what is missing for each</b></summary>

<!-- BEGIN questions -->
| Question | People | On the Help page? | What is missing |
| --- | --- | --- | --- |
| How many free answers do I get, and what happens when they run out? | 26 | No | The page never mentions the free answers: 3 in 24 hours on each site, then 5 a week once signed in. |
| What is this in plain words, and where do I start if I am not a developer? | 24 | In part | It explains AI Wallet, and not what a visitor does step by step. |
| Do I have to install something, or can I sign in on the site? | 14 | No | The page starts from the wallet and never says that a visitor can use a site without it. |
| Why was my ordinary question refused, or the answer held back? | 14 | No | The page does not say that a site's chat checks each question and each answer. |
| If I remove an account or disconnect a site, can the site still use my AI? | 14 | In part | It does not say that removing an account moves its sites to the account that remains, and a phone has no side panel ([#1624](https://github.com/tensorpass/aiconnect/issues/1624)). |
| Are my keys and sign ins safe, and what does a site see about me? | 14 | Yes | Nothing. |
| Does a free ChatGPT, Claude or Gemini account work, or do I need a paid plan? | 13 | In part | It does not say which accounts need a paid plan, as Claude and Grok do. |
| What do I install on an Android phone, and what do I have to allow? | 13 | In part | It does not mention the Allow prompt of Chrome, and the version is out of date ([#1427](https://github.com/tensorpass/aiconnect/issues/1427)). |
| The chat says it is not answering right now. Is it my account, the site or TensorPass? | 13 | In part | It does not say where to look when the answer was free or came from the TensorPass plan ([#1126](https://github.com/tensorpass/aiconnect/issues/1126)). |
| I am connected, but the site does not find my wallet or says I am signed out. What do I do? | 12 | In part | It covers a wallet that was updated, and not an account that signed you out or a wallet that is locked. |
| Where did my conversation go after I reloaded, changed page or came back? | 12 | No | The page does not say how long a conversation is kept, nor what erases it. |
| Is the site key required, where do I get it, and what do I lose without it? | 12 | No | The page sends a site owner to the docs. |
| What do I need on an iPhone or an iPad: which iOS, which browser, which app? | 11 | In part | It does not say that the app needs iOS 27.2, nor what to do in Chrome on an iPhone. |
| I typed a question before connecting. Will it be sent, or do I write it again? | 8 | No | The page does not say that the question waits and goes out once you connect. |
| How do I install the WordPress plugin without being a developer? | 8 | In part | The quickstart asks for a file that a developer has to build first. |
| Can I add the chat to a static site that has no MCP server? | 8 | In part | It does not say that the chat works without a server. |
| Why does ChatGPT ask for a device code and say Codex, and what if the code expires? | 7 | In part | It does not say that the code lasts fifteen minutes. |
| Who reads my question when the answer is free, and can it be used to train an AI? | 4 | No | The page describes what a site sees through AI Wallet, and nothing about a free answer. |
| I forgot my password or lost my recovery words. How do I get back in? | 4 | In part | In another browser it opens empty, as the security page says, and nothing says how to start again without the words. |
| If I sign in on the site instead of using AI Wallet, who can read my sign in? | 3 | No | The page says that a site cannot read a key, which holds for AI Wallet. A sign in made on the site is kept where its scripts can read it. |
<!-- END questions -->

</details>

<details><summary><b>How a message counts</b></summary>

A message counts for a question when the person asks it, says that they could not find the answer, or describes someone stuck or misled by it. A fault found by reading the code does not count. One message can raise several questions, and one person counts once for each question.

Every message that either search of [step 2](../2-search/README.md) places among the first 20 for a question was judged against it. A message outside both lists may be missing. The messages are the issues of the repository, without the ones of the team. Its forum, with 9 threads, and the emails to TensorPass are not here.

With small changes, the messages the company receives could come in too. `collect.py` is the part to adapt: it would bring them in the same format, and the other steps would stay the same. Those messages are private, so names and personal details would have to come out first, and nothing that links to them should be published.

</details>

## Files

- [`questions.json`](questions.json): the source. Each question, its messages, the sentence of the Help page about it and what is missing.
- [`collect.py`](collect.py) brings the messages and the Help page. [`evidence.py`](evidence.py) counts the people.
- [`evidence.json`](evidence.json) and [`help_page.json`](help_page.json): the counts, and what changed on the Help page. `python update.py --fetch` writes both.
