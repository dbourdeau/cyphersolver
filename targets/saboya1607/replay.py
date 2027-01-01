"""Adapter for docs/_replay.py: key_v3.tsv (first values only) on transcription_v4.txt, compared with reading_v4.txt."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key_v3.tsv').read_text(encoding='utf-8').splitlines()[1:]}
DIVIDED = False
POLYPHONY = {}
SURPLUS = {'299r.06': '817I<w>+n', '299r.18': 'nx+1w<p>', '299v.12': 'f1w<q>7xf'}   # one sign in each of these lines is left out by the edition
SOURCES = {'key': 'key_v3.tsv', 'transcription': 'transcription_v4.txt', 'reading': 'reading_v4.txt'}


def rows(name):
    return [l.split('\t', 1) for l in (H / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def mechanical():
    d = {'f299r': [], 'f299v': []}
    for a, t in rows('transcription_v4.txt'):
        if a in SURPLUS:
            m = SURPLUS[a]; p = m.replace('<', '').replace('>', ''); assert t.count(p) == 1, a
            t = t.replace(p, re.sub('<.>', '', m))
        d['f' + a[:4]] += [[(c, K.get(c))] for c in re.sub(r'\{[^}]*\}|\s', '', t)]
    return list(d.items())


def reading():
    d = {'f299r': '', 'f299v': ''}
    for a, t in rows('reading_v4.txt'):
        k = 'f' + a[:4]; t = re.sub(r'\{[^}]*\}', ' ', t).rstrip()
        d[k] = d[k][:-1] + t if d[k].endswith('-') else d[k] + ' ' + t
    return d
