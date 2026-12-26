#!/usr/bin/env python3
"""Leona Vicario papers, Genaro Garcia, "Leona Vicario, heroina insurgente" (1910), plate 2 (printed p. 110): the two
pieces in the second alphabet (nine lines of verse, six lines of a letter), sign by sign, for two readers.
The LETTERS of this alphabet are not printed by Garcia; they are ours. Both readers are AI agents.
Self-contained: standard library only, key and transcriptions inline, no network. Run: python3 reproduce_plate2.py
Proposed reading, Claude (Anthropic) agents for Andrew Sabo, 26 Dec 2026. Code MIT, text CC BY 4.0. No image is reproduced."""
import re

# common sign code : (letter, description)
KEY = {
    'V':   ('a', 'v, plain'),                       'Y2':  ('b', 'Y, two crossbars'),
    'Vod': ('c', 'v, dot inside and dot below'),    'Yf':  ('d', 'Y with a foot bar'),
    'Vd':  ('e', 'v, dot inside'),                  'Yq':  ('f', 'Y, blot or loop on the arm; also used for q'),
    'Yd':  ('g', 'Y, dot(s) above'),                'Yb':  ('h', 'Y, bar above'),
    'Yp':  ('i', 'Y, dot below'),                   'Y':   ('l', 'Y, plain'),
    'W':   ('m', 'v, blot low on the right arm (blind reader: right arm crossed or knotted)'),
    'N':   ('n', 'closed box on a v'),              'Vub': ('n', 'v, bar below'),
    'Wo':  ('o', 'v, blot high on the right arm (blind reader: the m shape plus a separate stroke)'),
    'P':   ('p', 'Y, stem and blots'),              'Vp':  ('r', 'v, dot below'),
    'Vdd': ('s', 'v, two dots'),                    'Yt':  ('t', 'Y, one crossbar'),
    'Vb':  ('u', 'v, bar above (u or v)'),          'Vh':  ('z', 'v, hook on the left arm'),
}
# signs with no letter in the key
NOKEY = {'X': 'blot', 'Ydp': "Y, dot above and dot below (blind Y'.)", 'Wub': 'm shape with bar below, clogged (blind Vx_)',
         'Vbx': 'bar-above v with crossed arm, blotted (blind V-x)'}

# The blind reader wrote its own notation; this maps it to the common codes. Its transcriptions below are kept as written.
BLIND = {'V': 'V', 'Y': 'Y', "V'": 'Vd', "V'.": 'Vod', "V''": 'Vdd', "V''.": 'Vdd', 'V-': 'Vb', 'V.': 'Vp', 'V_': 'Vub',
         'V#': 'N', 'Vh': 'Vh', 'Vx': 'W', 'Vx,': 'Wo', 'YT': 'Yf', 'Y1': 'Yt', 'Y2': 'Y2', "Y''": 'Yd', 'Y-': 'Yb',
         'Y.': 'Yp', 'Yx': 'Yq', "Yx'": 'P', "Y'.": 'Ydp', 'Vx_': 'Wub', 'V-x': 'Vbx', '[]': 'X', '[xx]': 'X'}
# A trailing comma is the blind reader's "separate slanting stroke below right" (the first reader takes such strokes as
# word dividers). It is dropped here, except in 'Vx,', which the blind reader's key gives as o.

def blind_codes(text):
    out = []
    for tok in text.split():
        if tok == '/': continue                                 # gap in the line
        tok = re.sub(r'\((blotted|blot|T)\)', '', tok).rstrip('?')
        if tok != 'Vx,': tok = tok.rstrip(',')
        out.append(BLIND[tok])
    return out

# ---- FIRST READER (PLATE2.md): written as sign/letter pairs, so the signs were recorded together with the reading. ----
# '-' = no letter taken. Word-dividing commas are left out (they are not signs).
FIRST = {
 'C1': 'Vod/c V/a Vh/z V/a Yf/d Wo/o Vp/r Yq/q Vd/u Vb/e Vd/e N/n V/-',
 'C2': 'Y/l V/a Vdd/s Vod/c Vb/u W/m Y2/b Vp/r Vdd/[e]s',
 'C3': 'Vod/c V/a Vh/z V/a Vub/n Yf/d Wo/o V/a Vub/n Yf/d V/a Vdd/s',
 'C4': 'Vub/n Wo/o Vod/c V/a X/- Vod/c Vd/e Vdd/s Vd/e Vub/n Y/l V/a Vdd/s',
 'C5': 'Vod/c Vb/u W/m Y2/b Vp/r Vd/e Vdd/s Vod/c V/a Vh/z V/a Vd/e Vub/n',
 'C6': 'Y/l V/a Vdd/s Yq/f V/a Y/l Yf/d V/a Vdd/s',
 'C7': 'P/p Wo/o Vp/r Yq/q Vb/u Vd/e Vb/e Vub/n Y/l V/a Vd/s Vod/c Vb/u W/m X/-',
 'C8': 'Y2/b V/r Vd/e Vdd/s Vdd/s Yp/i Y/l Vd/e Vd/e N/n Vod/c Vb/u W/m Y2/b Vp/r V/a Vdd/s',
 'C9': None,
 'A1': 'Vb/e Vdd/s Yt/t Yp/i W/m Y2/d Wo/o Yb/h Vd/e Vp/r W/m V/a N/n Wo/o',
 'A2': 'Vod/c Vb/e Y/l Vd/e Yf/b Vp/r V/a Vp/r Vb/e Yt/t Vb/e V/a Yp/l Vd/e Vdd/s Vdd/s',
 'A3': 'Yp/i N/n N/n Wo/o Vb/v Vd/e Y2/d V/a Yt/d Yp/i Wo/o Yd/g Vp/r V/a Vod/c Yp/i',
 'A4': 'V/a Vdd/s V/a Yf/d Yp/i X/o Vdd/s Vd/e Vdd/s Yt/t Wo/o Yp/i Y2/b Vb/u Vd/e',
 'A5': 'N/n V/a P/p Vd/e Vp/r Wo/o Vod/c Wo/o N/n Vb/e Y/l Yf/d Vd/e Vdd/s',
 'A6': 'Vd/e Wo/o N/d Vd/e Vb/v Vd/e Y/l Y/l Wo/o',
}
# ---- BLIND SECOND READER (blind2/STEP1_SIGNS.md, STEP2.md): signs in its notation, then its letter for each sign. ----
# Verses: signs were written before any reading was attempted. Letters follow blind2/STEP1_READING.md and STEP2.md,
# aligned sign by sign here; letters its text supplies without a sign (in [ ]) are not counted. '.' = no letter taken.
SECOND = {
 'C1': ("V'. V Vh V YT Vx V., Yx V' V-, V' V# V", 'c a z a d o r q e v e n a'),
 'C2': ("Y V V'', V'. V- Vx Y2 V. V''", 'l a s c u m b r s'),
 'C3': ("V'. V Vh V V_ YT Vx, V V_ YT V V''", 'c a z a n d o a n d a s'),
 'C4': ("V_ Vx, V'. V [] V''.? V' V'', V' V_, Y V V'", 'n o c a . c e s e n l a s'),
 'C5': ("V'. V- Vx Y2 V. V' V'' / V'.? V Vh V, V' V_", 'c u m b r e s c a z a e n'),
 'C6': ("Y V V'', Yx V Y YT V V'',", 'l a s f a l d a s'),
 'C7': ("Yx' Vx V. Yx V- V', V- V_, Y V? V' V'. V- Vx Vx_?", 'p o r q u e e n l a s c u m .'),
 'C8': ("Y1 V V' V' V'', Y.? Y, V', V' V# V'. V- Vx Y2 V. V? V'", '. . . . . . . . e n c u m b r a .'),
 'C9': None,
 'A1': ("V- V'' Y1 Y. Vx Y2 Vx, Y- V' V. Vx? V V# Vx,", 'e s t i m d o h e r m a n o'),
 'A2': ("V'. V- Y V' YT V. V V. V-, Y1 V-, V Y. V- V'', V''", 'c e l e b r a r e t e a y e s s'),
 'A3': ("Y. V#, V# Vx V- V' Y2 V Y1, Y'. Vx, Y'' V. V? V'. Y.", 'i n n o v e d a d y o g r a c i'),
 'A4': ("V V'', V, YT Y. [] V'', V'.? V'' Y1 Vx Y., Y2 V- V'',", 'a s a d i o s e s t o i b u e'),
 'A5': ("V# V,(T) Yx'(blotted) V'.? V. Vx, V'. Vx V# V' Y YT V' V''", 'n a p e r o c o n e l d e s'),
 'A6': ("V' V-x(blot) [xx] V''? V- V' Y Y Vx", 'e o d e v e l l o'),
}
# '?' = the blind reader's own doubt; it stays in the strings above and is printed under 'as written'.
# The blind reader gave its letters as running text; matching them to single signs was done in assembling this file.
# Its STEP1_SIGNS.md header says "100 signs" for the verses; its eight lines as listed hold 101 (with the blot).
# A1: the file also notes "(then a blotted b-like mark)" after the last sign. It is not counted as a sign.

# Readers' stated reasons for signs that do not fit: (reader, line, sign position counted from 1) : reason.
UE, BD, STROKE = 'u and e exchanged', 'b and d exchanged', 'm shape for o: stroke of the o missing'
FQ = 'f shape used for q'
WHY1 = {
 ('C1',8): FQ, ('C1',9): UE, ('C1',10): UE, ('C1',13): 'spare a', ('C2',9): 'e left out', ('C4',5): 'blot',
 ('C7',4): FQ, ('C7',7): UE, ('C7',11): 'e sign for s', ('C7',15): 'blot', ('C8',2): 'a sign for r',
 ('A1',1): UE, ('A1',6): BD, ('A2',2): UE, ('A2',5): BD, ('A2',9): UE, ('A2',11): UE, ('A2',13): 'i sign for l',
 ('A3',7): BD, ('A3',9): 't sign for d', ('A4',6): 'blot', ('A5',10): UE, ('A6',3): 'n sign for d',
}
WHY2 = {
 ('C1',6): STROKE + ', decided by sense', ('C1',8): 'f and q share a shape in this scan',
 ('C4',5): 'blot', ('C4',6): 'the c/z sign after the blot is irregular', ('C4',13): 'one dot (e) where s needs two',
 ('C7',2): STROKE, ('C7',4): 'f and q share a shape in this scan', ('C7',7): 'e written with a bar (= u)',
 ('C7',11): '"las" again with one dot', ('C7',15): 'last sign clogged', ('C8',17): 'no letter taken from the last sign',
 ('A1',1): 'bar sign taken as e', ('A1',6): 'b and d swapped', ('A2',2): 'bar sign taken as e',
 ('A2',5): 'b and d swapped', ('A2',9): 'bar sign taken as e', ('A2',11): 'bar sign taken as e',
 ('A2',14): 'bar sign taken as e',
 ('A3',4): STROKE, ('A3',7): 'b and d swapped', ('A3',9): 't with a stroke taken as d', ('A3',10): 'taken as y; not in the key',
 ('A3',11): STROKE, ('A4',6): 'blot taken as o', ('A4',8): 'c sign taken as e', ('A4',11): STROKE,
 ('A4',15): 's sign taken as e', ('A5',4): 'c sign taken as e', ('A5',8): STROKE,
 ('A6',2): 'blotted sign taken as o (weakest place)', ('A6',3): 'blot taken as d (weakest place)',
 ('A6',4): 'two-dot sign taken as e (weakest place)', ('A6',9): STROKE,
}

def first_line(n):
    if FIRST[n] is None: return None
    pairs = [p.split('/') for p in FIRST[n].split()]
    return [p[0] for p in pairs], ['.' if p[1] == '-' else p[1] for p in pairs]

def second_line(n):
    if SECOND[n] is None: return None
    signs, taken = blind_codes(SECOND[n][0]), SECOND[n][1].split()
    assert len(signs) == len(taken), (n, len(signs), len(taken))
    return signs, taken

def letter(sign): return KEY[sign][0] if sign in KEY else '?'
def fits(sign, taken):                                          # u/v and i/y are one letter in this spelling
    return taken == letter(sign) or (sign, taken) in (('Vb', 'v'), ('Yp', 'y'))

READERS = (('FIRST READER', first_line, WHY1), ('BLIND SECOND READER', second_line, WHY2))
PIECES = (('VERSES, nine lines', ['C%d' % i for i in range(1, 10)]), ('LETTER, six lines', ['A%d' % i for i in range(1, 7)]))
# lines for which a reader recorded no sign-by-sign transcription
NOTE9 = {'FIRST READER': 'signs_recorded = False. "About 11 broken signs ... then two small marks". NOT READ.',
         'BLIND SECOND READER': 'signs_recorded = False. "About 11 signs, mostly inverted". Its reading file says only that, '
         'turned upside down, it starts V, Y2, V\'., Y with foot, V\' (a b c d e): an alphabet, not text (medium confidence).'}
TEXT = {
 ('FIRST READER', 0): 'Cazador que en las cumbres cazando andas, no caces en las cumbres, caza en las faldas, porque en las '
                      'cumbres si le encumbras ...',
 ('BLIND SECOND READER', 0): 'Caza[do]r q[ue ven] a las cumbr[e]s, cazando andas; no ca[c]es en la[s] cumbres, caza en las '
                             'faldas; p[o]rque [e]n la[s] cum[bres] ........ encumbra.',
 ('FIRST READER', 1): 'Estim[a]do hermano: celebrare te alles sin novedad; io, gracias a Dios, estoi buena, pero con el deseo '
                      'de vello',
 ('BLIND SECOND READER', 1): '[E]stim[ad]o hermano: c[e]le[b]rar[e] t[e] ay[e]s sin n[o]ve[da]d; yo gracias a Di[o]s [e]st[o]i '
                             'bu[e]na, p[e]ro c[o]n el des[e][o] [de] vell[o].',
}

print('KEY (second alphabet)')
for k, (v, d) in KEY.items(): print(f'  {k:4} {v}  {d}')
print('  no letter in the key: ' + '; '.join(f'{k} = {d}' for k, d in NOKEY.items()))

for who, get, why in READERS:
    print(f'\n{who}: key applied sign by sign')
    if who == 'FIRST READER': print(' signs recorded as sign/letter pairs, together with the reading')
    else: print(' signs in its own notation, then mapped; its letters were matched to the signs when this file was assembled')
    for p, (title, names) in enumerate(PIECES):
        print(f'\n {title}')
        total = fit = bad = none = 0
        for n in names:
            L = get(n)
            if L is None:
                print(f'  {n}  {NOTE9[who]}'); continue
            signs, taken = L
            miss = [(k, s, t) for k, (s, t) in enumerate(zip(signs, taken), 1) if not fits(s, t)]
            nl = sum(t == '.' for t in taken)
            total += len(signs); fit += len(signs) - len(miss); bad += len(miss) - nl; none += nl
            print(f'  {n}  signs {len(signs):2}  fit {len(signs) - len(miss):2}  not fitting {len(miss)}')
            if who == 'BLIND SECOND READER':
                print(f'      as written : {SECOND[n][0]}')
            print(f'      signs : {" ".join(signs)}')
            print(f'      key   : {"".join(letter(s) for s in signs)}')
            print(f'      taken : {"".join(taken)}')
            for k, s, t in miss:
                if t == '.' and (p, n, who) == (0, 'C8', 'BLIND SECOND READER') and k <= 8:
                    continue
                got = 'no letter' if t == '.' else t
                print(f'        sign {k:2} {s}: key {letter(s)}, taken {got}: {why.get((n, k), "no reason given")}')
            if who == 'BLIND SECOND READER' and n == 'C8':
                print('        signs 1-8: NOT READ (strict values only; they make no Spanish)')
        print(f'  TOTAL signs {total}, fit {fit}, not fitting {total - fit} (read as another letter {bad}, no letter taken {none})')
        print(f'  reading adopted: {TEXT[(who, p)]}')

def align(a, b):
    """Minimum edit alignment on the letter the key gives each sign."""
    D = [[i + j if i * j == 0 else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            D[i][j] = min(D[i-1][j-1] + (letter(a[i-1]) != letter(b[j-1])), D[i-1][j] + 1, D[i][j-1] + 1)
    i, j, out = len(a), len(b), []
    while i or j:
        if i and j and D[i][j] == D[i-1][j-1] + (letter(a[i-1]) != letter(b[j-1])): out.append((a[i-1], b[j-1])); i -= 1; j -= 1
        elif i and D[i][j] == D[i-1][j] + 1: out.append((a[i-1], '-')); i -= 1
        else: out.append(('-', b[j-1])); j -= 1
    return out[::-1]

print('\nNOTE: f and q share one sign (Yq); q read from it is counted as not fitting, as in our posted totals.')

print('\nTWO READERS COMPARED (agreed = the signs each saw give the same key letter; aligned by minimum edit)')
for title, names in PIECES:
    print(f'\n {title}')
    tot = [0, 0, 0]
    for n in names:
        a, b = first_line(n), second_line(n)
        if a is None or b is None:
            print(f'  {n}  not compared: signs not recorded'); continue
        A = align(a[0], b[0])
        same = sum('-' not in (x, y) and letter(x) == letter(y) for x, y in A)
        one = [(x, y) for x, y in A if '-' in (x, y)]
        diff = [(k, x, y) for k, (x, y) in enumerate(A, 1) if '-' not in (x, y) and letter(x) != letter(y)]
        tot = [tot[0] + same, tot[1] + len(diff), tot[2] + len(one)]
        notes = [f'slot {k} {x}/{y}' for k, x, y in diff] + [f'slot {k} {x}/{y}' for k, (x, y) in enumerate(A, 1) if '-' in (x, y)]
        print(f'  {n}  agreed {same:2}  differ {len(diff)}  one reader only {len(one)}  {"; ".join(notes)}')
    print(f'  all  agreed {tot[0]}, differ {tot[1]}, one reader only {tot[2]}')
