#!/usr/bin/env python3
"""Which of the 22 Army kana tables of 1877 fits each telegram? Usage: python3 -I -B table_test.py CORPUS_DIR TRANSCRIPTION

Table n: plain iroha sign i <-> SEQ4[(i + 8 - 2n) mod 44] (rule published by Tomokiyo; sequence as in targets/kagoshima1879).
Score T = mean add-0.25 bigram log-likelihood + mean add-0.5 unigram log-likelihood + 0.1 * (valid - invalid voicing marks).
Null: 5,000 random re-orderings of the cipher alphabet; for each one T is MAXIMISED over the same 22 shifts,
so the reported p already pays for the choice among 22 tables.
"""
import collections, math, pathlib, random, re, sys, unicodedata

IROHA = list("イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス")
SEQ4 = list("ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト")
VOICED = set("カキクケコサシスセソタチツテトハヒフヘホ")
MAP = {"ン": "ム", "オ": "ヲ", "ヰ": "イ", "ヱ": "エ"}
nfd = lambda s: unicodedata.normalize("NFD", s.replace("゛", "\u3099").replace("゜", "\u309a"))


def signs(s):
    out = []
    for ch in nfd(s):
        if ch in "\u3099\u309a":
            if out:
                out[-1][1] = True
        elif MAP.get(ch, ch) in IROHA:
            out.append([MAP.get(ch, ch), False])
    return out


def corpus(d):
    seqs = []
    for p in sorted(pathlib.Path(d).iterdir()):
        t = p.read_text(encoding="utf-8")
        if p.name.startswith("ito1894"):
            buf = "".join(l.split("\t")[2] for l in t.splitlines()[1:] if l.count("\t") >= 2)
            seqs.append([x[0] for x in signs(buf)])
        else:
            for l in t.splitlines():
                if not l.startswith(("#", "==")):
                    for run in re.findall(r"[\u30A1-\u30F6\u3099\u309A\u309B\u309C]+", l):
                        q = [x[0] for x in signs(run)]
                        if len(q) >= 4:
                            seqs.append(q)
    return [q for q in seqs if q]


def telegrams(path):
    tel, cur = collections.OrderedDict(), None
    for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if l.startswith("=="):
            cur = l[3:].strip(); tel[cur] = []
        elif l and not l.startswith("#"):
            tel[cur] += signs(re.sub(r"\(\?[^)]*\)", "", l))
    return tel


def main():
    seqs = corpus(sys.argv[1])
    c1, c2 = collections.Counter(), collections.Counter()
    for q in seqs:
        c1.update(q); c2.update(zip(q, q[1:]))
    n = sum(c1.values())
    U = [math.log((c1[a] + .5) / (n + 22)) for a in IROHA]
    B = [[math.log((c2[a, b] + .25) / (c1[a] + 11)) for b in IROHA] for a in IROHA]
    ok = [1 if a in VOICED else -1 for a in IROHA]
    print("corpus signs", n, "bigrams", len(c2))
    pos4 = {c: i for i, c in enumerate(SEQ4)}

    def T(seq, voiced):
        m = len(seq)
        return (sum(U[x] for x in seq) / m + sum(B[a][b] for a, b in zip(seq, seq[1:])) / (m - 1)
                + .1 * sum(ok[x] for x, v in zip(seq, voiced) if v))

    shifts = [(8 - 2 * k) % 44 for k in range(1, 23)]
    rng = random.Random(18770218)
    for name, sg in telegrams(sys.argv[2]).items():
        idx, v = [pos4[a] for a, _ in sg], [b for _, b in sg]
        rows = []
        for k, sh in enumerate(shifts, 1):
            s = [(x - sh) % 44 for x in idx]
            rows.append((T(s, v), k, sum(ok[a] > 0 for a, b in zip(s, v) if b)))
        rows.sort(reverse=True)
        odd = max(T([(x - sh) % 44 for x in idx], v) for sh in range(1, 44, 2))
        null = []
        for _ in range(5000):
            p = list(range(44)); rng.shuffle(p)
            pi = [p[x] for x in idx]
            null.append(max(T([(x - sh) % 44 for x in pi], v) for sh in shifts))
        ge = sum(x >= rows[0][0] for x in null)
        print(f"\n{name}: {len(sg)} signs, {sum(v)} voiced")
        for t, k, d in rows[:4]:
            print(f"  table {k:2d}  T={t:.4f}  valid voicing {d}/{sum(v)}")
        print(f"  best of 22 unused odd shifts {odd:.4f}; null max {max(null):.4f}; family-wise p = {(ge + 1) / 5001:.5f}")


main()
