"""Turn every line round and cover it with pieces of the chant (chant.txt). Consonants only; letters of equal sound count as one.
A piece = 3 or more signs in a row that stand in a row in the chant; 2 signs count only at a line's edge or beside a piece (reported apart).
Controls: the same lines unreversed; 2,000 shuffles of the reversed signs.   Usage: python decode.py   writes decryption.txt"""
import os, random
H = os.path.dirname(os.path.abspath(__file__))
SAME = {'ሐ': 'ሀ', 'ኀ': 'ሀ', 'ሠ': 'ሰ', 'ዐ': 'አ', 'ፀ': 'ጸ'}
def base(c):
    b = chr(0x1200 + (ord(c) - 0x1200) // 8 * 8)
    return SAME.get(b, b)
eth = lambda s: [c for c in s if '\u1200' <= c <= '\u135a']
def lines():
    for l in open(os.path.join(H, 'transcription.txt'), encoding='utf8'):
        if l[0] != '#' and l.strip():
            n, t = l.split(' ', 1); yield n, eth(t)
P = eth(''.join(l for l in open(os.path.join(H, 'chant.txt'), encoding='utf8') if l[0] != '#'))
PB = ''.join(map(base, P))
def cover(s, k=3):
    """greedy longest pieces; returns [(start, end, place in chant)]"""
    b = ''.join(map(base, s)); free = [True] * len(b); out = []
    for n in range(len(b), k - 1, -1):
        for i in range(len(b) - n + 1):
            if all(free[i:i + n]) and b[i:i + n] in PB:
                out.append((i, i + n, PB.find(b[i:i + n]))); free[i:i + n] = [False] * n
    return sorted(out)
def total(S, k): return sum(e - i for s in S for i, e, _ in cover(s, k))
if __name__ == '__main__':
    L = list(lines()); rev = [t[::-1] for _, t in L]; fwd = [t for _, t in L]
    N = sum(map(len, rev)); random.seed(1)
    print('signs', N, 'distinct', len({c for s in rev for c in s}), '| chant', len(P))
    out = []
    for (n, _), s in zip(L, rev):
        c = cover(s, 3); r = ''; j = 0
        for i, e, p in c:
            r += ''.join(s[j:i]) + '(' + ''.join(s[i:e]) + '=' + ''.join(P[p:p + e - i]) + '@%d)' % p; j = e
        r += ''.join(s[j:]); out.append(n + ' ' + ''.join(s)); print(n, r)
    open(os.path.join(H, 'decryption.txt'), 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
    for k in (3, 4, 5):
        sh = []
        flat = [c for s in rev for c in s]; cut = [len(s) for s in rev]
        for _ in range(2000 if k > 3 else 1000):
            random.shuffle(flat); q = iter(flat); sh.append(total([[next(q) for _ in range(m)] for m in cut], k))
        print(f'pieces of {k}+: reversed {total(rev, k)} of {N}, unreversed {total(fwd, k)}, shuffled mean {sum(sh)/len(sh):.1f} max {max(sh)}')
