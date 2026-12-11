#!/usr/bin/env python3
"""Re-decode the whole text, rebuild the derived files and check every count. Standard library only; no network.
    python3 code/replay.py          check that the files in the repository are what the data give
    python3 code/replay.py --write  rewrite the derived files"""
import collections, csv, json, pathlib, random, re, sys
from collation import verify as verify_clear_copy
R = pathlib.Path(__file__).resolve().parent.parent
tsv = lambda p: list(csv.DictReader(open(R / p, encoding="utf8"), delimiter="\t"))
KEYROWS = tsv("key.tsv")
KEY = {r["sign"]: "" if r["value"] == "(null)" else r["value"] for r in KEYROWS}
GRADE = {r["sign"]: r["grade"] for r in KEYROWS}
OUTSIDE = {r["sign"] for r in KEYROWS if r["null_supported_outside"] == "yes"}
CODES = {f"[{r['code']}]": r for r in tsv("codes.tsv")}
STREAM = tsv("transcription.tsv")
ROMAN = str.maketrans({"ä": "a", "ö": "o", "ü": "u", "v": "u", "y": "i", "j": "i"})
fails = []
def check(name, got, want):
    print(("ok   " if got == want else "FAIL ") + name + f": {got}" + ("" if got == want else f" (expected {want})"))
    if got != want: fails.append(name)

# ---- 1. word plan against the sign stream
plan = []
for l in (R / "word_plan.txt").read_text(encoding="utf8").splitlines():
    if l and l[0] != "#": plan.append(l.split(" ", 1))
by_line = collections.defaultdict(list)
for i, r in enumerate(STREAM): by_line[r["line"]].append(i)
words, errors, cur = [], [], None
for line, body in plan:
    idx, p = by_line[line], 0
    def skip():
        global p
        while p < len(idx) and (STREAM[idx[p]]["kind"] == "point" or (STREAM[idx[p]]["kind"] == "sign" and KEY[STREAM[idx[p]]["token"]] == "")): p += 1
    for t in re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", body):
        if t[0] in "{[":
            skip()
            if p < len(idx) and STREAM[idx[p]]["token"] == t: p += 1
            else: errors.append((line, t))
            continue
        if not t.startswith("="): cur = {"line": line, "word": "", "pos": [], "supplied": []}; words.append(cur)
        w = t.strip("="); cur["word"] += w; i = 0
        while i < len(w):
            if w[i] == "<": j = w.index(">", i); cur["supplied"].append(w[i + 1:j]); i = j + 1; continue
            skip(); s = STREAM[idx[p]]["token"] if p < len(idx) else None
            if s in KEY and KEY[s] and w.startswith(KEY[s], i): cur["pos"].append(idx[p]); i += len(KEY[s]); p += 1
            else: errors.append((line, w, s)); break
    skip()
    if p != len(idx): errors.append((line, "unread", STREAM[idx[p]]["token"]))
check("word plan uses every letter sign and code, in order", errors, [])

# ---- 2. counts
signs = [r["token"] for r in STREAM if r["kind"] == "sign"]; codes = [r["token"] for r in STREAM if r["kind"] == "code"]
inside = set()
for w in words: w["span"] = [i for i in range(w["pos"][0], w["pos"][-1] + 1) if STREAM[i]["kind"] != "point"]; inside.update(w["span"])
def verdict(w, nulls, graded=True):
    why = [f"letters not in the signs: {x}" for x in w["supplied"]]
    for i in w["span"]:
        r = STREAM[i]; s = r["token"]
        if r["kind"] != "sign": why.append(f"{s} inside the word")
        elif KEY[s] == "" and s not in nulls: why.append(f"null without support: {s}")
        elif KEY[s] and graded and GRADE[s] == "C": why.append(f"single-use value: {s} = {KEY[s]}")
    return sorted(set(why))
allnull = {s for s, v in KEY.items() if v == ""}; good = {s for s in allnull if GRADE[s] != "C"}
n = lambda nulls, graded=True: sum(not verdict(w, nulls, graded) for w in words)
nulls = [i for i, r in enumerate(STREAM) if r["kind"] == "sign" and KEY[r["token"]] == ""]
count = {"letter_and_null_signs": len(signs), "sign_classes": len(KEY), "code_slots": len(codes), "code_types": len(set(codes)),
  "null_signs": len(nulls), "null_signs_between_words": sum(i not in inside for i in nulls),
  "null_signs_between_words_without_outside_support": sum(i not in inside and STREAM[i]["token"] not in OUTSIDE for i in nulls),
  "words_in_letter_signs": len(words), "words_spelled_all_values": n(allnull, False), "words_internal_count": n(good),
  "words_outside_supported_nulls_only": n(OUTSIDE), "words_with_no_null_inside": n(set()),
  "slots_words_plus_codes": len(words) + len(codes)}
want = {"letter_and_null_signs": 1715, "sign_classes": 55, "code_slots": 73, "code_types": 19, "null_signs": 399, "null_signs_between_words": 260,
  "null_signs_between_words_without_outside_support": 154, "words_in_letter_signs": 231, "words_spelled_all_values": 228, "words_internal_count": 223,
  "words_outside_supported_nulls_only": 176, "words_with_no_null_inside": 132, "slots_words_plus_codes": 304}
for k in want: check(k, count[k], want[k])
check("internal count without the three signs changed after decoding", sum(not verdict(w, good) and not any(STREAM[i]["first_reading"] for i in w["span"]) for w in words), 220)
check("codes.tsv slots", {c: int(r["slots"]) for c, r in CODES.items()}, dict(collections.Counter(codes)) and {c: codes.count(c) for c in CODES})

# ---- 3. derived files
def dec(r):
    s = r["token"]
    if r["kind"] != "sign": return s
    return KEY[s] or ("·" if s in OUTSIDE else "{" + s + "}")
out = ["# Mechanical decryption: the signs, then the value the key gives each one. No word division.",
       "# · = null supported by the glossed letters in D 4 Nr. 113/9; {sign} = taken as a null, but without outside support; [x] = code"]
for line in by_line:
    a = [STREAM[i]["token"] for i in by_line[line]]; b = [dec(STREAM[i]) if STREAM[i]["kind"] != "clear" else "" for i in by_line[line]]
    wd = [max(len(x), len(y)) for x, y in zip(a, b)]
    out += [line, "  " + " ".join(x.ljust(k) for x, k in zip(a, wd)).rstrip(), "  " + " ".join(y.ljust(k) for y, k in zip(b, wd)).rstrip()]
DER = {"decryption.txt": "\n".join(out) + "\n"}
rows = ["\t".join(["n", "line", "word", "signs", "internal_count", "outside_supported_nulls", "why_not"])]
for k, w in enumerate(words, 1):
    a, b = verdict(w, good), verdict(w, OUTSIDE)
    rows.append("\t".join([str(k), w["line"], w["word"], " ".join(STREAM[i]["token"] for i in w["span"]), "no" if a else "yes", "no" if b else "yes", "; ".join(b)]))
DER["words.tsv"] = "\n".join(rows) + "\n"
# ---- 4. the glossed letters of November 1643
G = tsv("gloss_113_9.tsv"); sq = lambda s: re.sub(r"(.)\1+", r"\1", s.translate(ROMAN))
same = lambda k, g: sq(k) == sq(g) or (g == "ei" and k == "e")
load = lambda p: json.load(open(R / p, encoding="utf8"))
PA, AU = load("tests/page_A_key.json"), load("tests/automatic_key.json")
S = [(r["sign"], "" if r["gloss_letters"] == "(none)" else r["gloss_letters"]) for r in G if r["shape_certain"] == "yes"]
res = {}
for name, k in (("page_A_key", PA), ("final_key", KEY), ("final_key_plus_F_as_v", {**KEY, "F": "v"})):
    res[name] = {"literal": sum(s in k and k[s] == g for s, g in S), "period_spelling_folded": sum(s in k and same(k[s], g) for s, g in S), "of": len(S)}
check("gloss test", {k: [v["literal"], v["period_spelling_folded"], v["of"]] for k, v in res.items()}, {"page_A_key": [194, 207, 243], "final_key": [216, 227, 243], "final_key_plus_F_as_v": [221, 232, 243]})
rnd = random.Random(3); used = sorted({s for s, _ in S if s in KEY}); best = 0; tot = 0
for _ in range(2000):
    v = [KEY[s] for s in used]; rnd.shuffle(v); m = dict(zip(used, v)); c = sum(s in m and same(m[s], g) for s, g in S); best = max(best, c); tot += c
print(f"     the same values dealt at random over the same signs, 2000 deals: mean {tot/2000:.1f}, best {best} of {len(S)}"); check("random deals stay below 100", best < 100, True)
# ---- 5. words on the pages the first fit never saw
fold = {"9:": "9", "r:": "r", "c:": "c", "i:": "i", "m:": "m", "2.": "2"}
def spelled(k, first):
    c = collections.Counter()
    for w in words:
        sy = [STREAM[i]["first_reading"] if first and STREAM[i]["first_reading"] else STREAM[i]["token"] for i in w["span"]]
        c["A" if w["line"][0] == "A" else "BC"] += not w["supplied"] and "".join(k.get(fold.get(s, s), "?") for s in sy) == w["word"].translate(ROMAN)
    return [c["A"], c["BC"]]
check("page-A key, words on page A / pages B+C", spelled(PA, True), [59, 66]); check("automatic key, words on page A / pages B+C", spelled(AU, True), [93, 116]); check("the same after three corrected signs", spelled(AU, False), [95, 117])
count["gloss_113_9"] = res; count["words_held_out"] = {"page_A_key_on_pages_B_C": [66, 130], "automatic_key_whole_text": [209, 231], "automatic_key_after_three_sign_corrections": [212, 231]}
DER["count.json"] = json.dumps(count, ensure_ascii=False, indent=1) + "\n"
# ---- 6. the published sign groups of 22 November 1643
LAB = {"r": "r hook", "z": "2 W", "b": "b 6", "g": "g 9", "o": "o c", "ö": "o c:", "v": "tri hook2", "w": "W orb", "4": "4 +", "[tri]": "tri", "[dag]": "dblbar", "[crs]": "+", "[hash]": "hash", "[q]": "qlong"}
for s in "678321tnmficelpa": LAB.setdefault(s, s)
rows = ["# The last column gives every value this key allows for each published label; · = null, ? = label not matched to a sign", "\t".join(["group", "published_signs", "published_gloss", "values_with_this_key"])]
for r in tsv("comparison_22nov1643.tsv"):
    v = []
    for s in r["published_signs"].replace("_", "").split():
        o = [({**KEY, "qlong": "a"}.get(x) or "·") for x in LAB.get(s, "").split() if x in KEY]; o = list(dict.fromkeys(o)); v.append("?" if not o else o[0] if len(o) == 1 else "(" + "|".join(o) + ")")
    rows.append("\t".join([r["group"], r["published_signs"], r["published_gloss"], " ".join(v)]))
DER["comparison_22nov1643_decoded.tsv"] = "\n".join(rows) + "\n"
# ---- 7. reading and translation
def body(p, a, b=None): t = (R / p).read_text(encoding="utf8").split(a)[1]; return t.split(b)[0] if b else t
if (R / "reading_de.md").exists():
    t = re.sub(r"\(so\)", "", body("reading_de.md", "## Reading")).replace("*", "")
    g = re.findall(r"\[([A-Z]|ß|\d+)(?::[^\]]*)?\]", t); flat = lambda s: "".join(re.findall(r"[a-zäöüß0-9]+", s.lower())).replace("ue", "ü")
    pl = " ".join(b for _, b in plan); pl_codes = re.findall(r"\[(.*?)\]", pl); pl = re.sub(r"= +=", "", re.sub(r"\[.*?\]", " ", pl)); pl = re.sub(r"-\} +\{", "", pl)
    check("German reading: codes in order", g == pl_codes, True); check("German reading: letters in order", flat(re.sub(r"\[[^\]]*\]", " ", t)) == flat(pl), True); check("German reading: supplied letters marked", len(re.findall("‹", t)), 3)
    t = body("translation_en.md", "## Translation"); e = re.findall(r"\[([A-Z]|ß|\d+)(?::[^\]]*)?\]", t)
    check("translation: each code slot appears once", dict(sorted(collections.Counter(e).items())), dict(sorted(collections.Counter(pl_codes).items()))); check("translation: words with supplied letters marked", len(re.findall("‹", t)), 3)
for p, t in DER.items():
    if "--write" in sys.argv: (R / p).write_text(t, encoding="utf8"); print("wrote", p)
    else: check(p + " matches the data", (R / p).exists() and (R / p).read_text(encoding="utf8") == t, True)
print("\nInternal count {words_internal_count}/{words_in_letter_signs}; with outside-supported nulls only {words_outside_supported_nulls_only}/{words_in_letter_signs}; excluding code proposals from the blind totals: {words_internal_count}/{slots_words_plus_codes} and {words_outside_supported_nulls_only}/{slots_words_plus_codes}.".format(**count))
verify_clear_copy("--write" in sys.argv)
sys.exit(1 if fails else 0)
