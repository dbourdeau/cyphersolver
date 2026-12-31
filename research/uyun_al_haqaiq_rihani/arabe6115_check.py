"""Compare key.tsv with the letters written under the signs in BnF Arabe 6115 (arabe6115_tokens.tsv).
Not blind: the same reader named the signs and read the letters. Signs with no safe match in key.tsv are listed, not scored."""
import csv, random, collections
rows = lambda p: list(csv.DictReader(open(p, encoding="utf8"), delimiter="\t"))
norm = lambda s: s.replace("ى", "ي")
key = {r["glyph_id"]: (set(norm(r["arabic_letter"]).split("/")), r["status"]) for r in rows("key.tsv")}
tok = rows("arabe6115_tokens.tsv")
known = [t for t in tok if t["sign"] in key and key[t["sign"]][1] != "open"]
hit = lambda t, l: norm(l) in key[t["sign"]][0]
by = collections.defaultdict(lambda: [0, 0])
for t in known:
    b = by[key[t["sign"]][1], t["basis"]]; b[1] += 1; b[0] += hit(t, t["letter"])
    if not hit(t, t["letter"]): print("differs:", t)
print(f"{len(tok)} signs, {len(known)} with a value in key.tsv")
for k, (a, n) in sorted(by.items()): print(*k, f"{a}/{n}")
rng = random.Random(6115); L = [t["letter"] for t in known]; real = sum(hit(t, t["letter"]) for t in known); s = []
for _ in range(5000):
    rng.shuffle(L); s.append(sum(hit(t, l) for t, l in zip(known, L)))
print(f"all {real}/{len(known)}; letters shuffled: mean {sum(s)/len(s):.1f}, best {max(s)}")
new = collections.defaultdict(collections.Counter)
for t in tok:
    if t not in known: new[t["sign"]][t["letter"]] += 1
print("not in the key:", {k: dict(v) for k, v in new.items()})
