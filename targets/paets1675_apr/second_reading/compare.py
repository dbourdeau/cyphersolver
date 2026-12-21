"""Compare the second reader's figures with transcription_1675-04-10.txt. Run: python compare.py"""
import difflib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {'P': '0197R', 'Q': '0200L', 'R': '0201L', 'S': '0201R'}


def load(path):
    out, cur = {}, None
    for line in open(os.path.join(HERE, path), encoding='utf-8'):
        if line.startswith('@'):
            cur = out.setdefault(line[1:].strip(), [])
        elif line.strip():
            cur.append(re.findall(r'\d+', re.sub(r'<[^>]*>', ' ', line)))
    return out


def ops(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()


first = load('../transcription_1675-04-10.txt')
total = same = 0
for k, lines in load('pages.txt').items():
    a, b = sum(first[PAGES[k]], []), sum(lines, [])
    for op, i, j, q, r in ops(a, b):
        same += (j - i) * (op == 'equal')
        if op != 'equal':
            print(PAGES[k], 'after', a[max(0, i - 3):i], 'first', a[i:j], 'second', b[q:r])
    total += len(a)
print(f'pages: {same} of {total} numbers the same')
where = dict((r[0], (r[1], int(r[2]))) for r in (l.split('\t') for l in open(os.path.join(HERE, 'strips.tsv'), encoding='utf-8').read().split('\n')[1:] if l))
total = same = 0
for k, lines in load('strips.txt').items():
    page, n = where[k][0].zfill(5), where[k][1]
    for b in (l for l in lines if l):
        near = range(max(1, n - 3), min(len(first[page]), n + 4) + 1)
        c = max(near, key=lambda i: difflib.SequenceMatcher(None, first[page][i - 1], b, autojunk=False).ratio() + 1e-4 * (i == n))
        a = first[page][c - 1]
        total += len(a)
        for op, i, j, q, r in ops(a, b):
            same += (j - i) * (op == 'equal')
            if op != 'equal':
                print(page, 'line', c, 'first', a[i:j], 'second', b[q:r])
print(f'strips: {same} of {total} numbers the same (some lines are in two strips)')
