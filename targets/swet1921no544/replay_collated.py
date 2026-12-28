"""Decrypt transcription_collated.txt with order 076 and the table of targets/swet1921. Standard library only.
Exit 0 when the text is the same as decryption_collated.txt."""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
key = {}
for line in (here.parent / "swet1921" / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    a = line.split("\t")
    key[a[0]] = a[1]
order = [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]
text = (here / "transcription_collated.txt").read_text(encoding="utf-8").split("Ciphertext groups:")[1]
g = [x for x in text.split() if x not in ("00025", "00050", "00075", "00100")][1:]
s = "".join(x[:2] + x[3:] for x in g[:10]) + "".join(g[10:-3]) + g[-1]
s = s[:556]
out, pos = [""] * 556, 0
for c in order:
    for r in range(c, 556, 21):
        out[r] = s[pos]
        pos += 1
p = "".join(out)
plain = "".join(key[p[i:i + 2]] or "?" for i in range(0, 556, 2))
print(plain)
sys.exit(plain != (here / "decryption_collated.txt").read_text(encoding="utf-8").strip())
