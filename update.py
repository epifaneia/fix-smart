"""One command keeps everything in step.

    python update.py            rebuilds every table, number and chart from the data in the repository (no network)
    python update.py --fetch    first brings the new messages and the current Help page, then rebuilds

What a person edits: 1-research/questions.json, 3-priority/ratings.json, and the text of 4-answers/*.md and of the guides.
What this file writes: the parts between BEGIN and END marks, the chart, the lists and the data of docs/index.html. A change by hand there is overwritten.
"""
import json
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


def reasons(ratings, question_id):
    """The step of pain with its reason, and the obstacles. Each reviewer gave a reason: the first one that applies is shown."""
    answers = ratings['answers'][question_id]
    name = {s['level']: s['name'] for s in ratings['pain']['steps']}
    worst = max(answers['pain'], key=lambda a: a['level'])
    levels = sorted({a['level'] for a in answers['pain']}, reverse=True)
    step = ' or '.join(f'{level}, {name[level].lower()}' for level in levels)
    found = [(q['ask'], next(a['why'] for a in answers[q['key']] if a['yes']))
             for q in ratings['obstacles'] if any(a['yes'] for a in answers[q['key']])]
    return step, worst['why'], found


def hurts(row):
    """The pain in words: 0 a little, 1 it hurts, 2 a lot. The first view shows words, and the numbers stay one click away."""
    return 2 if row['pain'] >= 8 else 1 if row['pain'] >= 4 else 0


def asked(row):
    """How many people ask, in words: 0 few, 1 some, 2 many."""
    return 2 if row['people'] >= 20 else 1 if row['people'] >= 10 else 0


def examples(rows):
    """Three questions that show how the choice works: what hurts most, what people ask most, and one that can wait."""
    told = [r for r in rows if r.get('in_short')]
    chosen = [r for r in told if r['answer_it']]
    return [max(chosen, key=lambda r: r['pain']), max(chosen, key=lambda r: r['people']),
            min((r for r in told if not r['answer_it']), key=lambda r: r['score'])]


def why(row, position, total, ratings, evidence, covers):
    step, reason, found = reasons(ratings, row['id'])
    lifted = row['floor'] > row['told']
    lines = [row.get('in_short', '')]
    if covers:
        lines += ['', 'It also answers: ' + ' '.join(q['question'] for q in covers)]
    lines += ['', '<details><summary>The numbers</summary>', '', f'**Score {row["score"]:.1f} out of 10**, number {position} of {total}.', '',
             f'- **Pain {row["pain"]:.0f}** ({step}). {linked(reason)}',
             f'- **Complaints {row["frequency"]:.1f}.** {row["people"]} people raise it'
             + (f', which alone would be {row["told"]:.1f}. Its floor lifts it: it is easy to end up here.' if lifted else '.')]
    lines += [f'- **In the way:** {linked(text)}' for _, text in found]
    lines += ['', '</details>', '']
    shown = evidence['questions'][row['id']]['messages']
    lines += [f'<details><summary>The {len(shown)} messages</summary>', '',
              '\n'.join(f'- {link(m["number"])} {m["title"]}' for m in shown), '', '</details>']
    return '\n'.join(lines)


def build():
    questions, evidence, ratings = rank.load()
    page = c.read_json(c.ROOT / '1-research/help_page.json')
    review = c.read_json(c.ROOT / '1-research/review.json')
    quality = c.read_json(c.ROOT / '2-search/quality.json')
    new = c.read_json(c.ROOT / '2-search/new.json')
    by_id = {q['id']: q for q in questions}
    rows = rank.ranking(questions, evidence, ratings)
    chosen = [r for r in rows if r['answer_it']]
    entry = answers_covering()
    missing = [r['id'] for r in chosen if entry.get(r['id']) != r['id']]
    changed = page['to_check']
    percent = lambda v: f'{v * 100:.0f} %'  # noqa: E731
    count = {k: sum(q['help'] == k for q in questions) for k in HELP_WORD}

    c.write_text(c.ROOT / '3-priority/priority.svg', chart.svg(rows, ratings['cut']))

    by = review['entries']
    person = (f'Claude Opus 5.6 sorted the messages, and each one is linked so that anyone can check it. '
              f'{by["by"]} designed the score and approved the entries on {by["on"]}.')
    persona = (f'Claude Opus 5.6 clasificó los mensajes, y cada uno está enlazado para que cualquiera lo compruebe. '
               f'{by["by"]} diseñó la nota y aprobó las respuestas el {by["on"]}.')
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

    agree = rank.agreement(ratings)
    checks = rank.checks(questions, evidence, ratings)
    names = lambda ids: ', '.join(by_id[i]['label'].lower() for i in ids) or 'none'  # noqa: E731
    middle = sorted(r['people'] for r in rows)[len(rows) // 2]
    fill(c.ROOT / '3-priority/README.md', {
        'examples': table(['Question', 'What can happen', 'How much it hurts', 'How many people ask', ''],
                          [[r['label'], r['in_short'], ('A little', 'It hurts', 'A lot')[hurts(r)],
                            ('Few', 'Some', 'Many')[asked(r)], 'Goes first' if r['answer_it'] else 'Can wait']
                           for r in examples(rows)]),
        'pain': table(['Pain', 'Step', 'When it applies'],
                      [[x['level'], x['name'], x['true_when']] for x in ratings['pain']['steps']]),
        'obstacles': '\n'.join(f'- {q["ask"]}' for q in ratings['obstacles']),
        'usual': f'With nothing in the way, a question counts at least as much as the middle one of the list, which '
                 f'{middle} people raise. Every obstacle halves that.',
        'ranking': table(['Question', 'Score', 'Pain', 'Complaints', 'People', 'Floor', 'On the Help page?', 'Entry'],
                         [[r['question'], f'**{r["score"]:.1f}**', f'{r["pain"]:.0f}', f'{r["frequency"]:.1f}', r['people'],
                           f'{r["floor"]:.1f}', HELP_WORD[r['help']],
                           f'[{entry[r["id"]]}](../4-answers/{entry[r["id"]]}.md)' if r['id'] in entry else '']
                          for r in rows]),
        'agreement': f'They gave the same pain to {agree["pain_same"]} of the {agree["questions"]} questions, and the same yes '
                     f'or no to {percent(agree["yes_no"])} of the {agree["pairs"]} obstacles.',
        'checks': table(['If instead…', 'Entries that stay', 'Out', 'In'],
                        [[f'{name[0].upper()}{name[1:]}', f'{v["stay"]} of {v["of"]}', names(v['out']), names(v['in'])]
                         for name, v in checks.items()])})

    for position, r in enumerate(chosen, 1):
        if entry.get(r['id']) == r['id']:
            covers = [by_id[i] for i, e in entry.items() if e == r['id'] and i != r['id']]
            fill(c.ROOT / f'4-answers/{r["id"]}.md',
                 {'why': why(r, position, len(chosen), ratings, evidence, covers)})

    def result(reason='in_short', base='4-answers/'):
        return [[f'[{title(r["id"])}]({base}{r["id"]}.md)', r.get(reason, '')] for r in chosen if r['id'] not in missing]
    fill(c.ROOT / '4-answers/README.md', {'entries': table(
        ['Answer', 'Why it is here'], result(base=''))})
    fill(c.ROOT / 'README.md', {
        'result': table(['Answer', 'Why it is here'], result()),
        'state': '\n'.join([state, ''] + notes)})
    fill(c.ROOT / 'README.es.md', {
        'result': table(['Respuesta (en inglés)', 'Por qué está aquí'], result('in_short_es')),
        'state': f'Datos hasta el mensaje {link(evidence["latest"]["number"])}, del {evidence["latest"]["date"]}. {persona}\n\n'
                 f'- Mensajes nuevos por revisar: {fresh}.\n- Cambios de la página de ayuda por comprobar: {len(changed)}.\n'
                 f'- Preguntas elegidas que aún no tienen respuesta: {len(missing)}.'})
    fill(c.ROOT / 'docs/index.html', {'data': '<script type="application/json" id="data">'
                                      + page_data(rows, chosen, questions, evidence, ratings, quality) + '</script>'})
    return {'questions': len(questions), 'chosen': len(chosen), 'without entry': missing, 'to check': len(changed), 'new': fresh}


def html(markdown):
    """The little Markdown an entry uses, as HTML: paragraphs, lists, bold and links."""
    text = markdown.replace('&', '&amp;').replace('<', '&lt;')
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', text)
    out = []
    for part in re.split(r'\n\s*\n', text.strip()):
        items = [line[2:] for line in part.split('\n') if line.startswith('- ')]
        out.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>' if items else f'<p>{part}</p>')
    return ''.join(out)


def entry_text(question_id):
    text = (c.ROOT / f'4-answers/{question_id}.md').read_text(encoding='utf-8')
    return re.search(r'## Entry for the Help page\n+(.*?)\n+(?:<!--|## )', text, re.S).group(1)


def page_data(rows, chosen, questions, evidence, ratings, quality):
    """Everything the page draws. The page itself holds only the words that explain it."""
    source = {q['id']: q for q in questions}
    short = lambda q: {'en': q['in_short'], 'es': q['in_short_es']} if 'in_short' in q else None  # noqa: E731
    data = {
        'messages': evidence['messages'], 'people': evidence['people'], 'marks': evidence['marks'],
        'words': round(100 * quality['words']['right_in_10']), 'meaning': round(100 * quality['meaning']['right_in_10']),
        'video': (c.ROOT / 'docs/flow.mp4').exists(),
        'same': rank.agreement(ratings)['pain_same'], 'middle': sorted(r['people'] for r in rows)[len(rows) // 2],
        'cut': ratings['cut'], 'steps': [[s['level'], s['name'], s['name_es']] for s in ratings['pain']['steps']],
        'questions': [{'id': r['id'], 'en': r['label'], 'es': source[r['id']]['label_es'],
                       'short': short(source[r['id']]), 'help': r['help'], 'people': r['people'],
                       'pain': r['pain'], 'told': round(r['told'], 2), 'often': round(r['frequency'], 2),
                       'hurts': hurts(r), 'asked': asked(r), 'score': round(r['score'], 1), 'chosen': r['answer_it']} for r in rows],
        'examples': [r['id'] for r in examples(rows)],
        'entries': [{'id': r['id'], 'title': title(r['id']), 'html': html(entry_text(r['id']))} for r in chosen]}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def title(question_id):
    return (c.ROOT / f'4-answers/{question_id}.md').read_text(encoding='utf-8').splitlines()[0].lstrip('# ')


if __name__ == '__main__':
    if '--fetch' in sys.argv:
        fetch()
    print(build())
