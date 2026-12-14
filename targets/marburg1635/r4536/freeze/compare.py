"""Frozen comparison: is HStAM 4 d Nr. 1218 image 0248 (DECODE R4536) a copy of the cipher of R4500 (targets/marburg1635)?
usage: python -I compare.py inputs/cipher_R1.txt inputs/cipher_R2.txt inputs/R4500_cipher_tokens_upstream.txt N"""
import sys, re, random
NORM = {'E': 'F', 'G': 'F', 'F2': 'F', 'B': 'F', 'Xi': 'X', 't': 'X', 'Q': 'q', 'M_': 'M', 'm_': 'M', 'U': '0', 'S': 'F'}
def toks(f, upstream=False):
    out = []
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#') or ':' not in ln: continue
        lab, rest = ln.split(':', 1)
        if not re.match(r'\s*(C|L)\d+', lab): continue
        for t in rest.split():
            if t == '/': continue
            t = t.rstrip('?').rstrip('^:').rstrip('^').rstrip('_')
            t = re.sub(r'\[.*', '', t)
            if not t: continue
            if upstream and t == '12': out += ['1', '2']; continue
            t = NORM.get(t, t)
            if re.fullmatch(r'\d\d+', t): out += list(t)
            elif re.fullmatch(r'[0-9TDAWFXqMjs?]', t): out.append(t)
    return out
def identity(a, b):
    """global alignment (match 1, mismatch 0, gap 0): matches / len(b)"""
    n, m = len(a), len(b); prev = [0] * (m + 1)
    for i in range(1, n + 1):
        cur = [0] * (m + 1)
        for j in range(1, m + 1):
            cur[j] = max(prev[j], cur[j-1], prev[j-1] + (1 if a[i-1] == b[j-1] else 0))
        prev = cur
    return prev[m] / m
if __name__ == '__main__':
    r1, r2, up, n = toks(sys.argv[1]), toks(sys.argv[2]), toks(sys.argv[3], True), int(sys.argv[4])
    print(f'tokens: R1 {len(r1)}, R2 {len(r2)}, R4500 upstream {len(up)}')
    for lab, x in (('R1', r1), ('R2', r2)):
        real = identity(x, up); nulls = []
        for s in range(n):
            y = x[:]; random.Random(s).shuffle(y); nulls.append(identity(y, up))
        print(f'{lab} vs R4500: identity {real:.3f}; shuffled max {max(nulls):.3f} mean {sum(nulls)/n:.3f}; PASS={real >= 0.70 and real > max(nulls)}')
