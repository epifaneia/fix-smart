"""One command keeps everything in step.

    python update.py            rebuilds every table, number and chart from the data in the repository (no network)
    python update.py --fetch    first brings the new messages and the current Help page, then rebuilds

What a person edits: 1-research/questions.json, 3-priority/harm.json, and the text of 4-answers/*.md and of the guides.
What this file writes: the parts between BEGIN and END marks, the chart and the lists. A change by hand there is overwritten.
"""
import re
import sys
from pathlib import Path

import common as c

for step in ('1-research', '2-search', '3-priority'):
    sys.path.insert(0, str(c.ROOT / step))
import chart  # noqa: E402
import rank  # noqa: E402

ISSUE = f'https://github.com/{c.REPO}/issues/'
HELP_WORD = {'no': 'No', 'partly': 'In part', 'yes': 'Yes'}
HELP_ES = {'no': 'No', 'partly': 'En parte', 'yes': 'Sí'}


def link(number):
    return f'[#{number}]({ISSUE}{number})'


def linked(text):
    return re.sub(r'#(\d+)', lambda m: link(m.group(1)), text)


def cell(text):
    return str(text).replace('|', '\\|')


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + ' --- |' * len(head)]
                     + ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in rows])


def fill(path, blocks):
    """Replaces what sits between <!-- BEGIN name --> and <!-- END name -->."""
    text = path.read_text(encoding='utf-8')
    for name, content in blocks.items():
        text, n = re.subn(rf'(<!-- BEGIN {name} -->\n).*?(<!-- END {name} -->)',
                          lambda m: f'{m.group(1)}{content}\n{m.group(2)}', text, flags=re.S)
        if n != 1:
            raise SystemExit(f'{path.name}: the marks of "{name}" appear {n} times')
    c.write_text(path, text)


def to_check(questions, page):
    """What a new Help page changes: a quote that is gone, or an answer that has arrived."""
    answers = ' '.join(e['answer'] for e in page['entries'])
    out = []
    for q in questions:
        if q['help_says'] and q['help_says'] not in answers:
            out.append((q, 'The sentence quoted here is no longer on the Help page.'))
        elif q['help'] != 'yes' and re.search(q['answered_when_page_says'], answers, re.I):
            out.append((q, 'The Help page now seems to answer it.'))
    return out


def fetch():
    """Everything that needs the network or the model. It runs only with --fetch."""
    import collect
    import evidence
    import measure
    collect.main()
    rows = c.read_json(c.CACHE / 'messages.json')
    questions = c.read_json(c.ROOT / '1-research/questions.json')
    review = c.read_json(c.ROOT / '1-research/review.json')
    c.write_json(c.ROOT / '1-research/evidence.json', evidence.count(rows, questions))
    page = c.read_json(c.CACHE / 'help_page.json')
    c.write_json(c.ROOT / '1-research/help_page.json', {
        'url': page['url'], 'updated': page['updated'], 'questions': [e['question'] for e in page['entries']],
        'to_check': [{'id': q['id'], 'reason': reason} for q, reason in to_check(questions, page)]})
    quality = measure.quality([r for r in rows if r['number'] <= review['messages_up_to']], questions)
    c.write_json(c.ROOT / '2-search/quality.json', quality)
    c.write_json(c.ROOT / '2-search/new.json',
                 measure.file_new(rows, questions, review['messages_up_to'], quality['filing']['threshold']))


def answers_covering():
    """Which entry of step 4 answers each question: its own, or another one that says it covers it."""
    out = {}
    for path in sorted((c.ROOT / '4-answers').glob('*.md')):
        if path.name != 'README.md':
            out[path.stem] = path.stem
            covers = re.search(r'<!-- covers: (.*?) -->', path.read_text(encoding='utf-8'))
            for other in covers.group(1).split(', ') if covers else []:
                out[other] = path.stem
    return out


def why(row, position, total, harm, evidence, covers):
    keys = harm['yes'].get(row['id'], {})
    also = [q['question'] for q in covers]
    lines = [f'**{row["people"]} people** raise it and its **harm is {row["harm"]}**: number {position} of {total}.', '']
    lines += [f'- **{q["ask"]}** {linked(keys[q["key"]])}' for q in harm['closed_questions'] if q['key'] in keys]
    if also:
        lines += ['', 'It also answers: ' + ' '.join(also)]
    shown = evidence['questions'][row['id']]['messages']
    lines += ['', f'<details><summary>The {len(shown)} messages</summary>', '',
              '\n'.join(f'- {link(m["number"])} {m["title"]}' for m in shown), '', '</details>']
    return '\n'.join(lines)


def build():
    questions, evidence, harm = rank.load()
    page = c.read_json(c.ROOT / '1-research/help_page.json')
    review = c.read_json(c.ROOT / '1-research/review.json')
    quality = c.read_json(c.ROOT / '2-search/quality.json')
    new = c.read_json(c.ROOT / '2-search/new.json')
    by_id = {q['id']: q for q in questions}
    rows = rank.ranking(questions, evidence, harm)
    chosen = [r for r in rows if r['answer_it']]
    entry = answers_covering()
    missing = [r['id'] for r in chosen if entry.get(r['id']) != r['id']]
    changed = page['to_check']
    percent = lambda v: f'{v * 100:.0f} %'  # noqa: E731
    count = {k: sum(q['help'] == k for q in questions) for k in HELP_WORD}

    c.write_text(c.ROOT / '3-priority/priority.svg', chart.svg(rows, harm['threshold']))

    signed = lambda part, yes, no: (yes if review[part]['by'] else no).format(**review[part])  # noqa: E731
    person = ' '.join([
        'Claude Opus 5.6 sorted the messages, and each one is linked so that anyone can check it.',
        signed('entries', '{by} approved the entries on {on}.', 'The entries wait for a person to approve them.'),
        signed('harm', '{by} approved the harm points on {on}.', 'The harm points wait for a person to approve them.')])
    persona = ' '.join([
        'Claude Opus 5.6 clasificó los mensajes, y cada uno está enlazado para que cualquiera lo compruebe.',
        signed('entries', '{by} aprobó las respuestas el {on}.', 'Las respuestas esperan la aprobación de una persona.'),
        signed('harm', '{by} aprobó los puntos de daño el {on}.',
               'Los puntos de daño esperan la aprobación de una persona.')])
    notes = [f'- **{by_id[i["id"]]["label"]}.** {i["reason"]}' for i in changed]
    notes += [f'- **{by_id[i]["label"]}** has no entry in step 4 yet.' for i in missing]
    fresh = len(new['messages'])
    notes.append(f'- {fresh} messages newer than #{review["messages_up_to"]} wait in the [list to review](2-search/new.md).'
                 if fresh else f'- No message newer than #{review["messages_up_to"]} waits for review.')
    state = (f'Data up to message {link(evidence["latest"]["number"])} of {evidence["latest"]["date"]}, and the '
             f'[Help page]({page["url"]}) as updated on {page["updated"]}. {person}')

    fill(c.ROOT / '1-research/README.md', {
        'numbers': f'{evidence["messages"]} messages from {evidence["people"]} people were collected. {len(questions)} '
                   f'questions came out of them. The Help page answers {count["yes"]}, answers a part of {count["partly"]} '
                   f'and says nothing about {count["no"]}.\n\n{state}',
        'questions': table(['Question', 'People', 'On the Help page?', 'What is missing'],
                           [[q['question'], evidence['questions'][q['id']]['people'], HELP_WORD[q['help']],
                             linked(q['missing'] or 'Nothing.')]
                            for q in sorted(questions, key=lambda q: -evidence['questions'][q['id']]['people'])])})
    s_words, s_meaning, filing = quality['words'], quality['meaning'], quality['filing']
    fill(c.ROOT / '2-search/README.md', {
        'quality': table(['', 'Search by words', 'Search by meaning'],
                         [['In the first 10 results: right messages, out of the ones that could be there', percent(s_words['right_in_10']),
                           percent(s_meaning['right_in_10'])],
                          ['The same in the first 20 results', percent(s_words['found_in_20']),
                           percent(s_meaning['found_in_20'])]])
                   + f'\n\nThe same model suggests a question for each new message. Tested on the {filing["judged"]} judged messages, '
                     f'each one hidden in turn, the suggestion was right {percent(filing["right_question"])} of the time. '
                     f'It also suggests a question for {percent(filing["others_let_through"])} of the other '
                     f'{filing["others"]} messages, so it only suggests, and a person decides.'})
    c.write_text(c.ROOT / '2-search/new.md', '\n'.join(
        ['# New messages to review', '',
         f'Messages newer than #{review["messages_up_to"]}. The tool suggests a question and a person decides.', '',
         table(['Message', 'Title', 'Suggested question', 'Closeness'],
               [[link(m['number']), m['title'], by_id[m['suggested']]['question'] if m['suggested'] else 'None of them',
                 f'{m["score"]:.2f}'] for m in new['messages']]) if fresh else 'None today.', '']))

    kinds = [f'**{q["ask"]}** {q["points"]} point{"s" if q["points"] > 1 else ""}' for q in harm['closed_questions']]
    checks = rank.checks(questions, evidence, harm)
    fill(c.ROOT / '3-priority/README.md', {
        'harm': '\n'.join(f'{k}. {text}' for k, text in enumerate(kinds, 1)),
        'ranking': table(['Question', 'People', 'Harm', 'People × harm', 'On the Help page?', 'Entry'],
                         [[r['question'], r['people'], r['harm'], r['score'], HELP_WORD[r['help']],
                           f'[{entry[r["id"]]}](../4-answers/{entry[r["id"]]}.md)' if r['id'] in entry else '']
                          for r in rows]),
        'checks': table(['If instead…', 'Stay in the first five', 'First'],
                        [[f'{name[0].upper()}{name[1:]}', f'{v["kept"]} of {v["of"]}'
                          + (f' (comes in: {", ".join(by_id[i]["label"].lower() for i in v["new"])})' if v['new'] else ''),
                          by_id[v['first']]['label']] for name, v in checks.items()]),
        'outside': outside(chosen, rank.first_five(questions, evidence, harm))})

    for position, r in enumerate(chosen, 1):
        if entry.get(r['id']) == r['id']:
            covers = [by_id[i] for i, e in entry.items() if e == r['id'] and i != r['id']]
            fill(c.ROOT / f'4-answers/{r["id"]}.md',
                 {'why': why(r, position, len(chosen), harm, evidence, covers)})

    def result(words, base='4-answers/'):
        return [[k, f'[{title(r["id"])}]({base}{r["id"]}.md)', r['people'], r['harm'], words[r['help']]]
                for k, r in enumerate(chosen, 1) if r['id'] not in missing]
    fill(c.ROOT / '4-answers/README.md', {'entries': table(
        ['', 'Entry', 'People', 'Harm', 'On the Help page today?'], result(HELP_WORD, ''))})
    fill(c.ROOT / 'README.md', {
        'result': table(['', 'Entry for the Help page', 'People who ask', 'Harm', 'On the Help page today?'],
                        result(HELP_WORD)),
        'state': '\n'.join([state, ''] + notes)})
    fill(c.ROOT / 'README.es.md', {
        'result': table(['', 'Respuesta (en inglés)', 'Personas que lo preguntan', 'Daño', '¿Está hoy en la ayuda?'],
                        result(HELP_ES)),
        'state': f'Datos hasta el mensaje {link(evidence["latest"]["number"])}, del {evidence["latest"]["date"]}. {persona}\n\n'
                 f'- Mensajes nuevos por revisar: {fresh}.\n- Cambios de la página de ayuda por comprobar: {len(changed)}.\n'
                 f'- Preguntas elegidas que aún no tienen respuesta: {len(missing)}.'})
    return {'questions': len(questions), 'chosen': len(chosen), 'without entry': missing, 'to check': len(changed), 'new': fresh}


def outside(chosen, first):
    """Entries that are there for what they cost, although few people raise them."""
    names = [f'{r["label"]} ({r["people"]} people)' for r in chosen if r['id'] not in first]
    return (f'Entries outside those five: {"; ".join(names)}. They are there for their harm, and not for their number.'
            if names else 'Every entry is among those five.')


def title(question_id):
    return (c.ROOT / f'4-answers/{question_id}.md').read_text(encoding='utf-8').splitlines()[0].lstrip('# ')


if __name__ == '__main__':
    if '--fetch' in sys.argv:
        fetch()
    print(build())
