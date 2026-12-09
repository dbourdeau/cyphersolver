"""Word counts for the cipher items of landsberg1677 (the read share counts only words written in cipher).

Usage: python scripts/count_words.py   (from targets/landsberg1677)
Each letter-cipher run is divided into the words the reading gives it (WORDS below, checked against
decryption_landsberg1677.txt); each code number is one word. A word is a hole when it is not read ([...]),
when its letters had to be changed by more than a one-figure slip, or when it is a code number whose key
word is not settled. One-figure slips seen on the image (README Conventions, 14 Nov 2026) count as read.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
WORDS = {  # run id: (words of the reading, holes among them, note)
    "R01": (["KAYSER"], [], ""), "R02": (["AUF", "NEUBERG"], [], ""), "R03": (["DUCKER"], [], "name; sense not settled"),
    "R04": (["[...]"], ["[...]"], "RODI<86>CHAVREN: one pair not in the alphabet, the word not identified"),
    "R05": (["KEIN"], [], ""), "R06": (["KAESER"], [], "spelling; one figure under a correction"),
    "R07": (["RENTEN"], [], ""), "R08": (["ARREST"], [], ""), "R09": (["PROBSTEN"], [], ""), "R10": (["COLLEN"], [], ""),
    "R11": (["NEUBOURQ"], ["NEUBOURQ"], "42 (Q) where G (17) is wanted: not a one-figure slip"),
    "R12": (["COADIUTORIE"], [], ""), "R13": (["ZU"], [], ""), "R14": (["COLLEN"], [], ""), "R15": (["LEBBET"], [], "spelling of lebet"),
    "R16": (["TODT"], [], ""), "R17": (["MUNSTER"], [], ""), "R18": (["VOR"], [], ""),
    "R19": (["ALLES", "THUET", "WAS"], [], ""), "R20": (["[...]"], ["[...]"], "nine figures 461951719; not divided"),
    "R21": (["WOL", "VERSTEEN"], [], "spelling of verstehen"), "R22": (["LEIDEN", "MUSSEN", "THUET"], [], ""),
    "R23": (["SEIN", "WIS"], [], "WIS: 15 (S) for 18 (R), one-figure slip read wir"), "R24": (["COMISSARII"], [], ""),
    "R25": (["SOLLE", "NOGH", "WOL"], [], "NOGH: 17 (G) for 16 (C), one-figure slip read noch"),
    "R26": (["IST", "ZU"], [], ""), "R27": (["WOLLE"], [], ""), "R28": (["WIR", "WIEDER"], [], ""),
}
UNSETTLED_CODES = {"115"}  # Düren is probable under the maintainer’s sure-words rule.


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


run_words = run_holes = code_words = code_holes = 0
for r in rows("transcription_landsberg1677.tsv"):
    if r["kind"] == "run":
        w, h, _ = WORDS[r["id"]]
        run_words += len(w); run_holes += len(h)
    else:
        code_words += 1; code_holes += r["digits"] in UNSETTLED_CODES
words, holes = run_words + code_words, run_holes + code_holes
print(f"letter-cipher words {run_words}, holes {run_holes}; code numbers {code_words}, holes {code_holes}")
print(f"cipher words {words}, holes {holes}, read {words - holes}, share {(words - holes) / words:.3f}")
