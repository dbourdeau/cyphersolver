"""Four-way collation of the telegram (Ball State DMR LSTACivWar 2070) and its docket (2071), ammen1864.

Copies:
  A  the first copy, ../../transcription.txt (3 Nov 2026, the AI agent Brice Dudout ran for this sheet; frozen before
     any calculation). Its doubts: the five words flagged after the decode (rig., both T., or, me; tokens 38, 3, 21,
     17, 106), as in ../blind_copy_2026-12-28/collate.py; it counts as undoubted elsewhere.
  B  the blind second copy, ../blind_copy_2026-12-28/ (28 Dec 2026). Its doubts: BLIND_DOUBTS of collate.py there.
  C  the blind third copy, ../blind_copy3_2026-12-28/ (28 Dec 2026). Its doubts: C_DOUBTS of collate3.py there.
  D  the blind fourth copy, the files beside this script (p2070.txt, p2071.txt, letters.md, README.txt), made on
     28 Dec 2026 from the Ball State IIIF images by an AI agent with no repository access, no key and no sight of A,
     B or C. Those files are not edited. Its doubts: D_DOUBTS below, one per body entry of its letters.md.

Alignment: all four copies give the body in the same 13 lines and 107 words (with the interlinear null), so the
alignment is word by word; the script asserts that each copy has 107 words.

Rule (maintainer decision of 28 Dec 2026, NOTES.md, four copies): a place is settled when at least two copies read it
undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a hole. The copy rule
settles places on the sheet, whatever the first copy read (session decision of 28 Dec 2026): a settled place is
counted with its settled reading. Where that is A's word, the word is sure when it was sure in the first count (not a
code word, a probable or an emended word). Where it is another word, the first count's verdict on A's word does not
apply; the settled word is judged on its own (SETTLED_READINGS below), and a settled word not listed there is a hole.

Words are compared without regard to capitals. A doubt on a word is one whose alternative is another word or another
letter; I/J (one form in this hand), the place of an i-dot, a capital only and "+" / "&" (one sign) are not doubts on
the word. An alternative that differs only by a full stop or comma (C: Capt / Capt., sig. / sig; D: sig. / sig,
General / General.) or by an apostrophe (D: Capt / Cap't) is not a doubt on the word either; --strict counts these
punctuation-only alternatives as doubts.

python3 -I collate4.py [--strict]   (writes result_collation4.txt, or result_collation4_strict.txt, beside this file)
"""
import importlib.util, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


C2 = _load('collate2', H.parent / 'blind_copy_2026-12-28' / 'collate.py')
C3 = _load('collate3', H.parent / 'blind_copy3_2026-12-28' / 'collate3.py')
STRICT = '--strict' in sys.argv

# D's doubts (letters.md beside this file), by token number: (letters.md entry, alternative, kind)
# kind: 'word' = a doubt on the word; 'stop' = punctuation only; 'none' = not a doubt on the word (I/J, capital, sign)
D_DOUBTS = {
    3: ('L1 w4 "T." (+ small raised mark)', 'T. / S. / J.', 'word'),
    4: ('L1 w5 "+"', '+ / &', 'none'),
    7: ('L2 w2 "G"', 'G / Y / 4', 'word'),
    9: ('L2 w4 "follwing"', 'follwing / following', 'word'),
    10: ('L2 w5 "now"', 'now / mow', 'word'),
    11: ('L2 w6 "I"', 'I / J', 'none'),
    17: ('L3 w2 "or"', 'or / n / ov', 'word'),
    21: ('L3 w6 "T."', 'T. / J. / F.', 'word'),
    22: ('L3 w7 "the"', 'the / The', 'none'),
    30: ('L4 w5 "Capt"', "Capt / Cap't", 'stop'),
    38: ('L5 w4 "sig."', 'sig. / sig,', 'stop'),
    43: ('L5 w9 "the"', 'the / The', 'none'),
    44: ('L5 w10 "recd"', 'recd / reed / recol', 'word'),
    53: ('L6 w9 "D"', 'D / J / S', 'word'),
    66: ('L8 w1 "acknwledge"', 'acknwledge / acknowledge', 'word'),
    68: ('L8 w3 "I"', 'I / J', 'none'),
    71: ('L8 w6 "G"', 'G / Y / 4', 'word'),
    72: ('L8 w7 "Odd"', 'Odd / Ood', 'word'),
    73: ('L8 w8-9 "all a"', 'all a / alla', 'word'),
    74: ('L8 w8-9 "all a"', 'all a / alla', 'word'),
    76: ('L9 w2 "that"', 'that / That', 'none'),
    81: ('L9 w7 "hell"', 'hell / bell', 'word'),
    83: ('L10 w2 "General"', 'General / General.', 'stop'),
    88: ('L10 w7 "G"', 'G / Y / 4', 'word'),
    89: ('L10 w8 "I"', 'I / J', 'none'),
    94: ('L11 w4 "Know"', 'Know / Knew', 'word'),
    99: ('ABOVE L11 "newer"', 'newer / never', 'word'),
    105: ('L12 w6 "Cypher"', 'Cypher / cypher', 'none'),
    106: ('L13 w1 "M"', 'M / No / Mr / Me', 'word'),
    107: ('L13 w2 "are."', 'are. / arc.', 'word'),
}


# Places settled with a reading other than A's word, by token: {settled word: hole reason, or None = read as written}
# 38: "sig." = Sig. (signed), the abbreviation before "W. T. Sherman", read as written (C and D undoubted; with --strict
# the place is unsettled and A's word keeps its first-count hole, rig. = probable Sig.).
SETTLED_READINGS = {38: {'sig.': None}}


def d_tokens():
    lines, above = [], None
    for line in (H / 'p2070.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(L\d+): (.*)$', line)
        if m:
            body = m.group(2).split('(')[0].split()          # drop the copyist's notes in brackets
            lines.append((m.group(1), [w for w in body if w != '^']))
        elif line.startswith('ABOVE L11'):
            above = line.split(':', 1)[1].split()[0]
    toks = []
    for lab, ws in lines:
        if lab == 'L11' and above:
            ws = ws + [above]          # "at caret" after the 8th and last word of L11
        toks += ws
    return toks


def norm(w):
    return w.lower()


def doubted(copy, i):
    if copy == 'A':
        return i in C2.FIRST_DOUBTED
    if copy == 'B':
        return bool(i in C2.BLIND_DOUBTS and C2.BLIND_DOUBTS[i][2])
    table = C3.C_DOUBTS if copy == 'C' else D_DOUBTS
    if i not in table:
        return False
    kind = table[i][2]
    return kind == 'word' or (STRICT and kind == 'stop')


def place(i, words):
    """words: {copy: word} -> (state, value, note); state in agree4 / settled / unsettled."""
    und = {}
    for cp, w in words.items():
        if not doubted(cp, i):
            und.setdefault(norm(w), []).append(cp)
    marks = ' / '.join(f'{cp} {w!r}' + (' (doubted)' if doubted(cp, i) else '') for cp, w in words.items())
    if len(und) == 1 and len(next(iter(und.values()))) == 4:
        return 'agree4', words['A'], ''
    ranked = sorted(und.items(), key=lambda kv: -len(kv[1]))
    if ranked and len(ranked[0][1]) >= 2 and (len(ranked) == 1 or len(ranked[1][1]) < len(ranked[0][1])):
        cps = ranked[0][1]
        val = words[cps[0]]
        return 'settled', val, f'{marks}; settled by {"+".join(cps)} undoubted'
    return 'unsettled', None, marks


HEAD = [  # (place, A, B, C, D) outside the count, as each copy writes it
    ('H1 date', "Knoxville, Sept. 29 '64", 'Knoxville, Sept. 29" 64', 'Knoxville, Sept. 29th 64', 'Knoxville, Sept. 29 "64'),
    ('H2', 'Brig Gen Ammen', 'Brig Gen Ammen', 'Brig Gen Ammen', 'Brig Gen Ammen'),
    ('H3', 'Comdg Dist. E. Tenn.', 'Comdg Dist. E. Tenn:', 'Comdg Dist. E. Tenn:', 'Comdg Dist. E. Tenn.'),
    ('Foot', '54', '54', '54', '54'),
    ('Docket 1', "Knoxville Sept 29 '64", 'Knoxville Sep 29" 64', 'Knoxville Sep. 29" 64', 'Knoxville Sep 29 "64'),
    ('Docket 2', 'No signature', 'No Signature', 'No Signature', 'No Signature'),
    ('Docket 3-4', 'To Brig Gen Ammen', 'to / Brig Gen Ammen', 'to / Brig Gen Ammen', 'to / Brig Gen Ammen'),
    ('Docket 5', 'Dispatch in cypher', 'Dispatch in cypher', 'Dispatch in cypher', 'Dispatch in cypher'),
]


def main():
    A, B, C, D = C2.first_tokens(), C2.blind_tokens(), C3.c_tokens(), d_tokens()
    assert len(A) == len(B) == len(C) == len(D) == 107, (len(A), len(B), len(C), len(D))
    cell = C2.cells()
    out = ['four-way collation, ammen1864 (A first copy, B, C, D blind copies)'
           + (' [--strict: punctuation-only doubts counted]' if STRICT else '')]
    diffs = [i for i in range(1, 108) if len({norm(x[i - 1]) for x in (A, B, C, D)}) > 1]
    out.append(f'body tokens: 107; the same in all four (capitals aside): {107 - len(diffs)}; differ somewhere: {len(diffs)}')
    for i in diffs:
        out.append(f'  token {i:3d} A {A[i-1]!r:13} B {B[i-1]!r:13} C {C[i-1]!r:13} D {D[i-1]!r:13} '
                   f'({"cipher word" if i in cell else "null"})')
    states = {i: place(i, {'A': A[i - 1], 'B': B[i - 1], 'C': C[i - 1], 'D': D[i - 1]}) for i in range(1, 108)}
    for kind in ('agree4', 'settled', 'unsettled'):
        allp = [i for i in states if states[i][0] == kind]
        cw = [i for i in allp if i in cell]
        out.append(f'{kind}: {len(allp)} places ({len(cw)} cipher words, {len(allp) - len(cw)} nulls)')
    for kind in ('settled', 'unsettled'):
        out.append(f'{kind} places:')
        for i in sorted(states):
            if states[i][0] == kind:
                out.append(f'  token {i:3d} {A[i-1]:12s} {"cipher" if i in cell else "null  "}  {states[i][2]}')
    sure, holes, sure_set, settled_other = 0, [], set(), []
    for i in sorted(cell):
        st, val, note = states[i]
        why = []
        if st != 'unsettled' and norm(val) != norm(A[i - 1]):
            # the sheet is read with the settled word; the first count's verdict on A's word does not apply
            judged = SETTLED_READINGS.get(i, {})
            if norm(val) not in judged:
                why.append(f'settled as {val!r}, not the first copy\'s word; not judged')
            elif judged[norm(val)]:
                why.append(f'settled as {val!r}: ' + judged[norm(val)])
            else:
                settled_other.append(f'  token {i:3d} {A[i-1]:12s} -> {val!r} (settled reading, read as written)')
        else:
            if i in C2.FIRST_HOLES:
                why.append('first count: ' + C2.FIRST_HOLES[i])
            if st == 'unsettled':
                why.append('unsettled')
        if why:
            holes.append(f'  token {i:3d} {A[i-1]:12s} grid {cell[i][0]} r{cell[i][1]} c{cell[i][2]}  ' + '; '.join(why))
        else:
            sure += 1
            sure_set.add(i)
    n = len(cell)
    out.append(f'cipher words: {n}; sure by the four-copy rule: {sure} = {sure / n:.3f}; holes: {n - sure}')
    # compare with the three-copy count (collate3 rule, its own STRICT flag follows sys.argv as well)
    three = set()
    for i in cell:
        st, val, _ = C3.place(i, A[i - 1], B[i - 1], C[i - 1])
        if i not in C2.FIRST_HOLES and st != 'unsettled' and norm(val) == norm(A[i - 1]):
            three.add(i)
    out.append('hole -> sure against the three-copy count: '
               + (', '.join(f'{i} {A[i-1]}' for i in sorted(sure_set - three)) or 'none'))
    out.append('sure -> hole against the three-copy count: '
               + (', '.join(f'{i} {A[i-1]}' for i in sorted(three - sure_set)) or 'none'))
    out.append('sure with a settled reading other than the first copy\'s word: ' + (str(len(settled_other)) if settled_other else 'none'))
    out += settled_other
    out.append('holes:')
    out += holes
    out.append('heading, foot and docket (outside the count):')
    for p, a, b, c, d in HEAD:
        out.append(f'  {p:11s} A {a!r} | B {b!r} | C {c!r} | D {d!r}')
    text = '\n'.join(out) + '\n'
    (H / ('result_collation4_strict.txt' if STRICT else 'result_collation4.txt')).write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
