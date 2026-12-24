"""Apply key.tsv to transcription.txt, write decryption.txt, and check that reading/reading_es.md adds or changes no letter.
Run: python3 verification/check_key.py"""
import re, unicodedata
from pathlib import Path

H = Path(__file__).resolve().parent.parent
key = {}
for line in (H / "key.tsv").read_text(encoding="utf8").splitlines():
    if line and not line.startswith(("#", "value")):
        v, s = line.split("\t")[:2]
        key[s] = "|" if v == "null" else v
out, signs, novalue = [], 0, 0
for line in (H / "transcription.txt").read_text(encoding="utf8").splitlines():
    if line.startswith("#"):
        continue
    ref, codes = line.split("\t")
    dec = [key.get(c.rstrip("?"), "?") for c in codes.split()]
    signs += len(dec)
    novalue += dec.count("?")
    out.append(ref + "\t" + "".join(dec))
(H / "decryption.txt").write_text(
    "# key.tsv applied to transcription.txt, nothing corrected. | = null, ? = sign without value.\n" + "\n".join(out) + "\n", encoding="utf8")
letters = re.sub(r"[|?]", "", "".join(x.split("\t")[1] for x in out))
body = (H / "reading/reading_es.md").read_text(encoding="utf8").split("\n\n", 2)[2]
words = body.split()
t = body.replace("[?]", "").lower()
t = "".join(c for c in unicodedata.normalize("NFD", t) if c.isalpha() and ord(c) < 128)
t = t.replace("j", "i").replace("y", "i").replace("v", "u")
print("signs", signs, "| without value", novalue, "| letters", len(letters))
print("words", len(words), "| marked [?]", sum("[?]" in w for w in words))
print("reading has exactly the letters of the decryption:", t == letters)
if t != letters:
    i = next(i for i, (a, b) in enumerate(zip(t, letters)) if a != b)
    print(i, t[i - 20:i + 20], letters[i - 20:i + 20])
