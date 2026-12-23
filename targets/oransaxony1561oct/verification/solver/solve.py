"""Homophonic substitution solver (simulated annealing, German 4-grams).
usage: python3 solve.py plant | python3 solve.py copy <file> [restarts] | python3 solve.py shuffle <file> <seed>
Needs german_corpus.txt beside it (built by lm_de.py from the DBNL text of Groen van Prinsterer I; not included here).
Path of the corpus adapted when copied into this folder; nothing else changed."""
import sys, math, random, re, collections
import os
corpus = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'german_corpus.txt')).read()
AL = 'abcdefghiklmnoprstuvwz'  # j->i, y kept? map y->i? keep y separate below
AL = 'abcdefghiklmnoprstuwyz'
def norm(s): return s.replace('j', 'i').replace('v', 'u').replace('q', 'k').replace('x', 'k')
UNI = {}
def model(text):
    text = norm(text)
    c4 = collections.Counter(text[i:i+4] for i in range(len(text) - 3))
    c3 = collections.Counter(text[i:i+3] for i in range(len(text) - 2))
    u = collections.Counter(text); ut = sum(u.values())
    UNI.clear(); UNI.update({a: u.get(a, 1) / ut for a in AL})
    LP = {k: math.log((v + 0.01) / (c3[k[:3]] + 0.3)) for k, v in c4.items()}
    floor = math.log(0.01 / 50)
    return LP, floor
def score(stream, key, LP, floor):
    s = ''.join(key[x] for x in stream)
    lm = sum(LP.get(s[i:i+4], floor) for i in range(len(s) - 3))
    N = len(s); cnt = collections.Counter(s)
    pen = sum((cnt.get(a, 0) / N - UNI[a]) ** 2 / UNI[a] for a in AL) * N * 2.0
    return lm - pen, s
def anneal(stream, LP, floor, seed, iters=60000):
    rnd = random.Random(seed); syms = sorted(set(stream))
    key = {x: rnd.choice(AL) for x in syms}
    cur, _ = score(stream, key, LP, floor); best = (cur, dict(key))
    for it in range(iters):
        T = 4.0 * (1 - it / iters) + 0.1
        x = rnd.choice(syms); old = key[x]
        if rnd.random() < 0.5:
            key[x] = rnd.choice(AL); y = None
        else:
            y = rnd.choice(syms); key[x], key[y] = key[y], key[x]
        new, _ = score(stream, key, LP, floor)
        if new >= cur or rnd.random() < math.exp((new - cur) / T): cur = new
        elif y is None: key[x] = old
        else: key[x], key[y] = key[y], key[x]
        if cur > best[0]: best = (cur, dict(key))
    return best
def read_copy(fn):
    st = []
    for l in open(fn):
        if l.startswith('#') or not re.match(r'^[RV]\d', l): continue
        l = re.sub(r'\[[^\]]*\]', ' ', l)
        for t in l.split()[1:]:
            if t in ('.', '/', ':', ','): continue
            st.append(t.split('/')[0].rstrip('?'))
    return st
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'plant':
        rnd = random.Random(5); start = 60000; plain = norm(corpus[start:start + 364])
        LP, floor = model(corpus[:start] + corpus[start + 364:])
        letters = sorted(set(plain)); homs = {}
        n = 0
        for a in letters:
            k = 2 if a in 'en' else 1
            homs[a] = [f's{n+i}' for i in range(k)]; n += k
        stream = [rnd.choice(homs[a]) for a in plain]
        res = [anneal(stream, LP, floor, s) for s in range(6)]
        sc, key = max(res, key=lambda r: r[0])
        dec = ''.join(key[x] for x in stream)
        acc = sum(a == b for a, b in zip(dec, plain)) / len(plain)
        print('plant best', round(sc, 1), 'letter accuracy', round(acc, 3)); print(dec[:200]); print(plain[:200])
    else:
        fn = sys.argv[2]; stream = read_copy(fn)
        LP, floor = model(corpus)
        if mode == 'shuffle':
            rnd = random.Random(int(sys.argv[3])); rnd.shuffle(stream)
        R = int(sys.argv[3]) if (mode == 'copy' and len(sys.argv) > 3) else 8
        res = [anneal(stream, LP, floor, s) for s in range(R)]
        res.sort(key=lambda r: -r[0])
        for sc, key in res[:3]:
            print(round(sc, 1), round(sc / len(stream), 3), ''.join(key[x] for x in stream)[:400])
        sc, key = res[0]
        print('KEY', ' '.join(f'{k}={v}' for k, v in sorted(key.items())))
