# minutes-2.py SHEET.tsv [-v] [--third] : the 34 pieces together (replaces minutes.py, kept as hashed). Run from anywhere ; SHEET is
# targets/dalonne1712keys/tables/scan094.tsv of pull request 3983. Every number of verification/reading_source.txt is set against
# the two blind copies ; classes, counts, reading, transcription and added_values.tsv are written from it.
import re, csv, math, os, sys, difflib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from commun import norm
from table import alt, eq
V = os.path.dirname(H); R0 = os.path.dirname(V); K = {}
def rows(f): return [r for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t') if r and r[0].isdigit()]
T = {int(r[0]): r[1] for r in rows(sys.argv[1])}
for f, g in ((os.path.join(os.path.dirname(R0), 'torring1718', 'key.tsv'), None), (V+'/deduced_before_sheet.tsv', 'D'), (R0+'/corpus/new_values.tsv', 'D2')):
    for r in rows(f):
        if g != 'D2' or K.get(r[0], ('', ''))[1] not in ('A', 'B'): K[r[0]] = (re.sub(r' ?\(.*', '', r[1]), g or r[2])
def copie(fs):
    """numbers of each page, additions and margin notes included, struck numbers left out"""
    p = {}
    for f in fs:
        for l in open(f'{V}/{f}', encoding='utf-8'):
            if l[0] == '#' or ':' not in l: continue
            r, t = l.split(':', 1); t = re.sub(r'\{[^}]*\}', ' ', t); t = re.sub(r'\[barre:[^\]]*\]', ' ', t)
            p.setdefault((f, r.split('.')[0].strip()), []).extend(x.replace('w', '8') for x in re.findall(r'[0-9w_?]+', re.sub(r'=\S+', '', t)) if re.search(r'\d|w', x))
    o = {}
    for (f, k), v in p.items(): o[k] = v          # a page copied twice : the later file, as in minutes.py
    return o
FS = ['copies/c-%s.txt', 'copies/m1-%s.txt', 'copies/m2-%s.txt'] + ['july/copies/j21-%s.txt', 'july/copies/j24-%s.txt'] + [f'autumn/copies/{x}-%s.txt' for x in ('aout', 'sept15', 'fin', 'ete')] + ['fragment/copies/tete-%s.txt', 'spring/copies/tout-%s.txt']
A, B = (copie([f % c for f in FS]) for c in 'ab')
THIRD = '--third' in sys.argv      # third blind copy of 45 page sides (1 January 2027) : a number counts when two of the three copies have it at its place
C3 = copie([f'third/copy_{c}.txt' for c in 'ABC']) if THIRD else {}
P = {'jan06': '051D 052G 052D', 'jan17': '029D 030G 030D 031G 031D 032G', 'feb21': '071D 072G 072D 073G 073D 074G', 'feb24': '067D 068G 068D 069G 069D 070G 070D',
     'jul21': '270D 271G 271D 272G 272D 273G 273D 274G 274D 275G 275D 276G 276D 277G 277D 278G 278D', 'jul24': '279D 280G 280D 281G 281D 282G 282D 283G 283D 284G 284D 285G 285D 286G',
     'aug03': '346D 347G 347D 348G 348D 349G 349D 350D 351G 351D 352G 352D', 'v361': '361D', 'sep15': '379D 380G 380D 381G 381D 382G 382D 383G 383D',
     'sep26': '384D 385G 385D 386G 386D 387G 387D', 'oct02': '388D 389G 389D 390D', 'aug03e': '335D 336G 336D 337G 337D 338G 338D 339G 339D 340G 340D 341G 341D 342G 342D 343G 343D 344G 344D 345D'}
SPRING = {'jan13': ('033D', '042D'), 'frag055': ('055G', '056G'), 'feb28': ('059D', '060D'), 'frag085': ('085G', '087G'), 'feb07': ('089D', '091G'), 'feb03': ('091D', '092D'), 'frag127': ('127G', '128D'), 'mar09': ('129D', '130D'),
          'mar06': ('133D', '135G'), 'mar02': ('136D', '138G'), 'frag151': ('151G', '151D'), 'frag169': ('169G', '172D'), 'frag181': ('181G', '188G'), 'may11': ('192D', '197G'), 'may08': ('198D', '201G')}
PG = [''.join(l.split()[:2]) for l in open(V+'/spring/decoupes.txt')]; P |= {k: ' '.join(PG[PG.index(a):PG.index(b)+1]) for k, (a, b) in SPRING.items()}
SUMMER = {'jun08': 'J09', 'jul06': 'L06', 'frag295': 'E95', 'aug21': 'A21', 'sep04': 'S04', 'frag373': 'S73', 'pieces': 'PET', 'jun12': 'J12'}     # one file of copies for each document
CTX = {'724', '727', '728', '733', '742', '750'}      # persons whose name rests on the context alone
OUTSIDE = '--outside' in sys.argv      # the minute of 12 June, whose test failed : counted for nobody, written apart
src = open(V+('/summer/j12-outside-protocol-source.txt' if OUTSIDE else '/reading_source.txt'), encoding='utf-8').read(); S = re.split(r'(?m)^## ', src)[1:]
o = ['# Reading, made by verification/tools/minutes-2.py from verification/reading_source.txt', '', '*clear in the minute* ; plain = sure ('+('two blind copies' if THIRD else 'both blind copies')+' agree and every value is glossed, or stands on the sheet in The Hague) ; {probable} ; [restored] ; ‹open›, with its numbers', '',
     'Persons 750 and 728 and the sum 788 are left open everywhere: only the context names them (NOTES.md, Persons).', '']
def compose(w, nums, strict=False):
    """is the word exactly the run of the values ? returns (exact, all glossed A/B, all glossed or on the sheet) ; strict : only values glossed or on the sheet may serve"""
    s = {norm(w)}; g = c = True
    for x in nums:
        n = x.strip(','); v = K.get(n); t = T.get(int(n)+27); vs = set()
        if v: vs |= {norm(z) for z in v[0].split('|') if not strict or v[1] in 'AB' or eq(z, t)}
        ok = bool(v) and (v[1] in 'AB' or any(eq(z, t) for z in v[0].split('|')))
        g &= bool(v) and v[1] in 'AB'
        if not ok:
            vt = alt(t) if t else set(); vs2 = {y[len(z):] for y in s for z in vt if z and y.startswith(z)}
            c &= bool(vs2); vs |= vt
        r = set()
        for y in s:
            for z in vs:
                if z and y.startswith(z): r.add(y[len(z):])
                elif ',' in x and z:
                    for q in range(len(z)-1, 0, -1):
                        if y.startswith(z[:q]): r.add(y[q:])
                elif "'" in w and z[:-1] and y.startswith(z[:-1]): r.add(y[len(z)-1:])
        s = r
    return '' in s, g, c
t3 = lambda a, b: f'{a}/{b} = {1000*a//b/1000:.3f}'
ec = []; ap = []; TOT = [0]*9
for bloc in S:
    tit, txt = bloc.split('\n', 1); j, tit = tit.split(' | ', 1); W = re.findall(r'<([\d.,]+)\|([^>]*)>', txt); N = [n.strip(',') for w in W for n in w[0].split('.')]
    ok = []; pg = [None]*len(N)
    for C, q in ((A, 'a'), (B, 'b')):
        if j in SUMMER: C = copie([f'summer/copies/{SUMMER[j]}-{q}.txt'])
        c = [x for p in (P[j].split() if j in P else C) for x in C.get(p, [])]; cp = [p for p in (P[j].split() if j in P else C) for x in C.get(p, [])]; h = [None]*len(N); pris = [0]*len(c)
        for a, b, n in difflib.SequenceMatcher(None, N, c, autojunk=False).get_matching_blocks(): h[a:a+n] = c[b:b+n]; pris[b:b+n] = [1]*n; pg[a:a+n] = [x or y for x, y in zip(pg[a:a+n], cp[b:b+n])]
        while True:                                # margin notes copied elsewhere on the page : same runs of three numbers or more, longest first
            best = (0, 0, 0)
            for a in range(len(N)):
                for b in range(len(c)):
                    n = 0
                    while a+n < len(N) and b+n < len(c) and h[a+n] is None and not pris[b+n] and N[a+n] == c[b+n]: n += 1
                    if n > best[0]: best = (n, a, b)
            n, a, b = best
            if n < 3: break
            h[a:a+n] = c[b:b+n]; pris[b:b+n] = [1]*n; pg[a:a+n] = [x or y for x, y in zip(pg[a:a+n], cp[b:b+n])]
        ok.append([x is not None for x in h])
    o3 = [False]*len(N)
    if THIRD:
        for z in range(1, len(N)): pg[z] = pg[z] or pg[z-1]                # a number neither copy has belongs to the page of the one before it
        for p3 in C3:
            ix = [z for z in range(len(N)) if pg[z] == p3]; c = C3[p3]; pris = [0]*len(c)
            for a, b, n in difflib.SequenceMatcher(None, [N[z] for z in ix], c, autojunk=False).get_matching_blocks():
                for q in range(n): o3[ix[a+q]] = True; pris[b+q] = 1
            while True:                # same rule for margin notes as above
                best = (0, 0, 0)
                for a in range(len(ix)):
                    for b in range(len(c)):
                        n = 0
                        while a+n < len(ix) and b+n < len(c) and not o3[ix[a+n]] and not pris[b+n] and N[ix[a+n]] == c[b+n]: n += 1
                        if n > best[0]: best = (n, a, b)
                n, a, b = best
                if n < 3: break
                for q in range(n): o3[ix[a+q]] = True; pris[b+q] = 1
    both = [x+y+z >= 2 for x, y, z in zip(*ok, o3)]; i = 0; cnt = {'a': {}, 'b': {}}; ctx = cx = 0; sans = []
    def mot(m):
        global i, ctx, cx
        ns = m[1].split('.'); w = m[2]; f = all(both[i:i+len(ns)]); nul = [N[z] for z in range(i, i+len(ns)) if not ok[0][z] and not ok[1][z]]; i += len(ns); pers = int(ns[0].strip(',')) >= 722; cx += w != '?' and ns[0].strip(',') in CTX
        if nul: sans.append(f"{m[1]}({w.lstrip('~')}): {' '.join(nul)}")
        if w == '?': cl = ('open',)*2; r = f'‹{m[1]}›'; ctx += m[1] == '728'
        elif pers: cl = ('named',)*2; r = '{'+w+'}'
        elif '[' in w: cl = ('restored',)*2; r = w
        else:
            force = w[0] == '~'; w = w.lstrip('~'); e, g, c = compose(w, ns); c = c and compose(w, ns, True)[0]; f = f and not force
            if not e: ec.append((j, w, m[1]))
            cl = ('sure' if f and e and g and ',' not in m[1] else 'probable', 'sure' if f and e and c and ',' not in m[1] else 'probable'); r = w if cl[1] == 'sure' else '{'+w+'}'
        for q, x in zip('ab', cl): cnt[q][('person ' if pers else '')+x] = cnt[q].get(('person ' if pers else '')+x, 0)+1
        return r
    o += ['## '+tit, '', re.sub(r'<([\d.,]+)\|([^>]*)>', mot, re.sub(r'\{([^}]*)\}', r'*\1*', txt)).strip(), '']; assert i == len(N)
    n = len(W); a, b = cnt['a'], cnt['b']; pp = sum(v for k, v in b.items() if k[:6] == 'person'); sp = b.get('sure', 0)+b.get('probable', 0); nm = sp+b.get('person named', 0)
    print(f'{j}: {tit}\n  words {n}, persons {pp} ; without persons: sure, glossed only {t3(a.get("sure", 0), n-pp)} ; sure, with the sheet {t3(b.get("sure", 0), n-pp)} ; sure or probable {t3(sp, n-pp)}')
    print(f'  all words, no name from the context {t3(nm-cx, n)} ; 750 and 728 open {t3(nm, n)} ; every name {t3(nm+ctx, n)} ({cx} and {ctx} places) ; restored {b.get("restored", 0)}, open {b.get("open", 0)}, persons open {b.get("person open", 0)}')
    print(f'  numbers {len(N)}, distinct {len(set(N))}, same in both copies {sum(both)}, copy A {sum(ok[0])}, copy B {sum(ok[1])}')
    for q, x in enumerate((n, nm, nm+ctx, len(N), sum(both), n-pp, nm-cx, len(sans), sum(len(x.split(': ')[1].split()) for x in sans))): TOT[q] += x
    if sans: ap.append(f'{j} ({len(sans)})\n  '+' ; '.join(sans))
print(f'All pieces: words {TOT[0]} ; no name from the context {t3(TOT[6], TOT[0])} ; 750 and 728 open {t3(TOT[1], TOT[0])} ; every name {t3(TOT[2], TOT[0])} ; numbers {TOT[3]}, same in both copies {TOT[4]} ; words with a number that neither copy has {TOT[7]} ({TOT[8]} numbers)')
print('distinct numbers in all', len({n.strip(',') for w in re.findall(r'<([\d.,]+)\|', src) for n in w.split('.')}))
U = {}
for w in re.findall(r'<([\d.,]+)\|', src):
    for n in w.split('.'):
        n = n.strip(','); v = K.get(n); t = T.get(int(n)+27, '-')
        if int(n) < 722 and not (v and v[1] in 'AB'): U[int(n)] = (v[0] if v else '-', {'C': 'torring1718, deduced there', 'D': 'deduced here before the sheet was opened', 'D2': 'deduced here, sheet already known (corpus/new_values.tsv)'}[v[1]] if v else 'sheet only' if t != '-' else 'no value', t, 'yes' if v and any(eq(z, t) for z in v[0].split('|')) else 'no' if v else '-')
if '-v' in sys.argv: print('\nWORDS WITH A NUMBER THAT NEITHER COPY HAS (settled on the image, or a run moved in the margin)'); print('\n'.join(ap)); print('\nWORDS THAT THE VALUES DO NOT SPELL EXACTLY (probable)'); [print(' ', *e) for e in ec]
if OUTSIDE:
    o[0] = '# OUTSIDE THE PROTOCOL. Minute of 12 June 1720: the test of the key failed on it (-2.774 against -2.554). Working reading, not counted, not claimed as read'
    open(V+'/summer/j12-outside-protocol_fr.md', 'w', encoding='utf-8').write('\n'.join(o).rstrip('\n')+'\n'); sys.exit()
open(R0+'/added_values.tsv', 'w', encoding='utf-8').write('number\tvalue\tbasis\tsheet in The Hague (number + 27)\tsame\n'+''.join(f'{k}\t'+'\t'.join(v)+'\n' for k, v in sorted(U.items())))
open(R0+'/decryption/reading_fr.md', 'w', encoding='utf-8').write('\n'.join(o).rstrip('\n')+'\n')
open(R0+'/transcription/minutes.txt', 'w', encoding='utf-8').write('# BayHStA, Gesandtschaft Wien 139. Numbers as settled after two blind copies, one word = numbers joined by dots; { } clear words; a comma after a number = small stroke under it; struck words left out; the lying knot is 8 (rule of torring1718)\n'+re.sub(r'<([\d.,]+)\|[^>]*>', r'\1', re.sub(r'(?m)^## \w+ \| ', '## ', src)))
