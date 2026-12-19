"""Apply key.tsv to the six transcriptions and print the literal outputs (signs, ';' and '?' kept)."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = {r["sign"]: r["value"].replace(" ", "") for r in csv.DictReader((HERE / "key.tsv").open(encoding="utf-8"), delimiter="\t")}
assert len(KEY) == 31 and len(set(KEY.values())) == 31
EXPECT = {
    "5689": "SAMEDIPARISDEUJOURSRAGAZ;MB",
    "5691": "RAPAZ?TRISTLOINTADPQJAM;MLENDB",
    "5692": "BERNE;VOYINTTMSENTOIAUCJOI?AIECRITTADMB",
    "5693": "GENEV;REVPARSAMED?MERCTADTMCEURMB",
    "5701": "JOIBONHEURENFINTADENBRJEUNMOCCTONFRERTENDB",
    "5738": "AUGMCHAGRCRUELINJUSTICJURJAMAIADORTOUJOUR",
}
total = 0
for n, want in EXPECT.items():
    s = (HERE / "notices" / n / "transcription.txt").read_text(encoding="utf-8").strip()
    out = "".join(c if c in ";?" else KEY[c] for c in s)
    total += sum(c.isalnum() for c in s)
    print(n, out, "ok" if out == want else "MISMATCH")
print("signs", total)
