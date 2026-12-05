"""marked_I.py: every marked word of the first-pass I reading (superscript note; G format: '⟨x⟩¹' corrected, 'x¹' left as decoded,
'[?]¹' no sense), with its note, its decoded form, its target and the pass-2 decode (key_v3.1, I_pass2_v31.tsv) of its line and the
next; auto status by the batch.py reconcile rule (marked_G.py: target in the pass-2 decode of the line and the next, the old decoded
form gone). Added from marked_F.py: 'strict' status = the target equals one whole decoded word of the line, or a word broken at a
line end joined with the next line's first word (the loose substring rule let 4 words through in batch F); plaincheck_I.tsv lists
every unmarked word of pass 1 not found in the pass-2 decode of its line + next. -> marked_I.tsv, plaincheck_I.tsv"""
import re
W = '/home/claude/gsp/I'
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
dec = {}
for l in open(f"{W}/I_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) >= 3: dec[(f[0], int(f[1][1:]))] = f[2]
def words(page, ln):
    a = dec.get((page, ln), "").split(); b = dec.get((page, ln + 1), "").split()
    out = {norm(w) for w in a}
    if a and a[-1].endswith("=") and b: out.add(norm(a[-1] + b[0]))
    if a and b: out.add(norm(a[-1] + b[0]))  # a word broken at the line end without the scribe's mark
    return out
txt = open(f"{W}/first_pass/reading.md", encoding="utf-8").read()
out, plain = [], []
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {m.group(1): m.group(2) for m in re.finditer(r"^(\d+)\. (.*)$", sec, re.M)}
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); text = re.sub(r"\{[^}]*\}|\[illustration[^\]]*\]", "", m.group(3))
        if text.strip() == "(word continued above)": continue
        here = norm(dec.get((page, ln), "")) + norm(dec.get((page, ln + 1), ""))
        for w in text.split():
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
            if not mm:
                if norm(w) and norm(w) not in here: plain.append([page, str(ln), w, dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
                continue
            word, n = mm.group(1), mm.group(2).translate(SUP); note = notes.get(n, "")
            if word.startswith("⟨"): kind, target = "corrected", word.strip("⟨⟩")
            elif word == "[?]": kind, target = "nosense", ""
            else:
                kind = "left"; t = re.search(r"Probable sense: ([^.;]+)", note) or re.search(r"sense ([a-z]+)", note); target = t.group(1).strip() if t else ""
            d = re.search(r"decoded '([^']+)'", note) or re.search(r"^'([^']+)' as decoded", note)
            dd = d.group(1) if d else ""
            ok = bool(target) and "[?]" not in target and norm(target) in here and (not dd or norm(dd) not in here or norm(dd) in norm(target))
            strict = ok and norm(target) in words(page, ln)
            out.append([page, str(ln), word, kind, dd, target, "resolved" if ok else "open", "strict" if strict else ("LOOSE" if ok else ""), note, dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
with open(f"{W}/marked_I.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tkind\tdecoded_pass1\ttarget\tauto_pass2\twhole_word\tnote\tpass2_decode_line|next\n")
    for r in out: f.write("\t".join(r) + "\n")
with open(f"{W}/plaincheck_I.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tpass2_decode_line|next\n")
    for r in plain: f.write("\t".join(r) + "\n")
print(len(out), "marked words;", sum(r[6] == "resolved" for r in out), "auto-resolved;", sum(r[7] == "LOOSE" for r in out), "loose;", len(plain), "plain words not found")
for r in out:
    if r[6] != "resolved" or r[7] == "LOOSE": print(r[0], r[1], r[2], r[3], r[4], '->', r[5], r[6], r[7], '::', r[9][:100])
print('--- plain not found')
for r in plain: print(*r)
