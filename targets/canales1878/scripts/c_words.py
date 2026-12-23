"""Check word_table.tsv against transcription_corrected.txt and key.tsv, and count it.  Usage: python scripts/c_words.py
Refuses a word marked sure whose groups do not give it letter for letter (accents aside)."""
import sys, unicodedata, pathlib
T = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(T / 'scripts'))
from c_correct import corrected, groups, PAGES, loadkey
def plain(w):
    w = unicodedata.normalize('NFD', w.lower().replace('ñ', '\1'))
    return ''.join(c for c in w if 'a' <= c <= 'z' or c == '\1').replace('\1', 'ñ')
key, lines, table = loadkey(str(T / 'key.tsv')), corrected(), {}
for l in (T / 'word_table.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or l.startswith('text\t'): continue
    f = l.split('\t'); table.setdefault(f[0], []).append(f)
total, bad = [0, 0, 0], 0
for doc, rows in table.items():
    want = [g for a, b in lines if a.startswith(PAGES[doc]) for g in groups(b, a)]
    if [g for r in rows for g in r[3].split()] != want: bad += 1; print(doc, 'groups differ from the transcription')
    c = [0, 0, 0]
    for r in rows:
        dec = ''.join(key.get(g.rstrip('?'), '#') for g in r[3].split())
        if dec != r[4]: bad += 1; print(doc, r[1], 'decoded column', dec)
        if (r[6] == 'sure') != (dec == plain(r[5])): bad += 1; print(doc, r[1], r[5], dec, 'state', r[6])
        c[('sure', 'probable', 'hole').index(r[6])] += 1
    print(f'{doc}: {c[0]} sure, {c[1]} probable, {c[2]} holes, {sum(c)} words, {len(want)} groups')
    total = [a + b for a, b in zip(total, c)]
n = sum(total)
print(f'all: {total[0]} of {n} sure ({total[0]/n:.1%}), {total[1]} probable, {total[2]} holes; sure or probable {(n-total[2])/n:.1%}')
sys.exit(1 if bad else 0)
