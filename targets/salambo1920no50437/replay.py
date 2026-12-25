"""Adapter for docs/_replay.py: salambo1920no50437 (Catalogue #12137).

Verifies every Latin-transliterated Russian character and bracketed wireless
repair in reading.md character-for-character against the mechanical SALAMBO
ragged columnar transposition decryption (Key 50, width 26, 437 cells).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _build_stream():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    raw_groups = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            raw_groups.extend(s.split())
    ins_before = meta.get("insert_masked_before_group")
    overrides = meta.get("group_overrides", {})
    norm = []
    for idx, g in enumerate(raw_groups):
        if ins_before is not None and idx == ins_before:
            norm.append("?????")
        if str(idx) in overrides:
            norm.append(overrides[str(idx)])
            continue
        g2 = re.sub(r"[^a-z?]", "?", g.lower())
        if idx < len(raw_groups) - 1 and len(g2) < 5:
            g2 = g2.ljust(5, "?")
        norm.append(g2)
    return "".join(norm), meta


def mechanical():
    stream, meta = _build_stream()
    p2w = meta["wire_block_for_each_plain_column_zero_based"]
    W = meta["width"]
    L = meta["length"]
    assert len(stream) == L, f"Stream length {len(stream)} != {L}"
    w2p = [0] * W
    for c, b in enumerate(p2w):
        w2p[b] = c
    q, rem = divmod(L, W)
    pos = 0
    cols = [""] * W
    for b in range(W):
        c = w2p[b]
        h = q + 1 if c < rem else q
        cols[c] = stream[pos : pos + h]
        pos += h
    units = []
    cell = 0
    for r in range(q + (1 if rem else 0)):
        cmax = rem if r == q else W
        for c in range(cmax):
            ch = cols[c][r]
            units.append((f"c{cell}", None if ch == "?" else ch))
            cell += 1
    return [("L01", [units])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out
