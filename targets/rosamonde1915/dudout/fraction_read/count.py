"""Strict word count for outcome.fraction_read, by RULE.md. Usage, from targets/rosamonde1915: python3 -I dudout/fraction_read/count.py"""
import math, re
WORD = re.compile(r'[^\W\d_]+')
CLEAR = {'happy', 'inuzuka', 'iron', 'trunk', 'know', 'own', 'rosamonde', 'porthos', 'hata'}


def words(text):
    """[(letters, marked)] in order; '' = an unread mark."""
    text = re.sub(r'\([^)]*\)', ' ', text.replace('*', ''))
    text = re.sub(r'\{([^}]*)\}', lambda m: ' '.join('{' + w + '}' for w in m.group(1).split()), text)
    text = re.sub(r"('s)\b", 's', text.replace("'[t]", '[t]').replace("n't", 'nt').replace("'ll", 'll'))
    out = []
    for t in text.replace('‹…›', ' … ').replace('…', ' … ').split():
        if t == '…':
            out.append(('', True)); continue
        w = ''.join(WORD.findall(t)).lower()
        if w:
            out.append((w, bool(re.search(r'[\[\]{}]', t))))
    return out


def given(ws, stream):
    """For each word, whether the decode gives every letter, on the best monotone alignment of the letters."""
    a = ''.join(w for w, _ in ws)
    n, m = len(a), len(stream)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if not i or not j:
                D[i][j] = i + j; continue
            D[i][j] = min(D[i-1][j-1] + (a[i-1] != stream[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    ok, i, j = [False] * n, n, m
    while i and j:
        if D[i][j] == D[i-1][j-1] + (a[i-1] != stream[j-1]):
            ok[i-1] = a[i-1] == stream[j-1]; i -= 1; j -= 1
        elif D[i][j] == D[i-1][j] + 1:
            i -= 1
        else:
            j -= 1
    res, p = [], 0
    for w, _ in ws:
        res.append(all(ok[p:p + len(w)])); p += len(w)
    return res


def plain(path):
    """decode blocks of texts/check_*.txt, one per comment header"""
    out, cur = [], ''
    for l in open(path, encoding='utf-8'):
        if l.startswith('#'):
            if cur: out.append(cur); cur = ''
        else:
            cur += re.sub(r'\s', '', l)
    return out + [cur] if cur else out


def arrows(path):
    out, cur = {}, None
    for l in open(path, encoding='utf-8'):
        if l.startswith('## '):
            cur = l[3:].split('|')[0].strip(); out[cur] = ''
        elif '->' in l and cur:
            out[cur] += l.split('->')[1].strip()
    return out


dec = {}
dec['20 Feb 1915'], dec['26 Feb 1915'], dec['7 Jul 1915'] = plain('texts/check_decryption.txt')
dec['9 Mar 1915'], = plain('texts/check_9mar1915.txt')
m16 = arrows('dudout/decryption.txt')
dec.update(zip(('1 May 1916', '4 May 1916', '8 May 1916', '10 May 1916', '11 May 1916', '12 May 1916', '13 May 1916'),
               (m16[k] for k in ('ros01', 'ros02', 'ros03', 'ros04', 'ros05', 'ros06', 'ros08'))))
s3 = arrows('dudout/00304/decryption.txt')
texts = []
for l in open('texts/readings_dudout.md', encoding='utf-8'):
    c = [x.strip() for x in l.split('|')]
    if len(c) == 5 and re.match(r'\d+ \w+ 191\d$', c[1]):
        texts.append((c[1], c[3], dec.get(c[1])))
blk = re.split(r'^## ', open('dudout/00304/reading.md', encoding='utf-8').read(), flags=re.M)
for b in blk:
    if b.startswith('00304 sheet'):
        k = b.split('|')[0].strip()
        texts.append((k, b.split('\n', 1)[1], s3[k]))
T = [0, 0, 0]
for name, body, d in texts:
    ws = words(body)
    g = given(ws, d) if d else [True] * len(ws)
    n = marks = sure = 0
    for (w, mk), ok in zip(ws, g):
        if w in CLEAR or w == 'inuzukas':
            continue
        n += 3 if (not w and name == '9 Mar 1915') else 1
        marks += not mk
        sure += (not mk) and ok
    T = [T[0] + sure, T[1] + marks, T[2] + n]
    print(f'{name:14} {sure:3}/{n:<3} marks alone {marks:3}/{n:<3} {"decode" if d else "marks only"}')
print(f'total          {T[0]}/{T[2]} = {math.floor(1000 * T[0] / T[2]) / 1000:.3f} (truncated); marks alone {T[1]}/{T[2]} = {math.floor(1000 * T[1] / T[2]) / 1000:.3f}')
