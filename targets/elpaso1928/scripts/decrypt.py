"""Apply key.tsv to transcription.txt, check that every reading follows from it, count words.
python3 scripts/decrypt.py          print the counts
python3 scripts/decrypt.py --write  also write texts/*_decryption.txt
A cipher word is clean when the key gives it as read. {key output/reading} in a reading is a hole; so is {.../?}."""
import pathlib, re, sys
T = pathlib.Path(__file__).resolve().parent.parent
KEY, USE = {}, {}
for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#use'): _, q, k = l.split('\t'); USE[q] = k
    elif l and l[0] != '#': k, g, p, _ = l.split('\t'); KEY.setdefault(k, {})[g] = p
A30 = 'a b c ch d e f g h i j k l ll m n ñ o p q r rr s t u v w x y z'.split()
def dec(q, gs):
    k = KEY[USE[q]]; out = []; n = 0
    for g in gs:
        if g[0] == '@': n = int(g[1:]); continue            # the typist's count jumps to this place of the period
        if g[0] == '(': out.append(g.lower()); continue     # typed in clear inside the run
        if 'shift1' in k: out.append(A30[(A30.index(g) - int(k[f'shift{n % 7 + 1}'])) % 30] if g in A30 else '·'); n += 1
        else: out.append(k.get(g, '·'))
    return ''.join(out)
runs = {}
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#': q, r, g = l.split('\t')[:3]; runs.setdefault(q, []).append((r, g.split('-')))
tot = [0, 0]
for q, rr in runs.items():
    f = T / f'texts/{q}_reading.md'; D = [(r, dec(q, g)) for r, g in rr]
    if '--write' in sys.argv: (T / f'texts/{q}_decryption.txt').write_text(f'# {q}: raw output of key.tsv. · = no value.\n' + ''.join(f'{r}\t{d}\n' for r, d in D), encoding='utf-8')
    if not f.exists(): print(q, 'key source, not counted:', len(rr), 'runs'); continue
    read = dict(re.findall(r'^\| (p\S+) \|.*?⟦(.*?)⟧', f.read_text(encoding='utf-8'), re.M)); n = c = 0
    for r, d in D:
        s = read[r]; assert re.sub(r'\{([^/}]*)/[^}]*\}', r'\1', s).replace(' ', '') == d, (q, r, s, d)
        for m in re.findall(r'\{[^/}]*/([^}]*)\}', s): n += 1 if m[0] in '(?' else len(m.split())
        w = [x for x in re.sub(r'\S*\{[^}]*\}\S*', ' ', s).split() if x[0] != '(']; n += len(w); c += len(w)
    tot[0] += c; tot[1] += n
    G = [g for _, gs in rr for g in gs if g[0] not in '@(']
    print(f'{q}: {c} of {n} words clean ({c / n:.3f}); {len(G)} signs, {len(set(G))} distinct, key {USE[q]}')
print(f'all: {tot[0]} of {tot[1]} ({tot[0] / tot[1]:.3f})')
