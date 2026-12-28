"""Three-way collation of the telegram (Ball State DMR LSTACivWar 2070) and its docket (2071), ammen1864.

Copies:
  A  the first copy, ../../transcription.txt (3 Nov 2026, the AI agent Brice Dudout ran for this sheet; frozen before
     any calculation). Its doubts: the words NOTES.md names under "Transcription doubts" (rig., both T., or, me),
     raised after the decode; as in ../blind_copy_2026-12-28/collate.py.
  B  the blind second copy, ../blind_copy_2026-12-28/ (28 Dec 2026; an AI agent with no repository access and no key).
     Its doubts: BLIND_DOUBTS of ../blind_copy_2026-12-28/collate.py (from its letters.md), unchanged.
  C  the blind third copy, the files beside this script (p2070.txt, p2071.txt, letters.md, README.txt), made on
     28 Dec 2026 from the Ball State IIIF images by an AI agent with no repository access, no key and no sight of A
     or B. Those files are not edited. Its doubts: C_DOUBTS below, one per entry of its letters.md.

Alignment: all three copies give the body in the same 13 lines and 107 words (with the interlinear null), so the
alignment is word by word; the script asserts that the three copies have 107 words.

Rule (maintainer decision of 28 Dec 2026, NOTES.md): a place where A and B agree and neither doubts is settled; C
cannot unsettle it (two of three still agree undoubted). A place where A and B differ, or where either doubts, is
settled only when C reads it undoubted and agrees with an undoubted reading of A or of B, so that two of the three
copies agree undoubted; otherwise it stays a hole. A cipher word is sure when it was sure in the first count (not a
code word, a probable or an emended word) and its place is settled with A's word (the word the reading uses).

Words are compared without regard to capitals. A doubt on a word is one whose alternative is another word or another
letter; as in collate.py, I/J (one form in this hand), the place of an i-dot and a capital only are not doubts on the
word. In C, an alternative that differs only by a full stop (Capt / Capt., sig. / sig, hell / hell.) or a "+" / "&"
(the same sign) is not a doubt on the word either; --strict counts the stop-only ones as doubts.

python3 -I collate3.py [--strict]   (writes result_collation3.txt, or result_collation3_strict.txt, beside this file)
"""
import importlib.util, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('collate2', H.parent / 'blind_copy_2026-12-28' / 'collate.py')
C2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C2)
STRICT = '--strict' in sys.argv

# C's doubts (letters.md beside this file), by token number: (letters.md entry, alternative, kind)
# kind: 'word' = a doubt on the word; 'stop' = a full stop only; 'none' = not a doubt on the word (I/J, i-dot, sign)
C_DOUBTS = {
    3: ('L1 w4 "T.r"', 'T.r / S.r / T.', 'word'),
    4: ('L1 w5 "+"', '+ / &', 'none'),
    7: ('L2 w2 "G"', 'G / y / 4', 'word'),
    11: ('L2 w6 "I"', 'I / J', 'none'),
    12: ('L2 w7 "ink"', 'ink / irk', 'word'),
    17: ('L3 w2 "or"', 'or / n / w', 'word'),
    20: ('L3 w5 "W."', 'W. / M.', 'word'),
    21: ('L3 w6 "T."', 'T. / S.', 'word'),
    22: ('L3 w7 "the"', 'the / tre', 'word'),
    23: ('L3 w8 "his"', 'his / hes', 'word'),
    25: ('L3 w10 "twenty"', 'twenty / twenty, / twentz', 'word'),
    30: ('L4 w5 "Capt"', 'Capt / Capt.', 'stop'),
    31: ('L4 w6 "Genl."', 'Genl. / Gent.', 'word'),
    32: ('L4 w7 "this"', "this / thi's (i-dot)", 'none'),
    38: ('L5 w4 "sig."', 'sig. / sig', 'stop'),
    44: ('L5 w9 "recd"', 'recd / reed / recol', 'word'),
    47: ('L6 w2 "Sept"', 'Sept / Lept', 'word'),
    53: ('L6 w10 "D"', 'D / ?', 'word'),
    55: ('L7 w1 "quiet"', 'quiet / quick', 'word'),
    58: ('L7 w4 "he"', 'he / be', 'word'),
    65: ('L7 w10 "to"', 'to / lo', 'word'),
    66: ('L8 w1 "acknowledge"', 'acknowledge (written ackrnvledge)', 'word'),
    71: ('L8 w5 "G"', 'G / y / 4', 'word'),
    72: ('L8 w6 "Odd"', 'Odd / Idd', 'word'),
    73: ('L8 w7-8 "all a"', 'all a / alla', 'word'),
    74: ('L8 w7-8 "all a"', 'all a / alla', 'word'),
    81: ('L9 w8 "hell"', 'hell / hell.', 'stop'),
    85: ('L10 w4 "Genl"', 'Genl / Gent', 'word'),
    87: ('L10 w6 "this"', "this / thi's (i-dot)", 'none'),
    88: ('L10 w7 "G"', 'G / y / 4', 'word'),
    89: ('L10 w8 "I"', 'I / J', 'none'),
    91: ('L11 w1 "well"', 'well / will', 'word'),
    94: ('L11 w4 "Know"', 'Know / Knew', 'word'),
    99: ('L11 interlinear "never"', 'never / newer', 'word'),
    105: ('L12 w6 "Cypher"', 'Cypher / Cyphers', 'word'),
    106: ('L13 w1 "M"', 'M / m / Mr', 'word'),
}


def c_tokens():
    lines, never = [], None
    for line in (H / 'p2070.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(L\d+): (.*)$', line)
        if m:
            lines.append((m.group(1), m.group(2).split()))
        elif line.startswith('ABOVE L11'):
            never = line.split(':', 1)[1].split()[0]
    toks = []
    for lab, ws in lines:
        if lab == 'L11' and never:
            ws = ws + [never]          # "caret ^ after 'the', 'never' written above at line end" (the 8th and last word)
        toks += ws
    return toks


def norm(w):
    return w.lower()


def doubted_a(i):
    return i in C2.FIRST_DOUBTED


def doubted_b(i):
    return i in C2.BLIND_DOUBTS and C2.BLIND_DOUBTS[i][2]


def doubted_c(i):
    if i not in C_DOUBTS:
        return False
    kind = C_DOUBTS[i][2]
    return kind == 'word' or (STRICT and kind == 'stop')


def place(i, a, b, c):
    """-> (state, value, note); state in agree3 / settled / unsettled."""
    da, db, dc = doubted_a(i), doubted_b(i), doubted_c(i)
    if norm(a) == norm(b) and not da and not db:
        if norm(c) == norm(a) and not dc:
            return 'agree3', a, ''
        if norm(c) != norm(a):
            return 'settled', a, f'A and B agree undoubted; C differs ({c!r})' + (' and doubts' if dc else '')
        return 'settled', a, f'A and B agree undoubted; C doubts ({C_DOUBTS[i][1]})'
    if not dc:
        for name, w, d in (('A', a, da), ('B', b, db)):
            if norm(c) == norm(w) and not d:
                return 'settled', w, f'A {a!r}{" (doubted)" * da} / B {b!r}{" (doubted)" * db}; C {c!r} undoubted agrees with {name}'
    why = [f'A {a!r}' + ' (doubted)' * da, f'B {b!r}' + (' (doubted %s)' % C2.BLIND_DOUBTS[i][1] if db else ''),
           f'C {c!r}' + (' (doubted %s)' % C_DOUBTS[i][1] if dc else '')]
    return 'unsettled', None, '; '.join(why)


HEAD = [  # (place, A, B, C) outside the count, as each copy writes it
    ('H1 date', "Knoxville, Sept. 29 '64", 'Knoxville, Sept. 29" 64', 'Knoxville, Sept. 29th 64'),
    ('H2', 'Brig Gen Ammen', 'Brig Gen Ammen', 'Brig Gen Ammen'),
    ('H3', 'Comdg Dist. E. Tenn.', 'Comdg Dist. E. Tenn:', 'Comdg Dist. E. Tenn:'),
    ('Foot', '54', '54', '54'),
    ('Docket 1', "Knoxville Sept 29 '64", 'Knoxville Sep 29" 64', 'Knoxville Sep. 29" 64'),
    ('Docket 2', 'No signature', 'No Signature', 'No Signature'),
    ('Docket 3-4', 'To Brig Gen Ammen', 'to / Brig Gen Ammen', 'to / Brig Gen Ammen'),
    ('Docket 5', 'Dispatch in cypher', 'Dispatch in cypher', 'Dispatch in cypher'),
]


def main():
    A, B, C = C2.first_tokens(), C2.blind_tokens(), c_tokens()
    assert len(A) == len(B) == len(C) == 107, (len(A), len(B), len(C))
    cell = C2.cells()
    out = ['three-way collation, ammen1864 (A first copy, B blind second copy, C blind third copy)'
           + (' [--strict: stop-only doubts of C counted]' if STRICT else '')]
    diffs = [(i, a, b, c) for i, (a, b, c) in enumerate(zip(A, B, C), 1) if not (norm(a) == norm(b) == norm(c))]
    out.append(f'body tokens: 107; the same in all three (capitals aside): {107 - len(diffs)}; differ somewhere: {len(diffs)}')
    for i, a, b, c in diffs:
        out.append(f'  token {i:3d} A {a!r:13} B {b!r:13} C {c!r:13} ({"cipher word" if i in cell else "null"})')
    states = {}
    for i in range(1, 108):
        states[i] = place(i, A[i - 1], B[i - 1], C[i - 1])
    for kind in ('agree3', 'settled', 'unsettled'):
        allp = [i for i in states if states[i][0] == kind]
        cw = [i for i in allp if i in cell]
        out.append(f'{kind}: {len(allp)} places ({len(cw)} cipher words, {len(allp) - len(cw)} nulls)')
    out.append('settled 2-of-3 places:')
    for i in sorted(states):
        if states[i][0] == 'settled':
            out.append(f'  token {i:3d} {A[i-1]:12s} {"cipher" if i in cell else "null  "}  {states[i][2]}')
    out.append('unsettled places:')
    for i in sorted(states):
        if states[i][0] == 'unsettled':
            out.append(f'  token {i:3d} {A[i-1]:12s} {"cipher" if i in cell else "null  "}  {states[i][2]}')
    # the count
    old_two_copy = set()
    for i in cell:
        if i in C2.FIRST_HOLES or (norm(A[i-1]) != norm(B[i-1])) or doubted_b(i) or (doubted_a(i)):
            old_two_copy.add(i)
    sure, holes = 0, []
    for i in sorted(cell):
        st, val, note = states[i]
        why = []
        if i in C2.FIRST_HOLES:
            why.append('first count: ' + C2.FIRST_HOLES[i])
        if st == 'unsettled':
            why.append('unsettled: ' + note)
        elif val is not None and norm(val) != norm(A[i - 1]):
            why.append(f'settled as {val!r}, not the first copy\'s word')
        if why:
            holes.append(f'  token {i:3d} {A[i-1]:12s} grid {cell[i][0]} r{cell[i][1]} c{cell[i][2]}  ' + '; '.join(why))
        else:
            sure += 1
    n = len(cell)
    moved = sorted(i for i in old_two_copy if i not in C2.FIRST_HOLES and states[i][0] != 'unsettled')
    out.append(f'cipher words: {n}; sure by the two-of-three rule: {sure} = {sure / n:.3f}; holes: {n - sure}')
    out.append(f'copy holes of the two-copy count now settled (hole -> sure): {len(moved)}: '
               + ', '.join(f'{i} {A[i-1]}' for i in moved))
    c_only = sorted(i for i in cell if states[i][0] == 'settled' and states[i][2].startswith('A and B agree'))
    out.append(f'cipher words where only C differs or doubts (A and B agree undoubted; stay sure): {len(c_only)}: '
               + ', '.join(f'{i} {A[i-1]}' for i in c_only))
    out.append('holes:')
    out += holes
    out.append('heading, foot and docket (outside the count):')
    for p, a, b, c in HEAD:
        same = 'same' if a == b == c else ('B = C' if b == c else ('A = C' if a == c else ('A = B' if a == b else 'all differ')))
        out.append(f'  {p:11s} A {a!r} | B {b!r} | C {c!r}  [{same}]')
    text = '\n'.join(out) + '\n'
    (H / ('result_collation3_strict.txt' if STRICT else 'result_collation3.txt')).write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
