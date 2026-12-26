"""Unedited output of ../key.tsv on transcription.txt, and the count against the words written under the cipher.
Run in this folder: python3 decrypt.py > decryption.txt"""
import pathlib, re
here = pathlib.Path(__file__).resolve().parent
key = {}
for line in (here.parent / "key.tsv").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith(("#", "sign\t")):
        sign, value = line.split("\t")[:2]
        key[sign] = value.split("/")[0]          # first value, as in ../scripts/decrypt.py

def rows(name):
    for line in (here / name).read_text(encoding="utf-8").splitlines():
        if "\t" in line and not line.startswith("#"):
            yield line.split("\t", 1)

def words(pairs):
    return re.sub(r"-\s+", "", " ".join(t for _, t in pairs)).split()

out = [(ref, "".join(key.get(c, c) for c in text)) for ref, text in rows("transcription.txt")]
for ref, text in out:
    print(ref + "\t" + text)

def same(w):
    """spelling of the time: u/v, ij/y/i/j, z/s, ff/f, aa/a"""
    w = re.sub(r"[.,]", "", w.lower())
    for a, b in (("ij", "i"), ("y", "i"), ("j", "i"), ("v", "u"), ("z", "s"), ("ff", "f"), ("aa", "a")):
        w = w.replace(a, b)
    return w

cipher, gloss = words(out), words(rows("gloss.txt"))
assert len(cipher) == len(gloss)
bad = [(a, b) for a, b in zip(cipher, gloss) if same(a) != same(b)]
print(f"# {len(cipher)} cipher words, {sum(len(t.replace('-', '').replace(' ', '')) for _, t in rows('transcription.txt'))} signs; "
      f"{len(cipher) - len(bad)} come from the key alone; different from the words under the line: {bad}")
