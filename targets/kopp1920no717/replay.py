#!/usr/bin/env python3
"""Deterministic replay and docs/_replay.py adapter for kopp1920no717 (SALAMBO Key 68: catalogues 6634 and 6637).

Run directly:
    python3 targets/kopp1920no717/replay.py --check
Run via repository replay checker:
    python3 docs/_replay.py kopp1920no717 --check
"""
import argparse
import csv
import hashlib
import json
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "6634/ciphertext.txt",
    "reading": "6634/alignment.tsv",
}
DOCS = ("6634", "6637")
HOLE = re.compile(r"…|\.\.\.|неясн|непрочит|не прочит")


def load_ct(doc: str) -> str:
    lines = (HERE / doc / "ciphertext.txt").read_text(encoding="utf-8").splitlines()
    return "".join(
        ch
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
        for ch in line.lower()
        if ch.isalpha() or ch == "?"
    )


def load_tsv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def decrypt_col(ct: str, readout_order: list[int]) -> str:
    n, w = len(ct), len(readout_order)
    h, r = divmod(n, w)
    lens = [h + (1 if c < r else 0) for c in range(w)]
    cols = [""] * w
    pos = 0
    for k in readout_order:
        cols[k] = ct[pos : pos + lens[k]]
        pos += lens[k]
    assert pos == n
    pt = "".join(cols[c][row] for row in range(h + (1 if r else 0)) for c in range(w) if row < len(cols[c]))
    # Round-trip re-encipherment check
    re_ct = "".join(pt[row * w + k] for k in readout_order for row in range(lens[k]))
    assert re_ct == ct, "roundtrip re-encipherment mismatch"
    return pt


def audit_words(rows_list: list[dict], plaintext: str) -> list[tuple[str, int]]:
    items, end = [], 0
    for row in rows_list:
        s, e = int(row["start"]), int(row["end"])
        assert s == end and plaintext[s:e] == row["raw"], (s, e, plaintext[s:e], row["raw"])
        end = e
        if row["strict"] == "separator":
            assert row["status"] == "marker" and set(row["raw"]) <= {"x"}
            continue
        assert row["strict"] in ("1", "0"), row
        if row["strict"] == "1":
            assert row["raw"] == row["latin"] == row["edition"] and "?" not in row["raw"] and "[" not in row["reading"]
            items.append(("read", e - s))
        else:
            kind = "unread" if HOLE.search(row["reading"]) else "hole"
            items.append((kind, e - s))
    assert end == len(plaintext), (end, len(plaintext))
    return items


def measure(items: list[tuple[str, int]]) -> dict:
    lengths = [n for kind, n in items if kind == "read"]
    mean = statistics.mean(lengths)
    words = read = 0
    for kind, n in items:
        if kind in ("gap", "unread"):
            words += max(1, round(n / mean))
        else:
            words += 1
            read += kind == "read"
    return {
        "read": read,
        "total": words,
        "holes": words - read,
        "share": round(read / words, 6),
        "mean_read_len": round(mean, 2),
    }


def mechanical():
    lines = []
    for doc in DOCS:
        for i, row in enumerate(load_tsv(HERE / doc / "alignment.tsv"), 1):
            if row["strict"] == "separator":
                continue
            start = int(row["start"])
            word = [(f"{doc}:{start + j + 1}", None if ch == "?" else ch) for j, ch in enumerate(row["raw"])]
            lines.append((f"{doc}:{i}", [word]))
    return lines


def reading():
    out = {}
    for doc in DOCS:
        for i, row in enumerate(load_tsv(HERE / doc / "alignment.tsv"), 1):
            if row["strict"] == "separator":
                continue
            ed = row["edition"]
            if ed == "[...]":
                out[f"{doc}:{i}"] = "#" * len(row["raw"])
            else:
                out[f"{doc}:{i}"] = ed
    return out


def body_tokens(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    body = text.split("## Cipher body\n\n", 1)[1].split("\n\n## ", 1)[0]
    return [t.rstrip(".,?!:;") for t in re.findall(r"\[[^\]]+\][.,?!:;]*|\S+", body)]


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def check_all(print_grid: bool = False):
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["readout_order_zero_based"]
    w = key["width"]
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    text_by_doc = {t["doc"]: t for t in prof["outcome"]["texts"]}

    results = {}
    for doc in DOCS:
        tr = load_tsv(HERE / doc / "transcription.tsv")
        ct_from_tr = "".join(r["used"] for r in tr)
        ct = load_ct(doc)
        assert ct == ct_from_tr == ct_from_tr.lower(), f"{doc}: transcription.tsv vs ciphertext.txt mismatch"
        assert len(ct) == key["documents"][doc]["declared_length"], (doc, len(ct))

        pt = decrypt_col(ct, order)
        dec_lines = [
            l.split(": ", 1)[1]
            for l in (HERE / doc / "decryption.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        assert "".join(dec_lines) == pt, f"{doc}: decryption.txt mismatch"
        if print_grid:
            print(f"=== {doc} ({len(pt)} cells, W={w}) ===")
            for r in range((len(pt) + w - 1) // w):
                print(f"{r:02d}: {pt[r*w:(r+1)*w]}")

        al = load_tsv(HERE / doc / "alignment.tsv")
        m = measure(audit_words(al, pt))
        results[doc] = m

        # Verify reading_ru.md matches alignment.tsv 1-to-1
        ru_al = [r["reading"] for r in al if r["strict"] != "separator"]
        ru_md = body_tokens(HERE / doc / "reading_ru.md")
        assert [t.lower() for t in ru_md] == [t.lower() for t in ru_al], (doc, ru_md[:10], ru_al[:10])

        # Verify profile.json counts
        tx = text_by_doc[doc]
        assert (tx["cipher_words"], tx["holes"]) == (m["total"], m["holes"]), (doc, tx, m)
        assert tx["read_share"] == m["share"], (doc, tx["read_share"], m["share"])

    counted = [results[doc] for doc in DOCS if text_by_doc[doc].get("state") != "decoded, not read"]
    pool = counted if counted else list(results.values())
    expected_fr = round(sum(m["read"] for m in pool) / sum(m["total"] for m in pool), 6)
    assert prof["outcome"]["fraction_read"] == expected_fr

    sums = HERE / "SHA256SUMS.txt"
    if sums.exists():
        for ln in sums.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            digest, rel = ln.split("  ", 1)
            assert sha256_lf(HERE / rel) == digest, f"SHA256 mismatch: {rel}"

    for doc in DOCS:
        m = results[doc]
        state = text_by_doc[doc]["state"]
        print(
            f"kopp1920no717/{doc}: {key['documents'][doc]['declared_length']} cells roundtrip exact; "
            f"{m['read']}/{m['total']} strict words ({100*m['read']/m['total']:.1f}%, {m['holes']} holes, "
            f"mean exact len {m['mean_read_len']}); state={state}."
        )
    if sums.exists():
        print("SHA256SUMS.txt verified.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    check_all(print_grid=not args.check)
