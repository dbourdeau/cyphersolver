"""Find the key from the cipher alone, with controls. Needs numpy, a C compiler (cc) and plain text files of Portuguese of the time (not included).

  python targets/navarro1806/solve.py TEXT.txt [TEXT.txt ...]

Used here: Project Gutenberg nos. 79564, 79619, 79650 (Accursio das Neves, Historia geral da invasão dos francezes, 1810-11), 18528, 28055 and 29377: 1.2 million letters.
key.tsv is read only afterwards, to compare.
  A  40 random starts on the whole text
  B  the same search on 20 copies with the signs shuffled, 20 starts each
  C  key from the left page alone, used unchanged on the right page, and the reverse; against 1000 keys with the values shuffled among the signs"""
import pathlib, random, re, subprocess, sys, tempfile, unicodedata
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d
AL = 'abcdefghiklmnopqrstuvxyz'; IX = {c: i for i, c in enumerate(AL)}; N = len(AL)


def model(paths):
    s = ''
    for p in paths:
        t = open(p, encoding='utf-8').read(); a, b = t.find('*** START'), t.find('*** END'); t = t[a + 80 if a >= 0 else 0:b if b > 0 else None]
        s += re.sub('[^a-z]', '', unicodedata.normalize('NFD', t.lower()).replace('j', 'i').replace('w', 'v'))
    v = np.array([IX[c] for c in s if c in IX], dtype=np.int64); P = None
    for k in range(1, 6):                      # letter sequences of 1 to 5, each backed off to the shorter one (Witten-Bell)
        i = np.zeros(len(v) - k + 1, dtype=np.int64)
        for j in range(k):
            i = i * N + v[j:len(v) - k + 1 + j]
        c = np.bincount(i, minlength=N ** k).reshape(-1, N).astype(float); n = c.sum(1, keepdims=True); t = (c > 0).sum(1, keepdims=True)
        if k == 1:
            P = (c + .5) / (n + .5 * N); continue
        low = np.tile(P.reshape(-1, N), (N, 1)); q = (c + t * low) / np.maximum(n + t, 1e-9); q[n[:, 0] == 0] = low[n[:, 0] == 0]; P = q
    print('language model from', len(v), 'letters'); return np.log10(P).astype(np.float32).ravel()


def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); L = model(sys.argv[1:]); L.tofile(tmp / 'lm')
    subprocess.run(['cc', '-O3', '-o', str(tmp / 'solve'), str(HERE / 'solve.c'), '-lm'], check=True)
    T = {lab: [s.rstrip('?') for s in t if s != '.'] for lab, t in d.lines()}; key = {s: v.replace('j', 'i') for s, v in d.key().items()}
    part = lambda p: [s for lab, t in T.items() if lab.startswith(p) for s in t]
    names = sorted(set(part('')), key=lambda s: (-part('').count(s), s)); no = {s: i for i, s in enumerate(names)}

    def search(t, seeds, starts, shuffle=0):
        (tmp / 't').write_text(' '.join(str(no[s]) for s in t)); ps = [subprocess.Popen([str(tmp / 'solve'), str(tmp / 'lm'), str(tmp / 't'), str(s), str(starts), '5000000', str(shuffle)], stdout=subprocess.PIPE, text=True) for s in seeds]
        return [sorted(((float(l.split()[0]), l.split()[1]) for l in p.communicate()[0].splitlines()), reverse=True) for p in ps]

    def score(v):
        v = np.array([IX[c] for c in v]); i = v[:-4]
        for j in range(1, 5):
            i = i * N + v[j:len(v) - 4 + j]
        return L[i].mean()
    full = part(''); R = sorted((r for x in search(full, range(1, 5), 10) for r in x), reverse=True); b = R[0]
    same = lambda k: sum(k[no[s]] == key[s] for s in full)
    print('A  best %.4f; within 0.001 of it: %d of %d starts; signs of the text with the value of key.tsv: %d of %d (%d stop signs cannot agree)' % (b[0], sum(r[0] > b[0] - .001 for r in R), len(R), same(b[1]), len(full), sum(key[s] == '.' for s in full)))
    print('   signs with another value:', ', '.join('%s %s (key %s, occurs %d)' % (s, b[1][no[s]], key[s], full.count(s)) for s in names if b[1][no[s]] != key[s]))
    S = [x[0][0] for g in range(5) for x in search(full, range(100 + 4 * g, 104 + 4 * g), 20, 1)]
    print('B  %d shuffled copies: best %.4f, mean %.4f, standard deviation %.4f' % (len(S), max(S), np.mean(S), np.std(S, ddof=1)))
    for p, q in (('L', 'R'), ('R', 'L')):
        r = max(x[0] for x in search(part(p), range(1, 5), 10)); seen = set(part(p)); t = part(q); u = [s for s in t if s in seen]; used = sorted(set(u)); rnd = random.Random(7); C = []
        for _ in range(1000):
            m = dict(zip(used, rnd.sample(used, len(used)))); C.append(score([r[1][no[m[s]]] for s in u]))
        ok = sum(s in seen and r[1][no[s]] == key[s] for s in t)
        print('C  key from page %s on page %s: %d of %d signs as in key.tsv (%.3f), %d not seen before; score %.3f, best of 1000 shuffled keys %.3f' % (p, q, ok, len(t), ok / len(t), sum(s not in seen for s in t), score([r[1][no[s]] for s in u]), max(C)))


if __name__ == '__main__':
    main()
