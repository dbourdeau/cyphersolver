#!/usr/bin/env python3
"""Deterministic replay and docs/_replay.py adapter for fatma1921 (catalogue 6247).

Standalone:
    python3 targets/fatma1921/replay.py --check
Through Cyphersolver's shared replay checker:
    python3 docs/_replay.py fatma1921 --check
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

# One-to-one ASCII transport for all 33 Cyrillic letters using disjoint first/second
# letter sets (and avoiding u/v, i/j, y) so docs/_replay.py compares Cyrillic
# strictly without folding и/й or е/э or cross-aligning letter halves.
CYR = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
_CODES = [a + b for a in "abcdefgh" for b in "klmnopqrt"][: len(CYR)]
TRANS = dict(zip(CYR, _CODES, strict=True))


def to_ascii(s: str) -> str:
    out = []
    for ch in s.lower():
        if ch in TRANS:
            out.append(TRANS[ch])
        elif ch in "[]#":
            out.append(ch)
    return "".join(out)


def load_groups() -> list[str]:
    grps = []
    for line in (ROOT / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for tok in s.split():
            assert len(tok) == 5 and tok.isdigit(), f"unexpected token: {tok}"
            grps.append(tok)
    assert len(grps) == 288
    return grps


def load_key() -> dict[str, str]:
    key = {}
    for line in (ROOT / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        key[parts[0]] = parts[1]
    assert len(key) == 100
    return key


def decode_stream(grps: list[str], key: dict[str, str]):
    assert grps[0] == "61215" and grps[21] == grps[22] == "12062"
    assert grps[31] == "22702" and grps[32] == "22703"
    assert grps[48] == "03643" and grps[49] == "03646"
    assert grps[-1] == "01100"

    s = grps[0][1:] + "".join(g for i, g in enumerate(grps) if i not in {0, 21, 31, 48})
    assert len(s) == 1424 and s.endswith("01100") and s[742] == "4" and s[923] == "8"

    seg1 = [s[i:i + 2] for i in range(0, 742, 2)]
    seg2 = [s[i:i + 2] for i in range(743, 923, 2)]
    seg3 = [s[i:i + 2] for i in range(924, 1422, 2)]
    pairs = seg1 + ["|"] + seg2 + ["|"] + seg3
    chars = [key[p] if p != "|" else "|" for p in pairs]
    return pairs, "".join(chars)


def format_decryption(text: str) -> str:
    lines = [
        "# Unedited output of key.tsv on transcription.txt (CAW-WBH I.301.8.653/2, pp. 12-15); zero silent repairs.",
        "# 60 symbols per line; | marks the two radio-fade pairing-shift seams at digits 742 (p. 13 L17) and 923 (p. 14 L4).",
    ]
    for i in range(0, len(text), 60):
        lines.append(text[i:i + 60])
    return "\n".join(lines) + "\n"


def load_words() -> list[dict]:
    rows = []
    lines = (ROOT / "words.tsv").read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    for line in lines[1:]:
        if not line.strip():
            continue
        rows.append(dict(zip(head, line.split("\t"), strict=True)))
    return rows


def parse_reading_words() -> list[str]:
    rd = (ROOT / "reading.md").read_text(encoding="utf-8")
    bqs = [l[1:].strip() for l in rd.splitlines() if l.startswith(">")]
    assert len(bqs) == 1, f"expected 1 blockquote in reading.md, got {len(bqs)}"
    bq = bqs[0]
    # Keep bracketed runs atomic and strip angle brackets around swapped-group words
    bq = bq.replace("<", "").replace(">", "")
    toks = []
    for raw in bq.split():
        t = raw.replace("[.]", "").replace("«", "").replace("»", "").rstrip(".,")
        if not t or t in {"№", "[...]"}:
            continue
        toks.append(t)
    assert len(toks) == 113, f"expected 113 reading words, got {len(toks)}"
    return toks


def audit():
    grps = load_groups()
    key = load_key()
    pairs, text = decode_stream(grps, key)
    out = format_decryption(text)
    expected = (ROOT / "decryption.txt").read_text(encoding="utf-8")
    assert out == expected, "decryption.txt mismatch"

    rows = load_words()
    recon = "".join(r["key_output"] for r in rows)
    assert recon == text, "words.tsv concatenation mismatch"
    pair_recon = [p for r in rows for p in r["raw_pairs"].split()]
    assert pair_recon == pairs, "words.tsv pair sequence mismatch"

    # Check validation.tsv matches the 710 pairs + 2 fade seams
    val_lines = [
        l for l in (ROOT / "validation.tsv").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.startswith("#")
    ]
    assert len(val_lines) == len(pairs)
    for line, p in zip(val_lines, pairs, strict=True):
        tok, v = line.split("\t")
        if p == "|":
            assert (tok, v) == ("gap", "?")
        else:
            kv = key[p]
            expected_v = "?" if kv in {".", '"', "№", "?"} else kv
            assert (tok, v) == (p, expected_v)

    lex_rows = [r for r in rows if r["is_word"] == "1"]
    rd_toks = parse_reading_words()
    assert len(lex_rows) == len(rd_toks) == 113

    for r, tok in zip(lex_rows, rd_toks, strict=True):
        if r["exact_strict_ortho"] == "1":
            assert "[" not in tok and tok.lower() == r["key_output"], (r["index"], tok, r["key_output"])
        else:
            assert "[" in tok and "]" in tok, (r["index"], tok, r["key_output"])

    w_tot = len(lex_rows)
    w_strict = sum(r["exact_strict_ortho"] == "1" for r in lex_rows)
    w_folded = sum(r["exact_single_copy"] == "1" for r in lex_rows)
    w_no_shifts = sum(
        r["exact_strict_ortho"] == "1"
        for r in lex_rows
        if int(r["end_pair"]) <= 370 or int(r["start_pair"]) >= 463
    )
    assert (w_strict, w_folded, w_no_shifts, w_tot) == (68, 75, 60, 113)

    prof = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    out_p = prof["outcome"]
    t0 = out_p["texts"][0]
    assert (t0["cipher_words"], t0["holes"]) == (113, 45)
    assert t0["read_share"] == round(68 / 113, 6)
    assert out_p["fraction_read"] == t0["read_share"]

    return lex_rows, rd_toks, key


def mechanical():
    lex_rows, _, key = audit()
    result = []
    for r in lex_rows:
        ps = r["raw_pairs"].split()
        units = [(p, to_ascii(key[p])) for p in ps]
        result.append((r["index"], [units]))
    return result


def reading():
    lex_rows, rd_toks, _ = audit()
    out = {}
    for r, tok in zip(lex_rows, rd_toks, strict=True):
        # reading.md marks every differing letter inside [...]; wrap marked words
        # wholesale for docs/_replay.py so repeated-letter insertions (e.g. име[е]тся)
        # do not flip side under edit-distance backtracking. Exact words carry no brackets.
        t = tok.replace("[?...]", "[#]")
        if "[" in t:
            out[r["index"]] = "[" + to_ascii(t.replace("[", "").replace("]", "")) + "]"
        else:
            out[r["index"]] = to_ascii(t)
    return out


def check_hashes():
    sha_file = ROOT / "SHA256SUMS.txt"
    if not sha_file.exists():
        return 0
    count = 0
    for line in sha_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(data).hexdigest() == digest, f"hash mismatch: {name}"
        count += 1
    return count


def main():
    lex_rows, _, _ = audit()
    if "--check" in sys.argv:
        n_sha = check_hashes()
        print(
            "OK: 710 pairs decoded deterministically; "
            "68/113 (60.2%) strict orthographic exact words, "
            "75/113 (66.4%) folded (и/й, е/э + literal воздерживаетесь), "
            f"60/113 strict without the two pairing shifts; {n_sha} SHA-256 entries verified."
        )
    else:
        grps = load_groups()
        key = load_key()
        _, text = decode_stream(grps, key)
        print(format_decryption(text), end="")


if __name__ == "__main__":
    main()
