"""Apply the archival key sheet (dudout/key_sheet3.tsv) mechanically to transcription_207.txt and transcription_239.txt
and compare letter by letter with decryption_207.txt / decryption_239.txt (the ciphertext-only reading).
The telegraph has no ñ: cipher ñ (plain u) is sent as n, so cipher n reads t|u, as in the published key.
Run from targets/mundic1912/: python3 dudout/apply_sheet3.py"""
import re, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
inv = {}
for line in open(os.path.join(here, 'key_sheet3.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p, c = line.rstrip('\n').split('\t')
    if len(c) == 1 and c.isalpha(): inv[c] = p
inv['n'] = '(t|u)'  # cipher n = plain t; cipher ñ (plain u) sent without tilde as n

def lines(fn):
    out = []
    for l in open(os.path.join(root, fn), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        tag, txt = l.rstrip('\n').split('\t', 1)
        out.append((tag, txt))
    return out

def dec(txt):
    res = []
    for w in txt.split():
        if w.startswith('='): res.append(w); continue
        res.append(''.join(inv.get(ch, '?' + ch) for ch in w))
    return ' '.join(res)

def letters(s):
    s = re.sub(r'=[^=]*=|\bmundic\b|=', '', s)  # signature left out
    return re.findall(r'\([^)]*\)|[a-zñ?]', s)

def same(x, y):  # a single value inside the published alternative counts as agreement
    if x == y: return True
    alt = lambda z: set(z.strip('()').split('|'))
    return alt(x) <= alt(y) or alt(y) <= alt(x)

tot = agree = 0
for t in ('207', '239'):
    print('== telegram', t)
    ref = dict(lines(f'decryption_{t}.txt'))
    for tag, txt in lines(f'transcription_{t}.txt'):
        d = dec(txt); r = ref.get(tag, '')
        a, b = letters(d), letters(r)
        n = sum(same(x, y) for x, y in zip(a, b)); tot += max(len(a), len(b)); agree += n
        print(f'{tag}\tsheet: {d}\n\tpub:   {r}\t[{n}/{max(len(a), len(b))}]')
print(f'letters agreeing with the published decryption (signature left out): {agree}/{tot}')
