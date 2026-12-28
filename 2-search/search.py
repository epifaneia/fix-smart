"""Step 2. Finds the messages that raise the same question, by meaning and not by the words they share.

    python 2-search/search.py "how many free answers do I get"
    python 2-search/search.py --words "how many free answers do I get"     the keyword search it is compared with
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as c  # noqa: E402

STOP = set('a an and are as at be but by can do does for from have how i if in into is it its me my not of on or say says '
           'so that the their then they this to what when where which who why will with you your'.split())


def words(text):
    return [w for w in re.findall(r'[a-z0-9]+', text.lower()) if w not in STOP]


def by_words(query, texts, k1=1.5, b=0.75):
    """BM25, the usual keyword ranking."""
    docs = [Counter(words(t)) for t in texts]
    size = np.array([sum(d.values()) for d in docs])
    scores = np.zeros(len(docs))
    for w in set(words(query)):
        tf = np.array([d[w] for d in docs])
        n = (tf > 0).sum()
        if n:
            idf = math.log(1 + (len(docs) - n + 0.5) / (n + 0.5))
            scores += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * size / size.mean()))
    return scores


def by_meaning(query, texts):
    """Cosine similarity between the question and each message, from a local embedding model."""
    return c.embed(texts) @ c.embed([query], query=True)[0]


if __name__ == '__main__':
    asked = ' '.join(a for a in sys.argv[1:] if not a.startswith('--'))
    if not asked:
        sys.exit(__doc__)
    rows = c.read_json(c.CACHE / 'messages.json')
    rank = by_words if '--words' in sys.argv else by_meaning
    scores = rank(asked, [r['text'] for r in rows])
    for k in np.argsort(-scores)[:15]:
        print(f'{scores[k]:6.2f}  #{rows[k]["number"]:<5} {rows[k]["title"][:110]}')
