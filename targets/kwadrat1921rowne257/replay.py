"""Adapter for docs/_replay.py: kwadrat1921rowne257 (Catalogue #8526)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "xz", "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "xh", "ц": "xc", "ч": "xk", "ш": "xs", "щ": "xq",
    "ъ": "q", "ы": "xw", "ь": "q", "э": "xe", "ю": "xu", "я": "xa",
}


def _enc(s):
    return "".join(_CYR_TO_LAT.get(ch.lower(), ch) for ch in s)


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            ps = line.rstrip("\n").split("\t")
            if not ps or ps[0].strip() in ("", "pair", "token") or ps[0].startswith("#"):
                continue
            if len(ps) >= 2 and ps[1].strip() != "?":
                key[ps[0].strip()] = ps[1].strip()
    return key


def extract_pairs():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    mode = meta["mode"]
    runs = [[]]
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s:
                continue
            if s.startswith("# CLEAR:"):
                if runs[-1]:
                    runs.append([])
                continue
            if s.startswith("#"):
                continue
            runs[-1].extend(s.split())
    runs = [r for r in runs if r]

    if mode == "burja":
        all_g = [g for r in runs for g in r]
        drop = set(meta.get("drop_group_indices", []))
        kept = [g for idx, g in enumerate(all_g) if idx not in drop]
        st = "".join("".join(c if c.isdigit() else "?" for c in g) for g in kept)
        return [st[i : i + 2] for i in range(0, len(st) - 1, 2)]

    if mode == "kaspij":
        pairs = []
        runs_skips = meta.get("runs_skips", [[] for _ in runs])
        for ri, r in enumerate(runs):
            r_use = list(r)
            if ri == 1 and meta.get("drop_run2_first_dup") and len(r_use) > 2 and r_use[1] == "60990":
                r_use.pop(1)
            if ri == 1 and meta.get("pad_run2_7199"):
                r_use = ["?7199" if x == "7199" else x for x in r_use]
            st = "".join("".join(c if c.isdigit() else "?" for c in g) for g in r_use)
            while st.endswith("00"):
                st = st[:-2]
            sk = set(runs_skips[ri] if ri < len(runs_skips) else [])
            st_c = "".join(ch for idx, ch in enumerate(st) if idx not in sk)
            for i in range(0, len(st_c) - 1, 2):
                pairs.append(st_c[i : i + 2])
        return pairs

    if mode == "kwadrat":
        pairs = []
        for r in runs:
            for tok in r:
                if tok.startswith("(") and tok.endswith(")"):
                    continue
                d = "540649" if tok == "5408649" else "".join(c if c.isdigit() else "?" for c in tok)
                if len(d) == 6 and "?" not in d:
                    a, b, c, d_, e, f = [int(x) for x in d]
                    pairs.append(f"{(b - a) % 10}{(c - f) % 10}")
                    pairs.append(f"{(d_ - a) % 10}{(e - f) % 10}")
                else:
                    pairs.extend(["??", "??"])
        return pairs
    raise ValueError(mode)


def mechanical():
    key = _load_key()
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    mode = meta["mode"]
    pairs = extract_pairs()
    units = []
    i = 0
    while i < len(pairs):
        p = pairs[i]
        if mode == "kaspij" and p == "14" and i + 1 < len(pairs) and pairs[i + 1] == "20":
            units.append(("14+20", "."))
            i += 2
            continue
        if mode == "kwadrat" and p == "98":
            units.append(("98", "."))
            i += 1
            continue
        if "?" in p or p not in key or key[p].isdigit():
            units.append((p, None))
        else:
            units.append((p, _enc(key[p])))
        i += 1
    return [("L01", [units])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = _enc(m.group(2).strip())
    return out
