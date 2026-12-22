#!/usr/bin/env python3
"""Reads the telegrams in transcription/ with one fixed rule and enciphers them again.

    python route.py            rewrites decryption/*.txt
    python route.py --check    compares only, and prints the counts

Rule: write the message in lines of six words. Send column 1 upward, 4 downward, 2 upward, 5 downward, 3 upward, 6 downward.
In front stands a word for the size of the grid (key.tsv). After every 12 words of the message comes one check word that means
nothing; D, E, J, M, P, R, S, U to Z, AA and AC to AE have one more at the very end. In July the lines run the other way, but for AE (22 July): telegram J (22 July) follows the same
path with the columns counted from the right (up 6, down 3, up 5, down 2, up 4, down 1), and has a check word after every ten words;
telegrams R to Z and AA to AD (1 to 20 July) have the path of J and a check word after every twelve. Y has three sections, each a grid of its own. Telegrams K, N and O have lines of five words, columns up 5, down 1, up 4, down 2, up 3, and no check words.
Telegram L is in Stager's cipher as Plum prints it: columns up 6, down 1, up 5, down 2, up 4, down 3, and a check word after every six words.
A word in {braces} stands on the sheet but is one too many; it is left out of the grid, the count and the comparison (one word, in U)."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROUTE = [(1, 'up'), (4, 'down'), (2, 'up'), (5, 'down'), (3, 'up'), (6, 'down')]
KEY = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
FORMS = {'J': ([(7 - c, way) for c, way in ROUTE], 10),                 # route and words between two check words; all others: ROUTE, 12
         'K': ([(5, 'up'), (1, 'down'), (4, 'up'), (2, 'down'), (3, 'up')], None),
         'L': ([(6, 'up'), (1, 'down'), (5, 'up'), (2, 'down'), (4, 'up'), (3, 'down')], 6)}
for t in 'R S T U V W X Y Z AA AB AC AD'.split(): FORMS[t] = (FORMS['J'][0], 12)
FORMS['N'] = FORMS['O'] = FORMS['K']
LINES = {k[1]: int(k[2]) for k in KEY if k[0] == 'first word'}
CHECKS = {k[1] for k in KEY if k[0] == 'check word'}
COUNT = {'A': 59, 'B': 39, 'D': 48, 'E': 74, 'F': 65, 'G': 52, 'I': 14, 'J': 133, 'K': 31, 'L': 92, 'M': 47, 'N': 56, 'O': 41, 'P': 34, 'Q': 59, 'U': 145, 'W': 53, 'Y': 396, 'AA': 53, 'AD': 118, 'AE': 27}
# The operator's count: first word, check words and & count, a number word such as Twenty-two counts as two, and in Y the headings of the sections count.
# None is sure on C, H, R, S, T, V, X and AC; the one on Z covers the note above it too, and the one on AB (71) is one less than the words on the sheet.
clean = lambda w: w.strip('[]').strip('~').lower()

def cells(rows, route):
    for col, way in route:
        for r in (range(rows, 0, -1) if way == 'up' else range(1, rows + 1)): yield r, col

def decipher(sent, route=ROUTE, every=12):
    rows, wide = LINES[clean(sent[0])], len(route)
    body = [w for i, w in enumerate(sent[1:], 1) if not every or i % (every + 1)]; checks = [w for i, w in enumerate(sent[1:], 1) if every and i % (every + 1) == 0]
    if len(body) == rows * wide + 1: checks.append(body.pop())
    assert len(body) == rows * wide and all(clean(c) in CHECKS for c in checks), (len(body), rows, checks)
    grid = dict(zip(cells(rows, route), body))
    return [[grid[r, c] for c in range(1, wide + 1)] for r in range(1, rows + 1)], checks

def encipher(grid, first, checks, route=ROUTE, every=12):
    out, ch, body = [first], iter(checks), [grid[r - 1][c - 1] for r, c in cells(len(grid), route)]
    for i, w in enumerate(body, 1):
        out.append(w)
        if every and i % every == 0 and i < len(body): out.append(next(ch))
    return out + list(ch)

if __name__ == '__main__':
    tot = whole = part = 0; ok = True
    for f in sorted((HERE / 'transcription').glob('*.txt')):
        sent = ' '.join(l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#')).split()
        extra = [w for w in sent if w[0] == '{']; sent = [w for w in sent if w[0] != '{']
        form = FORMS.get(f.stem, (ROUTE, 12)); grids = []; back = True; heads = 0
        for s in [p.split() for p in re.split(r'(?:^|\s)=\s', ' '.join(sent)) if p.strip()]:                    # Y: "= Section first" and so on
            if s[0] == 'Section': s = s[2:]; heads += 2
            grid, checks = decipher(s, *form); grids.append(grid); back &= encipher(grid, s[0], checks, *form) == s
        words = [w for grid in grids for row in grid for w in row]
        w = sum(x.startswith('[') and x.endswith(']') for x in words); p = sum('[' in x for x in words) - w
        n = sum(w != '=' for w in sent) + sum('-' in w and clean(w) in LINES for w in sent); op = COUNT.get(f.stem)
        text = f'# Telegram {f.stem}: output of route.py, not edited. {" + ".join(str(len(g)) for g in grids)} lines of {len(grids[0][0])} words, read from left to right.\n' + '\n#\n'.join('\n'.join(' '.join(r) for r in g) for g in grids) + '\n'
        d = HERE / 'decryption' / f.name
        if '--check' in sys.argv: same = d.read_text(encoding='utf-8') == text
        else: d.write_text(text, encoding='utf-8'); same = True
        good = back and same and op in (None, n); ok &= good; tot += len(words); whole += w; part += p
        print(f'{f.stem}: {sum(map(len, grids)):2} lines, {len(words)} words, {w} supplied, {p} partly seen; sent {n}, operator {op or "-"}; '
              f'enciphered again {"= sheet" if back else "DIFFERS"}; file {"same" if same else "DIFFERS"}' + (f'; left out as one word too many: {" ".join(extra)}' if extra else ''))
    norm = lambda t: re.findall('[a-z]+', t.lower().replace('&', ' and '))
    lines = lambda f: ' '.join(l for l in (HERE / f).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    a, b = norm(lines('decryption/M.txt')), norm(lines('contemporary/M_clear.txt')); diff = [x for x in zip(a, b) if x[0] != x[1]]
    ok &= len(a) == len(b) == 42 and diff == [('i', 'j')]
    c, e = norm(lines('decryption/P.txt')), norm(lines('contemporary/P_clear.txt')); ok &= c == e
    print(f'P against the clear copy of the time: {sum(x == y for x, y in zip(c, e))} of {len(c)} words the same')
    print(f'M against the clear copy of the time: {len(a) - len(diff)} of {len(a)} words the same; different: {diff}')
    a = norm(lines('decryption/L.txt'))[6:-6]; b = lines('contemporary/L_clear.txt').replace('17th', 'seventeenth').replace('19th', 'nineteenth').replace('10th', 'tenth').replace("Mack's", 'Macks')
    b = norm(b)[:len(a)]; diff = [x for x in zip(a, b) if x[0] != x[1]]; ok &= diff == [('marks', 'macks')]
    print(f"L against McClellan's own draft, text without address and signature: {len(a) - len(diff)} of {len(a)} words the same; different: {diff}")
    cell = lambda w: (lambda v: 'and' if v == '&' else v)(re.sub(r'\(.*/(.*)\)', r'\1', w.strip()).replace('(?)', '').strip('?').lower())
    for k, due in (('Y', 18), ('Z', 1), ('AA', 0), ('AB', 0)):          # cell by cell; the worksheet of Y runs from right to left and has sections 1 and 2 only
        ws = [[cell(w) for w in l.split('|')][::-1 if k == 'Y' else 1] for l in (HERE / f'contemporary/{k}_worksheet.txt').read_text(encoding='utf-8').splitlines() if '|' in l and l[0] != '#']
        us = [[cell(w) for w in l.split()] for l in (HERE / f'decryption/{k}.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#'][:len(ws)]
        diff = [(x, y) for r, s in zip(us, ws) for x, y in zip(r, s) if x != y]; ok &= len(diff) == due
        print(f'{k} against the worksheet of the time: {6 * len(ws) - len(diff)} of {6 * len(ws)} cells the same' + (f'; telegram and worksheet differ: {diff}' if diff else ''))
    print(f'all: {tot} words, {tot - whole - part} seen whole ({(tot - whole - part) / tot:.3f}), {part} in part, {whole} not seen')
    sys.exit(not ok)
