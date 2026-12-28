"""The two axes in one picture, written as plain SVG so that the same data always gives the same file.

Harm runs up in bands and people run to the right. Inside a band each question has its own line, so no label is hidden.
"""
from html import escape

SURFACE, INK, MUTED, GRID = '#ffffff', '#191919', '#666666', '#e6e6e6'
# Colour and shape both say what the Help page does, so the picture also reads without colour.
HELP = {'no': ('#257de0', 'The Help page does not answer it'), 'partly': ('#f47230', 'It answers a part'),
        'yes': ('#00b894', 'It answers it')}
LEFT, RIGHT, TOP, LINE, GAP, WIDTH = 96, 210, 104, 23, 16, 860


def mark(kind, x, y):
    colour = HELP[kind][0]
    ring = f'fill="{colour}" stroke="{SURFACE}" stroke-width="2"'
    if kind == 'no':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" {ring}/>'
    if kind == 'partly':
        return f'<path d="M{x:.1f} {y - 8:.1f}l8 8l-8 8l-8 -8z" {ring}/>'
    return f'<rect x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" {ring}/>'


def svg(rows, threshold):
    top_people = max(r['people'] for r in rows)
    limit = (top_people // 5 + 1) * 5
    x = lambda people: LEFT + (WIDTH - LEFT - RIGHT) * people / limit  # noqa: E731
    text = lambda x_, y_, words, extra='': (f'<text x="{x_:.1f}" y="{y_:.1f}" fill="{INK}" {extra}>'  # noqa: E731
                                            f'{escape(str(words))}</text>')
    bands, y = [], TOP
    for harm in sorted({r['harm'] for r in rows}, reverse=True):
        inside = sorted((r for r in rows if r['harm'] == harm), key=lambda r: (-r['people'], r['label']))
        bands.append((harm, y, inside))
        y += LINE * len(inside) + GAP
    bottom = y - GAP / 2
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {bottom + 52:.0f}" role="img" '
           'font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="13" '
           'aria-label="Questions by people who raise them and by harm">',
           f'<rect width="100%" height="100%" fill="{SURFACE}"/>',
           text(16, 28, 'Free answers is what most people ask. A forgotten password is what hurts most.'
                if (rows[0]['id'], bands[0][2][0]['id']) == ('free-answers', 'forgot-password')
                else 'How many people ask, and how much it hurts not to know', 'font-size="17" font-weight="600"')]
    at = 16
    for kind, (_, words) in HELP.items():
        out += [mark(kind, at + 7, 54), text(at + 21, 58.5, words)]
        at += 46 + len(words) * 6.9
    out.append(text(16, 88, 'Harm', f'font-weight="600"'))
    for people in range(0, limit + 1, 5):
        out += [f'<path d="M{x(people):.1f} {TOP - 8}V{bottom:.1f}" stroke="{GRID}"/>',
                f'<text x="{x(people):.1f}" y="{bottom + 18:.1f}" fill="{MUTED}" text-anchor="middle">{people}</text>']
    out.append(f'<text x="{x(limit / 2):.1f}" y="{bottom + 39:.1f}" fill="{MUTED}" text-anchor="middle">'
               'People who raise the question</text>')
    for number, (harm, start, inside) in enumerate(bands):
        end = start + LINE * len(inside)
        out.append(text(28, (start + end) / 2 + 5, harm, 'font-size="16" font-weight="600" text-anchor="middle"'))
        if number:
            limit_here = bands[number - 1][0] >= threshold > harm
            line = f'stroke="{INK}" stroke-width="1.5"' if limit_here else f'stroke="{GRID}"'
            out.append(f'<path d="M16 {start - GAP / 2:.1f}H{WIDTH - 16}" {line}/>')
            if limit_here:
                out += [text(WIDTH - 16, start - GAP / 2 - 7, 'Answered in step 4', 'text-anchor="end" font-weight="600"'),
                        f'<text x="{WIDTH - 16}" y="{start - GAP / 2 + 17:.1f}" fill="{MUTED}" text-anchor="end">'
                        'Left for later</text>']
        for k, r in enumerate(inside):
            line_y = start + LINE * (k + 0.5)
            out += [mark(r['help'], x(r['people']), line_y),
                    text(x(r['people']) + 14, line_y + 4.5, f'{r["label"]} · {r["people"]}')]
    return '\n'.join(out + ['</svg>']) + '\n'
