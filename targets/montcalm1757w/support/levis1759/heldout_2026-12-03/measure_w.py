"""Held-out measure for code W on the Levis letter of 10 Nov 1759.

Usage: python3 -I measure_w.py KEY.tsv FIGURES.txt GLOSS.txt PAGES [NSHUF] [SEED]

KEY.tsv     upstream W_1757_attestations.tsv (group, values_counts, pages)
FIGURES.txt lines "page<TAB>line<TAB>g g g ..." (groups may carry '?' or '*': such groups are dropped)
GLOSS.txt   lines "page<TAB>line<TAB>clear text" (the period decipherment written under the figures)
PAGES       comma list of pages to score, e.g. 308,309 or 'all'

Per page: decode every group that has a key value (most frequent value; ties: first listed),
drop groups without a value, normalise both strings to a-z, difflib ratio (autojunk off).
Score = character-weighted mean of the page ratios (weight = gloss length).
Null: values permuted among the key's groups, NSHUF times, random.Random(SEED).
"""
import sys, re, random, unicodedata, difflib, json


def norm(s):
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", s)


def load_key(path):
    key = {}
    for i, line in enumerate(open(path, encoding="utf-8")):
        if i == 0:
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 2:
            continue
        g = p[0].strip()
        if not g.isdigit():
            continue
        best, bestc = None, -1
        for part in p[1].split(";"):
            m = re.match(r"\s*(.*?)\s*\((\d+)\)\s*$", part)
            if not m:
                continue
            v, c = m.group(1), int(m.group(2))
            if c > bestc and norm(v):
                best, bestc = v, c
        if best is not None:
            key[g] = norm(best)
    return key


def load_lines(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 3:
            continue
        out.setdefault(p[0].strip(), []).append((p[1].strip(), p[2]))
    return out


def score(key, figs, gloss, pages):
    tot_w, tot = 0, 0.0
    per = {}
    for pg in pages:
        groups = []
        for _, t in figs.get(pg, []):
            groups += [g for g in re.split(r"[\s.]+", t) if g]
        dec = "".join(key.get(g, "") for g in groups if g.isdigit())
        gl = norm(" ".join(t for _, t in gloss.get(pg, [])))
        if not gl:
            continue
        r = difflib.SequenceMatcher(None, dec, gl, autojunk=False).ratio()
        per[pg] = round(r, 4)
        tot += r * len(gl)
        tot_w += len(gl)
    return (tot / tot_w if tot_w else 0.0), per


def main():
    keyp, figp, glp, pages = sys.argv[1:5]
    nshuf = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 17591110
    key = load_key(keyp)
    figs, gloss = load_lines(figp), load_lines(glp)
    pages = sorted(figs) if pages == "all" else pages.split(",")
    s, per = score(key, figs, gloss, pages)
    groups = [g for pg in pages for _, t in figs.get(pg, []) for g in re.split(r"[\s.]+", t) if g]
    clean = [g for g in groups if g.isdigit()]
    covered = sum(1 for g in clean if g in key)
    rng = random.Random(seed)
    ks, vs = list(key), list(key.values())
    null = []
    for _ in range(nshuf):
        rng.shuffle(vs)
        null.append(score(dict(zip(ks, vs)), figs, gloss, pages)[0])
    null.sort()
    res = {"pages": pages, "groups": len(groups), "clean_groups": len(clean),
           "groups_with_key_value": covered, "score": round(s, 4), "per_page": per,
           "null_n": nshuf, "null_mean": round(sum(null) / len(null), 4),
           "null_max": round(null[-1], 4), "null_p99": round(null[int(0.99 * len(null)) - 1], 4)}
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
