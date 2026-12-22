"""Adapter for docs/_replay.py: novoselov1920dec09 (Catalogue #11280)."""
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
            status = ps[2].strip() if len(ps) >= 3 else "confirmed"
            if len(ps) >= 2 and ps[1].strip() != "?" and status == "confirmed":
                key[ps[0].strip()] = ps[1].strip()
    return key


def extract_pairs():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    mode = meta["mode"]
    runs = [[]]
    raw_tokens = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s:
                continue
            if s.startswith("# CLEAR:"):
                if runs[-1]:
                    runs.append([])
                raw_tokens.append(("CLEAR", s))
                continue
            if s.startswith("#"):
                continue
            toks = s.split()
            runs[-1].extend(toks)
            for t in toks:
                raw_tokens.append(("TOK", t))
    runs = [r for r in runs if r]

    if mode in ("kaspij", "grid2d"):
        pairs = []
        runs_skips = meta.get("runs_skips", [[] for _ in runs])
        trim_00 = meta.get("trim_trailing_00", mode == "kaspij")
        for ri, r in enumerate(runs):
            st = "".join("".join(c if c.isdigit() else "?" for c in g) for g in r)
            if trim_00:
                while st.endswith("00"):
                    st = st[:-2]
            sk = set(runs_skips[ri] if ri < len(runs_skips) else [])
            st_c = "".join(ch for idx, ch in enumerate(st) if idx not in sk)
            for i in range(0, len(st_c) - 1, 2):
                pairs.append(st_c[i : i + 2])
        return pairs

    if mode == "burja":
        all_g = [g for r in runs for g in r]
        drop = set(meta.get("drop_group_indices", []))
        two_digit_set = set(meta.get("two_digit_groups", []))
        pieces = []
        for idx, g in enumerate(all_g):
            if idx in drop:
                continue
            if idx in two_digit_set:
                pieces.append("".join(c for c in g if c.isdigit()))
            else:
                pieces.append("".join(c if c.isdigit() else "?" for c in g))
        st = "".join(pieces)
        return [st[i : i + 2] for i in range(0, len(st) - 1, 2)]

    if mode == "klub_add":
        subs = [tuple(x) for x in meta["subtractors"]]
        phase = 0
        pairs = []
        for kind, tok in raw_tokens:
            if kind == "CLEAR":
                phase = 0
                continue
            if len(tok) == 6 and tok.isdigit():
                a, b, c = int(tok[0:2]), int(tok[2:4]), int(tok[4:6])
                s0, s1, s2 = subs[phase]
                if tok.endswith("3333"):
                    d0 = (a - s0) % 100
                    pairs.append(f"{d0:02d}")
                    phase = 0
                else:
                    for val, sv in ((a, s0), (b, s1), (c, s2)):
                        dv = (val - sv) % 100
                        pairs.append(f"{dv:02d}")
                    phase = 1 - phase
            else:
                phase = 0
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
