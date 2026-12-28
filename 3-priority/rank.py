"""Step 3. Places every question on two axes: how many people raise it, and how much it hurts not to know the answer.

    python 3-priority/rank.py            the table
    python 3-priority/rank.py --checks   the same ranking under other assumptions
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as c  # noqa: E402


def load():
    return (c.read_json(c.ROOT / '1-research/questions.json'), c.read_json(c.ROOT / '1-research/evidence.json'),
            c.read_json(c.ROOT / '3-priority/harm.json'))


def points(harm, question_id, equal=False):
    """The closed questions answered yes, added up. Each yes carries its written reason in harm.json."""
    yes = harm['yes'].get(question_id, {})
    return sum(1 if equal else q['points'] for q in harm['closed_questions'] if q['key'] in yes)


def ranking(questions, evidence, harm, people='people', equal=False):
    """Questions the Help page leaves open come first when they do harm, by people times harm."""
    rows = []
    for q in questions:
        hurt = points(harm, q['id'], equal)
        asked = evidence['questions'][q['id']][people]
        rows.append({'id': q['id'], 'label': q['label'], 'who': q['who'], 'question': q['question'], 'help': q['help'],
                     'people': asked, 'harm': hurt, 'score': asked * hurt,
                     'answer_it': q['help'] != 'yes' and points(harm, q['id']) >= harm['threshold']})
    return sorted(rows, key=lambda r: (not r['answer_it'], -r['score'], r['id']))


def first_five(questions, evidence, harm, **options):
    """The first open questions by people times harm alone, whatever their harm."""
    rows = [r for r in ranking(questions, evidence, harm, **options) if r['help'] != 'yes']
    return [r['id'] for r in sorted(rows, key=lambda r: (-r['score'], r['id']))[:5]]


def checks(questions, evidence, harm):
    """Do those five survive other reasonable choices?"""
    first, out = first_five(questions, evidence, harm), {}
    for name, options in (('every yes is worth one point', {'equal': True}),
                          ('people who say they applied for a job there are left out', {'people': 'without_applicants'}),
                          ('only people who show it happened to them count', {'people': 'first_hand'})):
        top = first_five(questions, evidence, harm, **options)
        out[name] = {'kept': sum(i in top for i in first), 'of': len(first), 'first': top[0],
                     'new': [i for i in top if i not in first]}
    return out


if __name__ == '__main__':
    data = load()
    for r in ranking(*data):
        print(f'{r["people"]:3} people x {r["harm"]} harm = {r["score"]:3}  {"ANSWER" if r["answer_it"] else "      "}  '
              f'help: {r["help"]:6}  {r["question"]}')
    if '--checks' in sys.argv:
        for name, value in checks(*data).items():
            print(name, value)
