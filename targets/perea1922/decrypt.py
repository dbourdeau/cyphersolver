"""Apply key.tsv to transcription.txt, check that every reading follows from it, count words.
python3 decrypt.py          print the counts
python3 decrypt.py --write  also write texts/*_decryption.txt
Groups are joined by "-"; a run without "-" is a run of letter signs. {key output/reading} in a reading is a hole; so is {.../?}.
After targets/perez1923/scripts/decrypt.py."""
import pathlib, re, sys
T = pathlib.Path(__file__).resolve().parent
KEY = {}
for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#': s, v = l.split('\t')[:2]; KEY[s] = v
runs = {}
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#': d, r, g = l.split('\t')[:3]; runs.setdefault(d, []).append((r, g))
def dec(g): return ''.join(x.lower() if x[0] == '(' else KEY.get(x, '·') for x in (g.split('-') if '-' in g else re.findall(r'\(.\)|\S', g)))   # (Y) = typed in clear inside the run
tot = [0, 0]
for d, rr in runs.items():
    if '--write' in sys.argv: (T / f'texts/{d}_decryption.txt').write_text(f'# {d}: raw output of key.tsv. · = no value.\n' + ''.join(f'{r}\t{dec(g)}\n' for r, g in rr), encoding='utf-8')
    read = dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧', (T / f'texts/{d}_reading.md').read_text(encoding='utf-8'), re.M)); n = c = 0
    for r, g in rr:
        s = read[r]; assert re.sub(r'\{([^/}]*)/[^}]*\}', r'\1', s).replace(' ', '') == dec(g), (d, r, s, dec(g))
        h = re.findall(r'\{[^/}]*/([^}]*)\}', s); w = [x for x in re.sub(r'\S*\{[^}]*\}\S*', ' ', s).split() if x[0] != '(']
        n += len(w) + sum(len(x.split()) for x in h); c += len(w)
    tot[0] += c; tot[1] += n
    print(f'{d}: {c} of {n} words clean ({c / n:.3f}), {n - c} holes')
print(f'all: {tot[0]} of {tot[1]} ({tot[0] / tot[1]:.3f})')
