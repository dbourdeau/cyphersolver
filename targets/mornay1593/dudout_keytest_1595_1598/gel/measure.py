#!/usr/bin/env python3
"""Mesure UNIQUE pré-enregistrée (PREREG.md) : clés de la PR #1044 sur les chiffres 1595-98 de Duplessis à sa femme.
Bibliothèque standard seulement. Lancer : python3 -I gel/measure.py  (depuis mornay1593-suite/)
Refuse de tourner si un fichier de gel/ ne correspond pas à MANIFEST.sha256, ou si la mesure a déjà été faite.
"""
import gzip, hashlib, json, os, random, sys, unicodedata

GEL = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(GEL)
OUT = os.path.join(ROOT, "resultats")
LOCK = os.path.join(OUT, "MESURE-FAITE.lock")

def check_manifest():
    man = os.path.join(GEL, "MANIFEST.sha256")
    if not os.path.exists(man):
        sys.exit("REFUS : MANIFEST.sha256 absent")
    listed = set()
    for line in open(man, encoding="utf-8"):
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.strip().lstrip("*")
        listed.add(name)
        p = os.path.join(GEL, name)
        if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
            sys.exit("REFUS : empreinte différente ou fichier absent : " + name)
    present = {f for f in os.listdir(GEL) if f != "MANIFEST.sha256" and not f.startswith(".") and f != "__pycache__"}
    if present != listed:
        sys.exit("REFUS : fichiers de gel/ hors manifeste : %s" % sorted(present ^ listed))

def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return w.replace("j", "i").replace("v", "u")

def load_key(fn):
    enc = {}
    for line in open(os.path.join(GEL, fn), encoding="utf-8"):
        if line.startswith("#") or line.startswith("letter") or not line.strip():
            continue
        letters, fig = line.split("\t")[:2]
        for l in letters.split("/"):
            enc[norm(l)] = int(fig.split()[0])
    return enc

MINLEN = 5  # choisi AVANT la mesure par l'essai de puissance sur les passages de référence (PREREG.md §4)

def load_lexicon():
    d = json.load(gzip.open(os.path.join(GEL, "lexique_fr.json.gz"), "rt", encoding="utf-8"))
    return {norm(w) for w, c in d.items() if len(w) >= MINLEN and c >= 5 and w.isalpha()}

def split_group(g):
    """Règle de la PR #1044 (check_reading.py) : '10' = une figure, sinon un chiffre = une figure ; un 0 isolé = sans valeur."""
    out, i = [], 0
    while i < len(g):
        if g[i:i + 2] == "10":
            out.append(10); i += 2
        else:
            v = int(g[i]); out.append(v if v != 0 else None); i += 1
    return out

def segments(groups):
    """Une suite -> segments de figures, coupés par les lettres imprimées '|'. Retourne liste de listes."""
    segs, cur = [], []
    for t in groups:
        if t == "|":
            if cur: segs.append(cur)
            cur = []
        else:
            cur.extend(split_group(t))
    if cur: segs.append(cur)
    return segs

def signatures(enc, words, maxlen=16):
    sig = set()
    for w in words:
        if len(w) > maxlen: continue
        try:
            sig.add(tuple(enc[c] for c in w))
        except KeyError:
            pass
    return sig

def coverage(segs, sig, maxlen=16):
    cov = tot = 0
    for s in segs:
        n = len(s); tot += n
        best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i - 1]
            for j in range(max(0, i - maxlen), i):
                t = tuple(s[j:i])
                if None in t: continue
                if t in sig and best[j] + (i - j) > best[i]:
                    best[i] = best[j] + (i - j)
        cov += best[n]
    return cov, tot

def shuffled(enc, seed):
    letters = sorted(enc); figs = [enc[l] for l in letters]
    random.Random(seed).shuffle(figs)
    return dict(zip(letters, figs))

def read_test():
    rows = []
    for line in open(os.path.join(GEL, "test_runs.tsv"), encoding="utf-8"):
        if line.startswith("T"):
            tid, page, groups = line.rstrip("\n").split("\t")
            rows.append((tid, groups.split()))
    return rows

def read_ref(fn, prefix):
    rows = []
    for line in open(os.path.join(GEL, fn), encoding="utf-8"):
        if line[:1] == prefix and line[1:2].isdigit():
            rows.append((line.split("|")[0].strip(), line.split("|")[2].split()))
    return rows

def main():
    check_manifest()
    if os.path.exists(LOCK):
        sys.exit("REFUS : mesure déjà faite (%s). Une seule mesure." % LOCK)
    os.makedirs(OUT, exist_ok=True)
    open(LOCK, "w").write("mesure lancée\n")
    words = load_lexicon()
    test = read_test()
    test_segs = [s for _, g in test for s in segments(g)]
    nfig = sum(len(s) for s in test_segs)
    nnone = sum(1 for s in test_segs for f in s if f is None)
    ngroups = sum(1 for _, g in test for t in g if t != "|")
    bad_groups = sum(1 for _, g in test for t in g if t != "|" and None in split_group(t))
    res = {"test_groups": ngroups, "test_figures": nfig, "figures_sans_valeur": nnone, "groupes_illisibles_par_la_regle": bad_groups, "keys": {}}
    for name, keyfile, ref, pre in (("A_lomenie1595", "key_A_lomenie1595.tsv", "ref_lomenie1595.txt", "L"),
                                     ("B_duplessis1597", "key_B_duplessis1597.tsv", "ref_duplessis1597.txt", "C")):
        enc = load_key(keyfile)
        sig = signatures(enc, words)
        c, t = coverage(test_segs, sig); L = c / t
        ref_segs = [s for _, g in read_ref(ref, pre) for s in segments(g)]
        rc, rt = coverage(ref_segs, sig); R = rc / rt
        ctrl = []
        for seed in range(1, 201):
            c2, _ = coverage(test_segs, signatures(shuffled(enc, seed), words))
            ctrl.append(c2 / t)
        best = max(ctrl)
        per = {}
        for tid, g in test:
            ss = segments(g); a, b = coverage(ss, sig); per[tid] = [a, b]
        passed = (L >= best + 0.30) and (L >= 0.85 * R)
        res["keys"][name] = {"L": round(L, 4), "R": round(R, 4), "R_figures": rt, "best_control": round(best, 4),
                             "mean_control": round(sum(ctrl) / len(ctrl), 4), "L_ge_best_plus_030": L >= best + 0.30,
                             "L_ge_085R": L >= 0.85 * R, "PASS": passed, "per_run_covered_total": per}
    json.dump(res, open(os.path.join(OUT, "mesure.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    open(LOCK, "a").write("mesure terminée\n")

if __name__ == "__main__":
    main()
