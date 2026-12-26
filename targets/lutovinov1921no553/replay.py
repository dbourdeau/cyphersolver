"""Adapter for docs/_replay.py: lutovinov1921no553 (Catalogue #9043).

Verifies every Latin letter and bracketed single-digit repair in reading.md
character-for-character against the mechanical SWET decryption (frozen
swet1921_latin/key.tsv + 25-column Order 049a).
"""
import collections
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0].strip() in ("", "pair") or parts[0].startswith("#"):
                continue
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    groups = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            groups.extend(s.split())

    fr = meta["framing"]
    skip = {fr["opener_group_index"]} | set(fr["counter_group_indices"]) | set(fr["drop_duplicate_group_indices"])
    ins_counts = collections.Counter(fr.get("insert_masked_group_before_raw_indices", []))
    reps = fr.get("replace_raw_groups", {})
    body = []
    for idx, g in enumerate(groups):
        for _ in range(ins_counts[idx]):
            body.append("?????")
        if str(idx) in reps:
            g = reps[str(idx)]
        if idx in skip:
            continue
        g_clean = re.sub(r"[^0-9]", "?", g).ljust(5, "?")[:5]
        body.append(g_clean)

    early_set = set(fr["early_indicator_body_groups_zero_based"])
    d_idx = fr["early_indicator_digit_index"]
    late_set = set(fr["late_indicator_body_groups_zero_based"])

    chunks = []
    for i, g in enumerate(body):
        if i in early_set:
            chunks.append(g[:d_idx] + g[d_idx + 1 :])
        elif i in late_set:
            continue
        else:
            chunks.append(g)

    stream = "".join(chunks)
    fill = fr["terminal_zero_fill"]
    if fill > 0:
        stream = stream[:-fill]

    w = meta["width"]
    n = len(stream)
    row = ["?"] * n
    pos = 0
    for col in meta["wire_block_to_grid_col_zero_based"]:
        for idx in range(col, n, w):
            row[idx] = stream[pos]
            pos += 1

    units = []
    for i in range(0, n, 2):
        p = row[i] + row[i + 1]
        if "?" in p:
            units.append((p, None))
            continue
        val = key.get(p, "?")
        if val == "?":
            units.append((p, None))
        elif val == ".":
            units.append((p, "."))
        else:
            units.append((p, val.lower()))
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
