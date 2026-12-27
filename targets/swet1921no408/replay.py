"""Replay SWET 1921 Order 011 (width 26, 480 declared digits, 280 surviving on sheet 1) for Cat. #11203."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def load_key():
    kj = json.loads(read("key.json"))
    table = {r["pair"]: r["text"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}
    return kj, table


def unwrap_payload():
    tokens = []
    for line in read("transcription.txt").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            tokens.extend(s.split())
    opener, fields = tokens[0], tokens[1:]
    assert opener == "80622" and len(fields) == 58
    seq = "".join((f[:2] + f[3:] if i < 10 else f) for i, f in enumerate(fields))
    return seq


def decrypt_grid():
    kj, table = load_key()
    seq = unwrap_payload()
    size = kj["declared_length"]
    order = kj["readout_order_zero_based"]
    padded = seq + "?" * (size - len(seq))
    row = ["?"] * size
    positions = [i for col in order for i in range(col, size, len(order))]
    for p, ch in zip(positions, padded):
        row[p] = ch
    lines = []
    for r_idx in range(0, size, len(order)):
        chunk = row[r_idx:r_idx + len(order)]
        cells = []
        for j in range(0, len(chunk), 2):
            pair = chunk[j] + chunk[j + 1]
            cells.append(table[pair] if "?" not in pair else "?")
        lines.append((r_idx // 2, cells))
    return lines


def mechanical():
    for offset, cells in decrypt_grid():
        yield str(offset), [[(f"{offset + j + 1}", c) for j, c in enumerate(cells)]]


def reading():
    return {str(offset): "[…]" for offset, _ in decrypt_grid()}


if __name__ == "__main__":
    lines = decrypt_grid()
    rendered = "\n".join(" ".join(cells) for _, cells in lines)
    assert rendered == read("decryption.txt").strip()
    n_ok = sum(1 for _, cells in lines for c in cells if c != "?")
    print(f"SWET Order 011 replay OK: {n_ok}/240 complete dinomes across 19 rows (decoded, not read).")
