"""strict2.py: the strict count on the digit stream.
A cipher word of LETTERS.md is READ when every one of its letters comes from the key applied to the digits as transcribed,
divided into numbers of the system in some way the rules allow:
  - numbers: key numbers 1-160 (single digits 1-9; 1-3 are word codes), the ten open codes (letters unread), 500/600 nulls;
  - a dot over a digit may count that digit twice (then divide again) or repeat a letter (no effect once double letters are
    collapsed); a number never crosses clear text;
  - spelling normalised on both sides: accents off, v=u, j=i, h dropped, double letters single; word codes may take the forms in
    key_v5 _rules['inflection'] and the key's recorded variants, and change a final vowel.
NOT READ: any letter not so given (a figure changed by the reader, a letter supplied, a dot set aside, a clerk's slip corrected).
The division found is compared with the transcriber's spacing; words whose reading needs a different division are listed as
'division chosen by the reader' (counted as read: no figure is changed).
usage: strict2.py [--trans DIR] [--letters FILE] [--only N] [--out FILE]"""
import re, sys, os, json, argparse
sys.path.insert(0, os.path.dirname(__file__))
import strict as S          # norm, collapse, alts, K, OPEN, INFL, words_of, LETTER_FOLIOS
K = S.K

VALS = {}
for n in list(K) + list(S.OPEN) + [500, 600]:
    if n in (500, 600): VALS[n] = ['']
    elif n in S.OPEN: VALS[n] = ['#']
    else:
        v = S.collapse(S.norm(K[n]))
        VALS[n] = S.alts(n) if (len(v) > 1 or n in S.INFL) else [v]
MAXV = max(len(a) for v in VALS.values() for a in v)

def stream(files):
    """list of items: ('d', digit, optional, token_id) or ('|',) boundary; token ids give the transcriber's spacing"""
    st = []; tid = 0; toks_txt = []
    for fn in files:
        for l in S.ordered_lines(fn):
            if ':' not in l: continue
            ln = os.path.basename(fn)[:-4] + ':' + l.split(':', 1)[0]
            body = l.rstrip('\n').split(':', 1)[1]
            for part in re.split(r'(\{.*?\})', body):
                if part.startswith('{'):
                    if st and st[-1][0] != '|': st.append(('|',))
                    continue
                for t in part.split():
                    t = re.sub(r'\?.*', '', t).replace('`', '').lstrip('|')
                    d = re.sub(r'\D', '', t)
                    if not d: continue
                    tid += 1; toks_txt.append((tid, t, ln))
                    if '^' in t:                                   # new letters: ^ after a dotted digit
                        for k, ch in enumerate(t):
                            if ch.isdigit():
                                st.append(('d', ch, False, tid))
                                if k + 1 < len(t) and t[k + 1] == '^': st.append(('d', ch, True, tid))
                        continue
                    first_dot = bool(re.match(r"^\d'", t)); last_dot = t.endswith("'"); both = t.endswith('.') and len(d) > 1
                    sq = t.endswith('²')
                    for k, ch in enumerate(d):
                        st.append(('d', ch, False, tid))
                        if (k == 0 and first_dot) or (k == len(d) - 1 and (last_dot or both)) or (both and k == 0):
                            st.append(('d', ch, True, tid))      # optional second copy
    if st and st[-1][0] != '|': st.append(('|',))
    return st, toks_txt

def numbers_from(st, j):
    """all (number, next_j, digit_positions) readable starting at stream position j"""
    out = []
    def rec(p, digs, pos):
        if digs:
            n = int(digs)
            if (n in VALS) and not (len(digs) > 1 and digs[0] == '0'):
                out.append((n, p, tuple(pos)))
        if len(digs) == 3 or p >= len(st) or st[p][0] != 'd': return
        rec(p + 1, digs + st[p][1], pos + [p])
        if st[p][2]: rec(p + 1, digs, pos)                      # skip optional copy
    # an optional copy at the start may be skipped too
    rec(j, '', [])
    if j < len(st) and st[j][0] == 'd' and st[j][2]:
        for n, p, pos in list(out): pass
        out2 = []
        def rec2(p, digs, pos):
            if digs:
                n = int(digs)
                if n in VALS and not (len(digs) > 1 and digs[0] == '0'): out2.append((n, p, tuple(pos)))
            if len(digs) == 3 or p >= len(st) or st[p][0] != 'd': return
            rec2(p + 1, digs + st[p][1], pos + [p])
            if st[p][2]: rec2(p + 1, digs, pos)
        rec2(j + 1, '', []); out += out2
    return out

def align(clean, st, W=None):
    W = W or max(len(clean), len(st))
    n, m = len(clean), len(st); INF = 10 ** 9
    NUMS = [numbers_from(st, j) for j in range(m)]
    def lo(j): return max(0, int(j * n / max(m, 1)) - W)
    def hi(j): return min(n, int(j * n / max(m, 1)) + W)
    cost = {}; back = {}
    def relax(i, j, c, bk):
        if j > m or i > n: return
        if not (lo(j) <= i <= hi(j)): return
        if c < cost.get((i, j), INF): cost[(i, j)] = c; back[(i, j)] = bk
    cost[(0, 0)] = 0
    for j in range(m + 1):
        for i in range(lo(j), hi(j) + 1):
            c = cost.get((i, j), INF)
            if c >= INF: continue
            if i < n: relax(i + 1, j, c + 1, ('dc', i, j, None))
            if j < m:
                it = st[j]
                if it[0] == '|' or it[2]:
                    relax(i, j + 1, c, ('free', i, j, None))
                    if it[0] == '|': continue
                relax(i, j + 1, c + 1, ('dd', i, j, None))
                for num, nj, pos in NUMS[j]:
                    for a_ in VALS[num]:
                        L = len(a_)
                        if a_ == '': relax(i, nj, c, ('null', i, j, (num, pos))); continue
                        if clean[i:i + L] == a_: relax(i + L, nj, c, ('m', i, j, (num, pos)))
                        elif L == 1 and i > 0 and clean[i - 1] == a_: relax(i, nj, c, ('dbl', i, j, (num, pos)))   # doubled letter collapsed in the clean text
                    if i < n: relax(i + 1, nj, c + 1, ('s', i, j, (num, pos)))
        if j > 2: 
            for i in range(lo(j - 2), hi(j - 2) + 1): cost.pop((i, j - 2), None)
    sup = [False] * n; used = [None] * n
    if (n, m) not in back and (n, m) != (0, 0): return sup, used, INF
    i, j = n, m
    while (i, j) != (0, 0):
        op, pi, pj, info = back[(i, j)]
        if op == 'm':
            for k in range(pi, i): sup[k] = True; used[k] = info
        i, j = pi, pj
    return sup, used, cost.get((n, m), -1)

def run(no, files, letters):
    st, toks = stream(files); ws = S.words_of(letters, no)
    clean = ''; owner = []
    for k, w in enumerate(ws):
        s = '#' if re.fullmatch(r'\{\d+\}', w) else S.norm(w.replace('[', '').replace(']', ''))
        for ch in s:
            if clean and ch == clean[-1] and ch != '#': continue
            clean += ch; owner.append(k)
    sup, used, cost = align(clean, st)
    res = []
    for k, w in enumerate(ws):
        idx = [p for p, o in enumerate(owner) if o == k]
        if re.fullmatch(r'\{\d+\}', w): st_ = 'code'
        elif '†' in w: st_ = 'dagger'
        elif '[' in w: st_ = 'supplied'
        elif not idx or all(sup[p] for p in idx): st_ = 'read'
        else: st_ = 'not_given'
        # division check: numbers used by this word, do they coincide with whole transcribed tokens?
        nums = [used[p] for p in idx if used[p]]
        div = ''
        if st_ == 'read' and nums:
            tids = set(); digits_used = set()
            for num, pos in nums:
                for q in pos: tids.add(st[q][3]); digits_used.add(q)
            for num, pos in set(nums):
                tset = {st[q][3] for q in pos}
                if len(tset) > 1: div = 'joined'
            # a transcribed token split across numbers
            for num, pos in set(nums):
                t = st[pos[0]][3]
                tdig = [q for q in range(len(st)) if st[q][0] == 'd' and st[q][3] == t and not st[q][2]]
                if not set(tdig) <= {q for _, ps in set(nums) for q in ps} and len({st[q][3] for q in pos}) == 1 and not div:
                    pass
        res.append((w, st_, div))
    return res, cost

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--trans', default='strict_trans'); ap.add_argument('--letters', default='LETTERS.md')
    ap.add_argument('--only', type=int, default=0); ap.add_argument('--out', default='strict2_words.tsv')
    a = ap.parse_args(); T = {'w': 0, 'l': 0, 's': 0, 'div': 0}
    rows = []
    for no, fol in S.LETTER_FOLIOS.items():
        if a.only and no != a.only: continue
        files = [os.path.join(a.trans, f + '.txt') for f in fol]
        if not all(os.path.exists(x) for x in files): continue
        if f'\n## {no}. ' not in open(a.letters).read(): continue
        res, cost = run(no, files, a.letters)
        W = len(res); loose = sum(1 for w, s, d in res if s not in ('code', 'dagger')); strict = sum(1 for w, s, d in res if s == 'read')
        dv = sum(1 for w, s, d in res if d)
        T['w'] += W; T['l'] += loose; T['s'] += strict; T['div'] += dv
        print(f'{no}\twords {W}\tloose {100*loose/W:.1f}\tstrict {100*strict/W:.1f}\tnot_given {sum(1 for w,s,d in res if s=="not_given")}\tsupplied {sum(1 for w,s,d in res if s=="supplied")}\tjoined_division {dv}', flush=True)
        rows += [(no, i, w, s, d) for i, (w, s, d) in enumerate(res)]
    with open(a.out, 'w') as fo:
        fo.write('letter\tword_no\tword\tstatus\tdivision\n')
        for r in rows: fo.write('\t'.join(map(str, r)) + '\n')
    if T['w']: print(f"ALL\twords {T['w']}\tloose {100*T['l']/T['w']:.1f}\tstrict {100*T['s']/T['w']:.1f}\tjoined {T['div']}")
