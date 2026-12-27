"""Replay and docs/_replay.py adapter for SALAMBO radiogram 502, Berlin to Moscow, 16 November 1920 (Cat. 9209)."""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "ciphertext.txt", "reading": "reading.md"}


def _decrypt():
    lines = [l for l in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    cipher = "".join("".join(lines).split())
    order = [int(l.split()[1]) for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if l and l[0].isdigit()]
    cipher_pad = cipher[:325] + "-" * 50 + cipher[325:895] + "-" * 5 + cipher[895:]
    w = len(order)
    assert sorted(order) == list(range(1, w + 1))
    plain = [""] * len(cipher_pad)
    it = iter(cipher_pad)
    for col in order:
        for i in range(col - 1, len(plain), w):
            plain[i] = next(it)
    return "".join(plain), w, order


def _load_alignment():
    grid, _, _ = _decrypt()
    rows = list(csv.DictReader((HERE / "alignment.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"))
    off = 0
    for row in rows:
        rec = row["received"]
        assert int(row["offset"]) == off
        assert grid[off : off + len(rec)] == rec
        off += len(rec)
    assert off == len(grid)
    return rows


def mechanical():
    for row in _load_alignment():
        i = int(row["offset"])
        if row["status"] == "doubtful":
            yield str(i), [[(str(i + j + 1), sign) for j, sign in enumerate(row["received"])]]
        else:
            yield str(i), [[(str(i + j + 1), None if sign in ("?", "-") else sign) for j, sign in enumerate(row["received"])]]


def reading():
    out = {}
    for row in _load_alignment():
        if row["status"] == "doubtful":
            out[row["offset"]] = "[…]"
        elif row["status"] == "exact":
            out[row["offset"]] = row["letters"]
        else:
            out[row["offset"]] = f"[{row['letters']}]"
    return out


if __name__ == "__main__":
    t, w, _ = _decrypt()
    rows = [t[i : i + w].replace("?", "[?]").replace("-", "[-]") for i in range(0, len(t), w)]
    want = [l[3:] for l in (HERE / "rows.txt").read_text(encoding="utf-8").splitlines() if l and l[0].isdigit()]
    print(len(t), "positions,", len(rows), "rows;", sum(a == b for a, b in zip(rows, want)), "of", len(want), "rows equal rows.txt")
    al = _load_alignment()
    ex = sum(1 for r in al if r["status"] == "exact")
    print(f"Alignment verified: {ex}/{len(al)} exact word spans ({100*ex/len(al):.1f}%).")
