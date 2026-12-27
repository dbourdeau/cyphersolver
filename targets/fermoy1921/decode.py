"""Decipher transcription.txt with the Playfair square of key.txt and write decryption.txt. Standard library only.
After reproduce.py by Andrew Sabo (issue #4332, MIT)."""
import pathlib
D = pathlib.Path(__file__).resolve().parent
def rows(name):
    return [l.strip() for l in (D / name).read_text(encoding="utf8").splitlines() if l.strip() and l[0] != "#"]
SQ = rows("key.txt")
POS = {c: (r, k) for r, row in enumerate(SQ) for k, c in enumerate(row)}
def pair(a, b, step):  # -1 deciphers, +1 enciphers
    (r1, c1), (r2, c2) = POS[a], POS[b]
    if r1 == r2:
        return SQ[r1][(c1 + step) % 5] + SQ[r2][(c2 + step) % 5]
    if c1 == c2:
        return SQ[(r1 + step) % 5][c1] + SQ[(r2 + step) % 5][c2]
    return SQ[r1][c2] + SQ[r2][c1]
ct = "".join(rows("transcription.txt")).replace(" ", "")
pairs = [ct[i:i + 2] for i in range(0, len(ct) - 1, 2)]
pt = [pair(*p, -1) for p in pairs]
assert [pair(*p, 1) for p in pt] == pairs
out = ("# Output of key.txt, pair by pair, not corrected. The last letter of the cipher has no partner.\n"
       + " ".join(pairs) + " | " + ct[2 * len(pairs):] + "\n" + " ".join(pt) + "\n" + "".join(pt) + "\n")
(D / "decryption.txt").write_text(out, encoding="utf8", newline="\n")
print(len(ct), "letters,", len(pairs), "pairs"); print("".join(pt))
