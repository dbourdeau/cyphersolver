"""schlesien1530: letter substitution with word division (HStAM 3 Nr. 3054 f. 45v-46r); key.tsv on text.txt,
compared with reading.md. Clear words are anchors (unit None); name signs have no key value."""
import os, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'text.txt', 'reading': 'reading.md'}

_spec = importlib.util.spec_from_file_location('s1530_decode', os.path.join(HERE, 'decode.py'))
_dec = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_dec)


def _key():
    return _dec.key()


def mechanical():
    K = _key(); out = []
    for lab, toks in _dec.lines():
        words = []
        for kind, v in toks:
            if kind == 'c':
                words.append([(ch, K.get(ch)) for ch in v])
            elif kind == 's':
                words.append([('<%s>' % v, None)])
            elif kind == 'w':
                words.append([(None, v)])
        out.append((lab, words))
    return out


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    res, lab = {}, None
    for line in text.split('\n'):
        m = re.match(r'## (f4[56][rv]\.\S+)', line)
        if m:
            lab = m.group(1)
        elif lab and line.startswith('⟦'):
            res[lab] = line.strip('⟦⟧ ')
    return res
