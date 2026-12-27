"""The rule of ../key.tsv, unchanged, on three letters of Amerongen to the Prince of Orange: python3 -B decode.py
Letters: 24-letter alphabet; the capital stands at 25; 25-48, 49-72 and 73-96 are three runs; the setting holds until the next capital.
Word codes (over 96): ../addition_2026-12-23/codes.tsv and codes.tsv here. Writes decryption.txt (letters from the rule, <n> = word code,
~ = lost figure, u stands for v and i for j) and count_output.txt. A letter word counts only if its figures, as they stand, give the whole word."""
import csv, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
AL = "abcdefghiklmnopqrstuwxyz"
load = lambda p: {r["code"]: r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}
OLD, NEW = load(H.parent / "addition_2026-12-23" / "codes.tsv"), load(H / "codes.tsv")
assert not OLD.keys() & NEW.keys()
key = {(r["setting"], r["sign"]): r["value"] for r in csv.DictReader(open(H.parent / "key.tsv", encoding="utf-8"), delimiter="\t")}
NAMES = {"A": "4 October 1672", "B": "20 February 1673", "C": "23 February 1673"}
def dec(cap, x, al=AL): return "".join("~" if "?" in n else al[(al.index(cap) + int(n) - 25) % 24] for n in x)
assert all(dec({"V": "u", "J": "i"}.get(s, s.lower()), [n]) == v for (s, n), v in key.items() if len(s) == 1 and n.isdigit() and int(n) < 97)
norm = lambda s: re.sub("[^a-z]", "", s.lower().replace("ae", "a").replace("ff", "f").replace("y", "i").replace("j", "i").replace("v", "u"))
words, cap, ref = [], None, None
for l in open(H / "transcription.txt", encoding="utf-8"):
    if l[0] == "#" or not l.strip(): continue
    r, rest = l.rstrip("\n").split(" ", 1)
    if r != ref: ref, cap = r, None
    if rest.startswith("set "): cap = rest[4:].lower(); continue
    x, gloss = rest.split("="); x = x.split(); first = ""
    if x[0].isalpha(): first = cap = {"V": "u"}.get(x[0], x[0].lower()); x = x[1:]
    words.append((r, cap, first, x, gloss))
out, cnt, ref, codes = [], {}, None, {}
for r, c, first, x, gloss in words:
    if r != ref: ref = r; out.append("# Amerongen to the Prince of Orange, " + NAMES[r])
    k = cnt.setdefault(r, dict(words=0, letters=0, whole=0, old=0, new=0)); k["words"] += 1
    if len(x) == 1 and len(x[0]) == 3:
        n = x[0]; k["old" if n in OLD else "new"] += 1; assert n in OLD or n in NEW, n
        codes.setdefault(n, []).append(gloss); out.append(f"{r}\t<{n}>"); continue
    t = first + dec(c, x); k["letters"] += 1; g = gloss.split(" (numbers: ")
    if len(g) == 2: assert t == g[1].rstrip(")"), (t, gloss)
    elif "~" not in t:
        k["whole"] += 1
        if norm(t) != norm(g[0]): print("spelling:", t, "|", g[0])
    out.append(f"{r}\t{t}")
for n, g in codes.items():
    if n in NEW: assert int(NEW[n]["times"]) == len(g), (n, len(g))
assert set(NEW) <= set(codes)
(H / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
log = []
def say(s): log.append(s); print(s)
tot = {k: sum(c[k] for c in cnt.values()) for k in cnt["A"]}
for r, c in list(cnt.items()) + [("all", tot)]:
    say(f"{NAMES.get(r, 'three letters')}: cipher words {c['words']}; spelt in letters {c['letters']}, whole from the rule {c['whole']}; codes known before {c['old']}, new codes {c['new']}; from the rule and the codes known before {c['whole'] + c['old']} ({(c['whole'] + c['old']) / c['words']:.3f})")
say(f"new codes {len(NEW)}; of the 20 earlier codes {len(set(codes) & set(OLD))} occur here")
say("glosses of the earlier codes: " + "; ".join(f"{n} {'/'.join(sorted(set(codes[n])))} (was {OLD[n]['value']})" for n in sorted(set(codes) & set(OLD))))
L = [(c, f, x, norm(g.split(" (")[0])) for _, c, f, x, g in words if not (len(x) == 1 and len(x[0]) == 3)]
hit = lambda al: sum(norm(f + dec(c, x, al)) == g for c, f, x, g in L)
rnd, best = random.Random(1673), 0
for _ in range(1000):
    a = list(AL); rnd.shuffle(a); best = max(best, hit("".join(a)))
say(f"letter words equal to the clear word beside them (spelling levelled): rule {hit(AL)} of {len(L)}; best of 1,000 shuffled alphabets {best}")
(H / "count_output.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
