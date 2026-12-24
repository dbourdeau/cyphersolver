"""Adapter for docs/_replay.py: zarkh1921no618 (Catalogue #6343).

Bilingual single-grid SWET dispatch (22-column Order 098, 520 payload digits = 260 pairs):
- L01 (pairs 0..126): Russian half decoded with frozen swet1921/key.tsv, mapped through an
  exact prefix-free 1-to-1 reversible Latin encoding over {a..z}\{j,v,y}.
- L02 (pairs 127..259): German half decoded with frozen targets/swet1921_latin/key.tsv.
"""
import collections
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "latin_key": "../swet1921_latin/key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}
GERMAN_START_PAIR = 127

_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "xz", "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "xh", "ц": "xc", "ч": "xk", "ш": "xs", "щ": "xq",
    "ъ": "q", "ы": "xw", "ь": "q", "э": "xe", "ю": "xu", "я": "xa",
}


def _encode_rev(s):
    return "".join(_CYR_TO_LAT.get(ch.lower(), ch) for ch in s)


def _load_key(path):
    key = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0].strip() in ("", "pair") or parts[0].startswith("#"):
                continue
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key_cyr = _load_key(os.path.join(HERE, SOURCES["key"]))
    key_lat = _load_key(os.path.join(HERE, "..", "swet1921_latin", "key.tsv"))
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
        g_clean = "".join(ch if ch.isdigit() else "?" for ch in g).ljust(5, "?")[:5]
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

    units_cyr = []
    units_lat = []
    for pair_idx, i in enumerate(range(0, n, 2)):
        p = row[i] + row[i + 1]
        if pair_idx < GERMAN_START_PAIR:
            if "?" in p:
                units_cyr.append((p, None))
                continue
            val = key_cyr.get(p, "?")
            if val in ("?", ".", "\""):
                if val in (".", "\""):
                    units_cyr.append((p, val))
                else:
                    units_cyr.append((p, None))
            else:
                units_cyr.append((p, _encode_rev(val)))
        else:
            if "?" in p:
                units_lat.append((p, None))
                continue
            val = key_lat.get(p, "?")
            if val == "?":
                units_lat.append((p, None))
            elif val == ".":
                units_lat.append((p, "."))
            else:
                units_lat.append((p, val.lower()))
    return [("L01", [units_cyr]), ("L02", [units_lat])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                label, text = m.group(1), m.group(2).strip()
                out[label] = _encode_rev(text) if label == "L01" else text
    return out
