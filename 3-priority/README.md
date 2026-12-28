# 3. Priority: which answer first?

[Guide](../README.md) · Before: [2. Search](../2-search/README.md) · Next: [4. Answers](../4-answers/README.md)

We look for problems that **happen a lot and really hurt**, both at once.

<!-- BEGIN examples -->
| Question | What can happen | Does it happen a lot? | Does it really hurt? |  |
| --- | --- | --- | --- | --- |
| Remove an account | The site can go on using another of your accounts. | Yes | Yes | **Goes first** |
| Where do I start | At worst, it costs a little time. | Yes | No |  |
| Who reads a free question | What you type may end up training an AI. | No | Yes |  |
<!-- END examples -->

**Why.** If we only counted, we would forget the problems that do real damage. If we only looked at the damage, we would chase things that hardly ever happen.

## People who never write count too

If it is easy to end up in a problem, it counts, even when almost nobody writes about it. Leaving a message here is not easy:

| What it takes | Who may stay behind |
| --- | --- |
| A GitHub account. | Someone who only wanted to ask a shop something. |
| One of three forms: a bug, a feature or a guard. A blank message is not possible. | Someone who only has a question. |
| For a bug, the version of the package and of the code. | A visitor, who never sees either. |
| A script, a test or numbered steps that show it. | Someone who got lost and cannot say how. |
| The full name and version of every AI model that helped. | Someone who does not know that models have versions. |
| English: all the messages but one are in it. | Someone who does not write it. |

Two more things are out of sight. Every message is from December 2026, so nobody has had months to forget a password. And TensorPass also takes questions by email, where only the team can count them.

## All the way in

The rest is for whoever wants to check it. Open only what you need.

<details><summary><b>How much it hurts: the scale</b></summary>

Start at the top and stop at the first step that is true.

<!-- BEGIN pain -->
| Pain | Step | When it applies |
| --- | --- | --- |
| 10 | No way back | They are locked out of something of theirs for good, and nobody can open it again, not even TensorPass. |
| 8 | Someone else gets in | Another party can use their account, or gets something private that they did not mean to share, and they do not know it. Writing in a chat of the site and the site being able to read it does not count. |
| 6 | Money | They pay, or use up a plan or credit they pay for, without needing to. One more answer does not count: it has to be an amount they would notice. |
| 4 | Stuck | They cannot get what they came for, and cannot get out of it without another person's help. |
| 2 | Setback | They lose time or have to do something again, and can go on by themselves. |
| 0 | Nothing | They only stay with a question. Nothing changes for them. |
<!-- END pain -->

</details>

<details><summary><b>How we count people who never write</b></summary>

The number comes from the people who raise the question, and the most asked one is worth 10. It never goes below a floor, which asks only one thing: how likely is it to end up here, whoever you are? These obstacles make it less likely:

<!-- BEGIN obstacles -->
- Do they have to leave the normal way of using it, or choose something unusual?
- Is there a simpler and more visible way to the same goal, which most people would take instead?
- Do two or more separate things have to happen together?
- Does it need a device, a provider or a kind of account that most people of the group do not have?
- Does the screen warn them clearly, before it happens, in words that most people understand?
- Does it need a mistake that few people make?
<!-- END obstacles -->

<!-- BEGIN usual -->
With nothing in the way, a question counts at least as much as the middle one of the list, which 12 people raise. Every obstacle halves that.
<!-- END usual -->

</details>

<details><summary><b>The formula, the chart and the 20 scores</b></summary>

**score = √(pain × complaints)**, from 0 to 10. That is the geometric mean: a pain that never happens scores 0, and so does something frequent that costs nothing. Being very strong in one of the two can make up for less of the other: free answers hurt less than a lost wallet, and they are what people ask most.

![Every question by its complaints and its pain](priority.svg)

A line that ends in an empty circle shows how far the floor moved a question. The table names the questions below the curve.

A question goes to [step 4](../4-answers/README.md) with a score of 5 or more, when the Help page does not fully answer it.

<!-- BEGIN ranking -->
| Question | Score | Pain | Complaints | People | Floor | On the Help page? | Entry |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Are my keys and sign ins safe, and what does a site see about me? | **6.6** | 8 | 5.4 | 14 | 4.6 | Yes |  |
| If I remove an account or disconnect a site, can the site still use my AI? | **6.6** | 8 | 5.4 | 14 | 0.8 | In part | [remove-account](../4-answers/remove-account.md) |
| How many free answers do I get, and what happens when they run out? | **6.3** | 4 | 10.0 | 26 | 2.3 | No | [free-answers](../4-answers/free-answers.md) |
| If I sign in on the site instead of using AI Wallet, who can read my sign in? | **6.1** | 8 | 4.6 | 3 | 4.6 | No | [direct-sign-in](../4-answers/direct-sign-in.md) |
| I forgot my password or lost my recovery words. How do I get back in? | **5.7** | 10 | 3.3 | 4 | 3.3 | In part | [forgot-password](../4-answers/forgot-password.md) |
| Does a free ChatGPT, Claude or Gemini account work, or do I need a paid plan? | **5.5** | 6 | 5.0 | 13 | 3.3 | In part | [which-plan](../4-answers/which-plan.md) |
| Do I have to install something, or can I sign in on the site? | **4.6** | 4 | 5.4 | 14 | 4.6 | No | [free-answers](../4-answers/free-answers.md) |
| The chat says it is not answering right now. Is it my account, the site or TensorPass? | **4.5** | 4 | 5.0 | 13 | 4.6 | In part |  |
| Why does ChatGPT ask for a device code and say Codex, and what if the code expires? | **4.3** | 4 | 4.6 | 7 | 4.6 | In part |  |
| Who reads my question when the answer is free, and can it be used to train an AI? | **4.3** | 8 | 2.3 | 4 | 2.3 | No | [free-answers](../4-answers/free-answers.md) |
| Can I add the chat to a static site that has no MCP server? | **4.3** | 4 | 4.6 | 8 | 4.6 | In part |  |
| What is this in plain words, and where do I start if I am not a developer? | **4.3** | 2 | 9.2 | 24 | 4.6 | In part |  |
| What do I need on an iPhone or an iPad: which iOS, which browser, which app? | **4.1** | 4 | 4.2 | 11 | 2.3 | In part |  |
| Why was my ordinary question refused, or the answer held back? | **4.0** | 3 | 5.4 | 14 | 4.6 | No |  |
| Is the site key required, where do I get it, and what do I lose without it? | **3.7** | 3 | 4.6 | 12 | 4.6 | No |  |
| How do I install the WordPress plugin without being a developer? | **3.6** | 4 | 3.3 | 8 | 3.3 | In part |  |
| What do I install on an Android phone, and what do I have to allow? | **3.2** | 2 | 5.0 | 13 | 1.2 | In part |  |
| Where did my conversation go after I reloaded, changed page or came back? | **3.0** | 2 | 4.6 | 12 | 4.6 | No |  |
| I am connected, but the site does not find my wallet or says I am signed out. What do I do? | **3.0** | 2 | 4.6 | 12 | 4.6 | In part |  |
| I typed a question before connecting. Will it be sent, or do I write it again? | **2.6** | 2 | 3.3 | 8 | 3.3 | No |  |
<!-- END ranking -->

</details>

<details><summary><b>Who gave the points</b></summary>

Two separate runs of Claude Opus 5.6 rated the 20 questions with the ladder and the obstacles. Neither saw the other's work, nor how many people ask each thing. When they differ, the average counts. Every reason is in [`ratings.json`](ratings.json).

<!-- BEGIN agreement -->
They gave the same pain to 16 of the 20 questions, and the same yes or no to 96 % of the 120 obstacles.
<!-- END agreement -->

Two choices were made after seeing the scores. The floor first started at 10, which hid the complaints. The cut was first 4, and it moved to 5, where the scores have their widest gap.

</details>

<details><summary><b>Would another choice change the answers?</b></summary>

<!-- BEGIN checks -->
| If instead… | Entries that stay | Out | In |
| --- | --- | --- | --- |
| There is no floor | 3 of 5 | sign in without ai wallet, forgot the password | none |
| The floor starts at the most asked question, and not at the middle one | 5 of 5 | none | chatgpt device code, who reads a free question, site with no mcp server, not answering right now, nothing to install, question refused, site key, wordpress plugin |
| People who say they applied for a job there are left out | 4 of 5 | which account or plan | none |
| Only people who show it happened to them count | 2 of 5 | sign in without ai wallet, forgot the password, which account or plan | not answering right now |
| Only the first reviewer counts | 5 of 5 | none | nothing to install |
| Only the second reviewer counts | 3 of 5 | free answers, forgot the password | none |
<!-- END checks -->

</details>

## Files

- [`ratings.json`](ratings.json): the source. The ladder, the obstacles and both ratings.
- [`rank.py`](rank.py) makes the scores and [`chart.py`](chart.py) the picture.
