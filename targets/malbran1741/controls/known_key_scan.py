"""Compare the 1741 values with every numeric table of the repository. Usage: known_key_scan.py REPO KEY.tsv"""
import sys, subprocess, re, csv, io, json, unicodedata
repo, keyf = sys.argv[1:3]
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if c.isascii() and c.isalpha())
    return s.replace("j", "i").replace("v", "u")
K = {int(r["group"]): norm(r["value"]) for r in csv.DictReader(open(keyf), delimiter="\t") if r["grade"] in ("confirmed", "single") and r["value"]}
files = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", "origin/HEAD", "targets"], capture_output=True, text=True).stdout.splitlines()
files = [f for f in files if re.search(r"(key|table|code|cle|gloss)[^/]*\.(tsv|json|csv|txt)$", f, re.I)]
p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
res = []
for f in files:
    p.stdin.write(("origin/HEAD:" + f + "\n").encode()); p.stdin.flush()
    h = p.stdout.readline().split()
    if len(h) != 3: continue
    n = int(h[2]); t = p.stdout.read(n).decode("utf-8", "ignore"); p.stdout.read(1)
    if n > 3_000_000: continue
    k = {}
    for m in re.finditer(r'(?m)(?:^|[\t",;{ ])(\d{1,4})"?[\t:=,; ]+"?([^\t",;\n}]+)', t): k.setdefault(int(m[1]), norm(m[2]))
    both = [g for g in K if k.get(g)]
    if len(both) >= 10: res.append((sum(K[g] == k[g] for g in both), len(both), f))
res.sort(key=lambda r: (-r[0], r[1]))
print("values used", len(K), "| tables with 10+ shared numbers:", len(res), "of", len(files), "files")
for r in res[:10]: print(r)
