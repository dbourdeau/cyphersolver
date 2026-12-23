"""python3 -I -B run3.py KEY BOOK(1|2) PROPOSED WORDS CLEARS_SETTLED CLEARS_1 CLEARS_2 OTHERKEY
WORDS: tsv telegram, rank, token as on the form (blind copy; no gloss column). CLEARS: '=== id' blocks.
Uses the unchanged functions of score.py (same directory). Glosses are never used per word: only the running text counts."""
import collections, importlib.util, os, random, sys
sp = importlib.util.spec_from_file_location('score', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score.py'))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
# pure pairs old form / new form missing from score.py, fixed before any test page was opened; 收 彈 轉 were seen missing in test 2
EXTRA = str.maketrans('收彈轉藥續决裝擊圓萬假塲廢檢鑛壓爐揭殘淺燒滯囘竝倂亞隨濕搜頽遲齊屆拂惡樂榮營勞勵勳嚴壞壤專將對帶廳彌徑恆應戀拔攝收效敍晉曉條檣歲歸氷滿潛濤瀨獻產疊發盜礙稱穩總繪缺臟艷莊萠藏虛螢覽覺譯讓豐輕辭邊郞醉釋鑄閱關陷雜靈靜飮驅驛體髮鷄默',
                      '収弾転薬続決装撃円万仮場廃検鉱圧炉掲残浅焼滞回並併亜随湿捜頹遅斉届払悪楽栄営労励勲厳壊壌専将対帯庁弥径恒応恋抜摂収効叙晋暁条檣歳帰氷満潜濤瀬献産畳発盗礙称穏総絵欠臓艶荘萌蔵虚蛍覧覚訳譲豊軽辞辺郎酔釈鋳閲関陥雑霊静飲駆駅体髪鶏黙')
BASE = dict(S.OLD)
def vol(t): return t.split('-')[0]
SUF = ['yori', 'made', 'nite', 'niwa', 'tomo', 'kara', 'chiu', 'shi', 'no', 'wo', 'wa', 'ni', 'to', 'ye', 'he', 'ha', 'su', 'si', 'ya', 'ga', 'mo', 'e', 'o']
def isuf(s): return s == '' or any(s.startswith(x) and isuf(s[len(x):]) for x in SUF)
def find(tok, K):
    """key word itself, or longest key word of 5 letters or more followed only by plain particles"""
    if tok in K: return tok
    for n in range(len(tok) - 1, 4, -1):
        if tok[:n] in K and isuf(tok[n:]): return tok[:n]
    return None
def main(full):
    S.OLD = {**BASE, **EXTRA} if full else BASE
    print("######## " + ("MAIN: old forms folded with the added table" if full else "FOR INFORMATION: folding of score.py alone, as in tests 1 and 2"))
    kf, book, pf, wf, cs, c1, c2, of = sys.argv[1:9]
    K = S.load_key(kf); O = S.load_key(of); late = set()
    for l in open(kf, encoding='utf-8').read().splitlines()[1:]:
        f = l.split('\t')
        if len(f) > 5 and f[5] == 'after the test': late.add(f[0])
    PR = {}
    for l in open(pf, encoding='utf-8').read().splitlines()[1:]:
        f = l.split('\t')
        if f[0] == book and f[4].strip() and f[6] != 'none' and f[3].lower() not in K: PR[f[3].lower()] = ([S.norm(x) for x in f[4].split('/')], f[7])
    T0 = collections.OrderedDict()
    for l in open(wf, encoding='utf-8').read().splitlines()[1:]:
        t, r, w = l.split('\t')[:3]
        w = ''.join(c for c in w.split('>')[-1].lower() if c.isalpha())
        if w: T0.setdefault(t, []).append(w)
    known = {**K, **PR}; T = collections.OrderedDict()
    print('== telegram: words, in this key, in the other key, verdict')
    CS = S.load(wf, cs)[1]
    for t, W in T0.items():
        n = sum(find(w, K) is not None for w in W); m = sum(find(w, O) is not None for w in W)
        ok = n >= 2 and 5 * n >= len(W); txt = bool(CS.get(t))
        print(f'{t}\t{len(W)}\t{n}\t{m}\t' + ('kept' if ok and txt else 'left out: no clear text' if ok else 'left out: under 2 key words or under 20%'))
        if ok and txt: T[t] = [(find(w, known) or w, '', '', '') for w in W]
    mean = {c: v[0] for c, v in K.items()}; GA = [c for c in K if K[c][1] in ('G', 'A')]
    if not T: print('no telegram kept'); return
    rnd = random.Random(20261223); ctl = []
    for kind in ('shuffled', 'shifted'):
        for _ in range(200):
            if kind == 'shuffled':
                q = GA[:]; rnd.shuffle(q); m2 = {a: mean[b] for a, b in zip(GA, q)}
            else:
                m2 = {a: mean[GA[min(max(i + rnd.choice((-3, -2, -1, 1, 2, 3)), 0), len(GA) - 1)]] for i, a in enumerate(GA)}
            ctl.append((kind, m2))
    rows = [('G and A, all', set(GA))]
    if late: rows += [('G and A, added after the first test (never tested)', set(GA) & late), ('G and A, frozen at the first test', set(GA) - late)]
    rows += [('G only', {c for c in GA if K[c][1] == 'G'}), ('A only', {c for c in GA if K[c][1] == 'A'})]
    dbt = {c for c in K if K[c][1] not in ('G', 'A')}
    for cname, cf in (('settled clear text', cs), ('clear text copy 1', c1), ('clear text copy 2', c2)):
        C = S.load(wf, cf)[1]; print('== ' + cname)
        res = S.run(T, C, mean, set(GA))[0]
        cres = [(k, S.run(T, C, m2, set(GA))[0]) for k, m2 in ctl]
        for name, el in rows:
            f = lambda r: S.tot({w: o for w, o in r.items() if w in el})
            e, E, o, N = f(res)
            sh = [f(r)[0] for k, r in cres if k == 'shuffled']; ne = [f(r)[0] for k, r in cres if k == 'shifted']
            print(f'{name}: entries {e}/{E}' + (f' = {e/E:.3f}' if E else '') + f'; occurrences {o}/{N}; shuffled best {max(sh)} mean {sum(sh)/200:.1f}; shifted best {max(ne)} mean {sum(ne)/200:.1f}')
        for v in sorted({vol(t) for t in T}):
            q = {w: [x for x in o if vol(x[0]) == v] for w, o in res.items()}; e, E, o, N = S.tot({w: o for w, o in q.items() if o}); print(f'   volume {v}, for information: entries {e}/{E}; occurrences {o}/{N}')
        e, E, o, N = S.tot(S.run(T, C, mean, dbt)[0]); print(f'doubtful entries, apart: {e}/{E}')
        mp = {**mean, **{w: v[0] for w, v in PR.items()}}
        rp = S.run(T, C, mp, set(GA) | set(PR))[0]; hit = {w: o for w, o in rp.items() if w in PR}
        print(f'proposals met: {len(hit)} of {len(PR)}')
        for w, o in hit.items(): print('   ', w, '/'.join(PR[w][0]), PR[w][1], o)
        if cf == cs:
            miss = [(w, mean[w], K[w][1], [(t, r) for t, r, h in o if not h], f'{sum(h for _, _, h in o)}/{len(o)}') for w, o in sorted(res.items()) if not all(h for _, _, h in o)]
    print('== entries not found at their place (settled text)')
    for x in miss: print('  ', *x)
main(True)
main(False)
