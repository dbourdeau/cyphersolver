"""Adapter for docs/_replay.py: the key in scripts/decode.py on transcription.tsv against the readings in texts/, word by
word as words.tsv aligns them (scripts/recount.py does the same and also counts).

A value that the folder's counting rule does not count (a value fixed by one word of the text only) is given as None,
so that the reading's bracket around it is checked as a hole. Clear letters inside cipher words are given with unit None.
Only cipher words are compared: «clear» passages of the readings are left out.
In a word the reading does not bracket, each unit is given with the reading's own letters when they equal the key's value
when they differ only by d and ð (the keys list "d, ð"): docs/_replay.py drops
ð and þ when it compares, so the key's d against the reading's ð would otherwise show as a difference."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'scripts/decode.py (keys/)', 'transcription': 'transcription.tsv', 'reading': 'texts/*_reading.md (words.tsv)'}

_spec = importlib.util.spec_from_file_location('lbs2121steingrimsson1745_recount', os.path.join(HERE, 'scripts', 'recount.py'))
_r = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_r)


def mechanical():
    res, fixers, problems, counted, U = _r.analyse()
    words = _r.tsv('words.tsv')
    out = []
    for doc in _r.D.DOCS:
        ws = []
        for w in words:
            if w['doc'] != doc:
                continue
            word = []
            letters = w['reading'] if '[' not in w['reading'] else ''
            pos = 0
            for uid in w['units'].split():
                u = U[(doc, uid)]
                v = u['value'] if (u['source'] == 'clear' or counted(u)) else None
                if v and letters:
                    seg = letters[pos:pos + len(v)]
                    if seg.lower().replace('ð', 'd') == v.lower().replace('ð', 'd'):
                        v = seg.lower()
                    pos += len(v)
                word.append((None if u['source'] == 'clear' else uid, v))
            ws.append(word)
        out.append((doc, ws))
    return out


def reading():
    return {doc: ' '.join(w for f in d['readings'] for w in _r.reading_words(f)) for doc, d in _r.D.DOCS.items()}
