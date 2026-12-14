"""Adapter for docs/_replay.py: key.tsv applied to transcription_1901-07-29.txt, against the reading word by word, in
the card's own word division (work/words.tsv; the words the reading marks are taken as reading_1901-07-29.md has
them, and the adapter refuses to run if one of them is not in that file). X (a sign outside the alphabet) and TBR.2
(the two-dot sign of schreibst) have no value in the key. Word 28, Kutt where the sense wants Kuss, is a hole (#)."""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1901-07-29.txt', 'reading': 'reading_1901-07-29.md'}
MARKED = {2: 'sc[h]reibe', 8: '[l]ieb', 19: 'sc[h]reibst', 20: 'bi[t]te nur', 22: 'o[h]ne', 23: '[G]eheim', 27: 'herzhaf[t]en'}   # word number -> the reading's form
POLYPHONY = {}


def _key():
    k = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('code\t') or not line.strip():
            continue
        code, _, value = line.rstrip('\n').split('\t')[:3]
        k[code] = value
    return k


def _words():
    return list(csv.DictReader(open(os.path.join(HERE, 'work', 'words.tsv'), encoding='utf-8'), delimiter='\t'))


def mechanical():
    k = _key(); out = {}
    for w in _words():
        out.setdefault('L' + w['line'], []).append([(s, k.get(s)) for s in w['signs'].split()])
    return list(out.items())


def reading():
    text = open(os.path.join(HERE, 'reading_1901-07-29.md'), encoding='utf-8').read()
    out = {}
    for w in _words():
        n = int(w['n'])
        if n in MARKED:
            assert MARKED[n] in text, MARKED[n]
        r = '#' if w['reading'].startswith('[?') else MARKED.get(n, w['reading']).replace(' ', '')
        out.setdefault('L' + w['line'], []).append(r)
    return {k: ' '.join(v) for k, v in out.items()}
