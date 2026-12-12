"""Audit the proposed day of 90R against K 259, keeping conflicting readings."""
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
A = HERE.parent / "aug1764/transcr"
M = HERE.parent / "may1764/transcr"
K = ROOT / "kvant_90R-93L/r31_2026-12-09"
with (K / "key_490_plus_30_provenance.tsv").open() as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
key = {r["code"]: r["value"] for r in rows if r["provenance"].startswith("witnessed")}
for r in rows:
    if r["code"] == "732":
        print("r31", r["code"], r["value"], r["provenance"])


def line(path, label):
    hits = [s.split(maxsplit=1)[1] for s in path.read_text(encoding="utf8").splitlines()
            if s.startswith(label+" ")]
    assert len(hits) == 1, (path, label)
    return hits[0]


def groups(path, label):
    text = re.sub(r"\[del:[^]]+\]", "", line(path, label))
    return re.findall(r"\d+", text)


def residual(seq, code, plain):
    left, right = seq.split(code)
    prefix, suffix = ["".join(key[g] for g in s.split()) for s in (left, right)]
    assert plain.startswith(prefix) and plain.endswith(suffix)
    result = plain[len(prefix):len(plain)-len(suffix)]
    print(seq, prefix+"["+result+"]"+suffix)
    return result


aug = A / "aug1764_cipher_merged.txt"
clear = A / "aug1764_clear_116-117.txt"
seq = groups(aug, "112L13")[2:16]
assert seq == "218 435 397 401 583 497 607 740 732 720 6 265 538 254".split()
for i in (1, 2):
    assert groups(A / f"passes/p{i}_112L.txt", "112L13")[2:16] == seq
    assert "mille sept cent vingt un" in line(A / f"passes/p{i}_116.txt", "116.09")
words = re.findall("[a-z]+", line(clear, "116.09").lower())
span = words[words.index("gouvernement")+1:words.index("elle")+1]
middle = residual(" ".join(seq), "740 732 720", "".join(span))
number_words = span[3:-3]
assert len(number_words) == 3 and "".join(number_words) == middle
may = M / "may1764_cipher_merged.txt"
may_clear = M / "may1764_clear_106R-107L.txt"
assert groups(may, "107R09")[-3:] == ["401", "720", "407"]
assert line(may_clear, "107L.08").startswith("Le premier loin")
assert groups(HERE.parent / "c100R_letter96_end.txt", "100R.11")[6:9] == ["170", "732", "709"]
print("One word per numeral, with 720 as unit 1:", list(zip(seq[7:10], number_words)))

nov = ROOT / "tx/g1765-11-15.txt"
nov_end = line(nov, "125R.10G").strip(",").split()[-5:]
tail = groups(nov, "125R.11C")[-7:]
assert residual(" ".join(tail), "733", "".join(nov_end)) == "30"
assert groups(ROOT / "tx/c1764-03-06.txt", "101R.02")[3:6] == ["221", "726", "709"]
assert "du 7 Fevr" in line(ROOT / "tx/p1764-03-06.txt", "102R.01")
assert groups(aug, "112R04")[8:10] == ["218", "713"]
assert "de Juin" in line(clear, "117.14")
assert groups(may, "105R02")[-1] == "729"
print("May exception", groups(may, "105R03")[:9], line(may_clear, "106R.02"))
with (K / "transcription_90R_93L_D.tsv").open() as f:
    d = list(csv.DictReader(f, delimiter="\t"))
# Only under the hypothesis of consecutive unit numbers from 7 to 10.
unit = {str(i): i-719 for i in range(726, 730)}
tens = {code: {"vingt": 20}[word] for code, word in zip(seq[7:10], number_words)
        if word == "vingt"}
for i, start in [(1, 3), (2, 19)]:
    merged = groups(HERE / "c90R-93L_merged.txt", f"90R0{i}")
    for name, values in [("merged", merged), ("D", d[i-1]["groups"].split())]:
        assert values[start:start+2] == ["732", "727"]
        print(name, i, values[start:start+3], "proposed day", tens[values[start]] + unit[values[start+1]])
