"""Own replay of Viktor Kvant's Stenbock 1714 deposit (Zenodo 10.5281/zenodo.24869566), 11 Dec 2026.

1. His key ('fasta_nyckel' in resultat.json) applied to his transcription of the held-out page 192 right, compared with
   the period gloss of that page (1 - Levenshtein/max, his metric), against 20 shuffled keys.
2. Word fit on every Swedish page (his French enclosures left out): gloss words whose letters are all matched by the
   key's decode in a character alignment (training pages included; a fit, not a held-out score).
3. His key compared with Brice Dudout's sure values for Stenbock's petition of [1 May] 1714 (targets/stenbock1713/dudout)
   and with K1710 (targets/stade1710/key.tsv).
4. Writes transcription_cipher.txt (all cipher groups, page side and row, from his corpus D).

    python -I targets/stenbock1714/replay/replay_stenbock1714.py > targets/stenbock1714/replay/replay.out
"""
import csv, difflib, glob, json, random, re
from collections import Counter
from pathlib import Path

T = Path(__file__).resolve().parents[1]
ROOT = T.parents[1]
DEP = ROOT / "research/kvant_zenodo_2026-12-05/stenbock1714"
K = json.load(open(DEP / "resultat.json", encoding="utf-8"))["fasta_nyckel"]
FRENCH = {"178H", "179V", "179H", "180V", "180H", "207H", "208V", "208H", "209V", "209H"}


def rows(page, side=None):
    out = []
    for r in csv.reader(open(DEP / f"D_corpus/D/A0073659_00{page}.tsv", encoding="utf-8"), delimiter="\t"):
        if not r or r[0] == "rad" or (side and not r[0].startswith(side)):
            continue
        out.append(r + [""] * (4 - len(r)))
    return out


def norm(s):
    return re.sub(r"[^a-zåäöéü]", "", s.lower())


def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def sim(a, b):
    return 1 - lev(a, b) / max(len(a), len(b), 1)


def page_strings(page, side, key):
    dec, gl = [], []
    for r in rows(page, side):
        if r[1] == "CH":
            dec.append(key.get(r[2].replace("?", "").strip(), ""))
            if r[3] and r[3] != "^":
                gl.append(r[3])
        else:
            dec.append(r[3]); gl.append(r[3])
    return norm("".join(dec)), norm(" ".join(gl).replace("^", ""))


# 1. held-out page 192 right
d, g = page_strings(192, "H", K)
s = sim(d, g)
random.seed(1)
codes, vals = list(K), list(K.values())
nulls = []
for _ in range(20):
    random.shuffle(vals)
    dn, gn = page_strings(192, "H", dict(zip(codes, vals)))
    nulls.append(sim(dn, gn))
ch = [r for r in rows(192, "H") if r[1] == "CH"]
print(f"192 right: {len(ch)} groups, {sum(r[2].replace('?', '') in K for r in ch)} in key; "
      f"similarity to the period gloss {s:.4f} (his 0.7132); 20 shuffled keys max {max(nulls):.4f} (his null max 0.2484)")


# 2. word fit
def wordfit(page, side):
    dec, gw = "", []
    for r in rows(page, side):
        if r[1] == "CH":
            dec += norm(K.get(r[2].replace("?", "").strip(), ""))
            if r[3] and r[3] != "^":
                gw += r[3].split()
        else:
            dec += norm(r[3]); gw += r[3].split()
    words = [(norm(w), "?" in w) for w in gw if norm(w)]
    gs = "".join(w for w, _ in words)
    ok = [False] * len(gs)
    for b in difflib.SequenceMatcher(a=gs, b=dec, autojunk=False).get_matching_blocks():
        for k in range(b.size):
            ok[b.a + k] = True
    full = near = unsure = 0; i = 0
    for w, q in words:
        m = sum(ok[i:i + len(w)]); i += len(w)
        unsure += q; full += m == len(w); near += (m >= len(w) - 1 or m >= 0.75 * len(w))
    return len(words), full, near, unsure


tot = [0, 0, 0, 0]
for f in sorted(glob.glob(str(DEP / "D_corpus/D/A0073659_*.tsv"))):
    p = f[-7:-4]
    for sd in "VH":
        if f"{int(p)}{sd}" in FRENCH:
            continue
        r = wordfit(p, sd)
        if f"{int(p)}{sd}" in ("178V", "192H"):
            print(f"word fit {int(p)}{sd} (held out): {r[0]} gloss words, {r[1]} every letter matched, {r[2]} near, {r[3]} marked ?")
        tot = [x + y for x, y in zip(tot, r)]
print(f"word fit, all Swedish pages: {tot[0]} gloss words; every letter matched {tot[1]} ({tot[1]/tot[0]:.3f}); "
      f"all but one letter or 3/4 {tot[2]} ({tot[2]/tot[0]:.3f}); gloss words marked ? by the transcriber {tot[3]} ({tot[3]/tot[0]:.3f})")


# 3. key comparisons
def n2(s):
    return re.sub(r"[^a-zåäöé]", "", s.lower().replace("w", "v"))


def agree(a, b):
    a, b = n2(a), n2(b)
    return a == b or (len(b) > 2 and (a.startswith(b) or b.startswith(a)))


pet = {}
for line in open(ROOT / "targets/stenbock1713/dudout/petition_groups.tsv", encoding="utf-8"):
    if line.startswith("#") or "\t" not in line:
        continue
    p = line.rstrip("\n").split("\t")
    if len(p) < 4:
        continue
    gs, word, st = p[1].split(), p[2], p[3]
    if len(gs) == 1 and st == "S" and not gs[0].endswith("!") and re.fullmatch(r"[A-Za-zåäöÅÄÖ]+", word.strip("-")):
        pet.setdefault(gs[0], Counter())[n2(word)] += 1
P = {c: v.most_common(1)[0][0] for c, v in pet.items()}
k1710 = {}
for line in open(ROOT / "targets/stade1710/key.tsv", encoding="utf-8"):
    if line.startswith("#") or "\t" not in line:
        continue
    a, b = line.rstrip("\n").split("\t")[:2]
    k1710[a.strip()] = n2(b)
for name, D in (("petition, sure one-group words (Dudout v2)", P), ("K1710 (stade1710)", k1710),
                ("K1710, codes >= 300", {c: v for c, v in k1710.items() if c.isdigit() and int(c) >= 300})):
    sh = [c for c in D if c in K]
    eq = [c for c in sh if agree(K[c], D[c])]
    dif = sorted(((c, K[c], D[c]) for c in sh if c not in eq), key=lambda x: int(x[0]) if x[0].isdigit() else 99999)
    print(f"key vs {name}: {len(sh)} shared codes, {len(eq)} agree")
    print("   differ:", "; ".join(f"{c} {a}/{b}" for c, a, b in dif))

# 4. transcription file
out = ["# Magnus Stenbock to Princess Ulrika Eleonora, Copenhagen 1714: cipher groups of K 255 (A0073659), from Kvant's corpus D",
       "# one line per page side and row (image, V = left page, H = right page); ? = his doubt mark; clear words and the period gloss left out",
       "# French enclosures (178H-180, 207H-209) included"]
for f in sorted(glob.glob(str(DEP / "D_corpus/D/A0073659_*.tsv"))):
    p = int(f[-7:-4]); cur = None; line = []
    for r in rows(f[-7:-4]):
        if r[0] != cur:
            if line:
                out.append(f"p{p}{cur}: " + " ".join(line))
            cur, line = r[0], []
        if r[1] == "CH":
            line.append(r[2])
    if line:
        out.append(f"p{p}{cur}: " + " ".join(line))
(T / "transcription_cipher.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
