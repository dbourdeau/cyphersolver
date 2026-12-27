"""Check recount_holes.tsv against the transcriptions and key.tsv, and print the counts of NOTES.md section 7.
Usage: python3 verification/gloss_promotion/recount.py   (run from anywhere)"""
import collections
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
WORDS = {"00182": 153, "00183": 167, "00185": 147}          # cipher words, as in profile.json (not recounted)
OLD = {"00182": 1, "00183": 1, "00185": 15}                 # holes before this recount
LEAVES = {"00184": (157, 19), "00186": (64, 11), "00187L": (31, 3)}

key = {}
for line in (ROOT / "key.tsv").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        code, value = (line + "\t").split("\t")[:2]
        key[code] = value

streams = {}
for page in WORDS:
    lines = (ROOT / f"transcription_{page}.txt").read_text(encoding="utf-8").splitlines()
    streams[page] = [(f"L{n:02d}", t) for n, l in enumerate(lines, 1) for t in l.split() if t != "|"]

holes = collections.Counter()
kinds = collections.Counter()
used = set()
bad = 0
for row in (HERE / "recount_holes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    page, line, groups, word, kind, note = row.split("\t")
    want = groups.split()
    stream = streams[page]
    at = next((i for i in range(len(stream)) if stream[i][0] == line
               and [t for _, t in stream[i:i + len(want)]] == want
               and not any((page, j) in used for j in range(i, i + len(want)))), None)
    if at is None:
        print("NOT FOUND", row)
        bad += 1
        continue
    used.update((page, j) for j in range(at, at + len(want)))
    holes[page] += 1
    kinds[kind] += 1
    print(page, line, "-".join(key.get(g, f"[{g}]") for g in want), "->", word, f"({kind})")

promoted = collections.Counter()
for row in (HERE / "verdicts.tsv").read_text(encoding="utf-8").splitlines():
    f = row.split("\t")
    if len(f) > 4 and f[4] == "promoted":
        promoted["00184" if f[0].startswith("184") else "00186" if f[0].startswith("186") else "00187L"] += 1

read = total = 0
for page, n in WORDS.items():
    print(f"{page}: {n - holes[page]}/{n} = {(n - holes[page]) / n:.4f}  (before {n - OLD[page]}/{n})")
    read += n - holes[page]
    total += n
for page, (n, h) in LEAVES.items():
    r = n - h + promoted[page]
    print(f"{page}: {r}/{n} = {r / n:.4f}  (before {n - h}/{n}; {promoted[page]} promoted)")
    read += r
    total += n
print("kinds:", dict(kinds))
print(f"all six files: {read}/{total} = {read / total:.4f}; 95 per cent needs {-(-total * 95 // 100)}")
raise SystemExit(1 if bad else 0)
