"""Audit 439 in the 91R16 gap and keep the letter 96 counterexample."""
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
K = ROOT / "kvant_90R-93L/r31_2026-12-09"
D = ROOT / "dudout/system_a"
J = D / "june1764"


def line(path, label):
    rows = [s.split(maxsplit=1)[1] for s in path.read_text().splitlines()
            if s.startswith(label + " ")]
    assert len(rows) == 1, (path, label)
    return rows[0]


def groups(path, label):
    return re.findall(r"\d+", re.sub(r"\[del:[^]]+\]", "", line(path, label)))


with (K / "key_490_plus_30_provenance.tsv").open() as f:
    key = {r["code"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}
c02 = json.loads((HERE.parent / "keyc02/key_c02.json").read_text())


def decode(gs):
    return "".join(key[g] for g in gs)


def align(label, gs, phrase):
    i = gs.index("439")
    left, right = decode(gs[:i]), decode(gs[i+1:])
    plain = re.sub("[^a-z]", "", phrase.lower())
    assert plain.startswith(left) and plain.endswith(right)
    middle = plain[len(left):len(plain)-len(right)]
    print(label, *gs, left+"["+middle+"]"+right)
    return middle


# The gloss crosses a line boundary between Mi and nistere.
jun = groups(J / "transcr/c1764-06-15.txt", "108R.03")
clear = J / "clears/p1764-06-15_clear_contemporary.txt"
words = (line(clear, "109R.01") + line(clear, "109R.02")).replace("=", "").split()
candidate = align("108R.03", jun[:4], " ".join(words[words.index("du"):words.index("sur")+1]))

mar = ROOT / "tx/p1764-03-06.txt"
a = groups(ROOT / "tx/c1764-03-06.txt", "101R.13")
b = groups(HERE.parent / "letter104/c104R-105L_merged.txt", "105L05")
assert a[-3:] == ["401", "439", "217"] and b[-6:] == ["401", "439", "213", "7", "350", "215"]
assert "le Ministere Danois" in line(mar, "102R.12")
assert "la Ministere d'ici dans" in line(mar, "103R.06")
print("101R.13", *a[-3:], "le Ministere Danois")
assert align("105L05", b[-5:], " ".join(line(mar, "103R.06").split()[3:6])) == candidate
text = (D / "clears/L096_clear_contemporary.txt").read_text()
after = text.split("le vrai moment ")[1].split()
early = groups(D / "transcr/i096.txt", "L10")[1:7]
assert align("96 L10", early, " ".join(after[:2])) == c02["439"][0]
print("96 L10 if 489", decode(["489" if g == "439" else g for g in early]))

with (K / "transcription_90R_93L_D.tsv").open() as f:
    d = {r["line"]: r["groups"].split() for r in csv.DictReader(f, delimiter="\t")
         if r["page"] == "00091_R"}
original = d["R16"][14:] + d["R17"][:1]
assert original == "540 402 407 583 555 302 402".split()
for name in ("pass1", "pass2", "merged"):
    path = HERE / ("c90R-93L_" + name + ".txt")
    revised = groups(path, "91R16")[14:] + groups(path, "91R17")[:1]
    assert revised == original[:2] + ["439"] + original[3:]
print("D", decode(original))
print("merged, r31", decode(revised))
print("merged, local 439", decode(revised[:2]) + candidate + decode(revised[3:]))
