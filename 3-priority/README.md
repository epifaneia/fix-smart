# 3. Priority: which answer first?

[Guide](../README.md) · Before: [2. Search](../2-search/README.md) · Next: [4. Answers](../4-answers/README.md)

**Why this step.** A count alone would leave the forgotten password near the end: few people write about it, and those who do can lose their wallet. So each question gets two measures.

- **People:** how many different people raise it.
- **Harm:** what not knowing the answer can cost them, from six yes or no questions:

<!-- BEGIN harm -->
1. **Can the person end up with no answer at all?** 1 point
2. **Can they lose something they cannot get back?** 2 points
3. **Can they share something private, or leave an access open, without knowing it?** 2 points
4. **Can they pay or spend more than they need to?** 1 point
5. **Does a page or a screen tell them something else today?** 1 point
6. **Does the screen leave them without a next step?** 1 point
<!-- END harm -->

Losing something and exposing something count double, because nobody can undo them. The reason for every yes is in [`harm.json`](harm.json).

![Every question by the people who raise it and by its harm](priority.svg)

A question goes to [step 4](../4-answers/README.md) when its harm is 3 or more and the Help page does not fully answer it, even if few people raise it. Their order is people times harm.

<!-- BEGIN ranking -->
| Question | People | Harm | People × harm | On the Help page? | Entry |
| --- | --- | --- | --- | --- | --- |
| How many free answers do I get, and what happens when they run out? | 26 | 3 | 78 | No | [free-answers](../4-answers/free-answers.md) |
| If I remove an account or disconnect a site, can the site still use my AI? | 14 | 4 | 56 | In part | [remove-account](../4-answers/remove-account.md) |
| What do I install on an Android phone, and what do I have to allow? | 13 | 3 | 39 | In part | [android](../4-answers/android.md) |
| Does a free ChatGPT, Claude or Gemini account work, or do I need a paid plan? | 13 | 3 | 39 | In part | [which-plan](../4-answers/which-plan.md) |
| Where did my conversation go after I reloaded, changed page or came back? | 12 | 3 | 36 | No | [chat-lost](../4-answers/chat-lost.md) |
| I forgot my password or lost my recovery words. How do I get back in? | 4 | 5 | 20 | In part | [forgot-password](../4-answers/forgot-password.md) |
| If I sign in on the site instead of using AI Wallet, who can read my sign in? | 3 | 4 | 12 | No | [direct-sign-in](../4-answers/direct-sign-in.md) |
| Are my keys and sign ins safe, and what does a site see about me? | 14 | 2 | 28 | Yes |  |
| Do I have to install something, or can I sign in on the site? | 14 | 2 | 28 | No | [free-answers](../4-answers/free-answers.md) |
| Why was my ordinary question refused, or the answer held back? | 14 | 2 | 28 | No |  |
| The chat says it is not answering right now. Is it my account, the site or TensorPass? | 13 | 2 | 26 | In part |  |
| I am connected, but the site does not find my wallet or says I am signed out. What do I do? | 12 | 2 | 24 | In part |  |
| Is the site key required, where do I get it, and what do I lose without it? | 12 | 2 | 24 | No |  |
| What is this in plain words, and where do I start if I am not a developer? | 24 | 1 | 24 | In part |  |
| What do I need on an iPhone or an iPad: which iOS, which browser, which app? | 11 | 2 | 22 | In part |  |
| Can I add the chat to a static site that has no MCP server? | 8 | 2 | 16 | In part |  |
| How do I install the WordPress plugin without being a developer? | 8 | 2 | 16 | In part |  |
| Why does ChatGPT ask for a device code and say Codex, and what if the code expires? | 7 | 2 | 14 | In part |  |
| Who reads my question when the answer is free, and can it be used to train an AI? | 4 | 2 | 8 | No | [free-answers](../4-answers/free-answers.md) |
| I typed a question before connecting. Will it be sent, or do I write it again? | 8 | 0 | 0 | No |  |
<!-- END ranking -->

## Would another choice change the order?

The first five open questions by people times harm, compared with the first five under other assumptions:

<!-- BEGIN checks -->
| If instead… | Stay in the first five | First |
| --- | --- | --- |
| Every yes is worth one point | 4 of 5 (comes in: nothing to install) | Free answers |
| People who say they applied for a job there are left out | 5 of 5 | Free answers |
| Only people who show it happened to them count | 3 of 5 (comes in: not answering right now, question refused) | Free answers |
<!-- END checks -->

<!-- BEGIN outside -->
Entries outside those five: Forgot the password (4 people); Sign in without AI Wallet (3 people). They are there for their harm, and not for their number.
<!-- END outside -->

## Files

- [`harm.json`](harm.json): the source. The six questions, their points and the reason for every yes.
- [`rank.py`](rank.py) makes the table and [`chart.py`](chart.py) the picture.
