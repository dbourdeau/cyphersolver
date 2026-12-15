"""make_reading_I_corr.py (make_reading_I.py reading manual_I_corr.json; correction after the count freeze): second-pass German reading and strict word count of batch I (make_reading_G.py logic for the superscript
reading format, with the strict_holes option and F's additions). Marked words are keyed by page|line|note number (89.01 has four
[?] on one line). Inputs: first_pass/reading.md (word breaks, line numbers), marked_I.tsv (auto status against the key_v3.1 decode of
BLIND_I_pass2.tsv), manual_I_corr.json. Marks: plain = read; <word> = hole (scribal form checked on the image, a letter left out, or a
frozen sign call in question); word? = hole on a sign undecided on the image; [?] = hole, no sense / not attempted.
Not-words (the two round brackets of p.85) are dropped from the count. Count rule (strict, by cipher words): a word is read only if
plain. {clear} text, [illustration] notes and '(word continued above)' are not words. need = ceil(0.95 x words)."""
import re, json, collections, os
W = '/home/claude/gsp/I'
C = json.load(open(f"{W}/manual_I_corr.json", encoding="utf-8"))
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
M = {}
for r in (l.rstrip("\n").split("\t") for l in open(f"{W}/marked_I.tsv", encoding="utf-8")):
    if r[0] != "page": M.setdefault((r[0], int(r[1]), r[2]), []).append(r)
txt = open(f"{W}/first_pass/reading.md", encoding="utf-8").read()
out, tot, holes, used, kinds = [], collections.Counter(), collections.defaultdict(list), set(), collections.Counter()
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
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w); base = mm.group(1) if mm else w
            if mm:
                k = f"{page}|{ln}|{mm.group(2).translate(SUP)}"; r = M[(page, ln, base)].pop(0)
                if k in C["not_words"]: used.add(k); kinds["not-word"] += 1; continue
                tot[page] += 1
                if k in C["read_as"]: used.add(k); new.append(C["read_as"][k][0]); kinds["read by manual decision"] += 1; continue
                for cls, mark in (("scribal", "<>"), ("strict_holes", "<>"), ("frozen_doubt", "<>"), ("undecided", "?")):
                    if k in C[cls]:
                        used.add(k); tg, why = C[cls][k]
                        shown = f"<{tg}>" if mark == "<>" else (tg + "?" if tg != "[?]" else "[?]")
                        holes[page].append(f"{page}.{ln:02d} {shown}: first pass {base}; {why}  [{cls}]"); new.append(shown); kinds[cls] += 1; break
                else:
                    if k in C["not_attempted"]:
                        used.add(k); holes[page].append(f"{page}.{ln:02d} [?]: {C['not_attempted'][k]}  [not_attempted]"); new.append("[?]"); kinds["not_attempted"] += 1
                    elif r[6] == "resolved": new.append(r[5]); kinds["auto-resolved"] += 1
                    else: raise SystemExit(f"unhandled marked word {k} {base} {r[4]} -> {r[5]}")
            else:
                tot[page] += 1; k = f"{page}|{ln}|{base}"
                if k in C["plain_undecided"]:
                    used.add(k); holes[page].append(f"{page}.{ln:02d} {base}?: {C['plain_undecided'][k]}  [undecided]"); new.append(base + "?"); kinds["undecided (plain in pass 1)"] += 1
                else: new.append(base); kinds["plain"] += 1
        out.append(f"`{page}.{ln:02d}` " + " ".join(new) + (f"   {extra}" if extra else "") + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
allk = [k for c in ("read_as", "scribal", "strict_holes", "undecided", "plain_undecided", "frozen_doubt", "not_attempted", "not_words") for k in C[c]]
miss = [k for k in allk if k not in used]; assert not miss, miss
assert not [k for k, v in M.items() if v], "marked words left over"
open(os.environ.get("BODY", f"{W}/reading_I_pass2_body.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
rows, T = [], [0, 0]
for p in sorted(tot, key=int):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h; need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
tab = ("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) +
       f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {need} | {'yes' if T[1] >= need else 'no, ' + str(need - T[1]) + ' short'} |\n")
open(os.environ.get("CNT", f"{W}/count_I_pass2.md"), "w", encoding="utf-8").write(tab); print(tab); print(dict(kinds))
