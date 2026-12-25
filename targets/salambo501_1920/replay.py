"""Replay of the column order for SALAMBO radiogram 501, Berlin to Moscow, 16 November 1920 (issue #2243).
Run from the repository root: python targets/salambo501_1920/replay.py"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "alignment.tsv",
}


def decrypt_text():
    lines = [l for l in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    cipher = "".join("".join(lines).split())
    order = [int(l.split()[1]) for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if l and l[0].isdigit()]
    w = len(order)
    assert sorted(order) == list(range(1, w + 1))
    plain = [""] * len(cipher)
    it = iter(cipher)
    for col in order:
        for i in range(col - 1, len(plain), w):
            plain[i] = next(it)
    t = "".join(plain)
    rows = [t[i : i + w].replace("?", "[?]").replace("-", "[-]") for i in range(0, len(t), w)]
    want = [l[3:] for l in (HERE / "rows.txt").read_text(encoding="utf-8").splitlines() if l and l[0].isdigit()]
    assert rows == want, "rows.txt mismatch"
    return cipher, t, rows, want


def load_spans():
    _, t, _, _ = decrypt_text()
    rows = list(csv.DictReader((HERE / "alignment.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"))
    assert "".join(r["literal"] for r in rows) == t
    return rows


def mechanical():
    rows = load_spans()
    words = []
    for r in rows:
        off = int(r["offset"])
        units = [(str(off + j + 1), None if ch == "?" else ch) for j, ch in enumerate(r["literal"])]
        words.append(units)
    yield "L01", words


def reading():
    rows = load_spans()
    return {"L01": " ".join(r["marked"] for r in rows)}


if __name__ == "__main__":
    cipher, _, rows, want = decrypt_text()
    print(len(cipher), "positions,", len(rows), "rows;", sum(a == b for a, b in zip(rows, want)), "of", len(want), "rows equal rows.txt")
