"""marked_E.py: every marked word of the first-pass E reading (a ⟨correction⟩ or [?]; E's notes are '- p.l decoded → shown'),
with its decoded form, target and the pass-2 decode (key_v3.1) of its line and the next; auto status by the batch.py
reconcile rule (target in the pass-2 decode of the line and the next, and the old decoded form gone). -> reconcile_E.tsv
Also lists every plain word not found in the pass-2 decode of its line + next (a sign change touched it) -> plaincheck_E.tsv"""
import re
W = '/home/claude/gsp/E'
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
dec = {}
for l in open(f'{W}/E_pass2_v31.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) >= 3: dec[(f[0], int(f[1][1:]))] = f[2]
txt = open(f'{W}/first_pass/reading.md', encoding='utf-8').read()
out, plain = [], []
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {}
    for m in re.finditer(r"^- (\d+)\.(\d+) (\S+) → (\S+)(.*)$", sec, re.M):
        notes.setdefault((int(m.group(2)), m.group(4)), []).append((m.group(3), m.group(5)))
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*)$", sec, re.M):
        ln = int(m.group(2)); text = re.sub(r"\{[^}]*\}\{clear\}", "", m.group(3))
        here = norm(dec.get((page, ln), "")) + norm(dec.get((page, ln + 1), ""))
        for w in text.split():
            if "⟨" in w or "[?]" in w:
                kind = "corrected" if "⟨" in w else "nosense"
                target = w.strip("⟨⟩") if kind == "corrected" else ""
                nl = notes.get((ln, w), [("", "")]); d = nl.pop(0) if nl else ("", "")
                dd = d[0]
                ok = bool(target) and norm(target) in here and (not dd or norm(dd) not in here or norm(dd) in norm(target))
                out.append([page, str(ln), w, kind, dd, target, "resolved" if ok else "open", d[1].strip(), dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
            else:
                if norm(w) and norm(w) not in here:
                    plain.append([page, str(ln), w, dec.get((page, ln), "") + " | " + dec.get((page, ln + 1), "")])
with open(f'{W}/reconcile_E.tsv', 'w', encoding='utf-8') as f:
    f.write("page\tline\tword_in_pass1\tkind\tdecoded_pass1\ttarget\tpass2\tnote\tpass2_decode_line|next\n")
    for r in out: f.write("\t".join(r) + "\n")
with open(f'{W}/plaincheck_E.tsv', 'w', encoding='utf-8') as f:
    f.write("page\tline\tword\tpass2_decode_line|next\n")
    for r in plain: f.write("\t".join(r) + "\n")
print(len(out), "marked words;", sum(r[6] == "resolved" for r in out), "resolved;", len(plain), "plain words not found")
for r in out: print(r[0], r[1], r[2], r[3], r[4], '->', r[5], r[6])
print('--- plain not found')
for r in plain: print(*r)
