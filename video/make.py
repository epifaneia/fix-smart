"""The video of the page: the drawing of scene.html, timed by a voice.

    python video/make.py draft                  no voice yet: the time a person needs to say each part, with the words on screen
    python video/make.py voice recording.m4a    the recording sets the time of each part. Writes docs/flow.mp4, its picture
                                                and its subtitles in English and Spanish

Needs: pip install playwright imageio-ffmpeg faster-whisper, and playwright install chromium.
"""
import base64
import difflib
import json
import re
import subprocess
import sys
import tempfile
import textwrap
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FPS, PARTS = 25, 4
LEAD, TAIL = 0.4, 1.2       # silence before the first word and after the last one


def ffmpeg():
    import imageio_ffmpeg
    return [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error']


def data():
    page = (ROOT / 'docs/index.html').read_text(encoding='utf-8')
    found = json.loads(re.search(r'id="data">(.*?)</script>', page, re.S).group(1))
    # The video uses the icons of the page, and not a copy.
    return found | {'icons': re.search(r'const EYES=.*?const TINT=.*?;\n', page, re.S).group(0)}


def reading_times(script, words_per_second=2.45, pause=0.7):
    """Start and end of each part for somebody who reads without hurry."""
    at, spans = LEAD, []
    for part in script:
        long = len(part['en'].split()) / words_per_second
        spans.append((at, at + long))
        at += long + pause
    return spans


def spoken_times(script, sound):
    """Start and end of each part in a recording. The words heard are matched with the words of the script."""
    from faster_whisper import WhisperModel
    segments, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(str(sound), language='en', word_timestamps=True)
    heard = [w for s in segments for w in s.words]
    plain = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())  # noqa: E731
    wanted = [(plain(w), k) for k, part in enumerate(script) for w in part['en'].split()]
    match = difflib.SequenceMatcher(None, [w for w, _ in wanted], [plain(w.word) for w in heard], autojunk=False)
    found = {}
    for a, b, size in match.get_matching_blocks():
        for n in range(size):
            found.setdefault(wanted[a + n][1], []).append(heard[b + n])
    lost = [part['id'] for k, part in enumerate(script) if len(found.get(k, [])) < len(part['en'].split()) / 2]
    if lost:
        raise SystemExit(f'These parts do not sound like the script: {lost}')
    print(f'{sum(map(len, found.values()))} of {len(wanted)} words heard as written')
    return [(found[k][0].start, found[k][-1].end) for k in range(len(script))]


def clock(s):
    return f'{int(s // 60):02d}:{s % 60:06.3f}'


def subtitles(script, spans, language='en'):
    out = ['WEBVTT', '']
    for part, (start, end) in zip(script, spans):
        pieces = []                         # a line ends with the sentence when it can
        for sentence in re.split(r'(?<=[.?!:]) ', part[language]):
            if pieces and len(pieces[-1]) + len(sentence) < 60:
                pieces[-1] += ' ' + sentence
            else:
                pieces += textwrap.wrap(sentence, 76 if len(sentence) <= 76 else len(sentence) // -(-len(sentence) // 76) + 8)
        size, at = sum(map(len, pieces)), start
        for piece in pieces:
            to = at + (end - at if piece is pieces[-1] else (end - start) * len(piece) / size)
            out += [f'{clock(at)} --> {clock(to)}', '\n'.join(textwrap.wrap(piece, 42)), '']
            at = to
    return '\n'.join(out)


def draw(order, first, last, target):
    """The frames [first, last) as a piece of video."""
    from playwright.sync_api import sync_playwright
    o = json.loads(Path(order).read_text(encoding='utf-8'))
    film = subprocess.Popen([*ffmpeg(), '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf',
                             'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p', '-color_range', 'tv', '-colorspace', 'bt709',
                             '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-tune',
                             'animation', '-crf', '20', '-g', '50', '-threads', '2', target], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1920, 'height': 1080})
        page.goto((HERE / 'scene.html').as_uri())
        page.evaluate('o => prepare(o.data, o.starts, o.end, o.words)', o)
        session = page.context.new_cdp_session(page)
        for frame in range(first, last):
            page.evaluate('t => paint(t)', frame / FPS)
            shot = session.send('Page.captureScreenshot', {'format': 'jpeg', 'quality': 94, 'optimizeForSpeed': True})
            film.stdin.write(base64.b64decode(shot['data']))
        browser.close()
    film.stdin.close()
    if film.wait():
        raise SystemExit(f'ffmpeg failed in {target}')


def picture(order, seconds, target):
    """One frame straight from the drawing, for the page to show before the video starts."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=0.75)
        page.goto((HERE / 'scene.html').as_uri())
        page.evaluate('o => prepare(o.data, o.starts, o.end, null)', order)
        page.evaluate('t => paint(t)', seconds)
        page.screenshot(path=str(target), type='jpeg', quality=88)
        browser.close()


def order_for(script, spans, words):
    # A part of the drawing starts a moment before its first word; the first one, with the video.
    starts = {part['id']: (0 if k == 0 else max(0, span[0] - 0.25)) for k, (part, span) in enumerate(zip(script, spans))}
    return {'data': data(), 'starts': starts, 'end': round(spans[-1][1] + TAIL, 2),
            'words': {p['id']: p['en'] for p in script} if words else None}


def make(order, target, sound=None, offset=0.0):
    frames = int(order['end'] * FPS)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        (folder / 'order.json').write_text(json.dumps(order, ensure_ascii=False), encoding='utf-8')
        jobs = [(frames * k // PARTS, frames * (k + 1) // PARTS, folder / f'{k}.mp4') for k in range(PARTS)]
        with ThreadPoolExecutor(PARTS) as pool:
            list(pool.map(lambda j: subprocess.run([sys.executable, '-X', 'utf8', __file__, '--draw', str(folder / 'order.json'),
                                                    *map(str, j)], check=True), jobs))
        (folder / 'list.txt').write_text(''.join(f"file '{j[2].name}'\n" for j in jobs), encoding='utf-8')
        voice = ['-ss', f'{max(0, offset):.3f}', '-i', str(sound), '-map', '0:v', '-map', '1:a', '-af',
                 f'highpass=f=80,acompressor=threshold=-27dB:ratio=2.5:attack=6:release=140:knee=6:makeup=6dB,'
                 f'loudnorm=I=-16:TP=-1.5:LRA=11,adelay={int(max(0, -offset) * 1000)}:all=1,apad',
                 '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '1'] if sound else []
        subprocess.run([*ffmpeg(), '-f', 'concat', '-safe', '0', '-i', str(folder / 'list.txt'), *voice, '-c:v', 'copy',
                        '-t', f'{frames / FPS:.2f}', '-movflags', '+faststart', str(target)], check=True)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--draw']:
        draw(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
        raise SystemExit
    script = json.loads((HERE / 'script.json').read_text(encoding='utf-8'))
    if sys.argv[1:2] == ['draft']:
        order = order_for(script, reading_times(script), words=True)
        make(order, HERE / 'draft.mp4')
        print(HERE / 'draft.mp4', order['end'], 's')
    elif sys.argv[1:2] == ['voice'] and len(sys.argv) == 3:
        spans = spoken_times(script, sys.argv[2])
        cut = spans[0][0] - LEAD
        spans = [(a - cut, b - cut) for a, b in spans]
        order = order_for(script, spans, words=False)
        make(order, ROOT / 'docs/flow.mp4', sys.argv[2], cut)
        for language in ('en', 'es'):
            (ROOT / f'docs/flow.{language}.vtt').write_text(subtitles(script, spans, language), encoding='utf-8', newline='\n')
        picture(order, order['end'] - 3, ROOT / 'docs/flow.jpg')
        print('docs/flow.mp4', order['end'], 's')
    else:
        raise SystemExit(__doc__)
