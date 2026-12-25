"""Scorer fixed before the new pages were opened.   python3 score.py KEY WORDS CLEARS [--detail]
WORDS  tsv: telegram, rank, word as on the form, kana sent in plain letters after it, gloss written in 1904 ('' = none), flag
       flag: P = plain name/word, ? = word or gloss read with doubt, '' = sure
CLEARS text: '=== id' line, then the running clear text of 1904 (body only, no heading)
"""
import collections, random, re, sys, unicodedata
OLD = str.maketrans('舩號國軍艦與會將來發當關聯總數經擔對體實寫圖處變傳價豫辨辯辦從應歸參兩廣敎學黨獨佛單戰爲盡續縣臺灣灣險驗氣狀舊證讀賣樣屬晝點鐵區據擧歐壹貳參拾仝著觸讓餘號劃繼續聽廳邊澤濱',
                    '船号国軍艦与会将来発当関聯総数経担対体実写図処変伝価予弁弁弁従応帰参両広教学党独仏単戦為尽続県台湾湾険験気状旧証読売様属昼点鉄区拠挙欧一二三十同着触譲余号画継続聴庁辺沢浜')
SMALL = str.maketrans('ァィゥェォッャュョヵヶヱヰヲ', 'アイウエオツヤユヨカケエイオ')
def norm(s):
    s = re.sub(r'\([^)]*\)$', '', s)
    s = unicodedata.normalize('NFKC', s)
    s = ''.join(chr(ord(c) + 96) if 'ぁ' <= c <= 'ゖ' else c for c in s)
    s = unicodedata.normalize('NFD', s).replace('\u3099', '').replace('\u309a', '')
    s = s.translate(OLD).translate(SMALL).replace('廿', '二十').replace('ホートセート', 'ホートサイト')
    s = re.sub(r'(.)々', r'\1\1', s)
    return ''.join(c for c in s if c.isdigit() or 'ァ' <= c <= 'ヺ' or c == 'ー' or '一' <= c <= '鿿')
def same(a, b):
    """gloss against meaning: equal, or one inside the other (shorter >= 2 signs and >= 2/3 of the longer)"""
    if a == b: return 2
    s, l = sorted((a, b), key=len)
    return 1 if len(s) >= 2 and s in l and 3 * len(s) >= 2 * len(l) else 0
def place(tok, text, n):
    """largest set of tokens whose meanings stand in the text, in order, not overlapping, each within 0.25 of its relative place"""
    L = len(text); best = [(0, ())] * (L + 1)          # best[p] = best result using text[:p]
    for i, (rank, ms) in enumerate(tok):
        new = best[:]
        for m in ms:
            if not m: continue
            p = text.find(m)
            while p >= 0:
                if abs((p + len(m) / 2) / L - (rank - .5) / n) <= .25:
                    c = (best[p][0] + 1, best[p][1] + (i,))
                    if c[0] > new[p + len(m)][0]: new[p + len(m)] = c
                p = text.find(m, p + 1)
        for p in range(1, L + 1):
            if new[p][0] < new[p - 1][0]: new[p] = new[p - 1]
        best = new
    return set(best[L][1])
def load_key(f):
    k = collections.OrderedDict()
    for l in open(f, encoding='utf-8').read().splitlines()[1:]:
        c, m, cl = l.split('\t')[:3]
        k[c] = ([norm(x) for x in m.split(' / ')], cl)
    return k
def load(words, clears):
    T = collections.OrderedDict(); C = {}; cur = None
    for l in open(words, encoding='utf-8').read().splitlines()[1:]:
        t, r, w, suf, g, fl = (l.split('\t') + [''] * 6)[:6]
        T.setdefault(t, []).append((w.split('>')[-1].strip().lower(), suf, norm(g), fl))
    for l in open(clears, encoding='utf-8').read().splitlines():
        if l.startswith('==='): cur = l[3:].strip(); C[cur] = ''
        elif cur and not l.startswith('#'): C[cur] += l
    return T, {k: norm(v) for k, v in C.items()}
def run(T, C, mean, elig):
    """returns {entry: [hit, ...]}, strict gloss hits, occurrences scored by gloss"""
    res = collections.defaultdict(list); strict = ng = 0
    for t, W in T.items():
        tok = []
        for r, (w, suf, g, fl) in enumerate(W, 1):
            if fl == 'P' or w not in elig: continue
            if g:
                s = max(same(g, m) for m in mean[w]); res[w].append((t, r, s > 0)); strict += s == 2; ng += 1
            else: tok.append((r, w))
        if tok and C.get(t):
            ok = place([(r, mean[w]) for r, w in tok], C[t], len(W))
            for i, (r, w) in enumerate(tok): res[w].append((t, r, i in ok))
    return res, strict, ng
def tot(res):
    ent = sum(sum(x[2] for x in o) * 2 > len(o) for o in res.values())
    return ent, len(res), sum(x[2] for o in res.values() for x in o), sum(map(len, res.values()))
def main():
    K = load_key(sys.argv[1]); T, C = load(sys.argv[2], sys.argv[3])
    print('== telegrams: words, of which in the key')
    keep = collections.OrderedDict()
    for t, W in T.items():
        cw = [w for w, s, g, fl in W if fl != 'P']; n = sum(w in K for w in cw)
        inn = n >= 2 and 5 * n >= len(cw)
        why = '' if inn else 'left out: fewer than 2 key words or under 20% (other code book?)'
        if inn and not C.get(t) and not any(g for _, _, g, _ in W): inn = False; why = 'left out: no gloss and no clear text'
        if inn: keep[t] = W
        print(f'{t}\t{len(cw)}\t{n}\t{why}')
    mean = {c: v[0] for c, v in K.items()}
    for name, cls in (('MAIN: classes G and A', ('G', 'A')), ('G only', ('G',)), ('A only', ('A',)), ('doubtful entries (G?, A?), apart', ('G?', 'A?'))):
        el = {c for c, v in K.items() if v[1] in cls}
        res, st, ng = run(keep, C, mean, el); e, E, o, O = tot(res)
        print(f'== {name}: entries {e}/{E}' + (f' = {e/E:.3f}' if E else '') + f'; occurrences {o}/{O}; by gloss {ng}, equal sign for sign {st}')
        if cls != ('G', 'A') : continue
        main_res = res; pool = [c for c in K if c in el]; rnd = random.Random(19040109); sh = []; near = []
        for _ in range(200):
            q = pool[:]; rnd.shuffle(q); sh.append(tot(run(keep, C, {a: mean[b] for a, b in zip(pool, q)}, el)[0])[0])
        for _ in range(200):
            m2 = {a: mean[pool[min(max(i + rnd.choice((-3, -2, -1, 1, 2, 3)), 0), len(pool) - 1)]] for i, a in enumerate(pool)}
            near.append(tot(run(keep, C, m2, el)[0])[0])
        if E: print(f'   200 shuffled keys: best {max(sh)}/{E}, mean {sum(sh)/200:.1f}; 200 keys shifted by 1 to 3 lines: best {max(near)}/{E}, mean {sum(near)/200:.1f}')
    if '--detail' in sys.argv:
        for w in sorted(main_res):
            bad = [x for x in main_res[w] if not x[2]]
            if bad: print('  miss', w, '/'.join(mean[w]), K[w][1], [(t, r, T[t][r - 1][2]) for t, r, _ in bad], f'{len(main_res[w])-len(bad)}/{len(main_res[w])}')
if __name__ == '__main__': main()
