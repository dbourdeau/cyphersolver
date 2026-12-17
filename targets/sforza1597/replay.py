"""Key replay for R5464 (cart. 1597 no. 164), for docs/_replay.py: the reading of 17 Dec 2026 (issue #2581).

Key: outside_KubaFracek_2026-12-17/r5464/key.tsv (the f. 75r key sheet of ms. Albertoni 97, as read by the contributor).
Transcription: outside_KubaFracek_2026-12-17/r5464/signs_r5464.txt (83 rows). Reading: outside_KubaFracek_2026-12-17/r5464/edition.txt,
the text of r5464_f75r_reading.md laid out by rows. Nulls ('-') and gap marks are left out; clear text {..} anchors the alignment.
The replay of the 13 Dec 2026 reading (r5464_key_v3.tsv, ctts/r5464_best/tokens_s37split.txt, r5464_reading.md) is replay_v3.py."""
import csv, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
D = HERE / 'outside_KubaFracek_2026-12-17' / 'r5464'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'outside_KubaFracek_2026-12-17/r5464/key.tsv',
           'transcription': 'outside_KubaFracek_2026-12-17/r5464/signs_r5464.txt',
           'reading': 'outside_KubaFracek_2026-12-17/r5464/edition.txt'}
LABEL = 'R5464'


def _key():
    with open(D / 'key.tsv', encoding='utf-8') as f:
        return {r['sign']: r['value'] for r in csv.DictReader(f, delimiter='\t', quoting=3)}


def _rows():
    out = []
    for s in (D / 'signs_r5464.txt').read_text(encoding='utf-8').splitlines():
        if s and s[0] != '#':
            n, rest = s.split(' ', 1)
            out.append((n, re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', rest)))
    return out


def mechanical():
    k, words = _key(), []
    for n, toks in _rows():
        w = []
        for t in toks:
            if t[0] == '{':
                w.append((None, t[1:-1])); continue
            if t[0] == '[':
                continue
            s = t.strip('<>').rstrip('?!')
            v = '-' if t.endswith('!') else k[s]
            if v != '-':
                w.append((s, v))
        words.append(w)
    return [(LABEL, words)]


def reading():
    lines = [l.split(' ', 1)[1] for l in (D / 'edition.txt').read_text(encoding='utf-8').splitlines() if l.startswith('5464.')]
    s = ''
    for l in lines:
        s = s[:-1] + l if s.endswith('-') else (s + ' ' + l if s else l)
    s = re.sub(r'\[([^\]<]*)<[^\]]*\]', r'[\1]', s)   # [l<h]: the reading's l, marked
    return {LABEL: s}
