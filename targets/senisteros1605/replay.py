"""Key replay for docs/_replay.py: key.tsv on the cipher words of transcription.txt, passage by passage (passages.tsv)."""
import importlib.util
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
_s = importlib.util.spec_from_file_location('senisteros_decode', HERE / 'decode.py')
_d = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_d)


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalnum())
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')


def mechanical():
    key = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[2:])
    seq, page = [], ''
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m, n = re.match(r'\[scan (.+)\]', l), re.match(r'(\d+) (.*)', l)
        if m:
            page = m.group(1)
        elif n:
            i, pos = int(n.group(1)), 0
            for t in re.sub(r'\u2039[^\u203a]*\u203a', '', n.group(2)).split():      # crossed out: skipped
                c = _d.is_cipher(page, i, t)
                for x in fold(t):
                    v = key[x] if c and x in key else x
                    if v.isalpha():
                        seq.append(((page, i, pos), (x if c else None, v)))
                        pos += 1
    at = {k: n for n, (k, _) in enumerate(seq)}
    out = []
    for l in (HERE / 'passages.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        n, a, b, c, e, f, g = l.split('\t')
        out.append((n, [[u for _, u in seq[at[(a, int(b), int(c))]:at[(e, int(f), int(g))] + 1]]]))
    return out


def reading():
    out = {}
    for part in re.split(r'\n### ', (HERE / 'reading.md').read_text(encoding='utf-8'))[1:]:
        n = part.split('.')[0]
        s = re.sub(r'[{}]|\.\.\.', '', part.split('\n', 1)[1])
        out[n] = ' '.join(fold(re.sub(r'\[t\]', '0', w)).replace('0', '[t]') for w in s.split() if fold(w))
    return out
