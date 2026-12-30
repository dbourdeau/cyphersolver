"""Adapter for docs/_replay.py: unified Zwiefalten Hildegard Litterae Ignotae (key.tsv) on transcription.txt."""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'u': ['u', 'v'], 'p': ['p', 'q']}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}

_spec = importlib.util.spec_from_file_location('zwiefalten1160_decode', HERE / 'decode.py')
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    T = _d.texts('transcription.txt', '@ ')
    out = []
    for k, lines in T.items():
        words = []
        for line in lines:
            for grp in line.split(' / '):
                toks = grp.split()
                if not toks:
                    continue
                word = []
                for t in toks:
                    if t.startswith('<') and t.endswith('>'):
                        word.append((None, t[1:-1]))
                    else:
                        v = _d.KEY.get(t, '?')
                        word.append((t, None if v == '?' else v))
                words.append(word)
        out.append((k, words))
    return out


def reading():
    R = _d.texts('reading.md', '## ')
    return {k: ' '.join(v) for k, v in R.items()}
