"""marked_D.py: list every marked word of the first-pass D reading (D format: ⟨word⟩ = corrected slip, [?] = unknown sign or
no-sense word, in place, no superscripts; notes '- PP.LL decoded → shown (...)'), with the pass-2 decode (key_v3.1) of its line
and the next line; auto status by the batch.py reconcile rule (the logic of marked_G.py). -> marked_D.tsv
kind: corrected (⟨word⟩), unknown ([?] inside a word: target = the word without [?]), nosense ([?] alone: no target)."""
import re, sys
W = sys.argv[1]
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
dec = {}
for l in open(f"{W}/D_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) >= 3: dec[(f[0], int(f[1][1:]))] = f[2]
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
out = []
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {}
    for m in re.finditer(r"^- (\d+)\.(\d+) (\S+) → (\S+)(.*)$", sec, re.M):
        notes.setdefault((int(m.group(2)), m.group(4)), []).append((m.group(3), m.group(5).strip()))
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); text = re.sub(r"\{[^}]*\}", "", m.group(3))
        for w in text.split():
            if "⟨" not in w and "[?]" not in w: continue
            nl = notes.get((ln, w), [])
            dd, why = nl.pop(0) if nl else ("", "NO NOTE")
            if w.startswith("⟨"): kind, target = "corrected", w.strip("⟨⟩")
            elif w == "[?]": kind, target = "nosense", ""
            else: kind, target = "unknown", w.replace("[?]", "").rstrip(".")
            here = norm(dec.get((page, ln), "")) + norm(dec.get((page, ln + 1), ""))
            ok = bool(target) and norm(target) in here and (not dd or norm(dd) not in here or norm(dd) in norm(target))
            out.append([page, str(ln), w, kind, dd, target, "resolved" if ok else "open", why, dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
with open(f"{W}/marked_D.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tkind\tdecoded_pass1\ttarget\tauto_pass2\tnote\tpass2_decode_line|next\n")
    for r in out: f.write("\t".join(r) + "\n")
print(len(out), "marked words;", sum(r[6] == "resolved" for r in out), "auto-resolved")
for r in out: print(r[0], r[1], r[2], r[3], r[4], '->', r[5], r[6], '::', r[8][:80])
