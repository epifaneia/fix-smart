"""The two axes in one picture, written as plain SVG so that the same data always gives the same file.

The curve joins every point with the same score. What lies above it gets an answer.
"""
from html import escape

SURFACE, INK, MUTED, GRID = '#ffffff', '#191919', '#666666', '#e6e6e6'
# Colour and shape both say what the Help page does, so the picture also reads without colour.
HELP = {'no': ('#257de0', 'The Help page does not answer it'), 'partly': ('#f47230', 'It answers a part'),
        'yes': ('#00b894', 'It answers it')}
LEFT, RIGHT, TOP, BOTTOM, WIDTH, HEIGHT = 64, 24, 84, 56, 900, 700


def mark(kind, x, y):
    colour = HELP[kind][0]
    ring = f'fill="{colour}" stroke="{SURFACE}" stroke-width="2"'
    if kind == 'no':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" {ring}/>'
    if kind == 'partly':
        return f'<path d="M{x:.1f} {y - 8:.1f}l8 8l-8 8l-8 -8z" {ring}/>'
    return f'<rect x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" {ring}/>'


def place(points, width_of):
    """Puts each label where it touches no mark and no other label: right, left, above or below its mark."""
    boxes = [(x - 9, y - 9, x + 9, y + 9) for x, y, _ in points]
    out = []
    for x, y, words in points:
        w = width_of(words)
        options = [(x + 13, y + 4.5), (x - w / 2, y - 14), (x - w / 2, y + 23), (x - 13 - w, y + 4.5)]
        options += [(x + 13, y + 4.5 + d) for d in (12, -12, 18, -18)] + [(x - 13 - w, y + 4.5 + d) for d in (12, -12, 18, -18)]

        def cost(option, order):
            a, b = option
            box = (a - 2, b - 12, a + w + 2, b + 4)
            hits = sum(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3]
                       for o in boxes if o != (x - 9, y - 9, x + 9, y + 9))
            outside = box[0] < LEFT or box[2] > WIDTH - 6
            return (hits + 10 * outside, order)
        best = min(range(len(options)), key=lambda k: cost(options[k], k))
        a, b = options[best]
        boxes.append((a - 2, b - 12, a + w + 2, b + 4))
        out.append((a, b, words))
    return out


def svg(rows, cut):
    top_x = min(10, int(max(r['frequency'] for r in rows)) + 1.5)
    top_y = min(10, int(max(r['pain'] for r in rows)) + 1.5)
    sx = lambda v: LEFT + (WIDTH - LEFT - RIGHT) * v / top_x  # noqa: E731
    sy = lambda v: HEIGHT - BOTTOM - (HEIGHT - TOP - BOTTOM) * v / top_y  # noqa: E731
    text = lambda x, y, words, fill=INK, extra='': (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" {extra}>'  # noqa: E731
                                                    f'{escape(str(words))}</text>')
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" '
           'font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="13" '
           'aria-label="Every question by its complaints and its pain">',
           f'<rect width="100%" height="100%" fill="{SURFACE}"/>',
           text(16, 28, 'What hurts and happens often gets an answer first', extra='font-size="17" font-weight="600"')]
    at = 16
    for kind, (_, words) in HELP.items():
        out += [mark(kind, at + 7, 54), text(at + 21, 58.5, words)]
        at += 46 + len(words) * 6.9
    for v in range(0, int(top_x) + 1, 2):
        out += [f'<path d="M{sx(v):.1f} {TOP}V{sy(0):.1f}" stroke="{GRID}"/>',
                text(sx(v), sy(0) + 18, v, MUTED, 'text-anchor="middle"')]
    for v in range(0, int(top_y) + 1, 2):
        out += [f'<path d="M{LEFT} {sy(v):.1f}H{WIDTH - RIGHT}" stroke="{GRID}"/>',
                text(LEFT - 10, sy(v) + 4.5, v, MUTED, 'text-anchor="end"')]
    out += [text((LEFT + WIDTH - RIGHT) / 2, HEIGHT - 12, 'Complaints, from 0 to 10', MUTED, 'text-anchor="middle"'),
            text(0, 0, 'Pain, from 0 to 10', MUTED,
                 f'text-anchor="middle" transform="translate(18 {(TOP + HEIGHT - BOTTOM) / 2:.0f}) rotate(-90)"')]
    start, steps = cut * cut / top_y, 60
    curve = [start + (top_x - start) * k / steps for k in range(steps + 1)]
    out.append('<path d="M' + 'L'.join(f'{sx(v):.1f} {sy(cut * cut / v):.1f}' for v in curve)
               + f'" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    out.append(text(sx(top_x) - 4, sy(cut * cut / top_x) - 24, f'Score {cut}', INK,
                    'text-anchor="end" font-weight="600"'))
    # Two questions in the same place stand side by side.
    taken, at = {}, {}
    for r in rows:
        spot = (round(sx(r['frequency'])), round(sy(r['pain'])))
        at[r['id']] = (sx(r['frequency']) + 15 * taken.get(spot, 0), sy(r['pain']))
        taken[spot] = taken.get(spot, 0) + 1
    named = [r for r in rows if r['score'] >= cut]
    for r in named:
        if r['frequency'] - r['told'] > .3:     # where it would be with what people say alone
            x, y = at[r['id']]
            out.append(f'<path d="M{sx(r["told"]):.1f} {y:.1f}H{x:.1f}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="3 4"/>'
                       f'<circle cx="{sx(r["told"]):.1f}" cy="{y:.1f}" r="5" fill="{SURFACE}" stroke="{MUTED}" stroke-width="1.5"/>')
    for r in rows:
        out.append(f'<g><title>{escape(r["question"])}</title>{mark(r["help"], *at[r["id"]])}</g>')
    points = [(*at[r['id']], f'{r["label"]} · {r["score"]:.1f}') for r in named]
    out += [text(a, b, words, INK, f'font-weight="600" stroke="{SURFACE}" stroke-width="4" paint-order="stroke"')
            for a, b, words in place(points, lambda w: len(w) * 7)]
    return '\n'.join(out + ['</svg>']) + '\n'
