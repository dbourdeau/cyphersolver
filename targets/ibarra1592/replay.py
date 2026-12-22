"""Replay adapter for docs/_replay.py: key.tsv (nos. 48-50) and key_no47.tsv (no. 47) applied to the transcriptions, compared with the readings.
Clear text ({...}) is left out. A sign lost on the leaf, or with no value, has no value here."""
import re
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decrypt  # noqa: E402
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': ['key.tsv', 'key_no47.tsv'], 'transcription': [f'transcription_{n}.txt' for n in decrypt.NOS],
           'reading': [f'reading_{n}.md' for n in decrypt.NOS]}


def mechanical():
    out = []
    for no in decrypt.NOS:
        words = []
        for lab, toks in decrypt.lines(no):
            for t in toks:
                v, _, s = decrypt.value(no, t)
                words.append([(t, None if s in ('lost', 'doubtful') else v)])
        out.append((no, words))
    return out


def text(no):
    t = (HERE / f'reading_{no}.md').read_text(encoding='utf-8').split('\n\n', 1)[1]
    return re.sub(r'\{[^}]*\}', ' ', t)


def reading():
    return {no: re.sub(r'\[\.\.\.\s*\d*\]', ' [...] ', text(no)) for no in decrypt.NOS}
