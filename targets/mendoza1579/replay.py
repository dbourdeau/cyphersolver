"""Adapter for docs/_replay.py: key.tsv on transcription/, compared with the Spanish of reading/. Reads data files only."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('mendoza79_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {'26': ('a', 'z')}
SOURCES = {'key': 'key.tsv', **{f'transcription {d}': f'transcription/{d}.txt' for d in sorted(set(D.DOCS.values()))}, **{f'reading {d}': f'reading/{d}.md' for d in sorted(set(D.DOCS.values()))}}
# letters the clerk wrote once where the words need them twice: pues [s]e, con [con]pañía; holes in the count
WRITTEN_ONCE = {('176.11', 13): '#', ('185.11', 14): '###'}


def mechanical():
    out = {d: [] for d in D.DOCS.values()}
    for n, r in D.rows('transcription').items():
        for i, g in enumerate(D.groups(r)):
            if (n, i) in WRITTEN_ONCE: out[D.DOCS[n[:3]]].append([('(supplied)', WRITTEN_ONCE[n, i])])
            out[D.DOCS[n[:3]]] += [[(t, None if v is None else v.lower())] for t, v in D.signs(g)]
    return list(out.items())


def reading():
    """Spanish of reading/. A word not read, […], is put back as the letters of the contributor's word list, in brackets, so that the signs fall in the right place."""
    out = {}
    for d in sorted(set(D.DOCS.values())):
        b = (H / 'reading' / f'{d}.md').read_text(encoding='utf-8').split('punctuation are the reader\'s.', 1)[1]
        listed = [x for w in D.words(d) for x in w.split('_')]
        text = [t for t in re.sub(r'\*[^*]*\*', '', b).split() if re.search(r'[\w…]', t)]
        plain = lambda w: re.sub(r'[()*]|\[.*?\]|\{.*?\}', '', w)
        out[d] = ' '.join('[' + plain(w) + ']' if '…' in t else t for t, w in zip(text, listed))
    return out
