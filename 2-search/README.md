# 2. Search: who else has the same question?

[Guide](../README.md) · Before: [1. Research](../1-research/README.md) · Next: [3. Priority](../3-priority/README.md)

One person asks whether their keys are safe. Another titles their message "Improve user confidence when connecting AI accounts" ([#1221](https://github.com/tensorpass/aiconnect/issues/1221)). It is the same question, and they hardly share a word.

So we look for messages by what they mean, and not only by the words they use. That way, fewer people are left out.

## All the way in

<details><summary><b>How it works</b></summary>

An embedding model turns each message into a list of numbers, and messages with a similar meaning get similar numbers. The tool compares a question with every message and shows the 15 closest. It runs on a local computer, at no cost and with no key.

```
python 2-search/search.py "how many free answers do I get"
```

To run it: Python 3.12, `pip install -r requirements.txt`, [Ollama](https://ollama.com) with `ollama pull mxbai-embed-large`, and `python 1-research/collect.py` once.

</details>

<details><summary><b>Does it work better than a search by words?</b></summary>

In the example above, the search by meaning puts the second message among its first 10 results. The search by words leaves it out of its first 60.

<!-- BEGIN quality -->
|  | Search by words | Search by meaning |
| --- | --- | --- |
| In the first 10 results: right messages, out of the ones that could be there | 57 % | 68 % |
| The same in the first 20 results | 62 % | 75 % |

The same model suggests a question for each new message. Tested on the 204 judged messages, each one hidden in turn, the suggestion was right 90 % of the time. It also suggests a question for 19 % of the other 688 messages, so it only suggests, and a person decides.
<!-- END quality -->

The right messages are the ones judged in [step 1](../1-research/README.md). They were judged only among the results of these two searches, so the table compares one with the other and is not an absolute score.

</details>

## Files

- [`search.py`](search.py): the search by meaning, and the one by words (add `--words`).
- [`measure.py`](measure.py): the numbers above, and the suggestion for each new message.
- [`new.md`](new.md): the new messages that wait for a person.
