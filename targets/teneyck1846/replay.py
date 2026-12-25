"""Adapter for docs/_replay.py: the code sheet applied to transcription.txt, against the coded words of reading.md
(decode.py gives the values). Ten Eyck joins the groups of one word with hyphens, so words are counted over the
transcription. Raised s and x are clear letters written on the group; + doubles the last letter. A {+per} of the
reading is passed as a marked emendation."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': '../morris1813/beling/key/codebook_M97_13_transcription.csv', 'transcription': 'transcription.txt',
           'reading': 'reading.md'}
_s = importlib.util.spec_from_file_location('decode_teneyck1846', os.path.join(HERE, 'decode.py'))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)


def mechanical():
    key, words, open_word = _d.load(), [], None
    for lab, toks in _d.lines():
        for t in toks:
            if t.startswith('"'):
                continue
            units = []
            for g in t.strip('/').strip('-').split('-'):
                n, mark = re.fullmatch(r'(\d+)([sx+]?)', g).groups()
                v = key[n]
                units.append((n + mark, v + (v[-1] if mark == '+' else mark)))
            if open_word is not None:
                open_word.extend(units)
            else:
                words.append(units)
            open_word = words[-1] if t.endswith('/') else None
    return [('code', words)]


def reading():
    txt = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    body = '\n'.join(l for l in txt.splitlines() if not l.startswith('#'))
    return {'code': re.sub(r'\{\+([^}]*)\}', r'[\1]', ' '.join(re.findall(r'⟦(.*?)⟧', body, re.S)))}
