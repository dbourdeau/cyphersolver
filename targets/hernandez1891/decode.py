"""Applies key.tsv to transcription.txt, and checks the key on the telegram of 1893 (check_telegram.tsv). Usage: python decode.py"""
import re, pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (D / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        print(re.sub(r"\d\d(?:\. ?\d\d)*", lambda m: "".join(KEY.get(x, f"[{x}]") for x in re.findall(r"\d+", m.group())), line))
n = ok = 0
for l in (D / "check_telegram.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c, p = l.split("\t")
    k = len(re.findall(r"\d\d", c)); n += k
    ok += k * ("".join(KEY.get(x, x) for x in c.split()) == p)
print(f"# telegram of 1893: {ok} of {n} numbers in words that agree with the translation of the time")
