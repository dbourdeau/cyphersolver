#!/usr/bin/python3 -I
"""K2c tools: decode a token transcription with a key, score against a plain text (LCS/len(plain)),
and run permuted-value controls. Usage:
  k2c.py decode KEY CIPHER [lines]
  k2c.py score KEY CIPHER PLAIN [--controls N --seed S]
Key TSV: token<TAB>value<TAB>kind (kind: L = letter/syllable, permuted in controls; C = code, kept).
Lines starting with # ignored. Cipher file: lines 'label<TAB>tokens' (tokens separated by spaces).
Normalisation (both sides): lowercase, accents removed, ñ->n, ç->z, v/u->b, y/j->i, h dropped,
non a-z dropped, then runs of the same letter collapsed to one."""
import sys, random, unicodedata

def load_key(path):
    key, kind = {}, {}
    for line in open(path, encoding='utf-8'):
        if not line.strip() or line.startswith('#'):
            continue
        p = line.rstrip('\n').split('\t')
        if len(p) < 2:
            continue
        key[p[0]] = p[1]
        kind[p[0]] = (p[2] if len(p) > 2 and p[2] else 'L')
    return key, kind

def load_cipher(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if not line.strip() or line.startswith('#'):
            continue
        lab, _, toks = line.rstrip('\n').partition('\t')
        out.append((lab, toks.split()))
    return out

def norm(s):
    s = s.lower().replace('ñ', 'n').replace('ç', 'z')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if 'a' <= c <= 'z')
    s = s.replace('v', 'b').replace('u', 'b').replace('y', 'i').replace('j', 'i').replace('h', '')
    out = []
    for c in s:
        if not out or out[-1] != c:
            out.append(c)
    return ''.join(out)

def decode(key, lines, mark=True):
    res = []
    for lab, toks in lines:
        d = []
        for t in toks:
            if t in key:
                v = key[t]
                d.append('' if v in ('|', ',', '?') else v)
            else:
                d.append('‹%s›' % t if mark else '')
        res.append((lab, d))
    return res

def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for ca in a:
        cur = [0]
        for j, cb in enumerate(b):
            cur.append(prev[j] + 1 if ca == cb else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]

def score(key, lines, plain):
    dec = ''.join(''.join(d) for _, d in decode(key, lines, mark=False))
    a, b = norm(dec), norm(plain)
    return lcs(a, b) / len(b), a, b

def controls(key, kind, lines, plain, n, seed):
    rnd = random.Random(seed)
    perm_tokens = [t for t in key if kind[t] == 'L']
    vals = [key[t] for t in perm_tokens]
    out = []
    for _ in range(n):
        v = vals[:]
        rnd.shuffle(v)
        k2 = dict(key)
        k2.update(zip(perm_tokens, v))
        out.append(score(k2, lines, plain)[0])
    return sorted(out)

def read_plain(path):
    return ' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#'))

if __name__ == '__main__':
    cmd = sys.argv[1]
    key, kind = load_key(sys.argv[2])
    lines = load_cipher(sys.argv[3])
    if cmd == 'decode':
        for lab, d in decode(key, lines):
            print(lab + '\t' + ' '.join(d))
        unk = sorted({t for _, ts in lines for t in ts if t not in key})
        print('# unknown tokens:', ' '.join(unk))
    elif cmd == 'score':
        plain = read_plain(sys.argv[4])
        n = int(sys.argv[sys.argv.index('--controls') + 1]) if '--controls' in sys.argv else 0
        seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 0
        s, a, b = score(key, lines, plain)
        print('decoded_norm:', a)
        print('plain_norm:  ', b)
        print('n_tokens', sum(len(t) for _, t in lines), 'plain_len', len(b))
        print('score %.3f' % s)
        if n:
            c = controls(key, kind, lines, plain, n, seed)
            med = c[len(c) // 2]; p99 = c[int(0.99 * (len(c) - 1))]
            print('controls n=%d seed=%d median %.3f p99 %.3f max %.3f' % (n, seed, med, p99, c[-1]))
            ok = s >= 0.85 and s >= c[-1] + 0.30
            print('PASS' if ok else 'FAIL', '(criterion: S >= 0.85 and S >= max control + 0.30)')
