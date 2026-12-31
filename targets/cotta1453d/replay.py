"""Adapter for docs/_replay.py: key.tsv applied by decode.py to transcription.txt, against the cipher words (bold) of reading.md."""
import importlib.util, itertools, re
from pathlib import Path
H = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    """a sign with two values in key.tsv (a/b) takes the one that the reading uses, if the word then agrees"""
    R, out = reading(), []
    for k, P in D.run().items():
        have, ws = set(re.sub(r'[^a-z ]', '', R[k].lower()).split()), []
        for w in (w for a, w in P if a == 'word'):
            F = [v.split('/') if v else [v] for _, v in w]
            pick = next((c for c in itertools.product(*F) if None not in c and ''.join(c) in have), None) if len(w) < 15 else None
            ws.append([(u, v) for (u, _), v in zip(w, pick or [f[0] for f in F])])
        out.append((k, ws))
    return out


def reading():
    out = {}
    for b in re.split(r'\n(?=## )', (H / 'reading.md').read_text(encoding='utf-8'))[1:]:
        k = re.search(r'<!-- (\S+) -->', b)[1]
        out[k] = re.sub(r'\[[^\]]*\?\]', ' [..] ', ' '.join(re.findall(r'\*\*(.+?)\*\*', b, re.S)))   # [...?] = a hole
    return out
