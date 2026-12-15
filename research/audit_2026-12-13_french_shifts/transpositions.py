"""Verify the transposition readings with Python 3. Optional argument: local Parquet directory."""
import csv
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BLOCK = (9, 3, 13, 11, 0, 16, 4, 1, 7, 12, 6, 14, 2, 15, 8, 5, 10)
MASK = (0, 2, 6, 10, 16, 17, 19, 24, 35, 37, 38, 40, 42, 45, 46, 49, 51,
        60, 63, 67, 71, 77, 84, 88, 92)


def grille():
    holes = MASK
    order = []
    for _ in range(4):
        order.extend(sorted(holes))
        holes = [10 * (i % 10) + 9 - i // 10 for i in holes]
    assert sorted(order) == list(range(100))
    return order


def normalize(text):
    s = unicodedata.normalize("NFD", text.lower()).encode("ascii", "ignore").decode()
    return re.sub("[^a-z]", "", s)


def prepare(key, text):
    if key in (10448, 10560, 10133):
        text = text.split("244", 1)[1].replace(" t) ", "").replace("\nB ", "").replace("\nD ", "")
    elif key in (10120, 10398):
        text = text.split("Love", 1)[1].split("— D.")[0]
    elif key == 10561:
        text = text.split("ME.", 1)[1]
    elif key == 10454:
        text = text.split("nouv!.?", 1)[1]
    else:
        text = text.split("—", 1)[1].split("Esp. lett.")[0].replace("\nII ", "")
    s = normalize(text)
    if key == 10343:
        s = s[:96] + "?" + s[96:]
    elif key == 10121:
        s = s[:9] + "?" + s[9:32] + "?" + s[32:]
    elif key in (10561, 10454):
        j = 55 if key == 10561 else 67
        s = s[:j] + s[j + 1:]
    return s


def read(key, s):
    if key in (10448, 10560, 10133):
        assert len(s) % 17 == 0 and sorted(BLOCK) == list(range(17))
        return "".join(s[j + i] for j in range(0, len(s), 17) for i in BLOCK)
    if key in (10120, 10398):
        return s[::2] + " / " + s[1::2]
    assert len(s) == 100
    return "".join(s[i] for i in grille())


def source(directory, row):
    import pyarrow.parquet as pq
    n = int(row["row"])
    f = directory / row["file"]
    if not f.exists():
        f = directory / f.name.replace("gallica_presse_", "fr")
    for batch in pq.ParquetFile(f).iter_batches(batch_size=64, columns=["file_id", "complete_text"]):
        if n < len(batch):
            assert batch.column(0)[n].as_py() == row["ark"]
            text = batch.column(1)[n].as_py()[int(row["start"]):int(row["end"])]
            assert hashlib.sha256(text.encode()).hexdigest() == row["sha256"]
            return text
        n -= len(batch)
    raise ValueError("Missing source row")


if __name__ == "__main__":
    with (ROOT / "transpositions.tsv").open(encoding="utf8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len({row["id"] for row in rows}) == len(rows) == 9
    for row in rows:
        key = int(row["id"])
        if len(sys.argv) == 2:
            raw = source(Path(sys.argv[1]), row)
            assert prepare(key, raw) == row["input"], key
        assert read(key, row["input"]) == row["output"], key
    print("Verified nine transposition records")
