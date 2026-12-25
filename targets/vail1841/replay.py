"""Adapter for docs/_replay.py: the code sheet applied to the *_transcription.txt files, against the coded words of the *_reading.md files
(decode.py gives the values and applies the plural, past-tense and doubling marks). Vail keeps the groups of a word
together, so words are counted over the transcription. Groups that stand for figures or quotation marks are left out.
A group with an unread figure has no value; {+ } of the reading is passed as a marked emendation. The last letter of
group 24 is faint on the sheet (stru[c/t?]); it is passed as stru without a value for the end, so {ct} is marked too."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
_s = importlib.util.spec_from_file_location('decode_' + os.path.basename(HERE), os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)
SOURCES = {'key': '../morris1813/beling/key/codebook_M97_13_transcription.csv', 'transcription': [x + '_transcription.txt' for x in _d.DESPATCHES],
           'reading': [x + '_reading.md' for x in _d.DESPATCHES]}


def mechanical():
    key, out, open_word = _d.load(), {}, None
    for sec in _d.DESPATCHES:
        words = out.setdefault(sec, [])
        for t in (t for _, toks in _d.lines(sec) for t in toks):
            if t.startswith('"'):
                continue
            units = []
            for n, mark in _d.groups(t):
                v = key.get(n)
                if v is None:
                    v = '#'
                elif '[c/t?]' in v:
                    v = _d.spelled(v.replace('[c/t?]', '#'), mark)
                elif v.startswith('['):
                    v = ''
                else:
                    v = _d.spelled(v, mark)
                units.append((n + mark, v))
            if open_word is not None:
                open_word.extend(units)
            else:
                words.append(units)
            open_word = words[-1] if t.endswith('/') else None
    return [(s, [w for w in ws if any(c.isalpha() or c == '#' for _, v in w for c in v)]) for s, ws in out.items()]


def reading():
    out = {}
    for x in _d.DESPATCHES:
        txt = open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8').read()
        body = '\n'.join(l for l in txt.splitlines() if not l.startswith('#'))
        out[x] = re.sub(r'\{\+?([^}]*)\}', r'[\1]', ' '.join(re.findall(r'⟦(.*?)⟧', body, re.S)))
    return out
