"""Unedited output of key.tsv on transcription.txt, one line per line of c. 574.

python3 decode.py          writes decryption.txt
python3 decode.py --check  compares only; exit 1 on any difference

Clear words of the sheet stay in [..]. | = the stop sign 3. A blotted sign gives ?.
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = {}
for line in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    sign, value = line.split("\t")[:2]
    KEY[sign] = "|" if value == "(stop)" else value

out = []
for line in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
    s = ""
    for m in re.finditer(r"(\[[^\]]*\])|(\{[^}]*\})|(\S+)", line):
        if m.group(1):
            s += " " + m.group(1) + " "
        elif m.group(2):
            s += "?"
        else:
            s += KEY[m.group(3)]
    out.append(s.strip())
text = "\n".join(out) + "\n"
if "--check" in sys.argv:
    ok = (H / "decryption.txt").read_text(encoding="utf-8") == text
    print("decryption.txt:", "identical" if ok else "DIFFERENT")
    sys.exit(0 if ok else 1)
(H / "decryption.txt").write_text(text, encoding="utf-8")
