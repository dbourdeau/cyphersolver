"""Align reader A (transcription.txt) and reader B (transcription_b.txt) line by line; keep signs both read alike.
Writes agreed.txt: per line the aligned tokens, '?' where they differ or either reader was unsure.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))

def load(fn):
    out = {}
    for l in open(os.path.join(HERE, fn), encoding='utf8'):
        m = re.match(r'^([rv]\d+[LR]?):(.*)', l)
        if not m: continue
        toks = []
        for t in m.group(2).split():
            if t.startswith('{'): toks.append(('CLEAR', t)); continue
            b = t.split('^')[0]
            if b in ('-', ''): continue
            if b == '∂': b = 'D'
            if b in ('⊙',): b = 'O.'
            if b == '∇': b = 'V'
            sure = not b.startswith('?')
            b = b.lstrip('?') or '?'
            toks.append((b, sure))
        out[m.group(1)] = toks
    return out

def align(a, b):
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = 0 if a[i-1][0] == b[j-1][0] else 1
            D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1, D[i-1][j-1] + c)
    i, j, path = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + (0 if a[i-1][0] == b[j-1][0] else 1):
            path.append((a[i-1], b[j-1])); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            path.append((a[i-1], None)); i -= 1
        else:
            path.append((None, b[j-1])); j -= 1
    return path[::-1]

A, B = load('transcription.txt'), load('transcription_b.txt')
tot = agree = 0
with open(os.path.join(HERE, 'agreed.txt'), 'w', encoding='utf8') as f:
    f.write('# signs read alike by readers A and B (? = disagreement or gap); clear words dropped\n')
    for k in B:
        a = [t for t in A.get(k, []) if t[0] != 'CLEAR']
        b = [t for t in B[k] if t[0] != 'CLEAR']
        row = []
        for x, y in align(a, b):
            if x and y and x[0] == y[0] and x[0] != '?':
                row.append(x[0]); agree += 1
            else:
                row.append('?')
            tot += 1
        f.write('%s: %s\n' % (k, ' '.join(row)))
        print(k, len(a), len(b), sum(1 for t in row if t != '?'))
print('aligned positions', tot, 'agreed', agree, '%.1f%%' % (100 * agree / tot))
