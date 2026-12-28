"""How well does the search work? Answered with numbers before trusting it.

Every message among the first 20 of either search was read and judged against each question (1-research/questions.json).
That gives two honest comparisons: how many of the first 10 results are right, and how many of the right messages
appear among the first 20. A third number says how often a new message would be filed under the right question.
"""
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]
import common as c  # noqa: E402
import search  # noqa: E402


def first(scores, numbers, n):
    return [numbers[k] for k in np.argsort(-scores, kind='stable')[:n]]


def filing(vectors, index, questions):
    """Each judged message is taken out, and its question has to be found from the other messages of each question."""
    hits, scores_in = 0, []
    judged = sorted({n for q in questions for n in q['messages']})
    for n in judged:
        scores = []
        for q in questions:
            rest = [index[m] for m in q['messages'] if m != n]
            centre = vectors[rest].mean(0)
            scores.append(float(vectors[index[n]] @ centre / np.linalg.norm(centre)))
        best = int(np.argmax(scores))
        hits += n in questions[best]['messages']
        scores_in.append(scores[best])
    return hits / len(judged), scores_in


def nearest_question(vector, vectors, index, questions):
    centres = np.stack([vectors[[index[m] for m in q['messages']]].mean(0) for q in questions])
    centres /= np.linalg.norm(centres, axis=1, keepdims=True)
    scores = centres @ vector
    return questions[int(np.argmax(scores))]['id'], float(scores.max())


def file_new(rows, questions, up_to, threshold):
    """The messages that arrived after the last review, each with the question it seems to raise, if any."""
    fresh = [r for r in rows if r['number'] > up_to]
    if not fresh:
        return {'messages': []}
    old = {n for q in questions for n in q['messages']}
    known = [r for r in rows if r['number'] in old]
    vectors = c.embed([r['text'] for r in known])
    index = {r['number']: k for k, r in enumerate(known)}
    out = []
    for r, v in zip(fresh, c.embed([r['text'] for r in fresh])):
        name, score = nearest_question(v, vectors, index, questions)
        out.append({'number': r['number'], 'title': r['title'], 'date': r['date'],
                    'suggested': name if score >= threshold else None, 'score': round(score, 2)})
    return {'messages': out}


def quality(rows, questions):
    numbers, texts = [r['number'] for r in rows], [r['text'] for r in rows]
    vectors = c.embed(texts)
    index = {n: k for k, n in enumerate(numbers)}
    out = {}
    for name, rank in (('words', search.by_words), ('meaning', search.by_meaning)):
        right10, found20 = [], []
        for q in questions:
            scores = rank(q['question'], texts)
            relevant = set(q['messages'])
            right10.append(len(relevant & set(first(scores, numbers, 10))) / min(10, len(relevant)))
            found20.append(len(relevant & set(first(scores, numbers, 20))) / min(20, len(relevant)))
        out[name] = {'right_in_10': round(float(np.mean(right10)), 3), 'found_in_20': round(float(np.mean(found20)), 3)}
    filed, inside = filing(vectors, index, questions)
    judged = {n for q in questions for n in q['messages']}
    others = [nearest_question(vectors[index[n]], vectors, index, questions)[1] for n in numbers if n not in judged]
    # The lowest score that still lets through 9 of every 10 messages that do raise a question.
    threshold = float(np.quantile(inside, 0.1))
    out['filing'] = {'right_question': round(filed, 3), 'threshold': round(threshold, 3),
                     'others_let_through': round(float(np.mean(np.array(others) >= threshold)), 3),
                     'judged': len(judged), 'others': len(others)}
    return out


if __name__ == '__main__':
    print(quality(c.read_json(c.CACHE / 'messages.json'), c.read_json(c.ROOT / '1-research/questions.json')))
