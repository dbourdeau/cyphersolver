#!/usr/bin/env python3
"""Checks of the second reading of n.194. Run in this folder: python check.py   (standard library only, exit 1 on failure)

1. groups.tsv holds the code groups of transcription.txt, in order, and the values printed in reading.md.
2. Counts: groups, and words inside the group values (the read share: README, cipher words only).
3. Controls (a) and (b) of RULE.md: glosses of A and B against values whose source is outside n.194; 1,000 shuffles."""
import pathlib, random, re, sys
D = pathlib.Path(__file__).resolve().parent
bad = []
rows = [l.split("\t") for l in (D / "groups.tsv").read_text(encoding="utf8").splitlines()[1:]]
found = []
for l in (D / "transcription.txt").read_text(encoding="utf8").splitlines():
    m = re.match(r"(\d+) (.*)", l)
    if m and m[1] != "99":                                     # line 99 is the date
        found += [(m[1], g) for g in re.findall(r"(?<!\d)(\d{2,4})\.", m[2])]
if found != [(r[0], r[1]) for r in rows]: bad.append("groups of transcription.txt and groups.tsv differ")
body = (D / "reading.md").read_text(encoding="utf8").split("## Reading")[1]
vals = [" ".join(v.split()) for v in re.findall(r"⟨([^⟩]*)⟩", body)]
if vals != [r[8] for r in rows]: bad.append("values of reading.md and groups.tsv differ")
W = re.compile(r"[^\W\d_]+")
words = sum(len(W.findall(v)) for v in vals)
holes = sum(len(W.findall(v)) for v in vals if v.startswith("[?"))
g = sum(v.startswith("[?") for v in vals)
print(f"groups {len(vals)}, sure {len(vals)-g} ({(len(vals)-g)/len(vals):.3f}); "
      f"words {words}, sure {words-holes} ({(words-holes)/words:.3f})")
# meaning of each abbreviated gloss, written out by hand; nothing here looks at the number
FULL = {"england": "Engelland", "cam": "Camerarius", "l cam": "Camerarius", "chur saxen": "Chursachsen", "chur s": "Chursachsen",
        "gesante": "Gesandte", "gesanten": "Gesandte", "m hofm": "Großhofmeister", "j m hofm": "Großhofmeister",
        "herzog in braunschw": "Hertzog in Braunschweig", "hertzog in braunschw": "Hertzog in Braunschweig",
        "lünebrg": "Hertzog in Lüneburg", "lünenburg": "Hertzog in Lüneburg", "k in denmarck": "König in Dennemarck",
        "k in dennmarck": "König in Dennemarck", "legation": "Legation", "n s creis": "Niedersächsischen Creis",
        "niders creis": "Niedersächsischen Creis", "nieders creis": "Niedersächsischen Creis", "n s c": "Niedersächsischen Creis", "ober p": "Oberpfalz",
        "brussel": "Brüssel", "brussl": "Brüssel"}
OUTSIDE = {"875", "419", "484", "552", "553", "1214", "1344", "1439", "1441", "1687", "1814", "2095", "2130"}   # key.tsv, other letters
norm = lambda s: " ".join(re.sub(r"\[\?\]|[\[\].]", "", s.replace(". ", " ")).lower().split())
for col, who in ((3, "A"), (6, "B")):
    t = [(FULL.get(norm(r[col]), r[col]), r[8]) for r in rows if r[1] in OUTSIDE and r[col] != "-"]
    ok = sum(a == b for a, b in t)
    rnd = random.Random(1622); best = 0
    for _ in range(1000):
        s = [b for _, b in t]; rnd.shuffle(s)
        best = max(best, sum(a == b for (a, _), b in zip(t, s)))
    print(f"reader {who}: {ok} of {len(t)} glosses agree with values from other letters; best of 1,000 shuffles {best}")
    if ok < 0.85 * len(t) or best >= ok: bad.append(f"control fails for reader {who}")
print("\n".join("FAIL " + b for b in bad) or "result: ok")
sys.exit(bool(bad))
