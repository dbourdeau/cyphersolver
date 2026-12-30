#!/usr/bin/env python3
"""Replay and verification script for berzin1921 (M316-046-0258b, catalogue 12056).

Run standalone from anywhere:
  python3 replay.py
  python3 replay.py --check

Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for
Cyphersolver's docs/_replay.py adapter:
  python3 docs/_replay.py berzin1921 --check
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
    "key": "key.json and key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

ABC29 = "абвгдежзиклмнопрстуфхцчшщыьюя"
LATIN_ENC = {
    ch: "ab"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ABC29)
}


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name: str) -> str:
    data = (ROOT / name).read_bytes()
    if not name.endswith(".gz"):
        data = data.replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def sub10(pair: str, key_pair: str) -> int:
    return ((int(pair[0]) - int(key_pair[0])) % 10) * 10 + ((int(pair[1]) - int(key_pair[1])) % 10)


def load_key():
    key = json.loads(read("key.json"))
    table = key["table"]
    assert len(table) == 29 and len(set(table)) == 29
    # Rebuild table from keyword and alphabet and verify exact agreement
    seen = []
    for ch in key["keyword"] + key["alphabet"]:
        if ch in key["alphabet"] and ch not in seen:
            seen.append(ch)
    assert "".join(seen) == table, "table does not match keyword + alphabet"
    assert key["map"] == {f"{i:02d}": ch for i, ch in enumerate(table)}
    return key


def parse_transcription(key):
    lines = read("transcription.txt").splitlines()
    head = lines[0].lstrip("# ").strip()
    tail = lines[-1].lstrip("# ").strip()
    toks = [t for ln in lines if ln.strip() and not ln.lstrip().startswith("#") for t in ln.split()]
    assert len(toks) == 80, f"expected 80 tokens, got {len(toks)}"
    ind = key["indicator"]
    assert toks[0] == ind and toks[9] == ind and toks[-3] == ind, "indicator framing mismatch"
    assert toks[-2:] == key["closing_groups"], "closing groups mismatch"
    hdr = toks[1:9]
    body_raw = toks[10:-3]
    slots = []
    for t in hdr + body_raw:
        if t == "206":
            slots.append("206?")
        elif t == "..........":
            slots.append("????")
        else:
            slots.append(t)
    assert len(slots) == 75, f"expected 75 payload slots, got {len(slots)}"
    return head, tail, slots


def decode_slots(key, slots):
    table = key["table"]
    keys = key["additive_pairs"]
    pad = key["odd_length_pad"]
    trace = []
    counts = {f"{i:02d}": 0 for i in range(29)}
    for slot, g in enumerate(slots):
        par = slot % 2
        for pi in range(2):
            pair = g[pi * 2 : pi * 2 + 2]
            if slot == 74 and pi == 1:
                assert pair == pad, f"expected odd-length pad {pad}, got {pair}"
                continue
            kp = keys[par * 2 + pi]
            if pair.isdigit():
                code = sub10(pair, kp)
                assert 0 <= code < 29, f"slot {slot} part {pi}: out-of-table code {code}"
                c_str = f"{code:02d}"
                ch = table[code]
                counts[c_str] += 1
                trace.append((slot, pi + 1, pair, kp, c_str, ch))
            else:
                trace.append((slot, pi + 1, pair, kp, "gap", "?"))
    return trace, counts


def latin_word(word: str) -> str:
    """Encode a Russian reading word bijectively in 2-letter Latin units for docs/_replay.py.
    Strict words encode unbracketed; words with [...] encode the lost/fade tail as '#' holes;
    bracketed emendations/expansions wrap the word in [ ] so edit-distance alignment in
    docs/_replay.py cannot shift a repeated substring across a bracket boundary."""
    if "..." in word:
        stem = re.sub(r"\[.*?\]", "", word)
        out = []
        for ch in stem:
            low = ch.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь")
            if low in LATIN_ENC:
                out.append(LATIN_ENC[low])
        # Slot 55 fade pair (2 Latin chars for 'с') + 3 '?' cells across slots 55-56
        return "".join(out) + "#####"
    has_brackets = "[" in word or "]" in word
    out = []
    for ch in word:
        if ch in "[]":
            continue
        low = ch.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь")
        if low in LATIN_ENC:
            out.append(LATIN_ENC[low])
    encoded = "".join(out)
    return f"[{encoded}]" if has_brackets else encoded


def audit(check_checksums: bool = True):
    key = load_key()
    head, tail, slots = parse_transcription(key)
    trace, counts = decode_slots(key, slots)
    literal = "".join(t[5] for t in trace)
    assert len(trace) == 149 and sum(counts.values()) == 144

    # 1. Verify key.tsv
    kt_rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(kt_rows) == 29
    for i, r in enumerate(kt_rows):
        c_str = f"{i:02d}"
        assert r["code"] == c_str and r["letter"] == key["table"][i]
        assert int(r["count_in_046_0258b"]) == counts[c_str]

    # 2. Verify decryption.txt
    dec_body = "".join(
        ln.strip() for ln in read("decryption.txt").splitlines() if ln.strip() and not ln.lstrip().startswith("#")
    )
    assert dec_body == literal, "decryption.txt does not match mechanical decode"

    # 3. Verify decode.tsv
    d_rows = list(csv.DictReader(read("decode.tsv").splitlines(), delimiter="\t"))
    assert len(d_rows) == 75
    d_chars = []
    for r in d_rows:
        d_chars.append(r["p1_char"])
        if r["p2_char"] != "[PAD:11]":
            d_chars.append(r["p2_char"])
    assert "".join(d_chars) == literal, "decode.tsv mismatch"

    # 4. Verify validation.tsv
    v_pairs = [
        tuple(ln.split("\t"))
        for ln in read("validation.tsv").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    assert v_pairs == [(t[4], t[5]) for t in trace], "validation.tsv mismatch"

    # 5. Verify words.tsv and counts
    w_rows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    assert len(w_rows) == 30, f"expected 30 words, got {len(w_rows)}"
    assert "".join(r["raw_decode"] for r in w_rows) == literal, "words.tsv raw_decode concatenation mismatch"
    n_strict = sum(int(r["strict_counted"]) for r in w_rows)
    n_abbr = sum(int(r["with_sender_abbrev"]) for r in w_rows)
    n_holes = len(w_rows) - n_strict
    assert (n_strict, n_abbr, len(w_rows), n_holes) == (22, 25, 30, 8), (n_strict, n_abbr, len(w_rows), n_holes)

    # 6. Verify gaps.tsv covers every non-strict word
    g_rows = list(csv.DictReader(read("gaps.tsv").splitlines(), delimiter="\t"))
    open_words = [r["reading"] for r in w_rows if r["strict_counted"] == "0"]
    gap_words = [r["reading"] for r in g_rows if r["scope"] == "046-0258b"]
    assert gap_words == open_words, (gap_words, open_words)

    # 7. Verify reading.md and translation.md
    rd_lines = [ln.strip() for ln in read("reading.md").splitlines() if ln.strip()]
    tr_lines = [ln.strip() for ln in read("translation.md").splitlines() if ln.strip()]
    assert rd_lines[0] == f"⟨{head}⟩" and rd_lines[-1] == f"⟨{tail}⟩"
    assert tr_lines[0] == f"⟨{head}⟩" and tr_lines[2] == f"⟨{tail}⟩"
    rd_words = [re.sub(r"[.,;:!?]+$", "", tok) for tok in rd_lines[1].split()]
    assert rd_words == [r["reading"] for r in w_rows], (rd_words, [r["reading"] for r in w_rows])
    assert "Раковс[...]" in rd_lines[1] and "Rakovs[...]" in tr_lines[1]

    # 8. Verify profile.json counts when present
    prof_path = ROOT / "profile.json"
    if prof_path.is_file():
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        assert len(out["texts"]) == 1
        t0 = out["texts"][0]
        assert (t0["cipher_words"], t0["holes"], t0["read_share"]) == (30, 8, round(22 / 30, 6))
        assert out["fraction_read"] == round(22 / 30, 6)
        assert "reading_review" not in t0

    # 9. Verify SHA256SUMS.txt when present
    sums_path = ROOT / "SHA256SUMS.txt"
    if check_checksums and sums_path.is_file():
        excluded = {"profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"}
        for ln in read("SHA256SUMS.txt").splitlines():
            if not ln.strip():
                continue
            exp_h, rel = ln.split("  ", 1)
            assert rel not in excluded, f"Excluded file present in SHA256SUMS.txt: {rel}"
            assert digest(rel) == exp_h, f"SHA-256 mismatch for {rel}"

    return {
        "slots": len(slots),
        "decoded_letters": sum(counts.values()),
        "total_cells": len(trace),
        "strict_words": n_strict,
        "with_sender_abbrev": n_abbr,
        "total_words": len(w_rows),
        "holes": n_holes,
        "literal": literal,
    }


def mechanical():
    key = load_key()
    _, _, slots = parse_transcription(key)
    trace, _ = decode_slots(key, slots)
    units = [(t[4], LATIN_ENC[t[5]] if t[5] != "?" else None) for t in trace]
    return [("046-0258b", [units])]


def reading():
    audit(check_checksums=False)
    rd_lines = [ln.strip() for ln in read("reading.md").splitlines() if ln.strip()]
    toks = [re.sub(r"[.,;:!?]+$", "", tok) for tok in rd_lines[1].split()]
    return {"046-0258b": " ".join(latin_word(tok) for tok in toks)}


def main():
    res = audit(check_checksums=True)
    print(
        f"REPLAY OK: berzin1921 (M316-046-0258b, cat. 12056) — "
        f"{res['slots']} slots, {res['decoded_letters']}/{res['total_cells']} decoded letters (0 misses), "
        f"{res['strict_words']}/{res['total_words']} strict words ({100 * res['strict_words'] / res['total_words']:.2f}%, "
        f"{res['holes']} holes; {res['with_sender_abbrev']}/{res['total_words']} with sender abbreviations)"
    )


if __name__ == "__main__":
    main()
