"""Copy test for no. 353 against R5437 (run after the frozen measurement, so post hoc).
Both slips are decoded with one key; under the right values two encipherments of one text agree, whatever the language.
Null: 1,000 keys permuting the values among the letter, syllable and word signs, used for both slips.
usage: python3 -I -B verification/copy_test.py   (from targets/cotta1453c)"""
import difflib, random, re, statistics
KEY = "../cotta1453/outside_KubaFracek_2026-12-16/key.tsv"
REF = "../cotta1453b/outside_KubaFracek_2026-12-16/signs_r5437.txt"
# mechanical renaming of the frozen names (cotta1453 key table) to the names of KEY; no reading involved
MAP = {"invT+": "E", "arcq": "PER", "arck": "CHE", "arcvp": "NON", "arcv-uu": "QUANDO", "inf-": "-inf-", "rc'": "rc'",
       "2//": "2#", "{lam_dot}": "lam."}
key = {}
for ln in open(KEY, encoding="utf-8").read().splitlines()[1:]:
    f = ln.split("\t")
    if len(f) > 1: key.setdefault(f[0], f[1])
VALS = [s for s, v in key.items() if v not in ("-", "?", "") and " " not in v and not v[0].isupper()]
def settled(path):
    out = []
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"(\d\d) (.*)", ln)
        if m: out += [t.rstrip("!") for t in re.sub(r"\{.*?\}", " ", m[2]).split()]
    return out
def frozen(path):
    out = []
    for ln in open(path, encoding="utf-8"):
        if not re.match(r"L\d:", ln): continue
        b = re.sub(r"<clear>.*?</clear>", " ", ln.split(":", 1)[1]).replace("{lam with dot below}", "{lam_dot}")
        b = re.sub(r"\{(?!lam_dot)[^}]*\}", "{hole}", b)
        for t in b.split():
            t = t.split("|")[0].rstrip("?"); out.append(MAP.get(t, t))
    return out
def dec(toks, k): return "".join(k.get(t, "#") for t in toks if k.get(t) != "-").replace(" ", "").lower()
def like(a, b, k): return difflib.SequenceMatcher(None, dec(a, k), dec(b, k), autojunk=False).ratio()
def shuf(s):
    vs = [key[x] for x in VALS]; random.Random(s).shuffle(vs); k = dict(key); k.update(zip(VALS, vs)); return k
ref = settled(REF)
if __name__ == "__main__":
    for name, a in (("frozen transcription", frozen("verification/frozen/t353.txt")), ("settled transcription", settled("transcription_353.txt"))):
        nul = [like(a, ref, shuf(s)) for s in range(1, 1001)]; r = like(a, ref, key)
        print(f"{name}: {len(a)} signs; unknown names {sorted(set(t for t in a if t not in key))}")
        print(f"  likeness of decodes 353 / R5437 = {r:.3f}; 1,000 shuffled keys mean {statistics.mean(nul):.3f}, max {max(nul):.3f}, at or above {sum(x >= r for x in nul)}")
        print("  " + dec(a, key))
    print("R5437 (" + str(len(ref)) + " signs)\n  " + dec(ref, key))
    # aligned signs: same value, same or different sign
    a = settled("transcription_353.txt"); A = [t for t in a if key.get(t) != "-"]; B = [t for t in ref if key.get(t) != "-"]
    va = [key.get(t, "#") for t in A]; vb = [key.get(t, "#") for t in B]
    same = diff = 0; pairs = {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, va, vb, autojunk=False).get_opcodes():
        if op == "equal":
            for x, y in zip(A[i1:i2], B[j1:j2]):
                if x == y: same += 1
                else: diff += 1; pairs[(key[x], x, y)] = pairs.get((key[x], x, y), 0) + 1
        else: print("  differs: 353", A[i1:i2], "| R5437", B[j1:j2])
    print(f"aligned signs with one value: {same + diff}; same sign {same}, another sign for the same letter {diff}")
    print("  " + "; ".join(f"{v}: {x}/{y} x{n}" for (v, x, y), n in sorted(pairs.items())))
