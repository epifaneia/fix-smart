"""Step 1b. Counts who raises each question. Writes evidence.json, the only file with counts, and it names nobody."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as c  # noqa: E402


def count(rows, questions):
    by_number = {r['number']: r for r in rows}
    people = lambda some: len({r['author'] for r in some})  # noqa: E731
    out = {}
    for q in questions:
        raised = [by_number[n] for n in q['messages'] if n in by_number]
        out[q['id']] = {
            'people': people(raised),
            'without_applicants': people(r for r in raised if not r['applicant']),
            'first_hand': people(r for r in raised if r['first_hand']),
            'messages': [{k: r[k] for k in ('number', 'title', 'date', 'state')} for r in raised],
        }
    last = rows[-1]
    raising = {n for q in questions for n in q['messages']}
    return {'latest': {'number': last['number'], 'date': last['date']}, 'messages': len(rows), 'people': people(rows),
            'applicants': people(r for r in rows if r['applicant']),
            # One character per message, in order: 1 when it raises one of the questions.
            'marks': ''.join('1' if r['number'] in raising else '0' for r in rows), 'questions': out}


if __name__ == '__main__':
    data = count(c.read_json(c.CACHE / 'messages.json'), c.read_json(c.ROOT / '1-research/questions.json'))
    c.write_json(c.ROOT / '1-research/evidence.json', data)
    print({k: v for k, v in data.items() if k != 'questions'})
