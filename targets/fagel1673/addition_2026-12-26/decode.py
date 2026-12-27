"""The published key of this folder on the six pieces of addition_2026-12-26, and the strict count.
Run in this folder: python3 -B decode.py
Writes decryption_1671.txt and decryption_letters.txt (output of ../key.tsv as it was before this addition; <n> = word code, ~ = lost or doubtful figure; u stands for v)
and count_output.txt. A cipher word counts as read from the key only if its numbers, as they stand on the page, give the whole word."""
import csv, difflib, pathlib, re
H = pathlib.Path(__file__).resolve().parent
rows = [l.rstrip("\n").split("\t") for l in open(H.parent / "key.tsv", encoding="utf-8")][1:]
K = {(r[0], r[1]): r[2] for r in rows if "addition_2026-12-26" not in r[3]}          # the key as published
NEW = {r["number"]: r["value"] for r in csv.DictReader(open(H / "codes.tsv", encoding="utf-8"), delimiter="\t")}
assert not [n for n in NEW if ("word", n) in K]
TABLES = ("33", "37", "38", "39", "43")
log = []
def say(*a): log.append(" ".join(map(str, a))); print(log[-1])

# ---- 5 November 1671
def tokens(line):
    """the numbers of a line; clear words, struck-out numbers, second values and gutter notes left out"""
    s = re.sub(r"\{[^}]*\}|\[[^\]]*\]|\(\d+\)|>gutter", " ", line)
    return re.findall(r"\d+(?:\.\.)?\??#?|[,.;|]", s)
table, stream, out = "39", [], []
for l in open(H / "transcription_1671.txt", encoding="utf-8"):
    m = re.match(r"(\d{4}[LR]\.\d+)\s+(.*)", l.split("//")[0])
    if not m: continue
    text = ""
    for t in tokens(m[2]):
        n = re.match(r"\d+", t)
        if not n: text += " "; continue
        n = n[0]
        if n in TABLES: table = n; continue
        cut = t != n
        if ("word", n) in K or n in NEW: v = f" <{n}> "
        elif int(n) <= 43: v = K.get((table, n), f"_{n}_")
        else: v = f"_{n}_"
        text += v + ("~" if cut else "")
        stream.append((m[1], n, v.strip()))
    if text.strip(): out.append(m[1] + "\t" + " ".join(text.split()))
(H / "decryption_1671.txt").write_text("\n".join(out) + "\n", encoding="utf-8")

norm = lambda s: re.sub(r"[\s'\-\[\]]", "", s.lower()).replace("v", "u").replace("j", "i")
reading = (H / "reading_nl.md").read_text(encoding="utf-8").split("## 1.")[1].split("## 2.")[0]
# reading_nl.md gives the word codes in plain words; here each is one word: its phrase is looked for in the order of the codes on the page
PHRASE = {"53": "geunieerde provincien", "54": "Haer Ho: Mo:", "55": "den Raedt van State", "60": "Vrieslandt", "61": "Overijssel", "62": "Stadt ende lande", "82": "Keijser",
          "92": "Churceulen", "127": "Ceulen", "152": "Coning van Sweden", "212": "Coning van Spaengien", "296": "Extraordinaris Envoye", "297": "Gedeputeerden", "301": "Coning",
          "312": "Heer", "313": "Heeren", "323": "Stadt", "325": "Stadt", "329": "triple alliantie", "345": "rupture", "351": "leger", "363": "assistentie"}
spans = " ".join(re.findall(r"\*([^*]+)\*", reading)).split()
words, at = [], 0
for n in [n for _, n, v in stream if v[0] == "<"]:
    ph = PHRASE[n].split()
    hits = [i for i in range(at, len(spans)) if spans[i:i + len(ph)] == ph]
    assert hits, (n, spans[at:at + 8])
    words += spans[at:hits[0]] + ["⟨" + PHRASE[n] + "⟩"]; at = hits[0] + len(ph)
words += spans[at:]
R, W = [], []
for i, w in enumerate(words):
    piece = ["⟨⟩"] if w[0] == "⟨" else list(norm(w))
    R += piece; W += [i] * len(piece)
S = ["⟨⟩" if v[0] == "<" else v for _, _, v in stream]
bad = {}
new_words, value_of = set(), {}
for op, a, b, c, d in difflib.SequenceMatcher(None, S, R, autojunk=False).get_opcodes():
    if op == "equal":
        for k in range(b - a):
            if S[a + k] == "⟨⟩":
                n = stream[a + k][1]; value_of.setdefault(n, set()).add(words[W[c + k]])
                if n in NEW: new_words.add(W[c + k])
    else:
        for w in (set(W[c:d]) or {W[c - 1]}): bad.setdefault(w, []).append((stream[min(a, len(stream) - 1)][0], "".join(S[a:b]) or "-", "".join(R[c:d]) or "-"))
codes = sum(w[0] == "⟨" for w in words)
clean = len(words) - len(new_words) - len(bad)
assert not new_words & set(bad)
say("States General to Amerongen, 5 November 1671")
say(f"  cipher words {len(words)}, of them word codes {codes}")
say(f"  whole from the published key as the numbers stand: {clean} ({clean/len(words):.3f})")
say(f"  word codes the published key lacks: {len(new_words)} words, {len({n for n in value_of if n in NEW})} codes")
say(f"  a wrong, lost, superfluous or run-together figure, mended from the gloss or the clear copy: {len(bad)} words")
for w, x in bad.items(): say("    ", words[w], "|", "; ".join(f"{p}: page gives {g}, word needs {r}" for p, g, r in x))
say("  word codes and the values read:", "; ".join(f"{n} {'/'.join(sorted(v))}" for n, v in sorted(value_of.items(), key=lambda x: int(x[0]))))

# ---- the four letters and the resolution of 19 October 1671
names = {"A": "Amerongen to H. Fagel, 28/29 February 1672", "V": "Vrijbergen, 9 November 1673", "W": "Vrijbergen, 20 November 1673", "H": "Amerongen to H. Fagel, 8 September 1672",
         "R": "States General, secret resolution, 19 October 1671"}
table, last, cnt, dec = "39", None, {}, []
for l in open(H / "transcription_letters.txt", encoding="utf-8"):
    if l[0] == "#" or not l.strip(): continue
    ref, rest = l.strip().split(" ", 1)
    nums, _, gloss = rest.partition("=")
    if ref != last: table, last = "39", ref; dec.append("# " + names[ref])
    x = nums.split()
    if not gloss and x[0] in TABLES: table = x[0]; continue
    v = ["" if n == "?" else K.get((table, n)) if int(n) <= 43 else K.get(("word", n)) and f"<{n}>" for n in x]
    slip = "?" in x or "(numbers: " in gloss
    ok = all(v) and not slip
    c = cnt.setdefault(ref, [0, 0, 0]); c[0] += 1; c[1] += ok; c[2] += slip
    assert ok or slip or (len(x) == 1 and x[0] in NEW), x
    dec.append(f"{ref}\t" + ("".join("~" if n == "?" else i or f"_{n}_" for n, i in zip(x, v)) if ok or slip else f"<{x[0]}>"))
(H / "decryption_letters.txt").write_text("\n".join(dec) + "\n", encoding="utf-8")
for r, (t, k, q) in cnt.items(): say(f"{names[r]}: cipher words {t}, from the published key {k} ({k/t:.3f}), word codes it lacks {t-k-q}" + (f", words with a wrong, lost or run-together figure {q}" if q else ""))
t, k = (sum(c[i] for c in cnt.values()) for i in (0, 1))
say(f"four letters and resolution: {k} of {t} ({k/t:.3f}); all six pieces: {k+clean} of {t+len(words)} ({(k+clean)/(t+len(words)):.3f})")
(H / "count_output.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
