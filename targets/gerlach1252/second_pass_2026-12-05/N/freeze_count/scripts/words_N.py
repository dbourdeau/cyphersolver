"""words_N.py <N folder>: words_M.py adapted to batch N. Reading lines are '161.01  word word' inside code blocks; footnote markers
'[n]' after a word; '[?]' = no-sense word; notes '1. ⟨x⟩: decoded *dcein* (...)' or 'x: kept as decoded (*al: / newege*)'.
Ties every word of the first-pass reading (ref/reading.md, first-pass word breaks) to its signs and gives its pass-2 letters
(key_v3.1 decode of BLIND_N_pass2.tsv) -> words_N.tsv.
Each reading word has a decoded form: the word's own letters if unmarked or kept as decoded, the note's decoded form if
corrected (⟨⟩) or [?] (split marks '=', ':', ' / ' removed). The decoded forms, in order, must equal the judge's letter
stream (= first-pass v2 decode, brackets removed); asserted over the whole batch. A word's span of first-pass tokens is mapped
to the pass-2 tokens through the IMAGE_CHECK_N.tsv edits (a token replaced by 0, 1 or 2 tokens); its pass-2 letters are the
key_v3.1 letters of those tokens ('#' for an unknown unit), with the R5 flag kept per sign.
Target: the printed word (⟨x⟩ content, or the word as printed); for a word kept as decoded, the note's 'context suggests *x*'
if any, else none; none for a [?] word. Clear-script {..} text and a lone '.' are not words. Auto status: 'undecided' if a
token of the span is undecided on the image (checked first, the H v1.1 lesson; class endswith 'undecided'); 'read' if the
pass-2 letters equal the target (u/v, j/i and case folded); else 'hand'."""
import re, sys, collections
W = sys.argv[1]
KEY = {}
for l in open(f"{W}/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter": KEY[f[1]] = f[0]
def rows(fn):
    R = [l.rstrip("\n").split("\t") for l in open(fn, encoding="utf-8")][1:]
    return {(r[0], r[1]): r[2].split() for r in R if len(r) > 2}
B1, B2 = rows(f"{W}/ref/BLIND.tsv"), rows(f"{W}/BLIND_N_pass2.tsv")
IC = [l.rstrip("\n").split("\t") for l in open(f"{W}/IMAGE_CHECK_N.tsv", encoding="utf-8")][1:]
UND = {(r[0], r[1], r[2], int(r[3])) for r in IC if r[5].endswith("undecided")}
edits = collections.defaultdict(dict)
for r in IC:
    toks = B1[(r[0], r[1])]; occ = int(r[3]); k = [i for i, t in enumerate(toks) if t == r[2]][occ - 1]
    edits[(r[0], r[1])][k] = r[4]
MAP = {}
for key, toks in B1.items():
    m, j = [], 0
    for i, t in enumerate(toks):
        new = edits[key].get(i, t); n = len(new.split()) if new != t else 1
        m.append(list(range(j, j + n))); j += n
    assert j == len(B2[key]), key
    MAP[key] = m
L2, R5 = {}, {}
for l in open(f"{W}/N_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) < 4: continue
    signs = [s.split(":") for s in f[3].split()]; toks = B2[(f[0], f[1])]; let = {}; k = 0
    for ti, t in enumerate(toks):
        b = t[:-1] if t.endswith("?") else t
        if t == "#": let[ti] = "#"
        elif b in KEY:
            assert signs[k][0].rstrip("?") == b, (f[0], f[1], ti, t, signs[k]); let[ti] = signs[k][1]
            if len(signs[k]) > 2 and signs[k][2] == "R5": R5[(f[0], f[1], ti)] = True
            k += 1
    L2[(f[0], f[1])] = let
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
stream = []
for j in J:
    p, L = j[0].replace("p.", ""), j[1]; toks = B1[(p, L)]
    u = [(ti, KEY[t.rstrip("?")] if t.rstrip("?") in KEY else "#") for ti, t in enumerate(toks) if t.rstrip("?") in KEY or t == "#"]
    letters = [c.lower() for c in re.sub(r"\[[SEN]+\]", "", j[2]) if c.isalpha() or c == "#"]
    assert "".join(letters) == "".join(x[1] for x in u), (p, L)
    stream += [(p, L, ti, c) for ti, c in u]
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
fold = lambda s: s.lower().replace("v", "u").replace("j", "i")
clean = lambda s: re.sub(r"[=:/\s]", "", s)
# plain words printed by the first-pass reading in a form other than the decoded letters (found by the stream assertion)
PLAINDEC = {("161", 14, "dritten"): "driten", ("168", 18, "aschen"): "asschen"}
out = []; pos = 0; s = stream
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    if not page.isdigit(): continue
    notes = {int(m.group(1)): m.group(2) for m in re.finditer(r"^(\d+)\. (.*)$", sec, re.M)}
    for m in re.finditer(r"^(\d+)\.(\d+)  (.*?)\s*$", sec, re.M):
        ln = int(m.group(2)); text = re.sub(r"\{[^}]*\}", " ", m.group(3))
        for w in text.split():
            if not re.search(r"[A-Za-z⟨\[]", w): continue  # a lone '.' is not a word
            w = w.rstrip(".")
            mk = re.findall(r"\[(\d+)\]", w); n = int(mk[0]) if mk else None
            bare = re.sub(r"\[\d+\]", "", w); note = notes.get(n, "")
            dm = re.search(r"decoded \(?\*([^*]*)\*", note)
            if bare.startswith("⟨"): kind = "corrected"
            elif bare == "[?]": kind = "nosense"
            elif "[?]" in bare: kind = "unknown"
            elif n is not None: kind = "asdecoded"
            else: kind = "plain"
            if kind in ("corrected", "nosense", "unknown"): dec = clean(dm.group(1))
            elif kind == "asdecoded" and dm: dec = clean(dm.group(1))
            else: dec = PLAINDEC.get((page, ln, bare), bare)
            if kind == "corrected": target = bare.strip("⟨⟩")
            elif kind == "nosense": target = ""
            elif kind == "unknown": target = bare.replace("[?]", "?")
            elif kind == "asdecoded":
                sm = re.search(r"[Cc]ontext suggests \*([a-z]+)\*", note); target = sm.group(1) if sm else ""
            else: target = PLAINDEC.get((page, ln, bare), bare)  # a PLAINDEC word: the hand's form, as the judge read it (S)
            span = s[pos:pos + len(dec)]
            assert "".join(c for _, _, _, c in span) == dec, (page, ln, w, dec, "".join(c for _, _, _, c in span))
            pos += len(dec)
            toks2, und = [], False
            for pg, L, ti, c in span:
                if (pg, L, B1[(pg, L)][ti], sum(1 for t in B1[(pg, L)][:ti + 1] if t == B1[(pg, L)][ti])) in UND: und = True
                for t2 in MAP[(pg, L)][ti]:
                    if (pg, L, t2) not in toks2: toks2.append((pg, L, t2))
            p2 = "".join(L2[(pg, L)].get(t2, "") for pg, L, t2 in toks2)
            r5 = sum(1 for pg, L, t2 in toks2 if R5.get((pg, L, t2)))
            if und: st = "undecided"
            elif kind == "nosense" or not target: st = "hand"
            elif fold(p2) == fold(target): st = "read"
            else: st = "hand"
            out.append([page, f"{ln:02d}", bare, kind, dec, target, p2, st, str(r5), note[:140], [(pg, L, ti) for pg, L, ti, c in span]])
assert pos == len(s), (pos, len(s))
with open(f"{W}/words_N.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tkind\tdecoded_pass1\ttarget\tpass2_letters\tauto\tR5_signs\tnote\n" + "\n".join("\t".join(r[:10]) for r in out) + "\n")
c = collections.Counter((r[3], r[7]) for r in out); print(len(out), "words", dict(c))
if __name__ == "__main__":
    for r in out:
        if r[3] != "plain" or r[7] != "read": print(r[0], r[1], r[2], r[3], r[4], '->', r[5], '|', r[6], r[7])
