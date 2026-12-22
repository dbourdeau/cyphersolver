#!/usr/bin/env python3
"""Deterministic verification of key.tsv on the 12 image-verified chains and reading.txt count for texeira1670."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

VERIFIED_12 = {
    "12.6": ("7121675143", "nembl"),
    "13.1": ("77612143432161", "stellet"),
    "16.5": ("15837161858343215385", "controlewr"),
    "17.7": ("673571198521", "mindre"),
    "18.1": ("5983676731", "komma"),
    "21.3": ("59.51", "k.b"),
    "23.2": ("235785214357972185", "förelöper"),
    "25.10": ("852115836797317177", "recompans"),
    "26.1": ("2161", "et"),
    "26.3": ("77316753216121", "samwete"),
    "26.4": ("6717776121", "måste"),
    "29.2": ("35272171", "igen"),
}


def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        c, v = line.split("\t", 1)
        key[c.strip()] = v.strip()
    return key


def decode_chain(chain, key):
    if "." in chain:
        return ".".join(decode_chain(p, key) for p in chain.split(".") if p)
    assert len(chain) % 2 == 0, f"Odd chain length: {chain}"
    return "".join(key[chain[i : i + 2]] for i in range(0, len(chain), 2))


def main():
    key = load_key(HERE / "key.tsv")
    assert len(key) == 25, f"Expected 25 key pairs, got {len(key)}"
    for cid, (digits, expected) in VERIFIED_12.items():
        got = decode_chain(digits, key)
        assert got == expected, f"{cid}: {digits} -> {got!r} != {expected!r}"
    print(f"OK: all {len(VERIFIED_12)} image-verified chains decode mechanically via key.tsv.")

    # Count words in reading.txt (joining line-end '=' pairs exactly as replay/make_reading.py)
    rows = []
    for line in (HERE / "reading.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        rows.append((parts[0], parts[1], parts[2]))
    tot = read_n = hole_n = 0
    i = 0
    while i < len(rows):
        cid, st, w = rows[i]
        if w.endswith("=") and i + 1 < len(rows):
            st2 = rows[i + 1][1]
            st = "H" if (st == "H" or st2 == "H") else "R"
            i += 2
        else:
            i += 1
        tot += 1
        if st == "R":
            read_n += 1
        else:
            hole_n += 1
    print(f"reading.txt strict count: {read_n}/{tot} ({100*read_n/tot:.1f}%) read, {hole_n} holes")
    assert (read_n, tot, hole_n) == (177, 184, 7), (read_n, tot, hole_n)
    print("OK: 177/184 (96.2%) read, 7 holes verified.")


if __name__ == "__main__":
    main()
