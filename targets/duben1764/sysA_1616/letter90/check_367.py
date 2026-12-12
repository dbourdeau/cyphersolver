"""Replay selected K 259 alignments. Run from any directory with Python 3."""
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
D = ROOT / "dudout/system_a"
A = HERE.parent / "aug1764/transcr"
K = ROOT / "kvant_90R-93L/r31_2026-12-09"
with (K / "key_490_plus_30_provenance.tsv").open(encoding="utf8") as f:
    key = {r["code"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}
c02 = json.loads((HERE.parent / "keyc02/key_c02.json").read_text())


def window(file, start, end=None):
    rows = file.read_text(encoding="utf8").splitlines()
    labels = [r.split()[0] if r.split() else "" for r in rows]
    return " ".join(r.split(maxsplit=1)[1]
                    for r in rows[labels.index(start):labels.index(end or start)+1])


def check(cipher, codes, clear, phrase):
    groups = codes.split()
    assert (" " + " ".join(re.findall(r"\d+", cipher)) + " ").count(" " + codes + " ") == 1
    assert clear.lower().replace("= ", "").count(phrase) == 1
    i = groups.index("367")
    left = "".join(key[g] for g in groups[:i])
    right = "".join(key[g] for g in groups[i+1:])
    plain = phrase.replace(" ", "").replace("'", "")
    assert plain.startswith(left) and plain.endswith(right)
    residual = plain[len(left):len(plain)-len(right)]
    print(codes, phrase, left + "[" + residual + "]" + right, sep="\t")
    return residual


residuals = [
    check(window(D / "transcr/i097g.txt", "L03", "L04"), "141 367 221",
          (D / "clears/L096_clear_contemporary.txt").read_text(encoding="utf8"),
          "aux interets du"),
    check(window(ROOT / "tx/c1764-03-06.txt", "102L.03", "102L.04"),
          "218 397 8 367 218 400", window(ROOT / "tx/p1764-03-06.txt", "102R.17"),
          "de l'interet de la"),
    check(window(D / "june1764/transcr/c1764-06-15.txt", "108R.04"),
          "213 367 581 472 106",
          window(D / "june1764/clears/p1764-06-15_clear_contemporary.txt", "109R.02", "109R.03"),
          "d'interessant a"),
    check(window(A / "aug1764_cipher_merged.txt", "114R13", "114R14"),
          "135 690 367 505 553", window(A / "aug1764_clear_116-117.txt", "116.22"),
          "aux interets per"),
]
with (K / "transcription_90R_93L_D.tsv").open(encoding="utf8") as f:
    hits = [(r["page"], r["line"], r["groups"].split())
            for r in csv.DictReader(f, delimiter="\t") if "367" in r["groups"].split()]
for page, line, groups in hits:
    i = groups.index("367")
    print(page, line, " ".join(groups[i-2:i+3]))
    if (page, line) == ("00090_R", "R17"):
        assert groups[7:12] == ["579", "17", "367", "583", "552"]
        for test in dict.fromkeys([c02["367"][0], key["367"], *residuals]):
            print(test, "".join(test if g == "367" else key[g] for g in groups[7:12]))
