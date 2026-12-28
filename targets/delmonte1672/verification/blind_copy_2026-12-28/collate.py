"""Collate the blind second copy of 28 Dec 2026 with the first copy of the digits (delmonte1672).

First copy (A): dudout/test/RELEVE-AVEUGLE-delmonte.tsv, made on 1 Dec 2026 by an AI sub-agent of Brice Dudout's
(issue #1135) that did not have the table; frozen before the measurement (MANIFEST-v1.sha256). The agent that ran it
had decoded run 1 of f. 110 before (declared in the pre-registration); the transcriber itself had no key. Its column
"incertitudes" lists its doubts.

Blind copy (B): the files beside this script (t9_v128.txt f. 110r, t9_v131.txt f. 113r, t9_v149_left.txt f. 130v,
t10_v260.txt f. 259r entries 101-111 and 204-225; README.txt), made on 28 Dec 2026 from the Foli@ IIIF images by an
AI agent with no repository access and no key. Those files are not edited. B keeps the digits as written, without
grouping: the digit strings are compared, then mapped onto the groups of the first parse (dudout/decryption.txt).

Rule (as servin1923 and trevino1878, "two copies"): a cipher word is sure only if it was sure in the count before
this collation and every digit of its groups is the same in both copies and doubted in neither. A digit that differs,
that one copy lacks, or that either copy doubts makes its word a hole. Nothing is settled by a look at the image or by
the decode. Doubts: every sign the first copy lists under "incertitudes", unless the entry itself calls it clear
("lisibles", "forme habituelle", "pas lu comme biffure"); every remark of the blind copy that puts a digit's identity
or the number of digits in question ("?", "or", "could be", "uncertain"), not remarks on ticks, spacing or the 4's
crossbar. f. 133 (view 151) has no blind copy and keeps its count (one copy, a disclosed limitation, as trevino1878's
first four telegrams and seggerde1540 R01-R10).

python3 -I collate.py           print the comparison, the words that become holes and the counts
"""
import difflib, json, pathlib, re

H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent

# ---------------------------------------------------------------- first copy (A)
A = {}
for l in (T / 'dudout' / 'test' / 'RELEVE-AVEUGLE-delmonte.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    r = l.split('\t')
    A[(r[1], int(r[3]))] = r[5]
PARSE = {}
for l in (T / 'dudout' / 'decryption.txt').read_text(encoding='utf-8').splitlines():
    f, run = l.split()[1], int(re.search(r'#(\d+)', l).group(1))
    PARSE[(f, run)] = re.search(r'\[ (.*?) \]', l).group(1).split()

# A's doubts: (run, context in A, offset, length, note). Context must occur once in the run.
A_DOUBTS = [
    (('110', 2), '441016', 2, 1, 'A: 1 of 44[1]016 "en forme de petit crochet incurvé, lu 1"'),
    (('110', 2), '441016', 4, 1, 'A: 1 of 4410[1]6 "en forme de petit crochet incurvé, lu 1"'),
    (('110', 2), '5994719', 5, 1, 'A: 1 between 7 and 9 "porte un point au-dessus"'),
    (('110', 9), '946990', 3, 2, 'A: "deux 9 (pas trois) après le 6"'),
    (('110', 11), '9454454966', 4, 1, 'A: 4 of 454[4]54 "possible surcharge (5→4 ?)"'),
    (('113', 1), '29491595', 4, 1, 'A: 1 between 9 and 5 "peut être le crochet du 5 plutôt qu\'un 1"'),
    (('113', 4), '00274015', 6, 1, 'A: 1 of 0[1]59 "ambiguïté trait/crochet du 5"'),
    (('113', 4), '0159159', 4, 1, 'A: 1 of 9[1]59 "ambiguïté trait/crochet du 5"'),
    (('113', 4), '629492', 3, 1, 'A: 4 of 629[4]9 "4 ou 9"'),
    (('113', 4), '5441101', 4, 1, 'A: second 1 of 4,1,1,0,1,6 "en petit crochet"'),
    (('113', 4), '5441101', 6, 1, 'A: 1 before 6 of 4,1,1,0,1,6 "en petit crochet"'),
    (('113', 4), '99455479', 3, 2, 'A: "55 ou 56 ou correction"'),
    (('113', 5), '919759', 1, 1, 'A: "1" or ":" (punctuation)'),
    (('113', 9), '9142691', 0, 1, 'A: the sign before the 9 read as the i of "portari"; "si c\'était un 1, suite = 19142691"'),
    (('130v', 1), '21201118211591', 9, 1, 'A: "long trait vertical avant 1159" not counted (a descender?)'),
    (('130v', 1), '1191450026', 4, 1, 'A: last digit of the line, in the binding, "5 ou 9"'),
]
# Not counted as figure doubts (noted): f. 113 run 2 digits 3-4 "lisibles"; f. 113 run 7 "pourrait être une
# date/autre chose" (whether 1773 is cipher, not what its digits are); f. 130v run 1 "11182 interlinéaire supposé
# remplacer le biffé" (its place, not its digits; B also sees it above the struck run).

# ---------------------------------------------------------------- blind copy (B)
B = {
    ('110', 1): ('l.06-07', '00,269,16569,|415491'),
    ('110', 2): ('l.08-09', '0477|6592?24,1591 0026,40,159,159,629,4,62,67,44,10,16,599,47,91 26271456'),
    ('110', 3): ('l.10', '61,21,15,91,97,69,94,90,46,94,5914'),
    ('110', 4): ('l.11', '1594,591641261492671 4,604520080'),
    ('110', 5): ('l.12', '9759144525'),
    ('110', 6): ('l.12-13', '951446215 91914 .|2691'),
    ('110', 7): ('l.14', '2245284'),
    ('110', 8): ('l.15-16', '1097|41591521591914279 1'),
    ('110', 9): ('l.17', '00,45,94,69,90,15,21,09,26,10,685'),
    ('110', 10): ('l.19', '9469901521592641'),
    ('110', 11): ('l.20', '05269454454966'),
    ('113', 1): ('l.07', '40216294 91595624'),
    ('113', 2): ('l.11', '01452008 4'),
    ('113', 3): ('l.13', '2622187'),
    ('113', 4): ('l.15-16', '002740159159|6294?92675441101659945647912627 1456'),
    ('113', 5): ('l.20', '9: 9759144525'),
    ('113', 6): ('l.21', '25782'),
    ('113', 7): ('l.21', '1773'),
    ('113', 8): ('l.22', '2142988'),
    ('113', 9): ('l.23', '9142691'),
    ('130v', 1): ('l.03-04', '2120 [struck: 55?504654] [above: 11182] 11591191 45|0026695550 4654'),
    ('130v', 2): ('l.04', '2011180'),
}
B_DOUBTS = [
    (('110', 2), '659224', 3, 2, 'B: "either 65922 4 or 659222 4 (two or three 2s)"'),
    (('110', 2), '441016', 2, 2, 'B: "10 read as 1 0 (looks like \'lo\')"'),
    (('110', 11), '9454454966', 1, 6, 'B: "the run 4544 is uncertain ... count of 4s: 3 or 4"'),
    (('113', 4), '629492', 3, 1, 'B: "the 4 after 629 is heavy/blotted (overwritten? ... could be 4 over 8 or another digit)"'),
    (('113', 4), '9945647', 3, 1, 'B: "5 in 9945 is uncertain (could be an S-shaped stroke or a struck digit)"'),
    (('113', 5), '99759', 0, 1, 'B: "9: = digit 9 followed by colon (or q: abbreviation?)"'),
    (('130v', 1), '21201118211591', 9, 1, 'B: "the 1 right after the strike may be part of the strike\'s end stroke"'),
    (('130v', 1), '1191450026', 4, 1, 'B: "45 written small and partly in the gutter: further digits may be lost"'),
]


def digits(s):
    s = re.sub(r'\[struck:[^\]]*\]', '', s)           # struck digits are not part of the final form
    return re.sub(r'\D', '', s)


def locate(s, ctx, off, n):
    i = s.find(ctx)
    assert i >= 0 and s.find(ctx, i + 1) < 0, (ctx, s)
    return set(range(i + off, i + off + n))


# ---------------------------------------------------------------- words (first count)
# (word, first group, last group) in the parse of dudout/decryption.txt; '?' = a hole before this collation.
# Elided articles go with their noun (all'Internunzio); a name code of several words counts its words, as the
# reading does (Ambasciatore di Francia, Religione Cattolica). Totals: 28, 16, 8 (and f. 133 18, not collated).
WORDS = {
    ('110', 1): [('alle', 0, 2), ('gioie', 3, 7)],
    ('110', 2): [('consegnate', 0, 6), ("all'Internunzio", 7, 17), ('di', 18, 18), ('Bruxelles', 19, 27)],
    ('110', 3): [('state', 0, 3), ('più', 4, 6), ('sicure', 7, 11)],
    ('110', 4): [('turbolenze', 0, 9), ('nella', 10, 11), ('Fiandra', 12, 13)],
    ('110', 5): [('prelato', 0, 4)],
    ('110', 6): [('recarmele', 0, 8)],
    ('110', 7): [('il', 0, 0), ('Texeira', 1, 2)],
    ('110', 8): [('di', 0, 0), ('portarmele', 1, 10)],
    ('110', 9): [('alla', 0, 1), ('visita', 2, 6), ("dell'Ambasciatore", 7, 10), ('di', 9, 10), ('Francia', 9, 10)],
    ('110', 10): [('visitarlo', 0, 7)],
    ('110', 11): [('da', 0, 0), ('lui', 1, 3), ('la', 4, 4), ('mano', 5, 6)],
    ('113', 1): [('in', 0, 0), ('Anversa', 1, 7)],
    ('113', 2): [('che', 0, 0), ('la', 1, 1), ('Fiandra', 2, 3)],
    ('113', 3): [("?l'{Hollanda}", 0, 2)],
    ('113', 4): [("all'Internunzio", 0, 11), ('di', 12, 12), ('?Bru{xe}lles', 13, 22)],
    ('113', 5): [('e', 0, 0), ('prelato', 1, 5)],
    ('113', 6): [('ministro', 0, 1)],
    ('113', 7): [('ecclesiastico', 0, 1)],
    ('113', 8): [('a', 0, 0), ('Roma', 1, 2)],
    ('113', 9): [('?{mele}', 0, 2)],
    ('130v', 1): [('agli', 0, 1), ('amici', 2, 3), ('et', None, (9, 9)), ('?{temer}', None, (10, 18)),
                  ('alli', 9, 11), ('nemici', 12, 15)],
    ('130v', 2): [('gli', 0, 0), ('amici', 1, 2)],
}
# f. 130v run 1 is read with the post-measurement correction 11 15 91 19 14 5[9] (et temer): 'et' rests on A's
# digit 9 (and the stroke before it that A did not count), 'temer' on A's digits 10-18 and a digit in the binding.
# f. 113 run 9 is read 19 14 26 91 (mele), a 1 that neither copy writes, before A's 9142691.
LETTER = {'110': 'f. 110, 6 Aug', '113': 'f. 113, copy of 16 Jul', '130v': 'f. 130v, Oct'}
F133 = (18, 13)


def spans(toks):
    out, i = [], 0
    for t in toks:
        out.append(set(range(i, i + len(t))))
        i += len(t)
    return out


def main():
    tot = dict(compared=0, same=0, differ=0, extra_b=0, doubted=0)
    holes_new, rows = [], []
    counts = {}
    for key in WORDS:
        a = A[key]
        line, braw = B[key]
        b = digits(braw)
        toks = PARSE[key]
        assert ''.join(toks) == a, key
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        a2b, bad, extra = {}, {}, 0
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal':
                for k in range(i2 - i1):
                    a2b[i1 + k] = j1 + k
            elif op == 'insert':
                extra += j2 - j1
                for k in (i1 - 1, i1):
                    if 0 <= k < len(a):
                        bad.setdefault(k, []).append('B has %r here, A nothing' % b[j1:j2])
            else:
                for k in range(i1, i2):
                    bad.setdefault(k, []).append('A %r, B %r' % (a[i1:i2], b[j1:j2] or '-'))
        doubt = {}
        for (k, ctx, off, n, note) in A_DOUBTS:
            if k == key:
                for i in locate(a, ctx, off, n):
                    doubt.setdefault(i, []).append(note)
        b2a = {v: k for k, v in a2b.items()}
        for (k, ctx, off, n, note) in B_DOUBTS:
            if k == key:
                for j in locate(b, ctx, off, n):
                    if j in b2a:
                        doubt.setdefault(b2a[j], []).append(note)
                    else:
                        doubt.setdefault(min(a2b, key=lambda x: abs(a2b[x] - j)), []).append(note)
        same = sum(1 for i in range(len(a)) if i not in bad)
        dd = sum(1 for i in doubt if i not in bad)
        tot['compared'] += len(a); tot['same'] += same; tot['differ'] += len(bad); tot['extra_b'] += extra
        tot['doubted'] += dd
        rows.append((key, line, a, b, len(a), same - dd, len(bad), dd, extra, bad, doubt))
        sp = spans(toks)
        for w, g0, g1 in WORDS[key]:
            ds = set(range(g1[0], g1[1] + 1)) if g0 is None else set().union(*sp[g0:g1 + 1])
            before = not w.startswith('?')
            why = sorted({n for i in ds for n in bad.get(i, [])} | {n for i in ds for n in doubt.get(i, [])})
            after = before and not why
            c = counts.setdefault(key[0], [0, 0, 0])
            c[0] += 1; c[1] += before; c[2] += after
            if before and not after:
                holes_new.append((key, w, why))
            elif not before:
                holes_new.append((key, w + ' (already a hole)', why))
    print('# Digits, run by run (A = first copy, B = blind copy)')
    print('folio run | B line | A digits | B digits | A | same, undoubted | differ | doubted | extra in B')
    for key, line, a, b, n, ok, df, dd, ex, bad, doubt in rows:
        print('%s #%d | %s | %s | %s | %d | %d | %d | %d | %d' % (key[0], key[1], line, a, b, n, ok, df, dd, ex))
        for i in sorted(set(bad) | set(doubt)):
            print('    A digit %d (%s): %s' % (i + 1, a[i], '; '.join(bad.get(i, []) + doubt.get(i, []))))
    print('\ntotal: %(compared)d digits of A compared; %(differ)d differ, %(extra_b)d extra digits in B; '
          '%(doubted)d doubted (same in both); %(same)d the same in both' % tot)
    print('\n# Words')
    for key, w, why in holes_new:
        print('%s #%d %s: %s' % (key[0], key[1], w, ' | '.join(why) if why else 'no digit concern'))
    print('\n# Counts (sure words before -> after)')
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
B_TABLE = {'101': '[..]lemagna.', '102': '[..]fian?a', '105': '[..]mb^re', '106': '< 106 [..]b^r. di francia',
           '111': '[..]mici', '204': '[..]ancesi.', '206': '[..]losia', '210': '[..]?h^e / [..]b^e?',
           '211': '[..]uerno', '212': '[..]olandà', '216': '[..]rantia (over a struck line)', '217': '[..]uerra',
           '220': '[..]ambio?', '221': '[..]rlanda', '224': '[..]p?s^e / [..]ys^e?', '225': '[..]rpe?o'}


def table():
    N = json.load(open(T / 'dudout' / 'nomenclator_f259.json', encoding='utf-8'))['codes']
    print('\n# Name list f. 259r, entries 101-111 and 204-225 (A = dudout/nomenclator_f259.json)')
    for k in sorted(set(B_TABLE) | {c for c in N if '101' <= c <= '111' or '204' <= c <= '225'}):
        print('%s | A: %s | B: %s' % (k, N.get(k, '(none)'), B_TABLE.get(k, '(not in the column)')))


if __name__ == '__main__':
    main()
