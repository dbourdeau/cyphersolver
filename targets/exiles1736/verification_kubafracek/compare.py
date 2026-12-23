#!/usr/bin/env python3
"""Compare blind_transcription.txt with ../transcription.txt, sign by sign and division by division.

Signs are the numbers. A division is the mark between two signs of one line: "." (same word) or "-" (word end).
Damage marks "~", the letter's own question marks "{q}" and clear text are left out of the sign count.
Standard library only; prints to stdout, writes nothing.  python compare.py
"""
import difflib, pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = pathlib.Path(__file__).resolve().parent

def parse(text):
    """-> (signs, marks): marks[i] is the division after signs[i]; None at line end or beside clear text."""
    signs, marks = [], []
    for seg in re.split(r'[|]', text):
        seg = seg.replace('~', '').replace('{q}', '?')
        toks = list(re.finditer(r'\d+', seg))
        for a, b in zip(toks, toks[1:] + [None]):
            signs.append(a.group())
            if b is None:
                marks.append(None)
            else:
                between = seg[a.end():b.start()]
                marks.append('?' if '?' in between else '-' if '-' in between else '.')
    return signs, marks

def load_blind():
    d = {}
    for l in (HERE / 'blind_transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            k, v = l.split('\t')
            p, n = re.match(r'P(\d)\.(\d+)$', k).groups()
            d[(int(p), int(n))] = parse(v)
    return d

def load_main():
    d = {}
    for l in (HERE.parent / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'p(\d)\.(\d+) (.*)', l)
        if m:
            s = parse(re.sub(r'<<.*?>>|\[.*?\]|/', '|', m[3]))
            if s[0]:
                d[(int(m[1]), int(m[2]))] = s
    return d

def main():
    A, B = load_blind(), load_main()
    print('lines only in blind:', sorted(set(A) - set(B)), ' only in transcription.txt:', sorted(set(B) - set(A)))
    na = nb = same = div = divsame = 0
    pages = {}
    sd, dd = [], []
    for k in sorted(set(A) & set(B)):
        (a, am), (b, bm) = A[k], B[k]
        na += len(a); nb += len(b)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        eq = sum(m.size for m in sm.get_matching_blocks())
        same += eq
        p = pages.setdefault(k[0], [0, 0]); p[0] += len(a); p[1] += eq
        for op, i, j, x, y in sm.get_opcodes():
            if op != 'equal':
                sd.append((k, i + 1, a[i:j], b[x:y]))
        if a == b:
            for i, (x, y) in enumerate(zip(am, bm)):
                if x in ('.', '-') and y in ('.', '-'):
                    div += 1; divsame += x == y
                    if x != y:
                        dd.append((k, i + 1, '.'.join(a[max(0, i-1):i+1]) + x + '.'.join(a[i+1:i+3]), y))
    print(f'signs: blind {na}, transcription.txt {nb}, equal {same}')
    for p, (n, e) in pages.items():
        print(f'  page {p}: {e} of {n}')
    print('sign differences:', len(sd))
    for k, i, a, b in sd:
        print(f'  p{k[0]}.{k[1]:02d} sign {i}: blind {a} / file {b}')
    print(f'word divisions compared {div}, equal {divsame}, different {len(dd)}')
    for k, i, c, y in dd:
        print(f'  p{k[0]}.{k[1]:02d} after sign {i}: blind {c} / file has "{y}"')

main()
