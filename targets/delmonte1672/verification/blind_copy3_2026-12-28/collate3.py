"""Three-way collation of the digits of ff. 110r, 113r and 130v and of the name list f. 259r (delmonte1672).

Copies:
  A  the first copy, dudout/test/RELEVE-AVEUGLE-delmonte.tsv (1 Dec 2026; an AI sub-agent of Brice Dudout's with no
     table; frozen before the measurement). Its doubts are the column "incertitudes".
  B  the blind second copy, ../blind_copy_2026-12-28/ (28 Dec 2026; an AI agent with no repository access and no key).
  C  the blind third copy, the files beside this script (t9_v128.txt f. 110r, t9_v131.txt f. 113r, t9_v149_left.txt
     f. 130v, t10_v260.txt f. 259r; README.txt), made on 28 Dec 2026 from the Foli@ IIIF images by an AI agent with
     no repository access, no key and no sight of A or B. Those files are not edited.

A and B, their doubts, the parse and the words are imported from ../blind_copy_2026-12-28/collate.py, unchanged.
C's digits are taken as written (separators, commas and dots dropped; struck digits dropped; clear letters such as
the q of "q:" and the i of "portari" are not digits). Every digit string is aligned on A's (difflib, no grouping), so
each place is a digit of A, or a digit that B or C has and A lacks (placed before A's digit i; its doubts are those
of A's digits i-1 and i, and it goes with the word of digit i).

Rule (maintainer decision of 28 Dec 2026, NOTES.md): a place where A and B agree and neither doubts is settled (C
cannot unsettle it: two of three still agree). A place where A and B differ, or where either doubts, is settled only
when C reads it undoubted and agrees with an undoubted reading of A or of B, so that two of the three copies agree
undoubted; otherwise it is unsettled. A word is sure when it was sure before the collations and every place of its
groups is settled with the value A's parse uses. A place settled against A's value makes its word a hole.

C's doubts: every sign C marks "?" or names in its "Doubtful readings"/"Doubts" lines, and every remark that puts a
digit's identity or count in question ("or", "could be", "looks like", "half in the gutter"); not its remarks on
commas, ticks, spacing or grouping (as for B). One choice is reported both ways: C's "1 with a dot above ('i')" in
f. 113 run 4 is counted as a doubt (as A's "porte un point au-dessus" and B's "looks like 'lo'" were); C does not list
it among its doubtful readings (--lenient leaves it out).

python3 -I collate3.py [--lenient]
"""
import difflib, importlib.util, pathlib, sys

H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('collate2', H.parent / 'blind_copy_2026-12-28' / 'collate.py')
C2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C2)
A, B, PARSE, WORDS, LETTER, F133 = C2.A, C2.B, C2.PARSE, C2.WORDS, C2.LETTER, C2.F133
LENIENT = '--lenient' in sys.argv

# ---------------------------------------------------------------- third copy (C): (line, as written, digits)
C = {
    ('110', 1): ('l.06-07', '0026916569|415491', '0026916569415491'),
    ('110', 2): ('l.08-09', '0477|6592241591,0026,401591,159,62,94,62,67,44,10,16,59,94,71,9126271456',
                 '04776592241591002640159115962946267441016599471' '9126271456'),
    ('110', 3): ('l.10', '61,21,15,91,97,69,94,90,46,94,5914', '612115919769949046945914'),
    ('110', 4): ('l.11', '1594,5916412614926714,604520080', '15945916412614926714604520080'),
    ('110', 5): ('l.12', '9759144525', '9759144525'),
    ('110', 6): ('l.12-13', '95144621591914.|2691', '951446215919142691'),
    ('110', 7): ('l.14', '2245284', '2245284'),
    ('110', 8): ('l.15-16', '1097|415915215919142791', '1097415915215919142791'),
    ('110', 9): ('l.17', '00,45,94,6990,15,2109261068 5', '00459469901521092610685'),
    ('110', 10): ('l.19', '9469901521592641;', '9469901521592641'),
    ('110', 11): ('l.20', '05.269454454966', '05269454454966'),
    ('113', 1): ('l.07', 'portarle 4021629491595624', '4021629491595624'),
    ('113', 2): ('l.11', '014520084', '014520084'),
    ('113', 3): ('l.13', '2622187', '2622187'),
    ('113', 4): ('l.15-16', '002740159159|629[4/9?]926754411(dotted)01 65994[56?]479126271456',
                 '0027401591596294926754411016599456479126271456'),   # [4/9?] taken as 4, [56?] as 56
    ('113', 5): ('l.20', 'di q: 9759144525', '9759144525'),             # q: is a clear abbreviation in C
    ('113', 6): ('l.21', '25782', '25782'),
    ('113', 7): ('l.21', '1773', '1773'),
    ('113', 8): ('l.22', '2142988', '2142988'),
    ('113', 9): ('l.23', 'portari9142691 ("possibly portarli")', '9142691'),
    ('130v', 1): ('l.03-04', '2120[struck: 55504654?][above: 11182]11159119145[gutter]|0026695550 4654',
                  '2120111821115911914500266955504654'),
    ('130v', 2): ('l.04', '2011180', '2011180'),
}
# (run, context in C's digits, offset, length, note)
C_DOUBTS = [
    (('110', 2), '441016', 2, 1, 'C: "In 10, the 1 carries a dot above (looks like io)"'),
    (('113', 4), '629492', 3, 1, 'C: "4th digit is a 9-shaped loop with a 4-like crossbar (4/9?)"'),
    (('113', 4), '9945647', 3, 2, 'C: "S-shaped stroke joined to a closed loop ... read as 56? (could be 55, or one corrected 5)"'),
    (('130v', 1), '1118211159', 5, 1, 'C: "the first 1 of 11159119145 touches the end of the strike line"; doubt "l.03 strike extent"'),
    (('130v', 1), '1191450026', 4, 1, 'C: "the final 5 is half in the gutter"'),
]
if not LENIENT:
    C_DOUBTS.append((('113', 4), '5441101', 4, 1, 'C: "1(dotted) = a 1 with a dot above (\'i\')"'))
# Not counted (noted): f. 110 run 9 "6990 grouping" and the final 5 "slightly apart" (separators and spacing);
# f. 110 run 11 the dot between 05 and 26 and the stroke above a 4 "from l.19"; f. 113 run 9 "portari ... possibly
# portarli" (a letter of the clear word); f. 113 run 7 nothing.


def align(a, x):
    """For each digit of a: x's digit there or '-'; and the digits x has that a lacks, as {i: str} (before a[i])."""
    val, ins = ['-'] * len(a), {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, x, autojunk=False).get_opcodes():
        if op in ('equal', 'replace'):
            for k in range(min(i2 - i1, j2 - j1)):
                val[i1 + k] = x[j1 + k]
            if j2 - j1 > i2 - i1:
                ins[i1 + (i2 - i1)] = ins.get(i1 + (i2 - i1), '') + x[j1 + (i2 - i1):j2]
        elif op == 'insert':
            ins[i1] = ins.get(i1, '') + x[j1:j2]
    pos = {}   # x index -> a index (equal and equal-length replace only)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, x, autojunk=False).get_opcodes():
        if op in ('equal', 'replace'):
            for k in range(min(i2 - i1, j2 - j1)):
                pos[j1 + k] = i1 + k
    return val, ins, pos


def doubts(key, s, table, pos=None, n=None):
    out = {}
    for (k, ctx, off, ln, note) in table:
        if k != key:
            continue
        i = s.find(ctx)
        assert i >= 0 and s.find(ctx, i + 1) < 0, (key, ctx, s)
        for j in range(i + off, i + off + ln):
            t = j if pos is None else pos.get(j, min(pos.values(), key=lambda v: abs(v - j)) if pos else 0)
            out.setdefault(t, []).append(note)
    return out


def classify(va, da, vb, db, vc, dc):
    if va == vb and not da and not db:
        return ('agree3' if (vc == va and not dc) else 'A=B'), va
    if not dc and ((not da and vc == va) or (not db and vc == vb)):
        return 'settled', vc
    return 'unsettled', None


def main():
    tot = {'agree3': 0, 'A=B': 0, 'settled': 0, 'unsettled': 0}
    places_out, holes, counts = [], [], {}
    for key in WORDS:
        a = A[key]
        b = C2.digits(B[key][1])
        cl, cw, c = C[key]
        vb, insb, posb = align(a, b)
        vc, insc, posc = align(a, c)
        dA = doubts(key, a, C2.A_DOUBTS)
        dB = doubts(key, b, C2.B_DOUBTS, posb)
        dC = doubts(key, c, C_DOUBTS, posc)
        places = []   # (label, a-index set it touches, class, value, A's value, detail)
        for i in range(len(a)):
            cls, v = classify(a[i], i in dA, vb[i], i in dB, vc[i], i in dC)
            places.append(('digit %d' % (i + 1), {i}, cls, v, a[i],
                           (a[i], vb[i], vc[i], dA.get(i, []) + dB.get(i, []) + dC.get(i, []))))
        for i in sorted(set(insb) | set(insc)):
            near = {i - 1, i} & set(range(len(a)))
            da = any(k in dA for k in near); db = any(k in dB for k in near)
            dc = any(k in dC for k in near)
            xb, xc = insb.get(i, '-'), insc.get(i, '-')
            cls, v = classify('-', da, xb, db, xc, dc)
            notes = sum((dA.get(k, []) + dB.get(k, []) + dC.get(k, []) for k in sorted(near)), [])
            owner = {i} if i < len(a) else {i - 1}   # an extra digit goes with the word of the digit after it
            places.append(('before digit %d (B or C has more)' % (i + 1), owner, cls, v, '-', ('-', xb, xc, notes)))
        for p in places:
            tot[p[2]] += 1
            if p[2] != 'agree3':
                places_out.append((key, p))
        sp = C2.spans(PARSE[key])
        for w, g0, g1 in WORDS[key]:
            ds = set(range(g1[0], g1[1] + 1)) if g0 is None else set().union(*sp[g0:g1 + 1])
            before = not w.startswith('?')
            mine = [p for p in places if p[1] & ds]
            bad = [p for p in mine if p[2] == 'unsettled' or p[3] != p[4]]
            after = before and not bad
            c3 = counts.setdefault(key[0], [0, 0, 0])
            c3[0] += 1; c3[1] += before; c3[2] += after
            holes.append((key, w, before, after, bad))
    print('# Places that are not agree3 (A = first copy, B = second, C = third; * = doubted)')
    print('folio run | place | A | B | C | class | settled value | notes')
    for key, (lab, _, cls, v, va, (xa, xb, xc, notes)) in places_out:
        print('%s #%d | %s | %s | %s | %s | %s | %s | %s' % (key[0], key[1], lab, xa, xb, xc, cls,
              '-' if v is None else v + ('' if v == va else ' (against A)'), '; '.join(notes)))
    print('\ntotal places: %d; agree3 %d; A=B (C differs or doubts, still settled) %d; settled 2 of 3 %d; '
          'unsettled %d' % (sum(tot.values()), tot['agree3'], tot['A=B'], tot['settled'], tot['unsettled']))
    print('\n# Words that were holes after the second copy, or are holes now')
    for key, w, before, after, bad in holes:
        if not after:
            why = ' | '.join('%s %s%s' % (p[0], p[2], '' if p[3] in (None, p[4]) else ' against A') for p in bad)
            print('%s #%d %s: %s' % (key[0], key[1], w + ('' if before else ' (hole before the collations)'),
                                     why or 'no digit concern'))
    print('\n# Counts (sure before the collations -> after the three-way collation)')
    S0 = S1 = N = 0
    for f in ('110', '113', '130v'):
        n, s0, s1 = counts[f]
        print('%s: %d -> %d of %d (%.3f)' % (LETTER[f], s0, s1, n, s1 / n))
        S0 += s0; S1 += s1; N += n
    n, s = F133
    print('f. 133, 8 Oct (one copy, not collated): %d of %d (%.3f)' % (s, n, s / n))
    print('all four: %d -> %d of %d (%.3f)' % (S0 + s, S1 + s, N + n, (S1 + s) / (N + n)))
    table()


# ---------------------------------------------------------------- the name list f. 259r
# (entry, A = dudout/nomenclator_f259.json, B, C, class, note). Visible letters only are compared: every name
# loses its first letters in the gutter in B and C. Codes the letters use on this stretch: 106, 111, 221.
TABLE = [
    ('101', '[Al]emagna?', '[..]lemagna.', '[..]lemagna.', 'settled', 'B and C undoubted "-lemagna"; A doubted'),
    ('102', '[biffé]', '[..]fian?a', '[..]fian?a', 'unsettled', 'B and C both doubt; not used'),
    ('105', '[Amb]asciatore?', '[..]mb^re', '[..]mbre', 'settled', 'B and C undoubted "-mb.re"; A doubted'),
    ('106', 'Amb.re di Francia', '[..]b^r. di francia', '[..]b?^r. di Francia', 'A=B',
     'used (f. 110 run 9); C doubts the first visible letter only, the name agrees'),
    ('107-110', '(none)', '(none)', '(none)', 'agree3', 'no name 107, so the 11 107 parse of f. 133 run 7 stays rejected'),
    ('111', '[A]mici', '[..]mici', '[..]mici', 'agree3', 'used'),
    ('204', 'Francesi', '[..]ancesi.', '(not copied)', 'A=B', 'C starts its second stretch at 206'),
    ('206', 'Gelosia?', '[..]losia', '[..]losia.', 'settled', 'B and C undoubted; A doubted'),
    ('210', '[?]', '[..]?h^e / [..]b^e?', '[..]?re', 'unsettled', 'not used'),
    ('211', 'Governo', '[..]uerno', '[..]uerno (or [..]merno)', 'A=B', 'not used'),
    ('212', 'Hollanda', '[..]olandà', '[..]olandà', 'agree3', 'visible "-olanda" in all three; not used'),
    ('216', '(none)', '[..]rantia', '[..]rantia (or [..]nantia)', 'unsettled', 'A has no 216; C doubts; not used'),
    ('217', '[Gu]erra?', '[..]uerra', '[..]uerra', 'settled', 'not used'),
    ('220', 'Hamburgo', '[..]ambio?', '[..]ambio', 'unsettled', 'A undoubted Hamburgo, C undoubted -ambio, B doubts; not used'),
    ('221', '[?]landa', '[..]rlanda', '[..]rlanda (or [..]landa)', 'unsettled',
     'used (f. 113 run 3); A unread before -landa, B undoubted r, C doubts r; stays probable {Hollanda}'),
    ('224', '[?]', '[..]p?s^e / [..]ys^e?', '[..]yp^e?', 'unsettled', 'not used'),
    ('225', 'Imperio', '[..]rpe?o', '[..]rpe?io', 'unsettled', 'not used'),
]


def table():
    print('\n# Name list f. 259r (A | B | C | class | note)')
    for row in TABLE:
        print('%s | %s | %s | %s | %s | %s' % row)


if __name__ == '__main__':
    main()
