"""key.tsv (built from the letter of 18 Feb 1742 only) applied to the later letter on f. 83, beside its period decipherment."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H)
key = {l.split('\t')[0]: l.split('\t')[1] for l in open(T + '/key.tsv', encoding='utf-8') if l[0].isdigit()}
n = kn = 0; new = set()
for l in open(T + '/key_source/later_letter_f83.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    k, c, g = l.rstrip('\n').split('\t'); out = []
    for t in re.sub(r'\[[^\]]*\]', '', c).split():
        if '?' in t: out.append(t); continue
        n += 1; kn += t in key; out.append(key.get(t, f'<{t}>'))
        if t not in key: new.add(t)
    print(f"{k:7} {'.'.join(out):48} | {g}")
print(f'{n} whole numbers, {kn} with a value in the February letter; without: {", ".join(sorted(new, key=int))}')
