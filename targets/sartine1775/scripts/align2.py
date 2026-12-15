"""Joint alignment of numeric code passages with their plain texts by iterated conditional Viterbi
(each chunk re-aligned against counts from all other chunks; a Dirichlet-process style emission
P(s|g) = (c[g,s] + a*P0(s)) / (n[g] + a)).  Chunks = paragraphs (cipher paragraph breaks match the
decipherment's paragraphs). Output: per-chunk alignment and the group->value table with counts.
Usage: python3 -I align2.py chunks.json out_prefix [iters]
chunks.json: [{"id":..., "cipher":[groups...], "plain":"text"}, ...]
"""
import sys, json, math, re, unicodedata
from collections import defaultdict, Counter
LP = {1: .10, 2: .34, 3: .26, 4: .13, 5: .07, 6: .04, 7: .025, 8: .015, 9: .01, 10: .006, 11: .004, 12: .003}
MAXL = 12; NULLP = float(__import__("os").environ.get("NULLP","0.004")); A = 0.5

def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.lower().replace('&', 'et'); return re.sub(r'[^a-z]', '', s)

def run(chunks, iters=12, fixed=None):
    allp = ''.join(c['plain'] for c in chunks); uf = Counter(allp); tot = sum(uf.values())
    f = {ch: uf[ch] / tot for ch in uf}
    def logp0(s):
        if not s: return math.log(NULLP)
        return math.log(LP[len(s)]) + sum(math.log(f.get(ch, 1e-4) * 8) for ch in s)
    cnt = defaultdict(Counter); aligns = [None] * len(chunks)
    def add(al, sign):
        for g, s in al: cnt[g][s] += sign
    for it in range(iters):
        changed = 0
        for k, ch in enumerate(chunks):
            if aligns[k]: add(aligns[k], -1)
            G, P = ch['cipher'], ch['plain']; N, M = len(G), len(P)
            band = max(60, int(0.25 * M))
            NEG = -1e18
            best = [dict() for _ in range(N + 1)]; best[0][0] = (0.0, None, None)
            for i in range(N):
                g = G[i]; cg = cnt[g]; ng = sum(cg.values())
                lo = int(i * M / N) - band; hi = int(i * M / N) + band
                for j, (sc, _, _) in best[i].items():
                    if j < lo or j > hi: continue
                    for L in range(0, MAXL + 1):
                        if j + L > M: break
                        s = P[j:j + L]
                        if fixed and g in fixed:
                            e = 0.0 if fixed[g] == s else (-12.0 if L else -12.0)
                        else:
                            e = math.log((cg.get(s, 0) + A * math.exp(logp0(s))) / (ng + A))
                        v = sc + e
                        cur = best[i + 1].get(j + L)
                        if cur is None or v > cur[0]: best[i + 1][j + L] = (v, j, s)
            if M not in best[N]:
                jbest = max(best[N], key=lambda j: best[N][j][0] - 5 * (M - j))
            else: jbest = M
            al = []; j = jbest
            for i in range(N, 0, -1):
                sc, jp, s = best[i][j]; al.append((G[i - 1], s)); j = jp
            al.reverse()
            if al != aligns[k]: changed += 1
            aligns[k] = al; add(al, +1)
        print('iter', it, 'chunks changed', changed, file=sys.stderr)
        if changed == 0: break
    return aligns, cnt

if __name__ == '__main__':
    chunks = json.load(open(sys.argv[1], encoding='utf-8'))
    for c in chunks: c['plain'] = norm(c['plain'])
    fixed = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else None
    aligns, cnt = run(chunks, int(sys.argv[3]) if len(sys.argv) > 3 else 12, fixed)
    out = sys.argv[2]
    with open(out + '_alignment.txt', 'w') as fo:
        for c, al in zip(chunks, aligns):
            fo.write(f"## {c['id']}\n")
            for k in range(0, len(al), 10):
                fo.write('  '.join(f'{g}={s or "0"}' for g, s in al[k:k + 10]) + '\n')
    with open(out + '_table.tsv', 'w') as fo:
        for g in sorted(cnt, key=lambda x: (len(x), x)):
            c = +cnt[g]
            if c: fo.write(g + '\t' + ' '.join(f'{s or "0"}:{n}' for s, n in c.most_common()) + '\n')
