"""Adapter for docs/_replay.py: key.tsv applied to the transcription files, against the reading files.
In the readings of 4° Ms. chem. 31 and 96 the cipher words are in capitals (three letters or more); only those are compared.
Of the cover, the line with the label. The writer has two u signs for the w of wurtz (f. 45v); the reading sets w, as its header says.
"""
import re
from pathlib import Path
import decode

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription*.txt', 'reading': 'reading*.md'}


def mechanical():
    out = []
    for p in sorted(HERE.glob('transcription*.txt')):
        doc = p.stem.replace('transcription', '').strip('_') or '*'
        words, join = [], False
        for raw in p.read_text(encoding='utf-8').splitlines():
            s = raw.strip()
            if s == '# join':
                join = True
            elif s and not s.startswith('#'):
                t = s.split()
                w = [(c, decode.value(t, i, doc)) for i, c in enumerate(t)]
                if join:
                    words[-1] += w
                else:
                    words.append(w)
                join = False
        out.append((doc, words))
    return out


def reading():
    out = {}
    for p in sorted(HERE.glob('reading*.md')):
        doc = p.stem.replace('reading', '').strip('_') or '*'
        body = p.read_text(encoding='utf-8').split('\n')
        lines = [l for l in body[1:] if l.strip()]
        if doc == 'cover52':
            out[doc] = lines[1]
        else:
            out[doc] = ' '.join(re.findall(r'\b[A-Z]{3,}\b', lines[-1])).replace('WURTZ', 'UUURTZ')
    return out
