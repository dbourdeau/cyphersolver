"""Apply key.tsv to transcription.tsv, write decryption.txt, compare with the clear words of the draft.
Descriptive only: the key was taken from these same clear words. Run: python3 verification/check_key.py"""
import collections
import csv
import random
from pathlib import Path

H = Path(__file__).resolve().parent.parent
A = "abcdefghiklmnopqrstvwxyz"


def rows(name):
    lines = (H / name).read_text(encoding="utf8").splitlines()
    return list(csv.DictReader((x for x in lines if not x.startswith("#")), delimiter="\t"))


K = {int(r["indicator"]): int(r["shift"]) for r in rows("key.tsv") if r["shift"].isdigit()}
G = rows("transcription.tsv")


def norm(s):
    return s.lower().replace(" ", "").replace("j", "i").replace("u", "v")


def run(key):
    cur, out = None, []
    for r in G:
        word, used = "", []
        for t in r["numbers"].split("."):
            d = t.rstrip("?")
            if not d.isdigit():
                word += "."
                used.append(cur)
            elif int(d) < 25:
                cur = int(d)
            else:
                word += A[(int(d) - key[cur]) % 24]
                used.append(cur)
        out.append((r, word, used))
    return out


def same(word, clear):
    c = norm(clear)
    return len(word) == len(c) and all(a == b or a == "." for a, b in zip(word, c))


def in_order(a, b):
    p = [0] * (len(b) + 1)
    for x in a:
        q = [0]
        for j, y in enumerate(b):
            q.append(p[j] + 1 if x == y else max(p[j + 1], q[j]))
        p = q
    return p[-1]


def total(out):
    return sum(in_order(w, norm(r["clear"])) for r, w, _ in out)


res = run(K)
text = ["# Unedited output of key.tsv on transcription.tsv, word by word. v = u or v, i = i or j, . = number not read."]
text += [f"{r['line']}\t{w}" for r, w, _ in res]
(H / "decryption.txt").write_text("\n".join(text) + "\n", encoding="utf8")
tokens = [t.rstrip("?") for r in G for t in r["numbers"].split(".")]
use = collections.Counter(i for _, _, u in res for i in u)
n = sum(use.values())
print("words", len(res), "| tokens", len(tokens), "| distinct numbers", len({t for t in tokens if t.isdigit()}))
print("letters", n, "| not read", sum(w.count(".") for _, w, _ in res), "| doubtful", sum(r["numbers"].count("?") for r in G),
      "| indicators written", sum(t.isdigit() and int(t) < 25 for t in tokens))
print("words equal to the clear", sum(same(w, r["clear"]) for r, w, _ in res))
print("letters under each indicator", dict(sorted(use.items())))
random.seed(1692)
ks, ctl = list(K), []
for _ in range(200):
    v = [K[k] for k in ks]
    random.shuffle(v)
    ctl.append(total(run(dict(zip(ks, v)))))
print("letters in order in the clear", total(res), "| 200 permuted keys: max", max(ctl), "mean", round(sum(ctl) / 200, 1))
for r, w, _ in res:
    if not same(w, r["clear"]):
        print("differs", r["line"], w, r["clear"], sep="\t")
