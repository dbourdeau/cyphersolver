"""make_reading_P.py <P folder> (make_reading_M.py logic): second-pass German reading and strict word count of a sub-batch from
words_<P>.tsv (every first-pass word tied to its key_v3.1 pass-2 letters) and manual_<P>.json (each decision with its reason).
Word = a word of the first-pass judges' text (their word breaks; a word run on over a line end counted once, at its first line).
Status: read = the pass-2 decode gives a real word of the text (auto 'cand' and not listed in manual); holes: 'hand' (<form>: the image
shows the hand writing a form that is not the word; or a sign not checked), 'strict' (<form>: a letter the hand left out), 'doubtful'
(<form>: a form not shown to be a real period word; held as a hole), 'undecided' (form?: a sign undecided on the image), 'unknown'
([?]: an unknown sign). 'gone' and 'notword' are not words (removed sign; catchword; line filler) and are not counted.
need = ceil(0.95 x words). Env BODY / CNT redirect the outputs (recount check)."""
import json, sys, collections, os
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
M = json.load(open(f"{W}/manual_{P}.json", encoding="utf-8"))
R = [l.rstrip("\n").split("\t") for l in open(f"{W}/words_{P}.tsv", encoding="utf-8")][1:]
used = set(); lines = collections.OrderedDict(); holes = collections.defaultdict(list); tot = collections.Counter(); hk = collections.Counter(); pages = []
for wid, pg, ln, jw, l1, marks, p2, auto, ch, ls, kn in R:
    k = f"{pg}|{ln}|{p2}"
    if pg not in pages: pages.append(pg)
    st, why = auto, ""
    if k in M["decisions"]: st, why = M["decisions"][k]; used.add(k)
    if st == "cand": st = "read"
    if st in ("gone", "notword"):
        lines.setdefault((pg, ln), []).append("{" + (p2 or jw) + "}"); hk["not a word: " + st] += 1; continue
    tot[pg] += 1
    if st == "read": shown = p2
    elif st == "undecided": shown = p2 + "?"; holes[pg].append(f"{pg}.{ln[1:]} {shown}: {why or 'a sign of the word is undecided on the image (IMAGE_CHECK)'}")
    elif st == "unknown": shown = "[?]"; holes[pg].append(f"{pg}.{ln[1:]} [?] (*{p2}*): {why or 'an unknown sign stays in the word'}")
    elif st in ("hand", "strict", "doubtful"): shown = f"<{p2}>"; holes[pg].append(f"{pg}.{ln[1:]} <{p2}>: {st}: {why}")
    else: sys.exit(f"bad status {st} {k}")
    if st != "read": hk[st] += 1
    lines.setdefault((pg, ln), []).append(shown)
miss = [k for k in M["decisions"] if k not in used]
assert not miss, miss
out, cur = [], None
for (pg, ln), ws in lines.items():
    if pg != cur:
        if cur: out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[cur]) + "\n" if holes[cur] else "\nHoles: none\n")
        out.append(f"\n## p.{pg}\n"); cur = pg
    out.append(f"`{pg}.{ln[1:]}` " + " ".join(ws) + "  ")
out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[cur]) + "\n" if holes[cur] else "\nHoles: none\n")
open(os.environ.get("BODY", f"{W}/reading_{P}_pass2_body.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
rows, T = [], [0, 0]; npass = 0
for pg in pages:
    t, h = tot[pg], len(holes[pg]); T[0] += t; T[1] += t - h; need = -(-95 * t // 100); ok = t - h >= need; npass += ok
    rows.append(f"| p.{pg} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | ceil({0.95*t:.2f}) = {need} | {'yes, ' + str(t-h-need) + ' over' if ok else 'no, ' + str(need-(t-h)) + ' short'} |")
need = -(-95 * T[0] // 100)
tab = ("| Page | Words | Holes | Read | Share | Need = ceil(0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) +
       f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | ceil({0.95*T[0]:.2f}) = {need} | {'yes, ' + str(T[1]-need) + ' over' if T[1] >= need else 'no, ' + str(need-T[1]) + ' short'} |\n"
       + f"\nPages passing: {npass} of {len(pages)}.\n\nHoles and non-words by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(hk.items())) + "\n")
open(os.environ.get("CNT", f"{W}/count_{P}_pass2.md"), "w", encoding="utf-8").write(tab); print(tab)
