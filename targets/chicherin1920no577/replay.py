"""Adapter for docs/_replay.py: chicherin1920no577 (Catalogue #10634).

Verifies every Latin-transliterated Russian character and bracketed wireless
repair in reading.md character-for-character against the mechanical ROSSIA
columnar transposition decryption (width 17, 136 cells).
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
    skip_set = set(meta.get("skip_group_indices", []))
    merge_pairs = {int(k): int(v) for k, v in meta.get("merge_with_next", {}).items()}
    active = []
    i = 0
    while i < len(raw_groups):
        if i in skip_set:
            i += 1
            continue
        if i in merge_pairs:
            g_clean = re.sub(r"[^a-zA-Z?]", "", raw_groups[i]) + re.sub(r"[^a-zA-Z?]", "", raw_groups[i + 1])
            active.append(g_clean)
            i += 2
            continue
        active.append(raw_groups[i])
        i += 1

    alpha_groups = [g for g in active if not g.isdigit()]
    num_groups = [g for g in active if g.isdigit()]

    ins_before = meta.get("insert_masked_before_group")
    ins_count = int(meta.get("insert_masked_count", 1))
    overrides = meta.get("group_overrides", {})
    strict_5 = meta.get("strict_5_cells", False)
    tail_pad = int(meta.get("tail_pad_unknowns", 0))
    trim_to_len = meta.get("trim_to_length")

    norm = []
    for idx, g in enumerate(alpha_groups):
        if ins_before is not None and idx == ins_before:
            norm.append("?????" * ins_count)
        if str(idx) in overrides:
            norm.append(overrides[str(idx)])
            continue
        g2 = re.sub(r"[^a-z?]", "?", g.lower())
        if strict_5:
            g2 = g2[:5].ljust(5, "?")
        elif idx < len(alpha_groups) - 1 and len(g2) < 5:
            g2 = g2.ljust(5, "?")
        norm.append(g2)
    if ins_before is not None and ins_before == len(alpha_groups):
        norm.append("?????" * ins_count)
    stream = "".join(norm)
    if tail_pad > 0:
        stream += "?" * tail_pad
    if trim_to_len is not None:
        stream = stream[:int(trim_to_len)]
    return stream, num_groups, meta


def mechanical():
    stream, num_groups, meta = _build_stream()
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
    if num_groups:
        units.append(("inner_numeric_cipher_body", None))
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
