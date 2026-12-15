"""Own replay of Viktor Kvant's Bender 1712 deposit (Zenodo 10.5281/zenodo.24869577), 11 Dec 2026.

Rebuilds his majority-gloss key (his nyckel.py, read not run: same units, same normalisation, same tie rule) from the
adjudicated corpus D only (his A and B reader files are not in the deposit), measures the held-out test on 224-225,
writes the key, the letter of 18 June 1712 as one transcription (237 + 238 left page + 239 right page + P.S. 241;
see NOTES), its decryption, and tallies the hand count in count_letter.tsv.

    python -I targets/bender1712/replay/replay_bender.py > targets/bender1712/replay/replay.out
"""
import csv, re
from collections import Counter, defaultdict
from pathlib import Path

T = Path(__file__).resolve().parents[1]
D = T.parents[1] / "research/kvant_zenodo_2026-12-05/bender1712/D_corpus/D"
TOLK = {"224_225": ["224", "225"], "226_227": ["226", "227"], "228": ["228"], "234_236": ["234", "235", "236"],
        "223": ["223"], "247_248": ["247", "248"], "249": ["249"], "250": ["250"]}


def norm(s):
    s = s.lower().replace("?", "").replace("#", "").strip().replace("w", "v").replace("ff", "f")
    return re.sub(r"[^a-zåäöé ]", "", s).strip()


def rows(p):
    return [r + [""] * (4 - len(r)) for r in csv.reader(open(D / f"{p}.tsv", encoding="utf-8"), delimiter="\t")
            if r and r[0] != "rad"]


def las(p):
    out = []
    for r in rows(p):
        if r[1] != "CH":
            continue
        t = r[2].replace("?", "").replace("#", "").strip()
        if t:
            out.append((t, norm(r[3]), "?" in r[3]))
    return out


def unit(n):
    if n == "228":
        return [x for x in las("228") if x[1]]
    return [x for s in TOLK[n] for x in las(s)]


def key(names):
    c = defaultdict(Counter)
    for n in names:
        for t, g, _ in unit(n):
            if g:
                c[t][g] += 1
    K = {}
    for t, cnt in c.items():
        tp = cnt.most_common(2)
        if len(tp) == 1 or tp[0][1] > tp[1][1]:
            K[t] = tp[0][0]
    return K


def numkey(x):
    return (0, int(x)) if x.isdigit() else (1, x)


KH = key([n for n in TOLK if n != "224_225"])
ref = [(t, g, q) for t, g, q in unit("224_225") if g]
for label, rr in (("all glosses of 224-225", ref), ("glosses without ?", [x for x in ref if not x[2]])):
    cov = [x for x in rr if x[0] in KH]
    ok = [x for x in cov if KH[x[0]] == x[1]]
    print(f"held-out 224-225 ({label}): key {len(KH)} values; {len(rr)} groups, covered {len(cov)} "
          f"({len(cov)/len(rr):.3f}), exact {len(ok)} ({len(ok)/len(cov):.3f})")

K = key(list(TOLK))
print("full key (all glossed units):", len(K), "values")
with open(T / "key_rebuild_D.tsv", "w", encoding="utf-8") as f:
    f.write("# Bender 1712 key rebuilt here from the period glosses in corpus D (majority rule of Kvant's nyckel.py), 11 Dec 2026\n")
    f.write("# code<TAB>value (normalised: w->v, ff->f, lower case). Known wrong against the registry: see NOTES.\n")
    for t in sorted(K, key=numkey):
        f.write(f"{t}\t{K[t]}\n")

# the letter: 237 (first page), 238 left page (V rows), 239 right page (H rows), P.S. 241
parts = [("237", None), ("238", "V"), ("239", "H"), ("241", None)]
tr, de = [], []
for p, side in parts:
    cur = None
    for r in rows(p):
        if side and not r[0].startswith(side):
            continue
        if r[0] != cur:
            tr.append(f"\n{p}{r[0]}:"); de.append(f"\n{p}{r[0]}:"); cur = r[0]
        if r[1] == "CH":
            tr.append(" " + r[2])
            t = r[2].replace("?", "").strip()
            de.append(" " + (K[t] if t in K else f"[{t}]"))
        else:
            tr.append(" <" + r[3] + ">"); de.append(" <" + r[3] + ">")
hdr = "# Karl XII to Magnus Stenbock, Bender 18 June 1712: 237 + 238 (left page) + 239 (right page) + P.S. 241, Ericsbergsarkivet vol. 292 (A0040373)\n# from Kvant's corpus D; <...> = clear text in the letter; ? = doubtful sign (his mark)\n"
(T / "transcription_letter.txt").write_text(hdr + "".join(tr).lstrip("\n") + "\n", encoding="utf-8")
(T / "replay/decryption_letter.txt").write_text(
    "# Unedited output of key_rebuild_D.tsv on transcription_letter.txt; [n] = code with no value; <...> = clear text\n"
    + "".join(de).lstrip("\n") + "\n", encoding="utf-8")
ng = sum(1 for p, s in parts for r in rows(p) if r[1] == "CH" and (not s or r[0].startswith(s)))
print("letter groups (237 + 238 left + 239 right + 241):", ng)

# hand count
tot = Counter()
for line in open(T / "count_letter.tsv", encoding="utf-8"):
    if line.startswith("#") or not line.strip():
        continue
    part, word, st = line.rstrip("\n").split("\t")[:3]
    tot[(part, st)] += 1
for part in ("237", "238V", "239H", "241"):
    r, h = tot[(part, "R")], tot[(part, "H")]
    print(f"count {part}: {r} read of {r+h} cipher words")
R = sum(v for (p, s), v in tot.items() if s == "R"); N = sum(tot.values())
print(f"count letter + P.S.: {R} read of {N} cipher words ({R/N:.3f}), {N-R} holes")

# sibling keys: K1710 (targets/stade1710) and Kvant's 1714 Stenbock key (research/.../stenbock1714/resultat.json)
import json
ROOT = T.parents[1]
n3 = lambda s: re.sub(r"[^a-zåäö]", "", s.lower().replace("w", "v"))
k1714 = json.load(open(ROOT / "research/kvant_zenodo_2026-12-05/stenbock1714/resultat.json", encoding="utf-8"))["fasta_nyckel"]
k1710 = {}
for line in open(ROOT / "targets/stade1710/key.tsv", encoding="utf-8"):
    if not line.startswith("#") and "\t" in line:
        a, b = line.rstrip("\n").split("\t")[:2]
        k1710[a] = b
for name, S in (("K1710", k1710), ("1714 Stenbock key", k1714)):
    w = [c for c in K if c in S and c.isdigit() and int(c) >= 300]
    eq = [c for c in w if n3(K[c]) == n3(S[c]) or n3(K[c]).startswith(n3(S[c])) or n3(S[c]).startswith(n3(K[c]))]
    print(f"rebuilt key vs {name}: {len(w)} shared word codes (>= 300), {len(eq)} agree")
    print("   differ:", "; ".join(f"{c} {K[c]}/{S[c]}" for c in sorted(set(w) - set(eq), key=int)))
