"""Step 3. Two numbers for every question, and one score from 0 to 10 with both: score = √(pain × complaints).

    pain         the worst thing that can really happen, on a ladder of six steps
    complaints   how many people write about it, and never less than its floor
    floor        how likely it is to end up there, whoever writes: with nothing in the way, as many complaints as the
                 middle question of the list; half of that for every obstacle

A pain that never happens scores 0, and so does something frequent that costs nothing.

    python 3-priority/rank.py            the table
    python 3-priority/rank.py --checks   which entries change under other choices
"""
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as c  # noqa: E402


def load():
    return (c.read_json(c.ROOT / '1-research/questions.json'), c.read_json(c.ROOT / '1-research/evidence.json'),
            c.read_json(c.ROOT / '3-priority/ratings.json'))


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def pain(answers, raters=(0, 1)):
    return mean(answers['pain'][k]['level'] for k in raters)


def floor(ratings, answers, usual, raters=(0, 1)):
    """What is easy to fall into counts at least as much as the usual question. Every obstacle halves it."""
    return usual / 2 ** sum(mean(answers[q['key']][k]['yes'] for k in raters) for q in ratings['obstacles'])


def ranking(questions, evidence, ratings, people='people', with_floor=True, raters=(0, 1), usual=None):
    most = max(e[people] for e in evidence['questions'].values())
    if usual is None:
        usual = 10 * statistics.median(e[people] for e in evidence['questions'].values()) / most
    rows = []
    for q in questions:
        answers = ratings['answers'][q['id']]
        r = {'id': q['id'], 'label': q['label'], 'who': q['who'], 'question': q['question'], 'help': q['help'],
             'in_short': q.get('in_short', ''), 'in_short_es': q.get('in_short_es', ''),
             'people': evidence['questions'][q['id']][people], 'pain': pain(answers, raters),
             'floor': floor(ratings, answers, usual, raters)}
        r['told'] = 10 * r['people'] / most
        r['frequency'] = max(r['told'], r['floor']) if with_floor else r['told']
        r['score'] = math.sqrt(r['pain'] * r['frequency'])
        r['answer_it'] = q['help'] != 'yes' and round(r['score'], 1) >= ratings['cut']
        rows.append(r)
    return sorted(rows, key=lambda r: (-round(r['score'], 9), r['id']))


def agreement(ratings):
    """What two reviewers who did not see each other say: how often they agree, and how far apart their pain is."""
    answers = ratings['answers'].values()
    pairs = [tuple(a['yes'] for a in one[q['key']]) for one in answers for q in ratings['obstacles']]
    same = mean(a == b for a, b in pairs)
    first, second = (mean(p[k] for p in pairs) for k in (0, 1))
    luck = first * second + (1 - first) * (1 - second)
    levels = [tuple(a['level'] for a in one['pain']) for one in answers]
    return {'yes_no': same, 'kappa': (same - luck) / (1 - luck) if luck < 1 else 1.0, 'pairs': len(pairs),
            'pain_same': sum(a == b for a, b in levels), 'pain_one_step': sum(abs(a - b) <= 2 for a, b in levels),
            'questions': len(levels)}


CHOICES = {
    'there is no floor': {'with_floor': False},
    'the floor starts at the most asked question, and not at the middle one': {'usual': 10},
    'people who say they applied for a job there are left out': {'people': 'without_applicants'},
    'only people who show it happened to them count': {'people': 'first_hand'},
    'only the first reviewer counts': {'raters': (0,)},
    'only the second reviewer counts': {'raters': (1,)},
}


def checks(questions, evidence, ratings):
    chosen = lambda **o: [r['id'] for r in ranking(questions, evidence, ratings, **o) if r['answer_it']]  # noqa: E731
    base, out = chosen(), {}
    for name, options in CHOICES.items():
        now = chosen(**options)
        out[name] = {'stay': sum(i in now for i in base), 'of': len(base), 'out': [i for i in base if i not in now],
                     'in': [i for i in now if i not in base]}
    return out


if __name__ == '__main__':
    data = load()
    for r in ranking(*data):
        print(f'{r["score"]:4.1f}  pain {r["pain"]:4.1f}  complaints {r["frequency"]:4.1f} (told {r["told"]:4.1f}, floor '
              f'{r["floor"]:4.1f})  {"ANSWER" if r["answer_it"] else "      "}  help: {r["help"]:6}  {r["question"]}')
    print(agreement(data[2]))
    if '--checks' in sys.argv:
        for name, value in checks(*data).items():
            print(name, value)
