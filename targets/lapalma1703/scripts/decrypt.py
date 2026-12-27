"""Raw output of key.tsv on transcription.txt. Run: python scripts/decrypt.py > decryption.txt"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
key = {}
for line in (root / "key.tsv").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith(("#", "sign\t")):
        sign, value = line.split("\t")[:2]
        key[sign] = value.split("/")[0]
for line in (root / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if "\t" not in line or line.startswith("#"):
        print(line)
        continue
    ref, text = line.split("\t", 1)
    out = ""
    for part in re.split(r"(\[\d+\])", text):
        if re.fullmatch(r"\[\d+\]", part):
            out += part[1:-1]
        else:
            out += "".join(key.get(c, key.get(c.lower(), "_" if c.isalnum() or c in "%#" else c)) for c in part.replace("?", ""))
    print(ref + "\t" + out)
