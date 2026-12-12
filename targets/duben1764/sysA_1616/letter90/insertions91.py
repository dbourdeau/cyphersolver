"""Replay two interlinear additions and the alternative readings of 91L14."""
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
K = ROOT / "kvant_90R-93L/r31_2026-12-09"
A = HERE.parent / "aug1764/transcr"
S = ROOT / "cvg_87-89/documents"


def table(path):
    with path.open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def line(path, label):
    rows = [s.split(maxsplit=1)[1] for s in path.read_text(encoding="utf8").splitlines()
            if s.startswith(label + " ")]
    assert len(rows) == 1
    return rows[0]


def numbers(path, label):
    return re.findall(r"\d+", line(path, label))


d = {r["line"]: r["groups"].split() for r in table(K / "transcription_90R_93L_D.tsv")
     if r["page"] == "00091_L"}
key = {r["code"]: r["value"] for r in table(K / "key_490_plus_30_provenance.tsv")}
merged = HERE / "c90R-93L_merged.txt"


def read(seq):
    return "".join(key.get(g, "["+g+"]") for g in seq)


# Positions based on the lower points of the braces, using 1-based group numbers.
for prev, current, last, start, stop in [("R02", "R03", 19, -2, 1), ("R12", "R13", 17, -4, 3)]:
    added = d[prev+"b_INS"]
    print(prev, "physical order at break", read(d[prev][start:] + added + d[current][:stop]))
    print(prev, "without addition at break", read(d[prev][start:] + d[current][:stop]))
    before, after = d[current][:last], d[current][last:]
    print(current, "after group", last, before[-1], "+", *added, "+", *after, "=>",
          read(before[-1:]), read(added), read(after))

assert numbers(merged, "91L03G") == ["474", "459", "409"]
assert d["R02b_INS"] == ["474", "449", "409"]
assert d["R03"][18:] == ["107", "415"]
print("Retain 415:", read(d["R02b_INS"] + ["415"] + d["R04"][:2]))
print("Replace 415:", read(d["R02b_INS"] + d["R04"][:2]))
print("D repeated runs:", read(d["R04"][2:11]), read(d["R04"][11:]))
print("D next line:", read(d["R05"][:5]))
assert d["R12b_INS"] == numbers(merged, "91L13G")
assert d["R13"][17:] == ["117", "219"]
assert numbers(merged, "91L13")[17:] == ["17", "219"]
print("With merged 17:", read(d["R13"][14:17] + d["R12b_INS"] + ["17", "219"]))


def residual(path, row, start, seq, clear_path, clear_row, word):
    gs = seq.split()
    assert numbers(path, row)[start-1:start-1+len(gs)] == gs
    assert word in line(clear_path, clear_row).lower().replace(".", "").replace(",", "").split()
    suffix = read(gs[1:])
    assert word.endswith(suffix)
    prefix = word[:-len(suffix)]
    print(row, seq, clear_row, "["+prefix+"]"+suffix)
    return prefix


aug = A / "aug1764_cipher_merged.txt"
clear = A / "aug1764_clear_116-117.txt"
com = residual(aug, "112L08", 11, "182 430 170", clear, "116.05", "commence")
assert com == residual(aug, "115.07", 16, "182 431", clear, "117.04", "comment")
ba = residual(S / "87-89_pass1.txt", "88R11", 9, "145 448 218 609",
              S / "85-86-swedish_v3.txt", "86R.18", "bandet")
# Keep both candidates for the disputed initial group. No changes to the source keys.
for edition, gs in [("D", d["R14"][4:8]), ("merged", numbers(merged, "91L14")[4:8])]:
    local = {"182": com, "145": ba}
    print(edition, *gs, "r31", read(gs), "local", "".join(local.get(g, read([g])) for g in gs))
