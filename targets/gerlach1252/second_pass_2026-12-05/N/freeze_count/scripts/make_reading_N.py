"""make_reading_N.py <N folder> (make_reading_M.py with N names; manual keys page|line|word|occ (occ = 1-based occurrence of the word on its reading line, as 164.07 has two [?]); class status 'strict' = a letter the hand left out, shown <word>,
kind 'strict'): second-pass German reading and strict word count of batch N from words_N.tsv (every reading
word tied to its signs and its key_v3.1 pass-2 letters) and manual_N.json.
Marks: plain word = read; <word> = hole, the image shows the hand writing another form (decoded form given); word? = hole,
stands on a sign undecided on the image; [?] = hole, no sense. Count rule (strict, by cipher words = first-pass reading words):
a word is read only if the pass-2 decode gives it; a letter supplied inside a word is a hole. need = ceil(0.95 x words).
Line-end editorial notes and {clear} text of the first-pass reading are not words."""
import json, sys, collections, re
W = sys.argv[1]
M = json.load(open(f"{W}/manual_N.json", encoding="utf-8"))
R = [l.rstrip("\n").split("\t") for l in open(f"{W}/words_N.tsv", encoding="utf-8")][1:]
SUP = re.compile(r"\[\d+\]")
used = set(); lines = collections.OrderedDict(); holes = collections.defaultdict(list); tot = collections.Counter(); hk = collections.Counter()
occ = collections.Counter()
for p, l, w, kind, dec, target, p2, auto, r5, note in R:
    occ[(p, l, w)] += 1; kk = f"{p}|{l}|{w}|{occ[(p, l, w)]}"
    st = auto; shown = None; why = ""
    if kk in M["read_as"]:
        st, shown = "read", M["read_as"][kk][0]; used.add(kk)
        assert M["read_as"][kk][0] == p2, (kk, p2)  # a read-as word must be exactly the pass-2 decode
    if kk in M["force_hole"]: st = "key"; why = M["force_hole"][kk][2]; used.add(kk)
    if kk in M["class"]: st = M["class"][kk][0]; why = M["class"][kk][1]; used.add(kk)
    bare = SUP.sub("", w).strip("⟨⟩")
    tot[p] += 1
    if st == "read":
        shown = shown or target or bare  # plain words: target = the printed word, or the hand's form for the two PLAINDEC words (words_N.py)
    else:
        tgt = target or bare
        if kind == "nosense": shown = "[?]"
        elif st == "undecided": shown = tgt.replace("?", "") + "?"
        else: shown = f"<{tgt.replace('?', '')}>"
        if st == "undecided":
            b = M["blocker"].get(kk, "UNSET"); used.add(kk)
            holes[p].append(f"{p}.{l} {shown}: pass-2 decode *{p2}*; sign undecided on the image, {b}"); hk["undecided: " + b.split(":")[0]] += 1
        elif st == "key":
            holes[p].append(f"{p}.{l} {shown}: pass-2 decode *{p2}*; {why}"); hk["key rule"] += 1
        elif st == "strict":
            holes[p].append(f"{p}.{l} {shown}: pass-2 decode *{p2}*; strict rule: {why}"); hk["strict (letter left out)"] += 1
        else:
            holes[p].append(f"{p}.{l} {shown}: pass-2 decode *{p2}*" + (f"; {why}" if why else "; the image shows the hand writing this form")); hk["hand form"] += 1
    lines.setdefault((p, l), []).append(shown)
miss = [k for x in ("read_as", "force_hole", "class", "blocker") for k in M[x] if k not in used]
assert not miss, miss
out, cur = [], None
for (p, l), ws in lines.items():
    if p != cur:
        if cur: out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[cur]) + "\n" if holes[cur] else "\nHoles: none\n")
        out.append(f"\n## p.{p}\n"); cur = p
    out.append(f"`{p}.{l}` " + " ".join(ws) + "  ")
out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[cur]) + "\n" if holes[cur] else "\nHoles: none\n")
open(f"{W}/reading_N_pass2_body.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
rows, T = [], [0, 0]
for p in sorted(tot, key=int):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h; need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
tab = ("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) +
       f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {need} | {'yes' if T[1] >= need else 'no, ' + str(need - T[1]) + ' short'} |\n"
       + "\nHoles by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(hk.items())) + "\n")
open(f"{W}/count_N_pass2.md", "w", encoding="utf-8").write(tab); print(tab)
