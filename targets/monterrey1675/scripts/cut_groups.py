"""monterrey1675, 26 Dec 2026: the second figure. At the binding many lines end in a group of which only the first figure is left.
For each such place listed in transcription/reread_2026-12-26/cut_places.tsv this script takes the last group of the line from the
prepared file, lists every code of key v6 that begins with the visible figure, and writes out the word each of them would make.
A place is added only if the wanted value is among them and it is the only one that makes a word fitting the sentence (that last
judgement was made by a reader and is written in the table, with the places turned down and why). Five more places are not cut:
there the two readers wavered between the same two signs, the count has a hole, and only one of the two makes a word in the sentence. These words are never in the main count.
Usage (from the target folder): python3 -I scripts/cut_groups.py"""
import importlib.util, re, sys
def mod(n):
    s = importlib.util.spec_from_file_location(n, f'scripts/{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
c = mod('count_keyv6')
R = 'transcription/reread_2026-12-26/'
key = {}
for l in open('verification/key_v6.tsv', encoding='utf-8'):
    k, v = l.rstrip('\n').split('\t')
    if v and not k.endswith("'"): key[k] = v
add = {}; sen = {}; bad = 0
for l in open(R + 'cut_places.tsv', encoding='utf-8'):
    if l.startswith('letter\t'): continue
    d, page, line, fig, before, want, after, word, dec, why = l.rstrip('\n').split('\t')
    g = [r.rstrip('\n').split('\t')[3].split() for r in open(R + d + '_prepared.tsv', encoding='utf-8') if r.startswith(f'{page[:-1]}\t{page[-1]}\t{line}\t')][0]
    if '|' in fig:
        hit = [x for x in fig.split('|') if key.get(x) == want]; ok = sum(set(x.split('|')) <= set(fig.split('|')) for x in g) == 1 and len(hit) == 1
        if dec == 'by the sentence': sen[d] = sen.get(d, 0) + 1; bad += not ok
        print(f'{d} {page} l{line}: doubtful sign {fig} ({" or ".join(key.get(x) or "no value" for x in fig.split("|"))}); {before}[..]{after}; wanted {want} -> {",".join(hit)}; {word}: {dec}. {why}')
        continue
    seen = fig in [x.split('[')[0] for x in g[-1].split('|')]
    cand = {k: v for k, v in key.items() if k.startswith(fig) and (k != fig) and (k.isdigit() if fig.isdigit() else k.isalpha())}
    hit = [k for k, v in cand.items() if v == want]
    ok = seen and bool(hit)
    if dec == 'added':
        add[d] = add.get(d, 0) + 1
        if not ok: bad += 1
    two = {k: v for k, v in cand.items() if len(k) == 2}
    print(f'{d} {page} l{line}: visible "{fig}"{"" if seen else " (NOT the last group of the line)"}; {before}[..]{after}; wanted {want} -> {",".join(hit) or "no such code"}; {word}: {dec}. {why}')
    print(f'     codes that begin so: {len(cand)} ({len(two)} of two signs): ' + ' '.join(f'{k}={v}' for k, v in sorted(two.items())))
res, _ = c.count(); S = sum(r[2] for r in res); N = S + sum(r[3] for r in res); A = sum(add.values()); Z = sum(sen.values())
print()
for label, d, s, h in res:
    a, z = add.get(d, 0), sen.get(d, 0)
    if a or z: print(f'{label} | {s} + {a}{f" + {z}" if z else ""} = {s + a + z} of {s + h} | {(s + a + z) / (s + h):.3f}')
print(f'total with {A} cut groups and {Z} settled by the sentence | {S} + {A} + {Z} = {S + A + Z} of {N} | {(S + A + Z) / N:.3f}   (image alone {S} of {N}, {S / N:.3f})')
if bad: sys.exit(f'{bad} added places do not hold')
