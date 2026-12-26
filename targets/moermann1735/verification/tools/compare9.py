"""Splits copy A into columns and lists the differences with copy B (numbers with strokes, words above the numbers, clear words).
Usage: python3 -I -B compare9.py COPIES_DIR"""
import difflib, os, re, sys, unicodedata
D = sys.argv[1]
parts = re.split(r'^@(\w+)\n', open(f'{D}/A-all.txt', encoding='utf-8').read(), flags=re.M)[1:]


def toks(t):
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('#'))
    while re.search(r'\[x:[^\[\]]*\]', t):
        t = re.sub(r'\[x:[^\[\]]*\]', ' ', t)
    t = t.replace('[x]', ' ').replace('[ins:', ' ').replace('(?)', '').replace('[:*', ' [* ').replace(':]', ' *] ')
    t = re.sub(r'(?<!\*)\]', ' ', t)
    t = re.sub(r'\b([JbeuaO])\.\s+(?=\d)', r'\1.', t)
    out = []
    for m in re.finditer(r'«[^»]*»|(\{[^}]*\})|[^\s{]+', t):
        s = m[0]
        if s[0] in '«{':
            s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
            s = re.sub('[^a-z0-9]+', '', s.replace('j', 'i').replace('y', 'i'))
            if s:
                out.append(('"' if m[0][0] == '«' else '{') + s)
        else:
            out.append(s.upper().rstrip('.;,'))
    return out


n = d = 0
for name, body in zip(parts[::2], parts[1::2]):
    p = f'{D}/A-253-{name}.txt'
    if not os.path.exists(p):
        open(p, 'w', encoding='utf-8').write(body)
    a, b = toks(body), toks(open(f'{D}/B-253-{name}.txt', encoding='utf-8').read())
    n += sum(x[0] not in '"{[*' for x in a)
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if op != 'equal':
            d += 1
            print(name, op, 'A', a[max(0, i-1):i], '>>', a[i:j], '| B', b[k:l])
print('numbers in A', n, 'differences', d)
