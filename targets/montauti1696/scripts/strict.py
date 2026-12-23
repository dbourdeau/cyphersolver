"""strict.py: strict and loose word counts per letter.
Strict: a cipher word of LETTERS (inside angle quotes) is read only if every letter of it is given by the key (key/key_v5.json and
its rules) from the numbers as transcribed (blind transcription + corrections seen on the image; no 'parse', 'context' or 'clerk'
overrides). Doubled letters are collapsed on both sides (the cipher often writes a double letter once); word codes may take the
inflected forms listed in key_v5 _rules['inflection'] and the key's recorded variants. Alignment: minimum-cost dynamic
programming between the decoded units and the clean letters.
Loose: the package's rule (all cipher words minus {code} words and words marked with a dagger).
usage: strict.py [--trans transcriptions] [--letters scripts/input/reader_words.md] [--out strict_words.tsv]"""
import re, sys, json, unicodedata, os, argparse
sys.path.insert(0, os.path.dirname(__file__))
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KJ = json.load(open(os.path.join(HERE, 'key', 'key_v5.json')))
TRANS, LETTERS = os.path.join(HERE, 'transcriptions'), os.path.join(HERE, 'scripts', 'input', 'reader_words.md')
K = {int(a): v['value'] for a, v in KJ.items() if not a.startswith('_')}
OTHERS = {int(a): list(v.get('others', {})) for a, v in KJ.items() if not a.startswith('_')}
INFL = {30: 'di de del dell della delle dello degli dei d', 31: 'da dal dall dalla dalle dallo dai dagli', 33: 'in nel nella nelle nello negli nei',
        34: 'il la lo le l gli', 2: 'questo questa queste questi', 3: 'quello quella quelle quelli quel', 1: 'quale quali', 39: 'et e ed'}

def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z#]', '', s.replace('v', 'u').replace('j', 'i')).replace('h', '')

def collapse(s):
    return re.sub(r'([a-z])\1+', r'\1', s)

def alts(n):
    v = K[n]; base = [v] + OTHERS.get(n, []) + INFL.get(n, '').split()
    out = set()
    for b in base:
        nb = collapse(norm(b))
        if not nb or nb == '0': continue
        out.add(nb)
        if len(nb) > 3 and nb[-1] in 'aeio':
            for e in 'aeio': out.add(nb[:-1] + e)
    return sorted(out)

LETTER_FOLIOS = {1: ['361r','361v'], 2: ['364r'], 3: ['376r','376v'], 4: ['393r','393v'], 5: ['395r','395v'],
 6: ['425r','425v','426r'], 7: ['432r','432v'], 8: ['434r','434v','435r'], 9: ['446r','446v'],
 10: ['452r','452v','453r','453v','454r'], 11: ['517v','518r'],
 12: ['409r','409v','410r','410v','411r'], 13: ['421r','421v','422r'], 14: ['430r','430v','431r'], 15: ['438r','438v','439r'],
 16: ['373r','373v','374r','374v','375r','375v'],
 17: ['377r','377v'],
 18: ['343r','343v'],
 19: ['339r','339v','340r','340v'],
 20: ['443r','443v','444r'],
 21: ['388r','388v','389r','389v','390r','390v'],
 22: ['403r','403v','404r'],
 23: ['448r','448v','449r','449v','450r'],
 24: ['538r','538v','539r','539v'],
 25: ['344r','344v'],
 26: ['329r','329v','330r','331r','331v'],
 27: ['324r','325r','325v_a'],
 28: ['325v_b','326r','326v']}
# 325v is shared: lines 1-5 end letter 27, lines 6-21 begin letter 28 (a copy of another letter); split as 325v_a and 325v_b

# reading order where the page is not read top to bottom: 373v lines 1-6 are a boxed insertion that belongs at the * after the
# figures of line 31 (the * stands at a clear-text break, so no number crosses it)
ORDER = {'373v': [(7, 31), (1, 6), (32, 999)]}
def ordered_lines(fn):
    import os as _o
    L = open(fn).read().split('\n')
    key = _o.path.basename(fn)[:-4]
    if key not in ORDER: return [l + '\n' for l in L if l]
    num = lambda l: int(l.split(':', 1)[0]) if ':' in l and l.split(':', 1)[0].strip().isdigit() else -1
    out = []
    for a, b in ORDER[key]: out += [l + '\n' for l in L if a <= num(l) <= b]
    return out

OPEN = {65, 76, 91, 116, 122, 124, 129, 132, 145, 158}
def segs(d, allow=1, memo=None):
    """all divisions of a digit string into numbers of the system -> letter strings.
    Single digits as letter signs 4-9; at most one single-digit word code (1 quale, 2 questo, 3 quello) per cluster;
    two and three digits only as key numbers or the ten known open codes; 500/600 nulls."""
    if memo is None: memo = {}
    if d == '': return {''}
    key = (d, allow)
    if key in memo: return memo[key]
    out = set()
    for L in (1, 2, 3):
        if len(d) < L or d[0] == '0': continue
        n = int(d[:L]); a2 = allow
        if L == 1 and n in (1, 2, 3):
            if allow < 1: continue
            a2 = allow - 1
        elif L == 1 and n not in (4, 5, 6, 7, 8, 9): continue
        if n in (500, 600): vs = ['']
        elif n in K: vs = alts(n) if (len(collapse(norm(K[n]))) > 1 or n in INFL) else [collapse(norm(K[n]))]
        elif n in OPEN: vs = ['#']
        else: continue
        rest = segs(d[L:], a2, memo)
        for v in vs:
            for r in rest: out.add(v + r)
            if len(out) > 20000: break
    memo[key] = out
    return out

def tok_digits(t):
    """expanded digit string of one transcribed token (dotted digits counted twice)"""
    t = t.lstrip('|')
    if t.endswith('²'): d = re.sub(r'\D', '', t); return d, d          # value doubled, digits as written
    m = re.fullmatch(r"(\d)'(\d*)([.']?)", t)
    if m: t = m[1] + m[1] + m[2] + m[3]
    d = re.sub(r'\D', '', t)
    if t.endswith("'"): return d + d[-1], d
    if t.endswith('.'): return d + d, d
    return d, d

MERGE = {tuple(p.split('=')[0].split()) for p in re.findall(r'\d+ \d+=\d+', KJ['_rules']['merge'])}

SRC = []
CUR = ['']
def units_from(files):
    U = []; SRC.clear()
    def add_value(n):
        if n in (500, 600): return
        SRC.append(str(n)+' '+CUR[0])
        if n not in K: U.append(('#', [])); return
        v = collapse(norm(K[n]))
        if len(v) == 1 and n not in INFL: U.append(('L', v))
        else: U.append(('C', alts(n)))
    for fn in files:
        for l in ordered_lines(fn):
            if ':' not in l: continue
            body = l.rstrip('\n').split(':', 1)[1]
            CUR[0] = os.path.basename(fn)[:-4] + ':' + l.split(':', 1)[0]
            for part in re.split(r'(\{.*?\})', body):
                if part.startswith('{'): continue
                toks = [re.sub(r'\?.*', '', t).replace('`', '') for t in part.split()]
                toks = [t for t in toks if re.search(r'\d', t)]
                i = 0
                while i < len(toks):
                    t = toks[i]
                    dotted = bool(re.search(r"['.]|^\d'", t)) and not t.endswith('²')
                    j = i + 1
                    firstdot_next = i + 1 < len(toks) and re.match(r"^\d'", toks[i+1])
                    if firstdot_next: dotted = True
                    if dotted or (i + 1 < len(toks) and (re.sub(r'\D','',t), re.sub(r'\D','',toks[i+1])) in MERGE):
                        while j < len(toks) and (re.search(r"['.]", toks[j-1]) or re.match(r"^\d'", toks[j]) or re.fullmatch(r"[123]", toks[j-1]) or (re.sub(r'\D','',toks[j-1]), re.sub(r'\D','',toks[j])) in MERGE) and not toks[j].startswith('|') and j - i < 8:
                            j += 1
                    if j - i == 1 and not dotted:
                        d = re.sub(r'\D', '', t)
                        if t.endswith('²'):
                            add_value(int(d)); i += 1; continue
                        add_value(int(d)); i += 1; continue
                    # a dot either counts its digit twice (digits then divided again) or repeats the whole number (double consonant)
                    opts = ['']
                    for x in toks[i:j]:
                        e, d = tok_digits(x)
                        cand = {e}
                        xx = x.lstrip('|')
                        if re.search(r"['.]$", xx): cand |= {d + d, d + d[-1]}
                        if xx.endswith('.') and len(d) == 2: cand |= {d[0] + d, d[0] + d[0] + d[1] + d[1]}
                        opts = [o + c for o in opts for c in cand]
                    A = sorted({collapse(norm(y)) for dig in opts for y in segs(dig)})[:20000] or ['#']
                    U.append(('C', A)); SRC.append(' '.join(toks[i:j])+' '+CUR[0]); i = j
    out = []; src = []
    for u, sr in zip(U, SRC):
        if out and u[0] == 'L' and out[-1][0] == 'L' and out[-1][1] == u[1]: continue
        out.append(u); src.append(sr)
    SRC[:] = src
    return out

def words_of(letters_md, no):
    txt = open(letters_md).read()
    sec = [s for s in re.split(r'\n## ', txt) if s.startswith(f'{no}. ')][0].split('*Translation.*')[0]
    ws = []
    for sp in re.findall(r'‹(.*?)›', sec, re.S):
        sp = re.sub(r'\{(\d+):[^}]*\}', r' {\1} ', sp)
        ws += [t for t in sp.split() if re.search(r'[^\W_]|[\[{]', t)]     # a lone punctuation mark is not a word
    return ws

UMAP = []
def align(clean, U):
    n, m = len(clean), len(U); INF = 10**9
    # cost[i][j]: best cost aligning clean[:i] with U[:j]
    prev = [j for j in range(m + 1)]; back = [[None] * (m + 1) for _ in range(n + 1)]
    rows = [prev]
    for j in range(1, m + 1): back[0][j] = ('du', 0)
    for i in range(1, n + 1):
        cur = [INF] * (m + 1); cur[0] = i; back[i][0] = ('dc', 0)
        for j in range(1, m + 1):
            best = rows[i-1][j] + 1; bk = ('dc', 0)          # clean char not given by cipher
            c = cur[j-1] + 1
            if c < best: best, bk = c, ('du', 0)              # unit not used
            t, a = U[j-1]
            if t == 'L':
                c = rows[i-1][j-1] + (0 if clean[i-1] == a else 1)
                if c < best: best, bk = c, ('m' if clean[i-1] == a else 's', 1)
            elif t == '#':
                c = rows[i-1][j-1] + (0 if clean[i-1] == '#' else 1)
                if c < best: best, bk = c, ('m' if clean[i-1] == '#' else 's', 1)
            else:
                for s in a:
                    L = len(s)
                    if L <= i and clean[i-L:i] == s:
                        c = rows[i-L][j-1]
                        if c < best: best, bk = c, ('m', L)
            cur[j] = best; back[i][j] = bk
        rows.append(cur)
    sup = [False] * n; i, j = n, m; UMAP[:] = [None] * n
    while i > 0 or j > 0:
        op, L = back[i][j]
        if op == 'm':
            for k in range(i - L, i): sup[k] = True; UMAP[k] = j - 1
            i -= L; j -= 1
        elif op == 's': UMAP[i-1] = j - 1; i -= 1; j -= 1
        elif op == 'dc': i -= 1
        else: j -= 1
    return sup, rows[n][m]

def count(no, files, letters_md):
    U = units_from(files); ws = words_of(letters_md, no)
    clean = ''; owner = []
    for k, w in enumerate(ws):
        s = '#' if re.fullmatch(r'\{\d+\}', w) else norm(w.replace('[', '').replace(']', ''))
        for ch in s:
            if clean and ch == clean[-1] and ch != '#': continue
            clean += ch; owner.append(k)
    sup, cost = align(clean, U)
    res = []
    for k, w in enumerate(ws):
        idx = [p for p, o in enumerate(owner) if o == k]
        if re.fullmatch(r'\{\d+\}', w): st = 'code'
        elif '†' in w: st = 'dagger'
        elif '[' in w: st = 'supplied'
        elif idx and all(sup[p] for p in idx): st = 'read'
        elif not idx: st = 'read'
        else: st = 'not_given'
        res.append((w, st))
    return res

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--trans', default=TRANS); ap.add_argument('--letters', default=LETTERS)
    ap.add_argument('--out', default='strict_words.tsv'); ap.add_argument('--only', type=int, default=0)
    a = ap.parse_args()
    tot = {'words': 0, 'loose': 0, 'strict': 0}
    with open(a.out, 'w') as fo:
        fo.write('letter\tword_no\tword\tstatus\n')
        for no, fol in LETTER_FOLIOS.items():
            if a.only and no != a.only: continue
            files = [os.path.join(a.trans, f + '.txt') for f in fol]
            if not all(os.path.exists(f) for f in files): print('missing', no); continue
            if f'\n## {no}. ' not in open(a.letters).read(): continue
            res = count(no, files, a.letters)
            for i, (w, st) in enumerate(res): fo.write(f'{no}\t{i}\t{w}\t{st}\n')
            W = len(res); loose = sum(1 for w, s in res if s not in ('code', 'dagger')); strict = sum(1 for w, s in res if s == 'read')
            tot['words'] += W; tot['loose'] += loose; tot['strict'] += strict
            print(f'{no}\twords {W}\tloose {100*loose/W:.1f}\tstrict {100*strict/W:.1f}\tnot_given {sum(1 for w,s in res if s=="not_given")}\tsupplied {sum(1 for w,s in res if s=="supplied")}')
    print(f"ALL\twords {tot['words']}\tloose {100*tot['loose']/tot['words']:.1f}\tstrict {100*tot['strict']/tot['words']:.1f}")
