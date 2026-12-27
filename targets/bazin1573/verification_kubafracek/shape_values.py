"""Letter value of each own shape from the ciphertext alone (no print): coordinate ascent on a French character 5-gram model.
Start: every shape takes the key value of the G code it meets most often in crosstab.tsv. Then each shape in turn tries every
letter, the doubles ss ll ff mm ee tt nn pp cc rr and 'null'; repeated until nothing changes. / and // stay null.
Run: python -I -B shape_values.py MODEL_TEXT   (MODEL_TEXT: French readings of other targets, Bazin left out)
Writes shape_values.tsv."""
import sys, re, math, collections, pathlib, unicodedata
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H)); import compare as c
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(x for x in s if x.isascii())
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('v', 'u'))
def model(txt):
    M = [collections.Counter() for _ in range(6)]
    for i in range(len(txt)):
        for n in range(6):
            if i + n <= len(txt): M[n][txt[i:i+n]] += 1
    memo = {}
    def lp(ctx, ch):
        k = ctx + ch
        if k in memo: return memo[k]
        p = 1 / 26
        for n in range(1, len(k) + 1):
            h = k[-n:-1]; tot = M[n-1][h]
            if tot: p = (M[n][k[-n:]] + 4 * p) / (tot + 4)
        memo[k] = math.log(p); return memo[k]
    return lp
def segs(A, page):
    out = []; cur = []
    for k in A:
        if page and k[:4] != page: continue
        for t in A[k]:
            b = c.base(t)
            if b[:2] == 'W:' or b in ('X', '~'): out.append(cur); cur = []
            elif b not in ('/', '//'): cur.append(b.replace('^', ''))
    out.append(cur); return [s for s in out if s]
def score(S, V, lp, floor=-math.log(26)):
    t = 0
    for s in S:
        x = ''.join(V[b] for b in s)
        for i in range(len(x)): t += lp(x[max(0, i-4):i], x[i]) - floor   # gain over uniform, so that a null earns nothing
    return t
def solve(S, V, lp):
    V = dict(V); cand = list('abcdefghilmnopqrstuxyz') + ['ss', 'll', 'ff', 'mm', 'ee', 'tt', 'nn', 'pp', 'cc', 'rr', '']
    cnt = collections.Counter(b for s in S for b in s); alt = {}
    for r in range(12):
        ch = 0
        for b in sorted(cnt, key=lambda b: (-cnt[b], b)):
            sub = [s for s in S if b in s]; sc = []
            for v in cand: V2 = dict(V); V2[b] = v; sc.append((score(sub, V2, lp), v))
            sc.sort(reverse=True); alt[b] = sc[:3]
            if sc[0][1] != V[b]: V[b] = sc[0][1]; ch += 1
        if not ch: break
    return V, cnt, alt
if __name__ == '__main__':
    lp = model(norm(open(sys.argv[1], encoding='utf-8').read()))
    A = dict(c.own()); key = {}
    for l in (H.parent / 'main_files_before_2026-12-25/key_bazin1573.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#': a = l.split('\t'); key[a[0]] = '' if a[2] == 'null' or a[3] == 'null' else a[1]
    start = {}
    for l in (H / 'crosstab.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        a = l.split('\t'); start.setdefault(a[0].replace('^', ''), '') or start.update({a[0].replace('^', ''): key.get(a[2].split(':')[0], '')})
    st = collections.defaultdict(str, start); S = segs(A, None)
    for b in {b for s in S for b in s}: st[b]
    V, cnt, alt = solve(S, st, lp); one = {}
    for p in ('p191', 'p192'): one[p], *_ = solve(segs(A, p), st, lp)
    n = sum(cnt.values()); print('letters', n, 'score per sign: start %.4f, end %.4f' % (score(S, st, lp) / n, score(S, V, lp) / n))
    out = ['shape\tcount\tkey value of its usual code\tvalue from the ciphertext\tgain over next value\tnext\tp191 alone\tp192 alone']
    for b in sorted(cnt, key=lambda b: (-cnt[b], b)):
        f = lambda v: v or 'null'
        out.append(f"{b}\t{cnt[b]}\t{f(st[b])}\t{f(V[b])}\t{alt[b][0][0]-alt[b][1][0]:.1f}\t{f(alt[b][1][1])}\t{f(one['p191'][b])}\t{f(one['p192'][b])}")
    (H / 'shape_values.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
