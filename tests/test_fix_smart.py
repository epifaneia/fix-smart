"""python -m unittest discover tests      (no network and no model needed)"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT)] + [str(ROOT / s) for s in ('1-research', '2-search', '3-priority')]
import collect  # noqa: E402
import common as c  # noqa: E402
import evidence as evidence_step  # noqa: E402
import rank  # noqa: E402
import search  # noqa: E402
import update  # noqa: E402

QUESTIONS, EVIDENCE, RATINGS = rank.load()
PAGES = [p for p in ROOT.rglob('*.md') if not {'cache', '.venv', 'node_modules'} & set(p.parts)]


class Reading(unittest.TestCase):
    def test_text_before_the_first_heading_is_kept(self):
        text = c.message_text('Title', 'My story\n### Actual\nIt stopped\n### Checks\n- [x] done')
        self.assertIn('My story', text)
        self.assertIn('It stopped', text)
        self.assertNotIn('done', text)

    def test_code_and_links_are_dropped(self):
        text = c.message_text('T', 'See [the page](https://a.example) ```secret code``` https://b.example')
        self.assertIn('the page', text)
        self.assertNotRegex(text, 'example|secret')

    def test_help_page(self):
        page = collect.help_entries('<main><p>Updated on 1 May 2026</p><h2>How?</h2><p>' + 'word ' * 20
                                    + '</p><h2>Menu</h2><p>x</p></main><h2>Footer</h2>' + 'word ' * 20)
        self.assertEqual(page['updated'], '1 May 2026')
        self.assertEqual([e['question'] for e in page['entries']], ['How?'])

    def test_team_bots_and_pull_requests_are_left_out(self):
        issue = lambda n, login, **more: {'number': n, 'title': 't', 'body': '', 'created_at': '2026-12-01T0', 'state':  # noqa: E731
                                          'open', 'user': {'login': login, 'type': 'User'}, **more}
        rows = collect.messages([issue(3, 'someone'), issue(1, 'ilanoh'), issue(2, 'other', pull_request={})])
        self.assertEqual([r['number'] for r in rows], [3])


class Counting(unittest.TestCase):
    def test_one_person_counts_once(self):
        row = lambda n, who: {'number': n, 'author': who, 'applicant': who == 'b', 'first_hand': False, 'title': '',  # noqa: E731
                              'date': '', 'state': 'open'}
        out = evidence_step.count([row(1, 'a'), row(2, 'a'), row(3, 'b')], [{'id': 'q', 'messages': [1, 2, 3]}])
        self.assertEqual((out['questions']['q']['people'], out['questions']['q']['without_applicants']), (2, 1))

    def test_words_put_the_right_text_first(self):
        scores = search.by_words('free answers left', ['the wallet is locked', 'no free answers left today', 'answers'])
        self.assertEqual(int(scores.argmax()), 1)

    def rated(self, level, obstacles, people):
        """The score of one question with this pain and these obstacles, next to a middle one and the most asked one."""
        q = lambda i, h='no': {'id': i, 'label': i, 'who': 'visitor', 'question': i, 'help': h}  # noqa: E731
        one = lambda pain, yes: {'pain': [{'level': pain}] * 2, 'a': [{'yes': yes > 0}] * 2, 'b': [{'yes': yes > 1}] * 2}  # noqa: E731
        ratings = {'cut': 5, 'obstacles': [{'key': 'a'}, {'key': 'b'}],
                   'answers': {'x': one(level, obstacles), 'middle': one(4, 0), 'top': one(4, 0)}}
        evidence = {'questions': {'x': {'people': people}, 'middle': {'people': 10}, 'top': {'people': 20}}}
        return next(r for r in rank.ranking([q('x'), q('middle'), q('top')], evidence, ratings) if r['id'] == 'x')

    def test_no_pain_scores_nothing_however_often_it_happens(self):
        self.assertEqual(self.rated(0, 0, 20)['score'], 0)

    def test_the_floor_lifts_what_is_easy_to_fall_into(self):
        self.assertEqual(self.rated(10, 0, 1)['frequency'], 5)      # as the middle question: 10 people of 20
        self.assertEqual(self.rated(10, 1, 1)['frequency'], 2.5)    # one obstacle, half
        self.assertEqual(self.rated(10, 2, 1)['frequency'], 1.25)

    def test_the_floor_never_lowers_what_people_say(self):
        self.assertEqual(self.rated(10, 2, 16)['frequency'], 8)


class Data(unittest.TestCase):
    def test_every_question_has_two_ratings_with_a_reason(self):
        levels = {x['level'] for x in RATINGS['pain']['steps']}
        self.assertEqual(set(RATINGS['answers']), {q['id'] for q in QUESTIONS})
        for name, answers in RATINGS['answers'].items():
            self.assertEqual(set(answers), {'pain'} | {q['key'] for q in RATINGS['obstacles']}, name)
            self.assertTrue(all(a['level'] in levels for a in answers['pain']), name)
            self.assertTrue(all(len(both) == 2 and all(a['why'] for a in both) for both in answers.values()), name)

    def test_every_message_of_a_question_was_found(self):
        for q in QUESTIONS:
            self.assertEqual([m['number'] for m in EVIDENCE['questions'][q['id']]['messages']], q['messages'], q['id'])
            self.assertEqual(q['messages'], sorted(set(q['messages'])), q['id'])

    def test_a_question_the_page_does_not_fully_answer_says_what_is_missing(self):
        for q in QUESTIONS:
            self.assertIn(q['help'], ('no', 'partly', 'yes'))
            self.assertEqual(q['help'] == 'yes', q['missing'] is None, q['id'])

    def test_a_change_of_the_help_page_is_noticed(self):
        one = next(q for q in QUESTIONS if q['id'] == 'free-answers')
        gone = {'entries': [{'answer': 'Nothing here.'}]}
        came = {'entries': [{'answer': one['help_says'] + ' You also get 3 free answers.'}]}
        self.assertIn('no longer', update.to_check([one], gone)[0][1])
        self.assertIn('seems to answer', update.to_check([one], came)[0][1])

    def test_a_bug_is_found_only_when_a_person_has_seen_it(self):
        lists, tried = update.bugs(), c.read_json(ROOT / '1-research/bugs/checks.json')
        known = {q['id']: q['text'] for q in c.read_json(ROOT / '1-research/bugs/questions.json')}
        self.assertEqual({(q['id'], x) for q, x, *_ in lists['found']}, {(t['id'], t['language']) for t in tried if t['refused']})
        self.assertFalse({(q['id'], x) for q, x in lists['to check']} & {(t['id'], t['language']) for t in tried})
        for t in tried:
            self.assertIn(t['language'], known[t['id']])
            self.assertRegex(t['on'], r'^\d{4}-\d\d-\d\d$')

    def test_nobody_is_named(self):
        self.assertNotIn('author', (ROOT / '1-research/evidence.json').read_text(encoding='utf-8'))


class Pages(unittest.TestCase):
    def test_every_local_link_opens(self):
        for page in PAGES:
            for target in re.findall(r'\]\((?!https?:|#|mailto:)([^)#]+)', page.read_text(encoding='utf-8')):
                self.assertTrue((page.parent / target).exists(), f'{page.name}: {target}')

    def test_every_chosen_question_has_an_entry_with_its_parts(self):
        for r in rank.ranking(QUESTIONS, EVIDENCE, RATINGS):
            if r['answer_it']:
                text = (ROOT / f'4-answers/{r["id"]}.md').read_text(encoding='utf-8')
                for part in ('## Entry for the Help page', '## Where each part comes from',
                             '## To confirm before publishing', '## Who asked for it first'):
                    self.assertIn(part, text, r['id'])

    def test_the_first_view_is_plain(self):
        hard = r'√|geometric|geométrica|\bfloor\b|\bsuelo\b|\.svg|\bembedding'
        for page in PAGES:
            if page == ROOT / '2-search/new.md':
                continue  # it quotes the titles that other people write
            seen = re.sub(r'<details>.*?</details>', '', page.read_text(encoding='utf-8'), flags=re.S)
            self.assertNotRegex(seen, hard, page.name)
        words = (ROOT / 'docs/index.html').read_text(encoding='utf-8')
        for steps in re.findall(r"\n steps:\{.*?\]\},", words, re.S):
            self.assertNotRegex(steps, hard + r'|\d')

    def test_rebuilding_changes_nothing(self):
        files = PAGES + [ROOT / '3-priority/priority.svg', ROOT / 'docs/index.html']
        before = {p: p.read_bytes() for p in files}
        subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'update.py')], check=True, capture_output=True)
        self.assertEqual([p.name for p in files if p.read_bytes() != before[p]], [])


if __name__ == '__main__':
    unittest.main()
