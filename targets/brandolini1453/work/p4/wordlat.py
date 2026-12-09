# Pass 4, step 1: every unread run of replay.tsv, its tokens taken through every look-alike value, segmented into
# words of a 15th-16th c. Italian lexicon (plus the words already read in these letters, weighted up).
# usage: python work/p4/wordlat.py  (from targets/brandolini1453); writes work/p4/candidates.tsv
import os, re, json, math, collections, itertools
T = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.dirname(os.path.dirname(T))
K = json.load(open(os.path.join(T, 'key.json'), encoding='utf-8'))
AMB = {'t': 'oia', '+': 'aoi', 'p': 'lu', 'pp': 'lu', 'E': 'ft', 'e': 'tf', 'q': 'eim', 'o': 'au', '4': 'im', 'h': 'mi',
       '1': 'ch', 'r': 'ba', 'L': 'rh', 'D1': 'at', '3': 'gm', 'y': 'uqv', 'd': 'eo'}
def norm(w): return w.lower().replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('k', 'c')
cnt = collections.Counter()
for f in ['it-quattrocento-tuscan.txt', 'it-renaissance.txt', 'it-nunziature.txt']:
    p = os.path.join(ROOT, 'lang', 'corpora', f)
    if not os.path.exists(p): p = os.path.join('C:/Users/dbour/cypher/lang/corpora', f)
    for w in re.findall(r"[a-zàèéìòù]+", open(p, encoding='utf-8', errors='ignore').read().lower()):
        cnt[norm(re.sub('[àèéìòù]', lambda m: 'aeeio u'[ 'àèéìòù'.index(m.group())], w))] += 1
own = collections.Counter()
for r in ['R5502', 'R5503', 'R5504', 'R5505', 'R5506', 'R5514', 'R5515', 'R5517', 'R5518']:
    t = open(os.path.join(T, f'reading_{r}.md'), encoding='utf-8').read().split('\n', 1)[1]
    t = re.sub(r'\{[^}]*\}|«[^»]*»|\[[^\]]*\]|<[^>]*>', ' ', t)
    for w in re.findall(r'[a-zA-Z]+', t): own[norm(w)] += 1
tot = sum(cnt.values())
LEX = {}
for w, c in cnt.items():
    if c >= 3 and (len(w) > 1 or w in 'aeoi'): LEX[w] = math.log(c / tot)
for w, c in own.items():
    if len(w) > 1 or w in 'aeoi': LEX[w] = max(LEX.get(w, -99), math.log(c / 2000))
MAXL = 14
def opts(t):
    if t in AMB: return AMB[t]
    v = K.get(t)
    return [norm(v)] if v else None
rows = []
for l in open(os.path.join(T, 'replay.tsv'), encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) < 5 or c[4] != 'unread': continue
    toks = c[1].split()
    O = [opts(t) for t in toks]
    if any(o is None for o in O) or not toks: rows.append((c[0], c[1], c[2], '', 0, 'open-code')); continue
    n = len(O)
    # DP over token positions: best[i] = (score, words); a word covers tokens i..j
    best = [None] * (n + 1); best[0] = (0.0, [])
    for i in range(n):
        if best[i] is None: continue
        strs = {'': 0}
        for j in range(i, min(n, i + MAXL)):
            new = {}
            for s in strs:
                for ch in O[j]:
                    new[s + ch] = 0
            if len(new) > 4000: new = dict(itertools.islice(new.items(), 4000))
            strs = new
            for s in strs:
                if s in LEX:
                    sc = best[i][0] + LEX[s] - 4.0
                    if best[j + 1] is None or sc > best[j + 1][0]: best[j + 1] = (sc, best[i][1] + [s])
    if best[n]:
        sc, ws = best[n]; per = sc / n
        rows.append((c[0], c[1], c[2], ' '.join(ws), round(per, 2), 'ok'))
    else:
        rows.append((c[0], c[1], c[2], '', 0, 'no-seg'))
with open(os.path.join(T, 'work', 'p4', 'candidates.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('letter\tcipher\tkey_output\tcandidate\tscore_per_token\tstatus\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
st = collections.Counter(r[5] for r in rows)
good = [r for r in rows if r[5] == 'ok' and r[4] > -4.2]
print(st, 'good', len(good), 'tokens good', sum(len(r[1].split()) for r in good), 'tokens all', sum(len(r[1].split()) for r in rows))
for r in good[:40]: print(r)
