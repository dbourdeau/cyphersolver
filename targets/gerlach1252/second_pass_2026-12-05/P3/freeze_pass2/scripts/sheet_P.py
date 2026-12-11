"""sheet_P.py <P folder> <page> [n_per_sheet] [filter]: run sign_P.py on the targets of a page (targets_<P>.tsv), n per sheet (default 20);
optional filter = substring that the token or source must contain. Labels: token with ? -> Q, # -> HASHMARK, [...n] -> UNK."""
import sys, subprocess, os, json
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]; p = sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 20; flt = sys.argv[4] if len(sys.argv) > 4 else ""
T = [l.rstrip("\n").split("\t") for l in open(f"{W}/targets_{P}.tsv", encoding="utf-8")][1:]
lab = lambda t: t.replace("?", "Q").replace("#", "HASHMARK").replace("[...", "UNK").replace("]", "").replace("=", "EQ")
specs = [f"{r[0]}:{r[1]}:{r[2]}:{lab(r[3])}" for r in T if r[0] == p and (not flt or flt in r[3] + r[4])]
for k in range(0, len(specs), n):
    subprocess.run([sys.executable, "-I", f"{W}/scripts/sign_P.py", W, f"p{p}_{flt or 'all'}_{k//n}"] + specs[k:k + n], check=True)
