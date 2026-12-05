"""make_reading_G.py: second-pass German reading and strict word count of batch G (logic of scripts2/make_reading.py,
adapted to the G reading format: 'PP.LL  text' lines, notes 'N. ⟨x⟩: decoded ...', 'N. 'x' as decoded ... Probable sense: y').
Inputs: ref/reading.md (first-pass word breaks and line numbers), marked_G.tsv (auto status of each marked word against the
key_v3.1 decode of BLIND_G_pass2.tsv), manual_G.json. Marks: plain word = read; <word> = hole, the decode gives another form
(reading's sense supplied); word? = hole, stands on a sign undecided on the image; [?] = hole, no sense.
Count rule (strict, by cipher words): a word is read only if plain. {clear} text, [illustration] notes and '(word continued
above)' are not words. need = ceil(0.95 x words)."""
import re, json, sys, collections
W = sys.argv[1]
CFG = json.load(open(f"{W}/manual_G.json", encoding="utf-8"))
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
def key(s): p, l, w = s.split("|"); return (p, int(l), w)
READ_AS = {key(k): v for k, v in CFG["read_as"].items()}
UNDEC = {key(k): v for k, v in CFG["undecided"].items()}
STRICT = {key(k): v for k, v in CFG["strict_holes"].items()}
UIH = {key(k): v for k, v in CFG["undec_in_holes"].items()}
M = {(r[0], int(r[1]), r[2]): r for r in (l.rstrip("\n").split("\t") for l in open(f"{W}/marked_G.tsv", encoding="utf-8")) if r[0] != "page"}
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
out, tot, holes, used = [], collections.Counter(), collections.defaultdict(list), set()
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip(); out.append(f"\n## p.{page}\n")
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); raw = m.group(3)
        extra = " ".join(re.findall(r"\{[^}]*\}|\[illustration[^\]]*\]", raw))
        text = re.sub(r"\{[^}]*\}|\[illustration[^\]]*\]", "", raw)
        if text.strip() == "(word continued above)":
            out.append(f"`{page}.{ln:02d}` (word continued above)  "); continue
        new = []
        for w in text.split():
            tot[page] += 1
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w); base = mm.group(1) if mm else w; k = (page, ln, base)
            if mm:
                r = M[k]; used.add(k)
                if k in READ_AS: new.append(READ_AS[k]); continue
                if r[6] == "resolved": new.append(r[5]); continue
                shown = "[?]" if base == "[?]" else "<" + (base.strip("⟨⟩") if base.startswith("⟨") else (r[5] or base)) + ">"
                why = UIH.get(k); used.add(("u",) + k) if why else None
                holes[page].append(f"{page}.{ln:02d} {shown}: first pass decoded *{r[4]}*" + (f"; sign undecided on the image: {why}" if why else "; the image shows the hand writing this form"))
                new.append(shown)
            elif k in UNDEC:
                holes[page].append(f"{page}.{ln:02d} {base}?: stands on {UNDEC[k]}, undecided on the image"); new.append(base + "?"); used.add(k)
            elif k in STRICT:
                holes[page].append(f"{page}.{ln:02d} {base}!: {STRICT[k]}"); new.append(base + "!"); used.add(k)
            else:
                new.append(base)
        out.append(f"`{page}.{ln:02d}` " + " ".join(new) + (f"   {extra}" if extra else "") + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
miss = [k for k in list(READ_AS) + list(UNDEC) + list(STRICT) if k not in used] + [k for k in UIH if ("u",) + k not in used]
assert not miss, miss
open(f"{W}/reading_G_pass2_body.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
rows, T = [], [0, 0]
for p in sorted(tot, key=lambda x: int(x)):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h; need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
tab = ("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) +
       f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {need} | {'yes' if T[1] >= need else 'no, ' + str(need - T[1]) + ' short'} |\n")
open(f"{W}/count_G_pass2.md", "w", encoding="utf-8").write(tab); print(tab)
