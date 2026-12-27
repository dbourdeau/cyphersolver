"""Apply key.tsv to cipher_tokens.txt, nothing corrected, and count the words of reading.md. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, count the words, test the key against the frames"""
import pathlib, random, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
rows, line = [], None
for l in (H / 'cipher_tokens.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#'): line = l[2:]
    elif l.strip(): rows.append((line, l.split()))
text = '# Output of the key, sign by sign, not corrected. ? = no value; co|ce = one sign with two values.\n' + ''.join(
    f"{n}\t{'-'.join(K[s] for s in t)}\n" for n, t in rows)
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if c.isalpha() or c in '?').replace('v', 'u').replace('j', 'i')
# The words in brackets of reading.md must follow from the signs in order. [..] = two signs without a value.
body = (H / 'reading.md').read_text(encoding='utf-8').split('\n---\n')[1]
words = [w for run in re.findall('⟦(.*?)⟧', body, re.S) for w in run.split()]
words = [w for w in ' '.join(words).split() if norm(w) or '[' in w]
signs = [(n, s) for n, t in rows for s in t]; i = exact = 0; holes = []
for w in words:
    want = norm(w.replace('[..]', '??').replace('[s]', '')); got = ''; ok = '[' not in w
    while len(got) < len(want):
        n, s = signs[i]; v = K[s]; i += 1
        if '|' in v:
            v, other = v.split('|')
            if not want.startswith(got + norm(v)): v, ok = other, False
        got += norm(v)
    assert got == want, (w, want, got)
    exact += ok
    if not ok: holes.append(w)
assert i == len(signs)
print(f'{len(words)} cipher words, {exact} letter by letter from the key ({exact / len(words):.1%}); not: {holes}')
cell = dict(BR='ab', U='cd', BL='ef', D='ghij', SQ='lm', C='no', TR='pq', PI='rs', TL='tuvxyz')
ty = [s for s in K if K[s] != '?']; val = [K[s] for s in ty]
hit = lambda v: sum(x[0] in cell[s.split('_')[0]] for s, x in zip(ty, v))
rng = random.Random(1); r = []
for _ in range(10000):
    v = val[:]; rng.shuffle(v); r.append(hit(v))
print(f'values in the letter cell of their frame: {hit(val)} of {len(ty)}; shuffled: mean {sum(r) / len(r):.1f}, best {max(r)}')
sys.exit(not same)
