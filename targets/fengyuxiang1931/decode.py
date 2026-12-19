"""fengyuxiang1931: replay the six worked examples of 馮玉祥密電譯法 (Chai Zhijian's report, 14 Jan 1931).

    python decode.py              plants, controls and the replay; writes decryption.tsv
    python decode.py --pre        plants and controls only (run before the freeze, to set the bound)

Each example's code is decoded with the specimen grid of transcription.txt and the rules of key.json; the marks
(一反, 二反, 三反) are undone in reverse order. Controls relabel the rows and columns of every grid at random.
"""
import os, random, sys

H = os.path.dirname(os.path.abspath(__file__))


def load():
    grids, ex = {}, []
    for line in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        p = [x.strip() for x in line.split('|')]
        if line.startswith('GRID '):
            page = p[0].split()[1]
            cols = p[1].split()[1:]
            rows = p[2].split()[1:]
            cells = {}
            for part in p[3:]:
                lab, chars = part.split(':')
                for c, ch in zip(cols, chars.split()):
                    cells[ch] = (lab.strip(), c)
            grids[page] = {'cols': cols, 'rows': rows, 'cells': cells}
        elif line.startswith('EX '):
            marks = [] if p[3].split()[1:] == ['-'] else p[3].split()[1:]
            ex.append({'n': p[0].split()[1], 'grid': p[2].split()[1], 'marks': marks,
                       'char': p[4].split()[1], 'code': p[5].split()[1]})
    return grids, ex


def encode(ch, grid, page, marks):
    row, col = grid['cells'][ch]
    s = page + col + row
    for m in marks:
        if m == '一反':
            s = page + row + col
        elif m == '二反':
            s = s[1] + s[0] + s[2:]
        elif m == '三反':
            s = s[2] + s[0] + s[1] + s[3:]
    return s


def decode(code, grid, page, marks):
    s = code
    for m in reversed(marks):
        if m == '三反':
            s = s[1] + s[2] + s[0] + s[3:]
        elif m == '二反':
            s = s[1] + s[0] + s[2:]
    first, second = s[2], s[3]
    col, row = (second, first) if '一反' in marks else (first, second)
    if s[:2] != page:
        return None
    for ch, (r, c) in grid['cells'].items():
        if (r, c) == (row, col):
            return ch
    return None


def relabel(grid, rnd):
    cols, rows = grid['cols'][:], grid['rows'][:]
    rnd.shuffle(cols)
    rnd.shuffle(rows)
    cm = dict(zip(grid['cols'], cols))
    rm = dict(zip(grid['rows'], rows))
    return {'cols': cols, 'rows': rows, 'cells': {ch: (rm[r], cm[c]) for ch, (r, c) in grid['cells'].items()}}


def score(grids, ex):
    return sum(decode(e['code'], grids[e['grid']], e['grid'], e['marks']) == e['char'] for e in ex)


def plants(grids):
    rnd = random.Random(1931)
    ok = n = 0
    for _ in range(500):
        page = rnd.choice(sorted(grids))
        ch = rnd.choice(sorted(grids[page]['cells']))
        marks = rnd.choice([[], ['一反'], ['二反'], ['三反'], ['一反', '二反'], ['一反', '三反']])
        n += 1
        ok += decode(encode(ch, grids[page], page, marks), grids[page], page, marks) == ch
    return ok, n


def controls(grids, ex):
    rnd = random.Random(1931)
    return [score({k: relabel(g, rnd) for k, g in grids.items()}, ex) for _ in range(1000)]


def main():
    grids, ex = load()
    ok, n = plants(grids)
    c = controls(grids, ex)
    print(f'plants: {ok}/{n} decoded back')
    print(f'controls: best {max(c)}/{len(ex)}, counts ' + str({k: c.count(k) for k in sorted(set(c))}))
    if '--pre' in sys.argv:
        return 0
    rows = []
    for e in ex:
        got = decode(e['code'], grids[e['grid']], e['grid'], e['marks'])
        enc = encode(e['char'], grids[e['grid']], e['grid'], e['marks'])
        rows.append((e, got, enc))
    with open(os.path.join(H, 'decryption.tsv'), 'w', encoding='utf-8') as f:
        f.write('example\tgrid\tmarks\tcode\tdecoded\tencoded_from_char\tchar_on_image\n')
        for e, got, enc in rows:
            f.write('\t'.join([e['n'], e['grid'], ' '.join(e['marks']) or '-', e['code'], got or '?', enc, e['char']]) + '\n')
    real = sum(got == e['char'] for e, got, _ in rows)
    encs = sum(enc == e['code'] for e, _, enc in rows)
    print(f'real key: decoded {real}/{len(ex)}, re-encoded {encs}/{len(ex)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
