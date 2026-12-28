"""Substitution solver that allows several signs for one letter and slips in the sign copy.

Usage: python scripts/tolerant.py CORPUS_DIR JOB [RESTARTS]
CORPUS_DIR holds *.conll (TOROT treebank, Old Russian and Church Slavonic) and *.txt (Wikisource, 17th c.).
Score = 5-letter model with every letter's log-probability cut off at FLOOR (so one wrong sign costs a fixed amount and not
the whole neighbourhood), minus the information in the choice between signs that share a letter: the sum over signs of
n_sign * log(n_letter / n_sign), times HOM. A rare miscopied sign is cheap, merging two common signs is dear.
Annealing from many random keys.
Every job is reported next to shuffled copies of the same signs. JOB names are at the end of the file.
"""
import glob
import os
import re
import sys

import numpy as np
from numba import njit, prange

sys.stdout.reconfigure(encoding="utf8")
FLOOR, HOM, N = -6.0, 1.0, 5
MAP = {"ѧ": "я", "ꙗ": "я", "ѩ": "я", "ѫ": "у", "ѭ": "ю", "ꙋ": "у", "ѹ": "у", "ѵ": "и", "і": "и", "ї": "и", "й": "и", "ѡ": "о", "ѿ": "от",
       "ѣ": "е", "є": "е", "ѥ": "е", "ё": "е", "э": "е", "ѕ": "з", "ꙁ": "з", "ѳ": "ф", "ѯ": "кс", "ѱ": "пс", "ъ": "ь", "ꙑ": "ы", "ꙙ": "я"}


def norm(t):
    t = "".join(MAP.get(c, c) for c in t.lower()).replace("оу", "у").replace("ьи", "ы")
    return re.sub("[^а-я]", "", t)


# Ownership and scribal formulas from other solved notes in Butskikh 2024 (Uvarov 285 left out).
FORM = """си кнга гдглемая цртвеная временник тож казанца ивана алексеевича макарова подписал своею рукою
писал сию тетрадку иван гаврилов блинов в лето а писал сию книгу троецкои дьячек гаврилко иванов снъ рекомыи дунаико
писалъ книгу сию федоръ мануиловъ снъ писалъ сию книгу глаголему мению многогрешьною рукою андреец
а сию книгу писал многогрешныи рабъ божеи ворошня а писалъ многогрешныи раб первои а по имени игнатеи пантелеевъ
сия книга изображени бгослови орловского купца ивана михаилова сна хлебникова куплена в москве
а писалъ антонии диак иконописаръ страницу сию а листъ сии написанъ бысть мца декабря многогрешныи васко мамыревъ писал сие
книга соборьникъ церковънои подписалъ попъ киприян михаиловъ аминь господи помилуи господи помози рабу своему
слава совершителю богу аминь писалъ попъ романъ помози ему господи писать рабъ божии приноситъ исусу христу дело рукъ человеческихъ
си книги писалъ рукою грешнаго раба никиты федорова сына а списывалъ с книги московского попа перфирья аминь
попа луки доментианова сна лаврентиевыхъ а писалъ сию книгу я же попъ лука своею рукою"""


def corpus(d):
    out, held = [], ""
    for f in sorted(glob.glob(os.path.join(d, "**", "*.conll"), recursive=True)):
        w = [l.split("\t")[1] for l in open(f, encoding="utf8", errors="ignore") if l.count("\t") >= 3]
        out.append(norm(" ".join(w)))
    for f in sorted(glob.glob(os.path.join(d, "**", "*.txt"), recursive=True)):
        out.append(norm(open(f, encoding="utf8", errors="ignore").read()))
    held = "".join(o[: len(o) // 25] for o in out)
    return "".join(o[len(o) // 25:] for o in out) + norm(FORM) * 25, held


def model(t):
    A = sorted(set(t))
    K = len(A)
    x = np.array([A.index(c) for c in t])
    P = np.full(K, 1 / K)
    for k in range(1, N + 1):
        idx = np.zeros(len(x) - k + 1, np.int64)
        for j in range(k):
            idx = idx * K + x[j: len(x) - k + 1 + j]
        c = np.bincount(idx, minlength=K ** k).reshape(-1, K).astype(np.float32)
        tot, d = c.sum(1, keepdims=True), (c > 0).sum(1, keepdims=True) + 1e-6
        back = np.tile(P.reshape(-1, K), (K ** (k - 1) // max(1, P.size // K), 1)) if k > 1 else P[None]
        P = ((c + d * back) / (tot + d)).astype(np.float32).ravel()
    uni = np.bincount(x, minlength=K) / len(x)
    return A, np.maximum(np.log(P), FLOOR).astype(np.float32), uni


@njit(cache=True)
def total(s, k, LP, K, used, cnt):
    v = 0.0
    n = len(s)
    for i in range(n - 4):
        v += LP[(((k[s[i]] * K + k[s[i + 1]]) * K + k[s[i + 2]]) * K + k[s[i + 3]]) * K + k[s[i + 4]]]
    h = 0.0
    used[:] = 0
    for a in range(len(k)):
        used[k[a]] += cnt[a]
    for a in range(len(k)):
        h += cnt[a] * np.log(used[k[a]] / cnt[a])
    return v - HOM * h


@njit(parallel=True, cache=True)
def solve(s, cnt, n, LP, K, cum, rest, its, seed, fixed):
    best = np.full(rest, -1e9)
    keys = np.zeros((rest, n), np.int64)
    for r in prange(rest):
        np.random.seed(seed + r)
        k = np.empty(n, np.int64)
        used = np.zeros(K, np.int64)
        for a in range(n):
            k[a] = fixed[a] if fixed[a] >= 0 else min(K - 1, np.searchsorted(cum, np.random.random()))
        cur = total(s, k, LP, K, used, cnt)
        for q in range(its):
            T = 7.0 * (1 - q / its) ** 1.5 + 0.12
            i = np.random.randint(n)
            if fixed[i] >= 0:
                continue
            if np.random.random() < 0.5:
                j = np.random.randint(n)
                if fixed[j] >= 0 or k[i] == k[j]:
                    continue
                k[i], k[j] = k[j], k[i]
                v = total(s, k, LP, K, used, cnt)
                if v >= cur or np.random.random() < np.exp((v - cur) / T):
                    cur = v
                else:
                    k[i], k[j] = k[j], k[i]
            else:
                o = k[i]
                b = min(K - 1, np.searchsorted(cum, np.random.random()))
                if b == o:
                    continue
                k[i] = b
                v = total(s, k, LP, K, used, cnt)
                if v >= cur or np.random.random() < np.exp((v - cur) / T):
                    cur = v
                else:
                    k[i] = o
            if cur > best[r]:
                best[r] = cur
                keys[r] = k
    return best, keys


class Solver:
    def __init__(self, d):
        t, self.held = corpus(d)
        self.A, self.LP, uni = model(t)
        self.K, self.cum = len(self.A), np.cumsum(uni)
        print(f"model: {len(t)} letters, {self.K} kinds; held out {len(self.held)}")

    def score_text(self, signs, text):
        """Score of a given reading, each sign taking its commonest letter in it."""
        u = sorted(set(signs))
        s = np.array([u.index(a) for a in signs])
        k = np.array([max(set(text), key=lambda c: sum(1 for a, b in zip(signs, text) if a == g and b == c)) for g in u])
        k = np.array([self.A.index(c) for c in k])
        v = total(s, k, self.LP, self.K, np.zeros(self.K, np.int64), np.bincount(s))
        return v / len(s), "".join(self.A[k[a]] for a in s)

    def run(self, signs, rest=120, its=60000, seed=1, fixed=None):
        u = sorted(set(signs))
        s = np.array([u.index(a) for a in signs])
        fx = np.array([self.A.index(fixed[a]) if fixed and a in fixed else -1 for a in u])
        b, k = solve(s, np.bincount(s), len(u), self.LP, self.K, self.cum, rest, its, seed, fx)
        o = np.argsort(-b)
        return [(b[i] / len(s), "".join(self.A[k[i][a]] for a in s)) for i in o]


def slip(signs, rate, rng):
    u = sorted(set(signs))
    return [u[rng.integers(len(u))] if rng.random() < rate else a for a in signs]


def shuffled(sv, signs, m, **kw):
    rng = np.random.default_rng(5)
    return sorted((sv.run(list(rng.permutation(signs)), **kw)[0][0] for _ in range(m)), reverse=True)


def acc(a, b):
    return sum(x == y for x, y in zip(a, b)) / len(b)


if __name__ == "__main__":
    import json
    sv = Solver(sys.argv[1])
    job = sys.argv[2]
    rest = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    here = os.path.dirname(os.path.abspath(__file__))
    if job == "uvarov":
        src = open(os.path.join(here, "uvarov_key.py"), encoding="utf8").read()
        S = re.search(r'SIGNS = """(.*?)"""', src, re.S).group(1).split()
        for r in sv.run(S, rest)[:4]:
            print("REAL %.3f %s" % r)
        print("shuffled", ["%.3f" % x for x in shuffled(sv, S, 6, rest=rest)])
    elif job == "synthetic":
        rng = np.random.default_rng(3)
        for L in (113, 90, 60, 30):
            for z in range(4):
                i = rng.integers(len(sv.held) - L)
                p = sv.held[i:i + L]
                s = slip(list(p), 0.10, rng)
                r = sv.run(s, rest)[0]
                print("L %d score %.3f right %.2f | %s | %s" % (L, r[0], acc(r[1], p), r[1][:50], p[:50]))
    else:
        items = json.load(open(job, encoding="utf8"))
        for name, S in items.items():
            S = S.split() if isinstance(S, str) else S
            R = sv.run(S, rest)
            sh = shuffled(sv, S, 8, rest=rest)
            print(f"\n{name}: {len(S)} signs, {len(set(S))} kinds; shuffled {['%.3f' % x for x in sh]}")
            for r in R[:3]:
                print("  %.3f %s" % r)
