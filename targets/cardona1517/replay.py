"""Adapter for docs/_replay.py: key.tsv on the four blocks, compared with words.txt."""
import importlib.util, pathlib
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('cardona_decode', H / 'scripts' / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription/', 'reading': 'words.txt'}


def mechanical():
    out = []
    for b in 'abcd':
        units = []
        for _, toks in D.lines(b):
            for t in toks:
                v = None if t == '??' else D.KEY[t][1]
                if v != '': units.append([(t, v)])
        out.append((b.upper(), units))
    return out


def reading():
    R = dict.fromkeys('ABCD', '')
    for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#': R[l[0]] += ' ' + l.split(' ', 1)[1]
    return {k: v.replace('+ ', '').replace('+]', ']') for k, v in R.items()}
