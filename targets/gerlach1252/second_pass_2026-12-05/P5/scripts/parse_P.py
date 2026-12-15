"""parse_P.py <P folder> (v2 from P3: a word also runs on when the BLIND line ends in '=', since the batch B judge marks no run-ons): tie every letter of the first-pass judges' text to its sign (frozen first-pass BLIND rows, key_v2 letters =
key_v3.tsv without rules), and cut the judges' text into words (first-pass word breaks; a word run on over a line end, judge '-' or
'=' at the line end, is one word, counted at the line where it starts).
Judge markup by source: p124-137 [x] = E, {x} = N ({B}{A}{M}{D} = clear-script sign-off, not units; '<=?>' a hyphen);
A [x] = E; B, C [x] = E, <x..> = N units, ^f = f read as long s (S); p138-150 has no marks (its slips are listed in JUDGE_NOTES only:
they are added from manual_p138.json, if present, as E marks). '_' and '#' = unknown units (N).
Asserts that the judges' letters (case folded) equal the key_v2 letters of each line's units ('#'/'_' for '#' and '[...n]').
Out: units_<P>.tsv (page line tok_index token letter mark), words1_<P>.tsv (wid page line judge_word letters marks span)."""
import sys, re, json, os
W = sys.argv[1]; C = json.load(open(f"{W}/config.json")); P = C["P"]
KEY = {}
for l in open(f"{W}/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter": KEY[f[1]] = f[0]
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
B = {}
for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 2: B[(f[0], f[1])] = TOK.findall(f[2])
def units(toks):
    u = []
    for i, t in enumerate(toks):
        b = t[:-1] if t.endswith("?") else t
        if b in KEY: u.append((i, KEY[b]))
        elif t == "#": u.append((i, "#"))
        elif re.fullmatch(r"\[\.\.\.(\d+)\]", t): u += [(i, "_")] * int(re.fullmatch(r"\[\.\.\.(\d+)\]", t).group(1))
    return u
P138 = json.load(open(f"{W}/manual_p138.json")) if os.path.exists(f"{W}/manual_p138.json") else {}
J = [l.split("\t") for l in open(f"{W}/ref/judge_{P}.tsv", encoding="utf-8").read().split("\n")[1:] if l.strip()]
U, lines, bad = [], [], []
for pg, L, txt, S, E, N, src, sc in J:
    t = txt
    t = re.sub(r"(\{[BAMD][:.·]?\}){2,}", " ", t) if src == "p124-137" else t
    t = re.sub(r"\{[^}]*\}", " ", t) if src != "p124-137" else t
    t = t.replace("<=?>", "")
    # per-char letters with marks; keep word boundaries
    chars = []  # (char, mark) or (' ', None) or ('-', None)
    i = 0
    while i < len(t):
        c = t[i]
        if c == "[" and src != "p138-150":
            j = t.index("]", i); [chars.append((x, "E")) for x in t[i+1:j]]; i = j + 1; continue
        if c == "{" and src == "p124-137":
            j = t.index("}", i); [chars.append((x, "N")) for x in t[i+1:j]]; i = j + 1; continue
        if c == "<" and src in ("B", "C"):
            j = t.index(">", i); [chars.append((x, "N")) for x in t[i+1:j]]; i = j + 1; continue
        if c == "^" and i + 1 < len(t):  # batch C: '^f' = f read as long s, scored S by its judge; kept as mark 'L' (a target class: f for long s)
            chars.append((t[i + 1], "L")); i += 2; continue
        if c.isalpha(): chars.append((c, "S"))
        elif c in "#_": chars.append((c, "N"))
        elif c.isspace(): chars.append((" ", None))
        elif c in "-=": chars.append(("-", None))
        i += 1
    u = units(B[(pg, L)])
    let = [c for c, m in chars if m]
    ok = len(let) == len(u) and all((a.lower() == b) or (a in "#_" and b in "#_") for a, b in zip(let, [x[1] for x in u]))
    if not ok: bad.append((pg, L, "".join(let), "".join(x[1] for x in u))); continue
    # p138-150 manual E marks: {"138|L02": [letter indices]}
    for suf, mk in (("", "E"), ("|N", "N")):
        for k in P138.get(f"{pg}|{L}{suf}", []) if src == "p138-150" else []:
            idx = [n for n, (c, m) in enumerate(chars) if m][k]; chars[idx] = (chars[idx][0], mk)
    k = 0; ws, cur = [], []
    for c, m in chars:
        if m:
            ti = u[k][0]; U.append((pg, L, ti, B[(pg, L)][ti], u[k][1], m)); cur.append((c.lower(), m, ti)); k += 1
        elif c == " ":
            if cur: ws.append(cur); cur = []
        elif c == "-":
            cur.append(("-", None, None))
    if cur: ws.append(cur)
    lines.append((pg, L, ws))
assert not bad, bad[:5]
# words, joining run-ons: a word whose last item is '-' joins the first word of the next line
words = []; carry = None
for pg, L, ws in lines:
    for n, w in enumerate(ws):
        sig = [(c, m, ti) for c, m, ti in w if m]
        runon_end = n == len(ws) - 1 and w and (w[-1][0] == "-" or B[(pg, L)][-1].startswith("="))  # judge '-'/'=' or the BLIND line ends in '=' (batch B's judge marks no run-ons)
        if carry is not None and n == 0:
            carry["letters"] += "".join(c for c, _, _ in sig); carry["marks"] += "".join(m for _, m, _ in sig)
            carry["span"] += [f"{pg}:{L}:{ti}" for _, _, ti in sig]; carry["judge"] += " | " + "".join(c for c, _, _ in w)
            if runon_end: continue
            words.append(carry); carry = None; continue
        if carry is not None: words.append(carry); carry = None
        d = {"page": pg, "line": L, "letters": "".join(c for c, _, _ in sig), "marks": "".join(m for _, m, _ in sig),
             "span": [f"{pg}:{L}:{ti}" for _, _, ti in sig], "judge": "".join(c for c, _, _ in w)}
        if not sig: continue
        if runon_end: carry = d
        else: words.append(d)
if carry: words.append(carry)
with open(f"{W}/units_{P}.tsv", "w", encoding="utf-8") as f:
    f.write("page\tline\ttok_index\ttoken\tletter_v2\tjudge_mark\n" + "\n".join("\t".join(map(str, r)) for r in U) + "\n")
with open(f"{W}/words1_{P}.tsv", "w", encoding="utf-8") as f:
    f.write("wid\tpage\tline\tjudge_word\tletters\tmarks\tspan\n")
    for i, d in enumerate(words): f.write(f"{i+1}\t{d['page']}\t{d['line']}\t{d['judge']}\t{d['letters']}\t{d['marks']}\t{' '.join(d['span'])}\n")
import collections
print(len(lines), "lines;", len(U), "units", dict(collections.Counter(r[5] for r in U)), ";", len(words), "words;",
      sum(1 for d in words if set(d["marks"]) != {"S"}), "with a mark; per page", dict(collections.Counter(d["page"] for d in words)))
