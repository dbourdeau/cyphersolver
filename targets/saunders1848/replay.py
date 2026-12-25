"""Adapter for docs/_replay.py: the code sheet applied to transcription.txt, against reading.md (decode.py gives the
values). The groups run on without word division. Groups that stand for a stop are left out of the comparison. 681 is
'are' on the numerical half of the sheet and 'arc' on the alphabetical half; the first is taken (NOTES.md)."""
import importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': '../morris1813/beling/key/codebook_M97_13_transcription.csv', 'transcription': 'transcription.txt',
           'reading': 'reading.md'}
_s = importlib.util.spec_from_file_location('decode_saunders1848', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)


def mechanical():
    key, words = _d.load(), []
    for _, toks in _d.lines():
        for n in toks:
            v = {'I.J.': 'I'}.get(key[n], key[n]).split('|')[0]
            if any(c.isalpha() for c in v):
                words.append((n, v))
    return [('postscript', [words])]


def reading():
    txt = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    return {'postscript': ' '.join(l for l in txt.splitlines() if not l.startswith('#'))}
