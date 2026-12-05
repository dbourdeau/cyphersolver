"""words_M.py <M folder>: words_H.py adapted to batch M (reading lines `120.01` ..., notes 'N. 120.02 decoded *x*', '#' units
in place of [...] units; judge letters case folded). Tie every word of the first-pass reading (ref/reading.md, first-pass word
breaks) to its signs and give its pass-2 letters (key_v3.1 decode of BLIND_M_pass2.tsv) -> words_M.tsv.
Each reading word has a decoded form: the word's own letters if unmarked, the note's decoded form if marked (⟨⟩, superscript
or [?]). The decoded forms of a page, in order, must equal the judge's letter stream of the page (= first-pass v2 decode);
asserted. A word's span of first-pass tokens is mapped to the pass-2 tokens through the IMAGE_CHECK_M.tsv edits (a token
replaced by 0, 1 or 2 tokens); its pass-2 letters are the key_v3.1 letters of those tokens ('_' for an unknown unit).
Target: the printed word (⟨x⟩ content, or the word as printed); for a superscript word left as decoded, the note's probable
sense; none for a [?] judged no sense. Auto status: read if the pass-2 letters equal the target (u/v and case folded);
'undecided' if a token of the span is undecided on the image (checked first, v1.1); else 'hand' (the image shows another form)."""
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
B1, B2 = rows(f"{W}/ref/BLIND.tsv"), rows(f"{W}/BLIND_M_pass2.tsv")
IC = [l.rstrip("\n").split("\t") for l in open(f"{W}/IMAGE_CHECK_M.tsv", encoding="utf-8")][1:]
UND = {(r[0], r[1], r[2], int(r[3])) for r in IC if r[5].endswith("undecided")}  # M classes: doubt-undecided (H wrote plain "undecided")
# ref token index -> pass2 token indices (apply logic: edits in reverse order, so compute forward with offsets)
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
# pass-2 letters per token from the decode file
L2 = {}
for l in open(f"{W}/M_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) < 4: continue
    signs = [s.split(":") for s in f[3].split()]; toks = B2[(f[0], f[1])]; let = {}; k = 0
    for ti, t in enumerate(toks):
        b = t[:-1] if t.endswith("?") else t
        if t == "#" or t.startswith("["): let[ti] = "#"
        elif b in KEY:
            assert signs[k][0].rstrip("?") == b, (f[0], f[1], ti, t, signs[k]); let[ti] = signs[k][1]; k += 1
    L2[(f[0], f[1])] = let
# units of the first pass per line (lettered signs and [...]), judge stream per page
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
stream = []
for j in J:
    p, L = j[0].replace("p.", ""), j[1]; toks = B1[(p, L)]
    u = [(ti, KEY[t.rstrip("?")] if t.rstrip("?") in KEY else "#") for ti, t in enumerate(toks) if t.rstrip("?") in KEY or t == "#"]
    letters = [c.lower() for c in j[2] if c.isalpha() or c == "#"]
    assert "".join(letters) == "".join(x[1] for x in u), (p, L)
    stream += [(p, L, ti, c) for ti, c in u]
txt = open(f"{W}/ref/reading.md", encoding="utf-8").read()
SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹"; tr = str.maketrans(SUP, "0123456789")
fold = lambda s: s.lower().replace("v", "u").replace("j", "i")
out = []; pos = 0; s = stream
for sec in re.split(r"^## p\.", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    notes = {int(m.group(1)): m.group(2) for m in re.finditer(r"^(\d+)\. (.*)$", sec.split("Notes:", 1)[1], re.M)} if "Notes:" in sec else {}
    for m in re.finditer(r"^`(\d+)\.(\d+)` (.*?)\s*$", sec, re.M):
        ln = int(m.group(2)); text = m.group(3)
        for w in text.split():
            sup = re.findall(f"[{SUP}]+", w); n = int(sup[0].translate(tr)) if sup else None
            bare = re.sub(f"[{SUP}]", "", w); note = notes.get(n, "")
            if n is not None:
                dm = re.search(r"decoded \*([^*]*)\*", note)
                dec = dm.group(1).replace("=", "")
                if not bare.startswith("⟨") and "[?]" not in bare: dec = bare  # word left as decoded: its own letters
            else:
                dec = bare
            kind = "plain" if n is None else "corrected" if bare.startswith("⟨") else "nosense" if bare == "[?]" else "unknown" if "[?]" in bare else "asdecoded"
            if kind == "corrected": target = bare.strip("⟨⟩")
            elif kind == "nosense": target = ""
            elif kind == "unknown": target = bare.replace("[?]", "?")
            elif kind == "asdecoded":
                sm = re.search(r"Probable sense: ([a-z]+)", note); target = sm.group(1) if sm else ""
                if "nothing" in note: target = ""
            else: target = bare
            span = s[pos:pos + len(dec)]
            assert "".join(c for _, _, _, c in span) == dec, (page, ln, w, dec, "".join(c for _, _, _, c in span))
            pos += len(dec)
            toks2, und = [], False
            for pg, L, ti, c in span:
                if (pg, L, B1[(pg, L)][ti], sum(1 for t in B1[(pg, L)][:ti + 1] if t == B1[(pg, L)][ti])) in UND: und = True
                for t2 in MAP[(pg, L)][ti]:
                    if (pg, L, t2) not in toks2: toks2.append((pg, L, t2))
            # include tokens inserted after the last sign of an edit (e.g. 'SIG SEVEN') - covered by MAP; letters:
            p2 = "".join(L2[(pg, L)].get(t2, "") for pg, L, t2 in toks2)
            if kind == "nosense": st = "undecided" if und else "hand"
            elif und: st = "undecided"  # v1.1: a word standing on a sign undecided on the image is a hole even if its letters match
            elif fold(p2) == fold(target): st = "read"
            else: st = "hand"
            out.append([page, f"{ln:02d}", w, kind, dec, target, p2, st, note[:140]])
assert pos == len(s), (pos, len(s))
with open(f"{W}/words_M.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\tword\tkind\tdecoded_pass1\ttarget\tpass2_letters\tauto\tnote\n" + "\n".join("\t".join(r) for r in out) + "\n")
c = collections.Counter((r[3], r[7]) for r in out); print(len(out), "words", dict(c))
for r in out:
    if r[3] != "plain" or r[7] != "read": print(r[0], r[1], r[2], r[3], r[4], '->', r[5], '|', r[6], r[7])
