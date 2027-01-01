"""Adapter for docs/_replay.py: key.tsv applied by decode.py to transcription.txt, against the cipher words (bold) of reading.md.
A number has several forms in the clerks' sheets (102 = peu / peut); the form that the reading uses is taken, and nothing else."""
import importlib.util, itertools, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False                       # counted over the words of the reading
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
fold = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('œ', 'oe')) if c.isascii() and c.isalpha())
bold = lambda: ' '.join(re.findall(r'\*\*(.+?)\*\*', (H / 'reading.md').read_text(encoding='utf-8'), re.S))


def mechanical():
    out = []
    for k, P in D.run().items():
        words = bold().split(); ws = []
        for a, w in P:
            if a != 'word': continue
            F = [[f.lstrip('*') for f in v.split('/')] if v else [None] for u, v in w]
            if len(w) == 1 and F[0][0] and (F[0][0] in D.MARK or not fold(F[0][0])): continue      # point, paragraph, end
            r = words.pop(0)
            if [None] in F: ws.append([(' '.join(u for u, _ in w), None)]); continue        # a word with an open number is one hole
            if w[0][0] == '497': r += words.pop(0)      # one number for two words
            pick = next((c for c in itertools.product(*F) if None not in c and ''.join(map(fold, c)) == fold(r)), [f[0] for f in F])
            ws.append([(u, v) for (u, _), v in zip(w, pick)])
        out.append((k, ws))
    return out


def reading():
    return {k: re.sub(r'\[[^\]]*\?\]', ' [..] ', bold()) for k in D.run()}
