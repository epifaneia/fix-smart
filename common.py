"""What the four steps share: paths, the project under study, the text of a message and the local embedding model."""
import hashlib
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'cache'
REPO = 'tensorpass/aiconnect'
MAINTAINERS = {'ilanoh', 'macsleven'}
HELP_URL = 'https://tensorpass.app/help'
MODEL = 'mxbai-embed-large'
OLLAMA = os.environ.get('OLLAMA_URL', 'http://localhost:11434')
# The prompt mxbai-embed-large was trained with for short queries against longer passages.
QUERY_PREFIX = 'Represent this sentence for searching relevant passages: '


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_json(path, data):
    write_text(path, json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def write_text(path, text):
    """Always LF, so a build on Windows and one on Linux give the same file."""
    Path(path).write_text(text, encoding='utf-8', newline='\n')


def sections(body):
    """The headed parts of a GitHub form: {'Part': ..., 'Expected': ...}."""
    parts = re.split(r'^###\s+(.+?)\s*$', body or '', flags=re.M)
    return {parts[k].strip(): parts[k + 1].strip() for k in range(1, len(parts) - 1, 2)}


# Headings that say how the form was filled, not what the person needs.
FORM_ONLY = {'Checks', 'Guards', 'AI models', 'Contribution', 'Version and commit', 'Version or commit',
             'Browser and system', 'Account that answered', 'Part'}


def message_text(title, body, limit=1500):
    """The title and what the person wrote, without the boxes of the form, code or links."""
    found = sections(body)
    before = re.split(r'^###\s', body or '', maxsplit=1, flags=re.M)[0]
    text = '\n'.join([before] + [v for k, v in found.items() if k not in FORM_ONLY])
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)
    text = re.sub(r'<[^>]+>|!\[[^\]]*\]\([^)]*\)', ' ', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'https?://\S+', ' ', text)
    return f'{title}\n{re.sub(chr(92) + "s+", " ", text).strip()}'[:limit]


def _embed_batch(texts):
    request = urllib.request.Request(
        f'{OLLAMA}/api/embed',
        data=json.dumps({'model': MODEL, 'input': texts, 'truncate': True}).encode(),
        headers={'Content-Type': 'application/json'},
    )
    with urllib.request.urlopen(request, timeout=300) as answer:
        return json.load(answer)['embeddings']


def embed(texts, query=False):
    """Unit vectors, one per text. A text already seen comes from the cache, so an update only pays for what is new."""
    CACHE.mkdir(exist_ok=True)
    store = CACHE / 'vectors.npz'
    known = dict(np.load(store)) if store.exists() else {}
    texts = [QUERY_PREFIX + t if query else t for t in texts]
    keys = [hashlib.sha256(f'{MODEL}\n{t}'.encode()).hexdigest()[:24] for t in texts]
    missing = {k: t for k, t in zip(keys, texts) if k not in known}
    if missing:
        names, values = list(missing), list(missing.values())
        for start in range(0, len(values), 32):
            for name, vector in zip(names[start:start + 32], _embed_batch(values[start:start + 32])):
                v = np.asarray(vector, dtype=np.float32)
                known[name] = v / np.linalg.norm(v)
        np.savez_compressed(store, **known)
    return np.stack([known[k] for k in keys])
