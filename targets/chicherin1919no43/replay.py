#!/usr/bin/env python3
"""Rebuild the 368-cell ciphertext and grid for chicherin1919no43 (catalogue 12151), verify alignment and hashes."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "alignment.tsv"}
POLYPHONY = {}


def load_page_tokens(path: Path) -> list[str]:
    toks = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        toks.extend(line.split())
    return toks


def load_stream(path: Path) -> str:
    return "".join(load_page_tokens(path))


def decrypt(ciphertext: str, order: list[int]) -> str:
    n, w = len(ciphertext), len(order)
    assert n % w == 0 and sorted(order) == list(range(w))
    rows = n // w
    cols = {}
    pos = 0
    for c in order:
        cols[c] = ciphertext[pos : pos + rows]
        pos += rows
    assert pos == n
    plain = "".join(cols[c][r] for r in range(rows) for c in range(w))
    assert "".join(plain[r * w + c] for c in order for r in range(rows)) == ciphertext
    return plain


def alignments() -> list[dict]:
    with (HERE / "alignment.tsv").open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def mechanical():
    lines = []
    for i, row in enumerate(alignments(), 1):
        if row["status"] == "marker":
            continue
        raw = row["received"]
        start = int(row["start"])
        word = [(f"12151:{start + j + 1}", None if ch == "?" else ch) for j, ch in enumerate(raw)]
        lines.append((str(i), [word]))
    return lines


def reading():
    out = {}
    for i, row in enumerate(alignments(), 1):
        if row["status"] == "marker":
            continue
        ed = row["edition"]
        if ed == "[...]":
            out[str(i)] = "#" * len(row["received"])
        else:
            out[str(i)] = ed
    return out


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def check_collation(page_toks: list[str]):
    blind_toks = load_page_tokens(HERE / "initial/blind_transcription.txt")
    expected = list(blind_toks)
    with (HERE / "collation.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            idx = int(row["group_idx"]) - 1
            assert expected[idx] == row["blind_first"] and row["blind_first"] != row["collated"], row
            expected[idx] = row["collated"]
    assert page_toks == expected, "page065/page066 differ from initial blind transcription + collation.tsv"


def russian_body_tokens() -> list[str]:
    text = (HERE / "reading_ru.md").read_text(encoding="utf-8")
    body = text.split("## Cipher body\n\n", 1)[1].split("\n\n## ", 1)[0]
    # Keep multi-word bracketed tokens like "[требуется от]" together when comparing
    return re.findall(r"\[[^\]]+\][.,?!:;]*|\S+", body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    order = key["order"]
    page_toks = [t for p in key["pages"] for t in load_page_tokens(HERE / p)]
    assert len(page_toks) == 67 and all(len(t) == 5 for t in page_toks)
    check_collation(page_toks)

    ct = "".join(page_toks) + "?" * key["missing_tail_cells"]
    assert len(ct) == key["length"] == 368
    assert ct == load_stream(HERE / "ciphertext.txt")

    pt = decrypt(ct, order)
    # Verify swapping the two unreceived '?' columns (wire cols 21 and 22) produces zero change
    swapped = order.copy()
    swapped[21], swapped[22] = swapped[22], swapped[21]
    assert decrypt(ct, swapped) == pt

    rendered = (
        "# Deterministic decryption of ciphertext.txt with key.json (Key 20, W=23, 16x23 = 368 cells)\n"
        + "\n".join(f"{r:02d}: {pt[r*23:(r+1)*23]}" for r in range(16))
        + "\n"
    )
    if not args.check:
        print(rendered, end="")

    dec_disk = (HERE / "decryption.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert dec_disk == rendered, "decryption.txt mismatch"

    rows = alignments()
    pos = 0
    exact = holes = intact_exact = intact_total = 0
    ru_from_al = []
    for row in rows:
        a, b = int(row["start"]), int(row["end"])
        assert a == pos < b and pt[a:b] == row["received"], row
        pos = b
        st = row["status"]
        if st == "marker":
            assert row["received"] == "x" and row["edition"] == "x"
            continue
        ru_from_al.append(row["russian"])
        if st == "exact":
            assert row["received"] == row["edition"] and "?" not in row["received"] and "[" not in row["russian"]
            exact += 1
            intact_exact += 1
            intact_total += 1
        else:
            assert row["edition"].startswith("[") and row["edition"].endswith("]")
            assert "[" in row["russian"]
            holes += 1
            if "?" not in row["received"]:  # no letter lost to the break-off (four slips and the lone d)
                intact_total += 1
    assert pos == len(pt)

    # Check Russian prose alignment ignoring trailing punctuation
    body_toks = [t.rstrip(".,?!:;") for t in russian_body_tokens()]
    al_toks = [t.rstrip(".,?!:;") for t in ru_from_al]
    assert [t.lower() for t in body_toks] == [t.lower() for t in al_toks], (body_toks[:10], al_toks[:10])

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    tx = out["texts"][0]
    total = exact + holes
    assert (tx["cipher_words"], tx["holes"]) == (total, holes)
    assert out["fraction_read"] == tx["read_share"] == round(exact / total, 6)

    sums = HERE / "SHA256SUMS.txt"
    if sums.exists():
        for ln in sums.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            digest, rel = ln.split("  ", 1)
            assert sha256_lf(HERE / rel) == digest, f"SHA256 mismatch for {rel}"

    print(
        f"12151: 368 slots ({ct.count('?')} unknown), roundtrip exact, tail-column swap invariant; "
        f"{exact}/{total} exact words ({exact/total:.1%}), {intact_exact}/{intact_total} intact ({intact_exact/intact_total:.1%}); "
        f"SHA256SUMS verified."
    )


if __name__ == "__main__":
    main()
