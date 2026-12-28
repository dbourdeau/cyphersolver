"""Collate the blind second copy (p2070.txt, p2071.txt, letters.md; not edited) with transcription.txt.

In a route cipher the body words are the ciphertext: a cipher word (a cell of the two grids, not a null or the
commencement word) is sure only if it was sure in the first count, both copies have the same word there and neither
copy doubts it. The first copy (../../transcription.txt) lists no doubts of its own; the six words NOTES.md names
under "Transcription doubts" (rig., both T., or, me, I) were raised after the decode and are treated as doubted by it;
its question on I (token 35) is I or J only.
A doubt of the blind copy (letters.md) makes its word a hole when its alternative is another word or another letter;
three kinds are not counted as doubts on the word, and are listed: I/J (one form in this hand, a convention stated in
reading.md), a capital only (Know/know) and the place of an i-dot (this / thi's).

Run: python collate.py  (writes result_collation.txt beside this file)
"""
import pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent
sys.path.insert(0, str(T))
import replay  # noqa: E402  route of key.json

# first count (reading.md, 28 Dec 2026): the 8 holes by token number
FIRST_HOLES = {12: 'ink (code, printed text)', 18: 'muscle (code, printed text)', 70: 'maxim (code, printed text)',
               6: 'was (probable forces)', 38: 'rig. (probable Sig.)', 21: 'T. (emended L.)', 17: 'or (emended N.)',
               106: 'me (emended M.)'}
FIRST_DOUBTED = {38, 3, 21, 17, 106}   # NOTES "Transcription doubts": rig., both T., or, me (and I, token 35: I/J only)

# blind copy's doubts (letters.md), by token number: (letters.md entry, alternative, counts as a doubt on the word?)
BLIND_DOUBTS = {
    3: ('H4 "T."', 'T / J', True),
    7: ('L1 "G"', 'G / 4', True),
    9: ('L1 "follwing"', 'follwing / following', True),
    11: ('L1 "I"', 'I / J', False),
    12: ('L1 "ink"', 'ink / inh', True),
    17: ('L2 "or"', 'or / n', True),
    21: ('L2 "W. T."', 'T / J', True),
    22: ('L2 "the"', 'the / tre', True),
    30: ('L3 "Capt"', 'C / L', True),
    32: ('L3 "this"', 'this / thi\'s (i-dot)', False),
    38: ('L4 "sig."', 'sig. / rig.', True),
    44: ('L4 "recd"', 'recd / reed', True),
    53: ('L5 "D"', 'D / to', True),
    58: ('L6 "he"', 'he / be', True),
    66: ('L7 "acknowledge"', 'acknowledge / ackmowledge', True),
    71: ('L7 "G"', 'G / 4', True),
    72: ('L7 "Odd"', 'Odd / Odd.', True),
    73: ('L7 "all a"', 'all a / alla', True),
    74: ('L7 "all a"', 'all a / alla', True),
    81: ('L8 "hell"', 'hell / hill', True),
    82: ('L9 "will"', 'will / well', True),
    87: ('L3 "this" (same in L9)', 'this / thi\'s (i-dot)', False),
    88: ('L9 "G I not"', 'G / 4', True),
    89: ('L9 "G I not"', 'I / J', False),
    91: ('L10 "well"', 'well / will', True),
    94: ('L10 "Know"', 'Know / know (capital only)', False),
    106: ('L12 "M"', 'M / me / Mr', True),
    107: ('L12 "are."', 'are. / are', True),
}


def first_tokens():
    return replay.tokens()


def blind_tokens():
    out, never = [], None
    for line in (H / 'p2070.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(H4|L\d+): (.*)$', line)
        if m:
            out.append((m.group(1), m.group(2).split()))
        elif line.startswith('ABOVE L10'):
            never = line.split(':', 1)[1].split()[0]
    toks = []
    for lab, ws in out:
        if lab == 'L10' and never:
            ws = ws[:8] + [never] + ws[8:]          # "caret ^ below, marking insertion after 'the'"
        toks += ws
    return toks


def cells():
    """token number -> (grid, row, column) for the cipher words; nulls are left out."""
    out = {}
    for g, (label, rows, blocks) in enumerate(replay.GRIDS, 1):
        for col, way, a, b, nulls in blocks:
            idx = [i for i in range(a, b + 1) if i not in nulls]
            order = range(rows) if way == 'down' else range(rows - 1, -1, -1)
            for r, i in zip(order, idx):
                out[i] = (g, r + 1, col)
    return out


def norm(w):
    return w.lower()


def main():
    a, b = first_tokens(), blind_tokens()
    assert len(a) == len(b) == 107, (len(a), len(b))
    cell = cells()
    lines, same, differ, case_only = [], 0, [], []
    for i, (x, y) in enumerate(zip(a, b), 1):
        if x == y:
            same += 1
        elif norm(x) == norm(y):
            case_only.append(i)
        else:
            differ.append(i)
    lines.append(f'tokens compared: 107; same: {same}; capital only: {len(case_only)}; differ: {len(differ)}')
    for i in case_only:
        lines.append(f'  capital only: token {i} first {a[i-1]!r} blind {b[i-1]!r} ({"cipher word" if i in cell else "null"})')
    for i in differ:
        lines.append(f'  differ: token {i} first {a[i-1]!r} blind {b[i-1]!r} ({"cipher word" if i in cell else "null"})')
    lines.append(f'blind doubts on body tokens: {len(BLIND_DOUBTS)} tokens '
                 f'({sum(1 for v in BLIND_DOUBTS.values() if v[2])} counted as doubts on the word)')
    sure, rows = 0, []
    for i in sorted(cell):
        why = []
        if i in FIRST_HOLES:
            why.append('first count: ' + FIRST_HOLES[i])
        if i in differ:
            why.append(f'copies differ ({a[i-1]} / {b[i-1]})')
        if i in BLIND_DOUBTS and BLIND_DOUBTS[i][2]:
            why.append('blind doubts ' + BLIND_DOUBTS[i][1])
        if i in FIRST_DOUBTED and i not in FIRST_HOLES:
            why.append('first copy doubted (NOTES)')
        if why:
            new = i not in FIRST_HOLES
            rows.append(f'  token {i:3d} {a[i-1]:12s} grid {cell[i][0]} r{cell[i][1]} c{cell[i][2]}  '
                        f'{"NEW " if new else "    "}{"; ".join(why)}')
        else:
            sure += 1
    n = len(cell)
    lines.append(f'cipher words: {n}; sure by the two-copy rule: {sure} = {sure / n:.3f}; holes: {n - sure}')
    lines += rows
    strict = sure - sum(1 for i, v in BLIND_DOUBTS.items() if not v[2] and i in cell and i not in FIRST_HOLES)
    lines.append(f'literal count (every letters.md entry a hole, I/J, i-dot and capital too): {strict} = {strict / n:.3f}')
    text = '\n'.join(lines) + '\n'
    (H / 'result_collation.txt').write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
