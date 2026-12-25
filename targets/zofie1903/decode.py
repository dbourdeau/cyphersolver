"""Sort the 55 places of transcription.txt into the four parts of key.txt. {d}: seen as a. Usage: python decode.py"""
import pathlib
D = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l.split() for l in (D / f).read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
g, k = rows("transcription.txt"), rows("key.txt")
parts = {n: "" for n in "1234"}
for r, (a, b) in enumerate(zip(g, k), 1):
    assert len(a) == len(b)
    for c, (x, n) in enumerate(zip(a, b), 1):
        parts[n] += "{d}" if (r, c) == (2, 8) else x
for n in "1234":
    print(n, parts[n])
print("all", "".join(parts.values()))
