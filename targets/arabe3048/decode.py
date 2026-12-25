"""Arabe 3048 trees: left branches = rank (units, tens, hundreds), right branches = digit. Writes decoded.txt, reading table, and
runs the chance test (control.txt). No argument needed; stdlib only; about 20 s."""
import csv, random, os
H = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(H, f)
key = {(l, int(r['right'])): r[f'left{l}'] for r in csv.DictReader(open(P('key.tsv'), encoding='utf8'), delimiter='\t') for l in (1, 2, 3)}
T = [(r['folio'], int(r['left']), int(r['right']), r['doubt'] or '', r['break_after'] or '') for r in csv.DictReader(open(P('trees.tsv'), encoding='utf8'), delimiter='\t')]
# the letters read for each tree, 1-based numbers; '?' in the tables = not read
READ = {'63r': dict(zip(range(10, 20), 'حصالباندكر')) | dict(zip(range(22, 26), 'ازرق'))}
def out():
    L, n, exact = [], {}, 0
    for f, l, r, d, b in T:
        n[f] = i = n.get(f, 0) + 1
        k = key.get((l, r)) or '/'.join(key[(x, r)] for x in (1, 2, 3)); rd = READ.get(f, {}).get(i, '')
        ok = rd == k; exact += bool(rd) and ok and not d
        L.append(f"{f}\t{i}\t{l}/{r}\t{k}\t{rd or '-'}\t{'' if not rd else ('count doubtful' if d else 'exact') if ok else 'count differs'}\t{d}\t{b}")
    s = 'folio\ttree\tleft/right\tkey gives\tread\tfit\tdoubt\tafter\n' + '\n'.join(L) + '\n'
    open(P('decoded.txt'), 'w', encoding='utf8', newline='\n').write(s)
    nr = sum(len(v) for v in READ.values()); return f'{len(T)} trees; {nr} in words read, {exact} of them from a clear count'
# Ordinary incense and simples of Arabic books of magic. Written after luban dhakar and azraq had been noticed, before hasaluban was: not a blind list.
TERMS = '''لبان لبان_ذكر كندر مقل مقل_ازرق ازرق ميعه ميعا ميعه_سايله ميعه_يابسه سندروس حلتيت صبر مر_وصبر عود عود_هندي عنبر مسك زعفران جاوي قسط كبريت كبريت_اصفر
كزبره كسبره محلب مصطكا مصطكي صندل صندل_احمر سنبل قرنفل قاقله لادن كافور جوز_بوا قشر_رمان ثوم بصل حرمل خردل فلفل فلفل_اسود زرنيخ زرنيخ_احمر زرنيخ_اصفر قرن_ايل ظفر
ظفر_افرنجي اظفار_الطيب شب نشادر ملح قطران زفت دم_الاخوين انزروت اشق جندبادستر عاقرقرحا شونيز كمون سذاب افيون بنج صمغ_عربي ورق_الغار قصب_الذريره حصالبان جاوي_ابيض'''.split()
terms = set()
for w in TERMS:
    w = w.replace('_', ''); terms |= {w, w.replace('ذ', 'د').replace('ث', 'ت')}
terms = [t for t in terms if len(t) >= 3]
CELLS = [(l, r) for l in (1, 2, 3) for r in range(1, 10)]
def cells(l, r):      # one branch more or less is allowed from five up; a tree with no left branch may have any rank
    return [(x, r + d) for x in ((l,) if l else (1, 2, 3)) for d in ((-1, 0, 1) if r >= 5 else (0,)) if 1 <= r + d <= 9]
def seq(f):
    s = []
    for g, l, r, d, b in T:
        if g == f: s.append(cells(l, r)); s += ['W'] if 'waw' in b else []
    return s
def score(s, k):      # trees covered by terms of three letters or more that do not overlap
    O = [{'و'} if c == 'W' else {k[x] for x in c} for c in s]; B = [(0, ())]
    for i in range(1, len(s) + 1):
        b = B[i - 1]
        for t in terms:
            j = i - len(t)
            if j >= 0 and B[j][0] + len(t) > b[0] and all(t[q] in O[j + q] for q in range(len(t))): b = (B[j][0] + len(t), B[j][1] + (t,))
        B.append(b)
    return B[-1]
def main():
    R = [out()]; rnd = random.Random(7); N = 4000
    for f in ('63r', '64r'):
        s = seq(f); b, w = score(s, key); R.append(f'f. {f}, incense terms only: {b} letters covered ({", ".join(w)})')
        v = [key[c] for c in CELLS]; a = []
        for _ in range(N): rnd.shuffle(v); a.append(score(s, dict(zip(CELLS, v)))[0])
        R.append(f'  random keys: {sum(x >= b for x in a)} of {N} reach it, best {max(a)}'); a = []
        for _ in range(N): q = s[:]; rnd.shuffle(q); a.append(score(q, key)[0])
        R.append(f'  shuffled trees: {sum(x >= b for x in a)} of {N} reach it, best {max(a)}')
    t = '\n'.join(R) + '\n'; open(P('control.txt'), 'w', encoding='utf8', newline='\n').write(t); print(t)
if __name__ == '__main__': main()
