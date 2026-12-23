"""Keyword battery (14 Dec 2026). For each message: every listed keyword in both G.H.Q. set-ups (single), and for
Elphin also every ordered pair of them (double: plain -> La -> Lb -> cipher, Archer WS 819 p. 18), scored by quadgrams
per scored quadgram. Usage: python3 battery.py target | controls"""
import sys, random, itertools, wsolve
KW = ['PORTSAID','PERSIANGULF','CUMBERLAND','SICAMORE','SYCAMORE','STEADY','EXPLAIN','WHICVALZ','RATHDOWNEY','FAWGES','FAWCES',
      'REFUND','DOUBTFUL','YOUGHAL','HONDURAS','REMOVAL','PASTURE','INTERVAL','MICHAEL']
def bodies():
    def get(path, lab):
        s = [l.split('\t')[1].strip() for l in open(path) if l.startswith(lab + '\t')][0]
        t = ''.join(c for c in s if c.isupper() or c == '?'); return t[3:-3]
    return {'E': [get('../elphin1921/transcription.txt', 'E1'), get('../elphin1921/transcription.txt', 'E2')],
            'W1': [get('../waterford1921/transcription.txt', 'W1')], 'M1': [get('../south2_1921/transcription.txt', 'M1')]}
KEYS = {}
for w in KW:
    for b in (wsolve.layout, wsolve.firstway): KEYS[(w, b.__name__)] = b(w)
def sc(key, bs):
    d = [wsolve.apply(key, b) for b in bs]; return sum(wsolve.score(x) for x in d) / max(1, sum(wsolve.nscored(x) for x in d)), d
def run(bs, double):
    res = [(sc(k, bs)[0], n, None) for n, k in KEYS.items()]
    if double:
        A = wsolve.A
        for (na, ka), (nb, kb) in itertools.product(KEYS.items(), repeat=2):
            comp = ''.join(ka[A.index(kb[A.index(c)])] for c in A)   # decrypt: cipher -> Lb -> La
            res.append((sc(comp, bs)[0], na, nb))
    res.sort(reverse=True, key=lambda x: x[0]); return res
if __name__ == '__main__':
    B = bodies()
    if sys.argv[1] == 'target':
        for m, bs in B.items():
            r = run(bs, m == 'E')
            for s, na, nb in r[:3]:
                k = KEYS[na] if nb is None else ''.join(KEYS[na][wsolve.A.index(KEYS[nb][wsolve.A.index(c)])] for c in wsolve.A)
                print(m, '%.3f' % s, na, nb, ' | '.join(sc(k, bs)[1]))
    else:
        for m, bs in B.items():
            best = -99
            for seed in range(6000, 6020):
                sh = []
                for b in bs:
                    l = list(b); random.Random(seed).shuffle(l); sh.append(''.join(l))
                best = max(best, run(sh, m == 'E')[0][0])
            print(m, 'BEST NULL %.3f' % best)
