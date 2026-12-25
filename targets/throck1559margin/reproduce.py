#!/usr/bin/env python3
"""Margin of BL Add MS 4136 f. 32 (DECODE R2988) against Throckmorton's letter of 10 July 1559.

Self-contained, standard library only. Run: python3 reproduce.py        (all results, under two minutes)
                                            python3 reproduce.py --lines (also the table used in READING.md)

What it does
 1. Holds a sign table frozen from the three starred lines at the foot (TABLE).
 2. Lays that table, in order, on the main block (M00 to M09 of the margin, which the table was not taken from)
    against the words of the letter, and scores the fit. Nothing is refitted.
 3. Does the same with the letter's words shuffled and with the table's values shuffled (fixed seed).
 4. Repeats 2 and 3 on the crowd project's own first transcription.
 5. Grades every group of a lay made by hand (LAY) with a mechanical rule: firm / fits / not read.
 6. Repeats 2, 3 and 5 after two pairs of signs are separated on the image. That change was made
    by someone who knew the letter, so it is reported apart and is not used as evidence.

Sources: letter text, D. Bourdeau, cyphersolver.com/throck1559.html (CC BY 4.0); first transcription (CROWD),
the same project, targets/throck1559margin/margin_transcription.txt (CC BY 4.0); second reading (SECOND), 25 Dec 2026.
Text CC BY 4.0, code MIT.
"""
import random, re, sys, time
from collections import Counter

SEED, N, NV = 1559, 200, 100  # random seed; shuffles of the words; shuffles of the table's values

LETTER = """It may please your Majesty to be advertised that whereas I sent letters to the same by maister Gray of the
eight of this moneth at five of the clock in the afternoone and UNK by Carew letters of the same date written at
midnight touching the French King's state UNK I iudge your Majesty will be desirous to be further enformed thereof UNK
then UNK it not conuenient to put in to writing the hoole discours of such things as I wish your Majesty to have
knowledge of considering the present time have I iudged it best to dispatche this gentelman to whom I enforme the same
of the state of all UNK here at good lenght to whom it may please your Majesty to giue credit He hath since his coming
on this side done your Majesty diuerse and sundry wais so good and painfull seruice as he hath deserud to be well
considered and rewarded beseching your Majesty to be so much his good and gracious lady as he may perceiue his seruice
hath bin acceptable wherof I have had good experience as I shal be able to declare more plainli and particularly to
your Majesty when it shall please the same to command me to attend upon your Majesty And UNK I beseche God to preserue
your Majesty in health welth and all felicite UNK Paris the tenth of July""".split()      # UNK = unread in the letter

# Second reading, as first saved. Signs joined by +; dots kept; / : [ ] { } < and _(x) are marks, not signs.
SECOND = r"""
M00 y+r u^i:
M01 i u+y z+p+l. t .z+v+p+7 s l^6 a p+v -+i+i+r+6 a o p^u. n u+y+p+v+.r? h+y th o .y+h+v th i: u+O
M02 i 7+y+r. th o c+-_(z:) \ o .u+n+\. h .-+6. n c^r+e? -+e+i+i+r+6 th o p^u. 7 i: e+r+i+\ i. u+y+7+y+h+i
M03 i+e._(3) o p+v ^(h+z h+y) i. l_(a+\) a a_(h+7) y+r u^i. e+y+-+r 7+l+r.+6 t 7+r+o+r z.+y+7 o+th -+z. 6 a o+z
M04 i v e+v+i.+v a a_(i) \ e+r+i+3' o i.+= 7+6+c.+r+6 th 6_(.e) s+z+p 6 a e+6+l. y+r u^i. a h+v z+7+e+O+r+h. th
M05 e+y+7+m o z+v i+u. 6. a a_(h+7) i r+p+v a 7+6+a+-+e? h+v+-+u+\ i. w e+\ z+y. o p^u: th o p+v+i:
M06 th - s+z+p i+r: i h_(7) -+e+y+v m i u+y z+p+l. y^i+r u^i. a h+y+r. e+r+7+i a i i^o p+z.
M07 i+6 e+3+z? .\ s+z+7. 7+\. th L 7+i+v+p. h 6_(h+e+y) 3+y+6 6. h_(7) h a+y+7+= p+r+v+c. 6 i i^o 7+p+r+v+7
M08 t e+= e+p+7+r+7 h r+e+r+7+7 n+p+e+h o q u^i: t 6. O_(e) :6 h_(7) h h+r^c+.6 -+z+y 6 i u+y a+r+e+o+v. i+6
M09 p+r+v+c. i^o n+\ c'+c+z+7 l^th i h+v h_(7) s+r+r+y+z. 6 a 6+l n+i. i^z. a 7+c+-+r: u+r. z+y+\
D10 .h+r+6+7 u_(-). u+r s+u+r+v+\ a o q.+\+p u^i:
S11 z'+\+-+y h a^r+v+c+-+r+-+y a y+r u^i: l+\ .i 6+l z.+p. o p^u: a e+u+h u. a
S12 'i+i+h .a+\ y+r u^i: h o+6 i n+p+q. h_(7) a z.+p+r+v. y+r. u^i: \ i.+-+o e+O h
S13 - L+-+c+i: alpha a^r+p o i+\+o th v._(-+y)
"""   # D10 leaves out the two clear figures, 8 and 1559. The struck-out group in M03 is left out.

CROWD = r"""
M01 u+d z+e+l' t i'+v+e+r s i^6? d? u+h - y+y+d^? c+o+o+p' u: n u+d+v^r y+d th o 'd+y+v th : u+O
M02 h+u+i. th o c- z: o+i o+i+u+n+i. h '.6. n c+r+e - e+l+l+r+d th o+c+p". 7 e+r+l i .u+o+z+d
M03 z: o+i? d? d^? u' d h+7 y+r u:' e+y+n 7+p+r.6 t l+o+r+r '.l+7 th - z: 6 d o+z
M04 v e+h+i.+v a a- i e+y+r+z' o i.+= 7+6+c.+d th 6 6^h: o+z^? 6 i e+6'. y+r u' a+l h+-? e+h. th
M05 e'+h+7+m o+c v i+u. 6. 6. a a^(h+7) i p+v a+7+6+d h' .: y+v+-+i i+u. w h: i'+z. o c+p" th o+p'+v i:
M06 6 - o+y r+r. i h^7 -e+h w i u+d z+e+l' d+r u' a e+y+u. .e+7 i+r+c a i i^o p+z.
M07 i^6 u+z .i i: e+h+z. 7 7+i. th l 7+v+p. h 6^h+o e+d^6 6. h^7 h a+d a+d+l= p+w+c. 6 i i^o 7+p+r
M08 t e= e'+h+r+r+7 h r+e. r+e+7+7 7+p+e+h+7 o q u" t 6. a^h i+6 h^7 7+y+c: .6 -+z+d 6 i u+d a+r+a?
M09 p+w+c. i^o n+i i'+c+c+r+r+7 p+th a h+v h^7 e+y+u+d+z: 6 a d? n. i -+z. a 7 -+r: u+r. z+d+i
"""   # the braced editorial notes in M03, M04 and M06 are left out

# Frozen from the starred lines S11 to S13 only.
TABLE = {'z':{'p'}, 'p':{'s'}, 'r':{'r'}, '\\':{'n'}, 'y':{'y'}, '-':{'l'}, 'o':{'th'}, 'a':{'t','p'},
         'h':{'nd','g'}, 'u':{'m'}, 'c':{'c'}, 'i':{'t'}, 'l':{'wh'}, '6':{'s'}, 'L':{'f'}, '7':{'d'},
         'n':{'b'}, 'q':{'ch'}, 'th':{'OF'}, 'e':{'w'}}
# Which signs are called firm was decided after seeing how each did in the main block too; it affects the marks, not the scores.
FIRM = set('p \\ h u r 6 o - c a i 7 n th'.split())     # the rest are doubtful even where they fit

# Hand lay: for each group, the place of the letter's word (0 = It); x = no word of the letter offered.
LAY = {
'M00':'3 4',
'M01':'0 1 2 5 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24',
'M02':'25 26 27 28 29 30 31 32 33 x 35 36 37 38 39 40 41 x 42 43 44',
'M03':'45 46 49 47 48 x x 51 52 53 54 55 57 58 60 61 62 x x x x',
'M04':'66 67 68 69 70 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88',
'M05':'89 90 91 92 93 94 95 96 97 98 99 101 x 103 104 105 106 107 108 109 110',
'M06':'111 112 x 114 115 116 117 119 120 121 122 123 124 125 126 127 x 128 129 130',
'M07':'131 132 133 135 136 x x 139 140 141 142 143 144 145 146 147 148 149 150 151',
'M08':'152 154 155 156 157 158 x x 160 161 163 164 165 166 167 168 169 170 171 172 173 174',
'M09':'175 176 177 178 179 180 181 183 184 185 186 187 188 189 190 191 192 193',
'D10':'x x x x x x x x',
'S11':'193 194 195 196 197 198 199 200 201 202 203 204 205 206 207 208',
'S12':'209 210 211 212 213 x 215 216 217 218 219 220 221 222 223 224 225',
'S13':'226 227 x 229 230 231 232 233'}

# Words the letter does not have, or has unread, offered for some groups: (line, group from 1, word, what it is).
OFFER = [('M02',10,'also','unread sign after "and"'), ('M03',7,'whereupon','unread group before "I iudge"'),
         ('M03',21,'think','unread, before "it [?not] conuenient"'), ('M05',15,'can','their [?I]; issue #1766 has "can"'),
         ('M06',3,'things','open code sign r after "all"'), ('S12',6,'thus','open code sign v after "And"'),
         ('D10',1,'endorsed','date line'), ('D10',3,'mr','date line'), ('D10',4,'throckmorton','date line'),
         ('D10',5,'to','date line'), ('D10',6,'the','date line'), ('D10',7,'queens','date line'), ('D10',8,'majesty','date line')]

# Third look at the image, by someone who knew the letter. Two labels each cover two shapes:
#   a = backward c, but also a small hook like a j;  i = rising stroke, but also an upright stroke.
# (line, group number from 1): new label. Values from the starred lines: j from July, 1 from health.
THIRD = {('M01',8):'j', ('M03',8):'j', ('M03',9):'j', ('M03',20):'j', ('M04',15):'j', ('M05',6):'j', ('M05',7):'j',
         ('M09',6):'j', ('M09',11):'j', ('D10',2):'j', ('S13',8):'j',
         ('M04',9):'1', ('M06',4):'1', ('M06',18):'1', ('M06',19):'1', ('M07',1):'1', ('M07',18):'1', ('M07',19):'1',
         ('M08',19):'1', ('M08',22):'1', ('M09',2):'1', ('M09',14):'1', ('S12',15):'1'}

SPELL = {'preserue':'preserve','seruice':'service','deserud':'deservd','giue':'give','diuerse':'diverse',
         'perceiue':'perceive','conuenient':'convenient','iudge':'judge','iudged':'judged'}

def norm(w): w = w.lower().replace("'", ''); return SPELL.get(w, w)

def parse(text, merge_d=False):
    out = {}
    for ln in text.strip().splitlines():
        ln = ln.strip()
        if not ln: continue
        name, *gs = ln.split(); out[name] = []
        for g in gs:
            g = re.sub(r"[.:'\"?]", '', re.sub(r'[_()^]', '+', g))
            p = [('y' if merge_d and q == 'd' else q) for q in g.split('+') if q]
            if p: out[name].append(p)
    return out

# ---------- the scored test: consonants as in the independent check (doubles written once) ----------
def skel(w):
    if w in ('i', 'a'): return ('I' if w == 'i' else 'A',)
    if w == 'of': return ('OF',)
    out, i = [], 0
    while i < len(w):
        if w[i:i+2] in ('th', 'ch', 'sh', 'wh', 'nd'): out.append(w[i:i+2]); i += 2; continue
        c = w[i]; i += 1
        if c in 'aeiou' or (c == 'y' and out and i < len(w)): continue
        c = 'c' if c == 'k' else c
        if not out or out[-1] != c: out.append(c)
    return tuple(out) or (w[0].upper(),)

def one(g, w, T, trace=False):
    """Best in-order lay of one group on one word: +1 value agrees, -1 disagrees, -0.2 sign has no value,
    -0.5 sign left over, -0.15 consonant not written."""
    n, m = len(g), len(w); d = [[-.15*j for j in range(m+1)]]
    f = lambda x, y: (1. if y in T[x] else -1.) if x in T else -.2
    for i in range(1, n+1):
        r = [d[i-1][0]-.5]
        for j in range(1, m+1): r.append(max(d[i-1][j]-.5, r[j-1]-.15, d[i-1][j-1]+f(g[i-1], w[j-1])))
        d.append(r)
    if not trace: return d[n][m]
    i, j, o = n, m, []
    while i:
        if j and abs(d[i][j]-d[i-1][j-1]-f(g[i-1], w[j-1])) < 1e-9: o.append((g[i-1], w[j-1])); i -= 1; j -= 1
        elif abs(d[i][j]-d[i-1][j]+.5) < 1e-9: o.append((g[i-1], None)); i -= 1
        else: j -= 1
    return o[::-1]

def scores(M, words, T):                      # every kind of group against every kind of word, once
    ks = sorted(set(map(skel, words)))
    return {g: {k: one(g, k, T) for k in ks} for g in set(map(tuple, M))}

def lay(M, words, S, trace=False):            # order kept; 0.3 for a group or a word passed over
    K = [skel(w) for w in words]; m = len(K); D = [[-.3*j for j in range(m+1)]]
    for g in M:
        s = S[tuple(g)]; p = D[-1]; r = [p[0]-.3]; last = r[0]
        for j in range(m):
            b = p[j]+s[K[j]]; x = p[j+1]-.3
            if x > b: b = x
            if last-.3 > b: b = last-.3
            r.append(b); last = b
        D.append(r)
    if not trace: return D[-1][m]
    i, j, o = len(M), m, []
    while i and j:
        if abs(D[i][j]-D[i-1][j-1]-S[tuple(M[i-1])][K[j-1]]) < 1e-9: o.append((i-1, j-1)); i -= 1; j -= 1
        elif abs(D[i][j]-D[i-1][j]+.3) < 1e-9: i -= 1
        else: j -= 1
    return D[-1][m], o[::-1]

def fitcount(M, words, S, T):
    ok = no = 0; per = Counter()
    for i, j in lay(M, words, S, True)[1]:
        for a, b in one(M[i], skel(words[j]), T, True):
            if a in T:
                good = b in T[a]; ok += good; no += not good; per[a, good] += 1
    return ok, no, per

def test(title, M, words, T, rnd, full=True):
    S = scores(M, words, T); real = lay(M, words, S)
    print(f"\n{title}\n  {len(M)} groups, {sum(map(len, M))} signs, {len(words)} letter words\n  REAL SCORE {real:.1f}")
    if not full: return S
    c = []
    for _ in range(N): x = words[:]; rnd.shuffle(x); c.append(lay(M, x, S))
    print(f"  letter's words shuffled, {N} times: mean {sum(c)/N:.1f}, best {max(c):.1f}")
    c = []
    for _ in range(NV): v = list(T.values()); rnd.shuffle(v); c.append(lay(M, words, scores(M, words, dict(zip(T, v)))))
    print(f"  table's values shuffled, {NV} times: mean {sum(c)/NV:.1f}, best {max(c):.1f}")
    return S

# ---------- grading the hand lay ----------
def cons(w):                                  # consonants for grading: doubles kept, sh split
    if w == 'i': return ['I']
    if w == 'of': return ['OF']
    tail = ['OF'] if w in ('wherof', 'thereof') else []
    if tail: w = w[:-2]
    out, i = [], 0
    while i < len(w):
        if w[i:i+2] in ('th', 'ch', 'wh', 'nd'): out.append(w[i:i+2]); i += 2; continue
        c = w[i]; i += 1
        if c in 'aeiou' or (c == 'y' and out and i < len(w)): continue
        out.append('c' if c == 'k' else c)
    return out+tail

def grade(g, word, T, firm):
    """firm: every sign is on the FIRM list and writes, in order, a consonant of the word with its frozen value.
    fits: exactly one sign fails that, and at least one passes. not read: the rest.
    Also: a firm first sign must write the word's first consonant. A lone sign must write the only consonant of the
    word, or a word of two letters. Lone a and lone i stand for more than one word, so they are never better than fits."""
    if word is None: return 'not read', 0
    K = cons(word); n, m = len(g), len(K)
    ok = lambda i, j: K[j] in T.get(g[i], ()) and not (g[i] == 'a' and (K[j] == 't') != (n == 1))
    best = {}
    def go(i, j):                             # most firm matches, then most doubtful signs in their own value
        if i == n: return (0, 0, ())
        if (i, j) not in best:
            a = go(i+1, j); r = (a[0], a[1], ((i, None),)+a[2])
            for k in range(j, m):
                if ok(i, k):
                    a = go(i+1, k+1); f = g[i] in firm; r = max(r, (a[0]+f, a[1]+(not f), ((i, k),)+a[2]), key=lambda t: t[:2])
            best[i, j] = r
        return best[i, j]
    good, _, path = go(0, 0); bad = n-good; first = path[0][1]
    if g[0] in firm and first not in (0, None): return 'not read', good
    if n == 1:
        if not good or (len(set(K)) > 1 and len(word) > 2): return 'not read', good
        return ('fits' if g[0] in 'ai' else 'firm'), good
    return ('firm' if not bad else 'fits' if bad == 1 and good else 'not read'), good

def graded(R, T, firm):
    rows = []
    for ln, pl in LAY.items():
        pl = pl.split(); assert len(pl) == len(R[ln]), (ln, len(pl), len(R[ln]))
        for k, (g, p) in enumerate(zip(R[ln], pl)):
            w = None if p == 'x' else LETTER[int(p)]
            c, good = grade(g, norm(w) if w else None, T, firm); rows.append((ln, k, g, p, w, c, good))
    return rows

def tally(rows, title):
    print(f"  {title}")
    for nm, keep in (('main block M00-M09', 'M'), ('date line D10', 'D'), ('starred lines S11-S13', 'S'), ('whole margin', 'MDS')):
        r = [x for x in rows if x[0][0] in keep]; c = Counter(x[5] for x in r)
        part = sum(1 for x in r if x[5] == 'not read' and x[6] > 1); none = sum(1 for x in r if x[4] is None)
        print(f"    {nm:22s} {len(r):3d} groups: firm {c['firm']:3d}, fits {c['fits']:3d}, not read {c['not read']:3d}"
              f"  (of these, two or more firm signs in place {part}, no letter word {none})")

if __name__ == '__main__':
    t0 = time.time(); rnd = random.Random(SEED)
    R = parse(SECOND); star = LETTER.index('plainli')
    idx = [i for i in range(star+1) if LETTER[i] != 'UNK']; words = [norm(LETTER[i]) for i in idx]
    keys = [(l, k) for l in R if l[0] == 'M' and l != 'M00' for k in range(len(R[l]))]; M = [R[l][k] for l, k in keys]
    print(f"seed {SEED}; {N} shuffles of the words and {NV} of the values per control. The table comes from S11-S13; the scored groups are M01-M09.")
    S = test('A. SECOND READING, main block', M, words, TABLE, rnd)
    ok, no, per = fitcount(M, words, S, TABLE); tot = sum(map(len, M)); free = sum(x not in TABLE for g in M for x in g)
    print(f"  signs laid on the letter that have a frozen value: {ok} fit, {no} do not ({100*no/(ok+no):.0f}% do not)")
    print(f"  of all {tot} signs: {ok} fit ({100*ok/tot:.0f}%), {no} do not, {free} have no frozen value, "
          f"{tot-ok-no-free} are in groups the program passed over")
    c = []
    for _ in range(30): x = words[:]; rnd.shuffle(x); c.append(fitcount(M, x, S, TABLE)[:2])
    print(f"  same count with the words shuffled, 30 times: mean {sum(a for a, _ in c)/30:.0f} fit of {sum(a+b for a, b in c)/30:.0f} laid"
          f" ({100*sum(a for a, _ in c)/sum(a+b for a, b in c):.0f}%), most {max(a for a, _ in c)}")
    print('  per sign, fits/does not:', ', '.join(f"{s} {per[s, True]}/{per[s, False]}" for s in TABLE if per[s, True]+per[s, False]))
    path = lay(M, words, S, True)[1]
    hand = {(l, k): p for l, pl in LAY.items() for k, p in enumerate(pl.split())}
    same = sum(hand[keys[i]] == str(idx[j]) for i, j in path)
    print(f"  the program lays {len(path)} groups; {same} of them on the same word as the lay by hand")
    print('\n  alignment made by the program (group=word), line by line:')
    for l in R:
        r = ['+'.join(M[i])+'='+words[j] for i, j in path if keys[i][0] == l]
        if r: print('   ', l, ' '.join(r))

    cr = lambda d: [g for ln in parse(CROWD, d).values() for g in ln]
    test("B. CROWD PROJECT'S FIRST TRANSCRIPTION, its signs d and y taken as one sign (as in the second reading)", cr(True), words, TABLE, rnd)
    test("C. THE SAME, untouched (d then has no value)", cr(False), words, TABLE, rnd)

    print('\nD. HAND LAY, graded by rule (second reading as first saved)')
    rows = graded(R, TABLE, FIRM); tally(rows, 'table and signs as frozen')
    print('    firm by number of signs in the group:', dict(sorted(Counter(len(x[2]) for x in rows if x[5] == 'firm').items())))
    used = {x[3] for x in rows}; miss = [f"{LETTER[i]}({i})" for i in range(len(LETTER)) if LETTER[i] != 'UNK' and str(i) not in used]
    print(f"    letter words with no group of their own ({len(miss)}):", ' '.join(miss))

    base = []
    mr = [x for x in rows if x[0][0] == 'M' and x[4]]
    for _ in range(N):
        ws = [x[4] for x in mr]; rnd.shuffle(ws)
        c = Counter(grade(x[2], norm(w), TABLE, FIRM)[0] for x, w in zip(mr, ws)); base.append((c['firm'], c['firm']+c['fits']))
    real = Counter(x[5] for x in mr)
    print(f"    chance level, main block: the same words dealt out at random, {N} times: firm mean {sum(a for a, _ in base)/N:.0f}, most "
          f"{max(a for a, _ in base)} (real {real['firm']}); firm+fits mean {sum(b for _, b in base)/N:.0f}, most {max(b for _, b in base)} (real {real['firm']+real['fits']})")
    print('    words offered where the letter has none (suggestions, graded by the same rule, not counted above):')
    for l, k, w, what in OFFER:
        c, good = grade(R[l][k-1], w, TABLE, FIRM); print(f"      {l} {'+'.join(R[l][k-1]):12s} {w:12s} {c:8s} {good} of {len(R[l][k-1])} signs firm   {what}")
    same3 = [f"{l} group {k+1}" for l in R for k, g in enumerate(R[l]) if g == ['s', 'z', 'p']]
    print('      the group s+z+p stands at', ' and '.join(same3), '(the first is the letter\'s "things")')
    tb = [(l, k+1, LETTER[int(p)+0]+' '+LETTER[int(p)+1]) for l, pl in LAY.items() for k, p in enumerate(pl.split()) if R[l][k] == ['t'] and p != 'x']
    print('    the sign t has no value in the table; its places in the main block:', '; '.join(f"{l} {k} at \"{w}\"" for l, k, w in tb))

    print('\nE. AFTER THE THIRD LOOK (a split into a and j, i into i and 1). Made knowing the letter: not evidence.')
    R3 = {l: [list(g) for g in v] for l, v in R.items()}
    place = {(x[0], x[1]+1): x[4] or '(none)' for x in rows}
    for new, what in (('j', 'small hook'), ('1', 'upright stroke')):
        for lab in 'aiuv':
            q = [(l, k) for (l, k), v in THIRD.items() if v == new and next(x for x in R[l][k-1] if x in 'aiuv') == lab]
            if q: print(f"  {what}, first read as {lab}: "+', '.join(f"{l} {k} {place[l, k]}" for l, k in q))
    for (l, k), new in THIRD.items():
        g = R3[l][k-1]; at = next(q for q, x in enumerate(g) if x in 'aiuv'); g[at] = new
    T3 = dict(TABLE, **{'j': {'j', 'I'}, '1': {'h'}}); M3 = [R3[l][k] for l, k in keys]
    S3 = test('  main block', M3, words, T3, rnd); a, b, per3 = fitcount(M3, words, S3, T3); print(f"  {a} fit, {b} do not")
    print('  i, 1, a, j fits/does not:', ', '.join(f"{s} {per3[s, True]}/{per3[s, False]}" for s in 'i1aj'))
    rows3 = graded(R3, T3, FIRM | {'j', '1'}); tally(rows3, 'hand lay')

    if '--lines' in sys.argv:
        print('\nLINES')
        for x, y in zip(rows, rows3):
            print('\t'.join([x[0], str(x[1]+1), '+'.join(x[2]), x[3], str(x[4]), x[5], str(x[6]), '+'.join(y[2]), y[5]]))
    print(f"\ntime {time.time()-t0:.0f} s", file=sys.stderr)
