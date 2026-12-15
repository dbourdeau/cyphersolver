"""marked_G.py: list every marked word of the first-pass G reading (superscript note) with its note, and the pass-2
decode (key_v3.1) of its line and the next line; auto status by the batch.py reconcile rule. -> marked_G.tsv"""
import re, sys
W = sys.argv[1]
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
dec = {}
for l in open(f"{W}/G_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) >= 3: dec[(f[0], int(f[1][1:]))] = f[2]
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
out = []
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {m.group(1): m.group(2) for m in re.finditer(r"^(\d+)\. (.*)$", sec, re.M)}
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); text = re.sub(r"\{[^}]*\}|\[illustration[^\]]*\]", "", m.group(3))
        for w in text.split():
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
            if not mm: continue
            word, n = mm.group(1), mm.group(2).translate(SUP); note = notes.get(n, "")
            if word.startswith("⟨"): kind, target = "corrected", word.strip("⟨⟩")
            elif word == "[?]": kind, target = "nosense", ""
            else:
                kind = "left"; t = re.search(r"Probable sense: ([^.;]+)", note); target = t.group(1).strip() if t else ""
            d = re.search(r"decoded '([^']+)'", note) or re.search(r"^'([^']+)' as decoded", note)
            dd = d.group(1) if d else ""
            here = norm(dec.get((page, ln), "")) + norm(dec.get((page, ln + 1), ""))
            ok = bool(target) and "[?]" not in target and norm(target) in here and (not dd or norm(dd) not in here or norm(dd) in norm(target))
            out.append([page, str(ln), word, kind, dd, target, "resolved" if ok else "open", note, dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
with open(f"{W}/marked_G.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tkind\tdecoded_pass1\ttarget\tauto_pass2\tnote\tpass2_decode_line|next\n")
    for r in out: f.write("\t".join(r) + "\n")
print(len(out), "marked words;", sum(r[6] == "resolved" for r in out), "auto-resolved")
for r in out: print(r[0], r[1], r[2], r[3], r[4], '->', r[5], r[6], '::', r[8][:90])
