"""Step 1a. Brings every public message (GitHub issue) people outside the team wrote, and the questions the Help page answers.

The text of both stays in cache/, which is not published: the repository keeps numbers, titles, dates and links.
"""
import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common as c  # noqa: E402

APPLICANT = re.compile(r'shortlist|applicant|\bappl(?:ied|ying) (?:for|to)\b.{0,60}(?:role|position|job|tensorpass)'
                       r'|my application (?:for|to)|support specialist (?:role|post)', re.I | re.S)


def get(url, headers=None):
    request = urllib.request.Request(url, headers={'User-Agent': 'fix-smart', **(headers or {})})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return answer.read().decode('utf-8'), answer.headers


def fetch_issues():
    headers = {'Accept': 'application/vnd.github+json'}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = f'Bearer {os.environ["GITHUB_TOKEN"]}'
    # GitHub refuses page numbers on long lists: each answer carries the link to the next page.
    url, found = f'https://api.github.com/repos/{c.REPO}/issues?state=all&per_page=100', []
    while url:
        text, answer_headers = get(url, headers)
        found += json.loads(text)
        following = re.search(r'<([^>]+)>;\s*rel="next"', answer_headers.get('Link') or '')
        url = following.group(1) if following else None
    return found


def first_hand(body):
    """The person shows it happened to them: a screenshot, or the 'Actual' part of the bug form filled in."""
    parts = c.sections(body)
    return 'user-attachments' in (body or '') or len(parts.get('Actual', '') or parts.get('What happened', '')) > 40


def messages(issues):
    rows = []
    for i in issues:
        if 'pull_request' in i or i['user']['login'] in c.MAINTAINERS or i['user']['type'] == 'Bot':
            continue
        body = i['body'] or ''
        rows.append({
            'number': i['number'], 'title': i['title'], 'date': i['created_at'][:10], 'state': i['state'],
            'reason': i.get('state_reason'), 'author': i['user']['login'],
            'applicant': bool(APPLICANT.search(f'{i["title"]}\n{body}')), 'first_hand': first_hand(body),
            'text': c.message_text(i['title'], body),
        })
    return sorted(rows, key=lambda r: r['number'])


def help_entries(page):
    """The questions of the Help page with their answers, and the date the page says it was updated."""
    page = re.sub(r'<(script|style|svg)[\s\S]*?</\1>', ' ', page)
    page = page.partition('</main>')[0]
    clean = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()  # noqa: E731
    entries = []
    for block in re.split(r'<h2[^>]*>', page)[1:]:
        question, _, answer = block.partition('</h2>')
        entries.append({'question': clean(question), 'answer': clean(answer)})
    updated = re.search(r'Updated on ([0-9]+ \w+ [0-9]{4})', clean(page))
    return {'url': c.HELP_URL, 'updated': updated.group(1) if updated else None,
            'entries': [e for e in entries if len(e['answer']) > 60]}


def main():
    c.CACHE.mkdir(exist_ok=True)
    rows = messages(fetch_issues())
    c.write_json(c.CACHE / 'messages.json', rows)
    page = help_entries(get(c.HELP_URL)[0])
    c.write_json(c.CACHE / 'help_page.json', page)
    print(f'{len(rows)} messages from {len({r["author"] for r in rows})} people; '
          f'{len(page["entries"])} answers on the Help page, updated on {page["updated"]}')


if __name__ == '__main__':
    main()
