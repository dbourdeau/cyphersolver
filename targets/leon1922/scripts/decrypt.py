"""Apply key.tsv to transcription.txt; check that the readings follow from it; count words.
python3 scripts/decrypt.py          print the decryption and the counts
python3 scripts/decrypt.py --write  also write texts/L*_decryption.txt
A cipher word is clean when every group has a letter in the key and the reading writes that word outside { }."""
import pathlib, re, sys, unicodedata
T = pathlib.Path(__file__).resolve().parent.parent
key, late = {}, set()
for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    g, p, s = l.split('\t'); key[g] = p
    if s.startswith('added'): late.add(g)
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha() and c.isascii())
runs = {}
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip(): continue
    i, g = l.split('\t'); runs.setdefault(i[:2], []).append((i, [w.split('-') for w in g.split()]))
tot = [0, 0, 0]
for L, rr in runs.items():
    marks = re.findall(r'⟦([^⟧]*)⟧', (T / f'texts/{L}_reading.md').read_text(encoding='utf-8').split('\n\n', 2)[2])
    read = [w for m in marks for w in m.replace(',', ' ').split()]
    words = [(w, ''.join(key.get(g, '·') for g in w)) for _, ws in rr for w in ws]
    assert len(read) == len(words), (L, len(read), len(words))
    clean = frozen = 0
    for (w, d), r in zip(words, read):
        if '{' in r: print(f'  {L} not sure: {"-".join(w)} gives {d}, reading {r}'); continue
        assert fold(r) == d, (L, r, d)
        clean += 1; frozen += not late & set(w)
    n = len(words); tot = [a + b for a, b in zip(tot, (n, clean, frozen))]
    print(f'{L}: {clean} of {n} words clean ({clean / n:.3f}); without the two added letters {frozen}')
    out = [f'# {L}: raw output of key.tsv. · = no value or figure not legible.'] + [i + '\t' + ' '.join(''.join(key.get(g, '·') for g in w) for w in ws) for i, ws in rr]
    if '--write' in sys.argv: (T / f'texts/{L}_decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(f'all: {tot[1]} of {tot[0]} ({tot[1] / tot[0]:.3f}); without the two added letters {tot[2]} ({tot[2] / tot[0]:.3f})')
G = [g for rr in runs.values() for _, ws in rr for w in ws for g in w]
print('runs', sum(map(len, runs.values())), 'groups', len(G), 'distinct', len({g for g in G if '?' not in g}))
for L, rr in runs.items(): print(L, 'groups', sum(len(w) for _, ws in rr for w in ws), 'distinct', len({g for _, ws in rr for w in ws for g in w}))
