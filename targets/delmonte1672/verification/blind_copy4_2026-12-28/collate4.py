"""Four-way collation of the digits of ff. 110r, 113r and 130v and of the name list f. 259r (delmonte1672).

Copies:
  A  the first copy, dudout/test/RELEVE-AVEUGLE-delmonte.tsv (1 Dec 2026; an AI sub-agent of Brice Dudout's with no
     table; frozen before the measurement). Its doubts are the column "incertitudes".
  B  the blind second copy, ../blind_copy_2026-12-28/ (28 Dec 2026; an AI agent with no repository access and no key).
  C  the blind third copy, ../blind_copy3_2026-12-28/ (28 Dec 2026; an AI agent with no repository access, no key and
     no sight of A or B).
  D  the blind fourth copy, the files beside this script (t9_v128.txt f. 110r, t9_v131.txt f. 113r, t9_v149_left.txt
     f. 130v, t10_v260.txt f. 259r; README.txt), made on 28 Dec 2026 from the Foli@ IIIF images by an AI agent with no
     repository access, no key and no sight of A, B or C. Those files are not edited.

A, B, their doubts, the parse and the words come from ../blind_copy_2026-12-28/collate.py; C, its doubts and the
aligner from ../blind_copy3_2026-12-28/collate3.py; all imported unchanged. D's digits are taken as written (ticks,
bars "4~", separators dropped; struck digits dropped; a figure written "a/b?" is taken as a and doubted). Every digit
string is aligned on A's (difflib, no grouping), so each place is a digit of A, or a digit that another copy has and
A lacks (placed before A's digit i; its doubts are those of A's digits i-1 and i; it goes with the word of digit i).

Rule (maintainer decision of 28 Dec 2026, NOTES.md, extended to four copies): a place where A and B agree and neither
doubts is settled (a different reading or a doubt in C or D alone does not unsettle it). A place where A and B differ,
or where either doubts, is settled when at least two copies read it undoubted and agree, and no other reading has as
many undoubted copies; otherwise it is unsettled. A word is sure when it was sure before the collations and every
place of its groups is settled with the value A's parse uses. A place settled against A's value makes its word a hole.

D's doubts: every sign D marks "?" or "a/b?" and every remark in its "Line-specific doubts" or line notes that puts a
digit's identity or count in question ("could be", "or", "half in the gutter"). Not counted (as for B and C): ticks
and their positions, bars through 4s, the ";" after f. 110 run 10, "no gap seen before the final 5" (f. 110 run 9),
and f. 113 run 2 "a short stroke also touches the 5" (it names no other figure; A and B agree undoubted there, so
it would change nothing).

python3 -I collate4.py
"""
import importlib.util, pathlib

H = pathlib.Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C3 = load('collate3', H.parent / 'blind_copy3_2026-12-28' / 'collate3.py')
C2 = C3.C2
A, B, PARSE, WORDS, LETTER, F133 = C2.A, C2.B, C2.PARSE, C2.WORDS, C2.LETTER, C2.F133
C, C_DOUBTS, align, doubts = C3.C, C3.C_DOUBTS, C3.align, C3.doubts

# ---------------------------------------------------------------- fourth copy (D): (line, as written, digits)
D = {
    ('110', 1): ('l.06-07', '00,26,91,65,69|415491', '0026916569415491'),
    ('110', 2): ('l.08-09', '04~77|65,92,24~,15,91,00,26,4~0,15,91,59,62,94~,62,67,4~4~,10?,16,59,94~,71,9126271456',
                 '04776592241591002640159159629462674410165994719126271456'),
    ('110', 3): ('l.10', '61,21,15,91,97,69,94~,90,4~6,94~,5914', '612115919769949046945914'),
    ('110', 4): ('l.11', '15,94~,5916412614926714~,604520080', '15945916412614926714604520080'),
    ('110', 5): ('l.12', '9759144525', '9759144525'),
    ('110', 6): ('l.12-13', '95144621591914|2691', '951446215919142691'),
    ('110', 7): ('l.14', '2245284', '2245284'),
    ('110', 8): ('l.15-16', '1097|415915215919142791', '1097415915215919142791'),
    ('110', 9): ('l.17', '00,45,94~,69,90,15,21092610685', '00459469901521092610685'),
    ('110', 10): ('l.19', '94~69901521592641;', '9469901521592641'),
    ('110', 11): ('l.20', '05269454~4~54966', '05269454454966'),
    ('113', 1): ('l.05', 'portarle 4021629491595624', '4021629491595624'),
    ('113', 2): ('l.09', '014~520084~', '014520084'),
    ('113', 3): ('l.11', '2622187', '2622187'),
    ('113', 4): ('l.13-14', '002740159159|6294/9?9267544110165994~55/6?479126271456',
                 '0027401591596294926754411016599455479126271456'),   # 4/9? taken as 4, 5/6? as 5
    ('113', 5): ('l.18', '9:/q.? 9759144~525', '99759144525'),           # the "9 (or q)" before ":" taken as 9, doubted
    ('113', 6): ('l.19', '25782', '25782'),
    ('113', 7): ('l.19', '1773', '1773'),
    ('113', 8): ('l.20', '2142988', '2142988'),
    ('113', 9): ('l.21', 'portari9142691 (i/9 boundary unsure)', '9142691'),
    ('130v', 1): ('l.03-04', '2120[struck: 55504654][above: 11182]1115911914 5[gutter]|00266955504654',
                  '2120111821115911914500266955504654'),
    ('130v', 2): ('l.04', '2011180', '2011180'),
}
# (run, context in D's digits, offset, length, note)
D_DOUBTS = [
    (('110', 2), '441016', 2, 2, 'D: "10?": "first digit written as a curved i with a dot above ... could be read 1o/io"'),
    (('113', 4), '629492', 3, 1, 'D: "4th digit is a 4 written into/over a 9 (or 9 over 4)" (4/9?)'),
    (('113', 4), '9945547', 4, 1, 'D: "after 9945 the next digit is a 5 or 6 written over another figure" (5/6?)'),
    (('113', 5), '99759', 0, 1, 'D: "a separate 9 (or q) followed by :" (9:/q.?)'),
    (('113', 9), '9142691', 0, 1, 'D: "portari runs straight into 9142691; the letter/digit boundary (i/9) is unsure"'),
    (('130v', 1), '1118211159', 5, 1, 'D: "a long 1 whose tail runs down into a loop ... (the first 1 is the long-tailed stroke: 1?)"'),
    (('130v', 1), '1191450026', 4, 1, 'D: "a small 5 at the gutter edge with its tail lost in the gutter"; "the 5 half in the gutter"'),
]


def classify(r):
    """r: [(value, doubted)] for A, B, C, D. Returns (class, settled value or None)."""
    (va, da), (vb, db) = r[0], r[1]
    if va == vb and not da and not db:
        if all(v == va and not d for v, d in r[2:]):
            return 'agree4', va
        rival = [v for v, d in r[2:] if not d and v != va]
        if len(rival) == 2 and rival[0] == rival[1]:
            return 'A=B contested', None   # C and D agree undoubted against A and B: a tie
        return 'A=B', va
    n = {}
    for v, d in r:
        if not d:
            n[v] = n.get(v, 0) + 1
    if n:
        best = max(n.values())
        top = [v for v in n if n[v] == best]
        if best >= 2 and len(top) == 1:
            return 'settled', top[0]
    return 'unsettled', None


def main():
    tot = {'agree4': 0, 'A=B': 0, 'A=B contested': 0, 'settled': 0, 'unsettled': 0}
    places_out, words, counts = [], [], {}
    for key in WORDS:
        a = A[key]
        b = C2.digits(B[key][1])
        c, d = C[key][2], D[key][2]
        vb, insb, posb = align(a, b)
        vc, insc, posc = align(a, c)
        vd, insd, posd = align(a, d)
        dA = doubts(key, a, C2.A_DOUBTS)
        dB = doubts(key, b, C2.B_DOUBTS, posb)
        dC = doubts(key, c, C_DOUBTS, posc)
        dD = doubts(key, d, D_DOUBTS, posd)
        dd = (dA, dB, dC, dD)
        places = []   # (label, a-index set, class, value, A's value, readings, notes)
        for i in range(len(a)):
            r = [(a[i], i in dA), (vb[i], i in dB), (vc[i], i in dC), (vd[i], i in dD)]
            cls, v = classify(r)
            places.append(('digit %d' % (i + 1), {i}, cls, v, a[i], r, sum((x.get(i, []) for x in dd), [])))
        for i in sorted(set(insb) | set(insc) | set(insd)):
            near = {i - 1, i} & set(range(len(a)))
            r = [('-', any(k in dA for k in near))]
            for ins, dx in ((insb, dB), (insc, dC), (insd, dD)):
                r.append((ins.get(i, '-'), any(k in dx for k in near)))
            cls, v = classify(r)
            owner = {i} if i < len(a) else {i - 1}
            notes = sum((x.get(k, []) for k in sorted(near) for x in dd), [])
            places.append(('before digit %d (another copy has more)' % (i + 1), owner, cls, v, '-', r, notes))
        for p in places:
            tot[p[2]] += 1
            if p[2] != 'agree4':
                places_out.append((key, p))
        sp = C2.spans(PARSE[key])
        for w, g0, g1 in WORDS[key]:
            ds = set(range(g1[0], g1[1] + 1)) if g0 is None else set().union(*sp[g0:g1 + 1])
            before = not w.startswith('?')
            bad = [p for p in places if p[1] & ds and (p[2] in ('unsettled', 'A=B contested') or p[3] != p[4])]
            after = before and not bad
            n = counts.setdefault(key[0], [0, 0, 0])
            n[0] += 1; n[1] += before; n[2] += after
            words.append((key, w, before, after, bad))
    print('# Places that are not agree4 (A = first copy, B = second, C = third, D = fourth; * = doubted)')
    print('folio run | place | A | B | C | D | class | settled value | notes')
    for key, (lab, _, cls, v, va, r, notes) in places_out:
        print('%s #%d | %s | %s | %s | %s' % (key[0], key[1], lab, ' | '.join(x + ('*' if dx else '') for x, dx in r),
              cls, '-' if v is None else v + ('' if v == va else ' (against A)')) + (' | ' + '; '.join(notes) if notes else ''))
    print('\ntotal places: %d; agree4 %d; A=B undoubted, C or D differs or doubts (still settled) %d; '
          'A=B contested by C and D together %d; settled (>= 2 undoubted agree, no rival as many) %d; unsettled %d'
          % (sum(tot.values()), tot['agree4'], tot['A=B'], tot['A=B contested'], tot['settled'], tot['unsettled']))
    print('\n# Words that are holes after the four-way collation')
    for key, w, before, after, bad in words:
        if not after:
            why = ' | '.join('%s %s%s' % (p[0], p[2], '' if p[3] in (None, p[4]) else ' against A') for p in bad)
            print('%s #%d %s: %s' % (key[0], key[1], w + ('' if before else ' (hole before the collations)'),
                                     why or 'no digit concern'))
    print('\n# Counts (sure before the collations -> after the four-way collation)')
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
# (entry, A, B, C, D, class, note). Visible letters only are compared (every name loses its first letters in the
# gutter in B, C and D). Codes the letters use on this stretch: 106, 111, 221.
TABLE = [
    ('101', '[Al]emagna?', '[..]lemagna.', '[..]lemagna.', '[..]emagna ("l"?)', 'settled', 'B and C undoubted "-lemagna"'),
    ('102', '[biffé]', '[..]fian?a', '[..]fian?a', '[..]spa?na', 'unsettled', 'not used'),
    ('105', '[Amb]asciatore?', '[..]mb^re', '[..]mbre', '[..]mbre ("mb^re"?)', 'settled', 'B, C and D "-mb(^)re"'),
    ('106', 'Amb.re di Francia', '[..]b^r. di francia', '[..]b?^r. di Francia', '[..]b^r. di francia', 'A=B',
     'used (f. 110 run 9); D agrees, C doubts the first visible letter only'),
    ('107-110', '(none)', '(none)', '(none)', '(none: 103, 104, 107-110 absent)', 'agree4',
     'no name 107, so the 11 107 parse of f. 133 run 7 stays rejected'),
    ('111', '[A]mici', '[..]mici', '[..]mici', '[..]mici', 'agree4', 'used'),
    ('204', 'Francesi', '[..]ancesi.', '(not copied)', '[..]ancesi (named before the stretch)', 'A=B', 'not used'),
    ('206', 'Gelosia?', '[..]losia', '[..]losia.', '[..]losia', 'settled', 'B, C and D undoubted'),
    ('210', '[?]', '[..]?h^e / [..]b^e?', '[..]?re', '[..]n?be', 'unsettled', 'not used'),
    ('211', 'Governo', '[..]uerno', '[..]uerno (or [..]merno)', '[..]ueino / [..]uerno', 'A=B', 'not used'),
    ('212', 'Hollanda', '[..]olandà', '[..]olandà', '[..]olandà', 'agree4', 'visible "-olanda" in all four; not used'),
    ('216', '(none)', '[..]rantia', '[..]rantia (or [..]nantia)', '[..]rantia (above a struck 216 entry)', 'settled',
     'B and D undoubted; not used'),
    ('217', '[Gu]erra?', '[..]uerra', '[..]uerra', '[..]uerra', 'settled', 'not used'),
    ('220', 'Hamburgo', '[..]ambio?', '[..]ambio', '[..]ambio', 'settled', 'C and D undoubted "-ambio" against A; not used'),
    ('221', '[?]landa', '[..]rlanda', '[..]rlanda (or [..]landa)', '[..]?landa (r/i before landa)', 'unsettled',
     'used (f. 113 run 3); "-landa" in all four; the letter before it: B r undoubted, C and D doubt; stays probable {Hollanda}'),
    ('224', '[?]', '[..]p?s^e / [..]ys^e?', '[..]yp^e?', '[..]yss^e (ending unsure)', 'unsettled', 'not used'),
    ('225', 'Imperio', '[..]rpe?o', '[..]rpe?io', '[..]?eu?io', 'unsettled', 'not used'),
]


def table():
    print('\n# Name list f. 259r (A | B | C | D | class | note)')
    for row in TABLE:
        print('%s | %s | %s | %s | %s | %s | %s' % row)


if __name__ == '__main__':
    main()
