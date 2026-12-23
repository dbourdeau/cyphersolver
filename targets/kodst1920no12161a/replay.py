"""Adapter for docs/_replay.py: kodst1920no12161a (Catalogue #6845)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _enc(s: str) -> str:
    return s.replace("ł", "l").replace("Ł", "L")


def _load_key():
    confirmed = {}
    cuts = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            ps = line.rstrip("\n").split("\t")
            if not ps or ps[0].strip() in ("", "unit") or ps[0].startswith("#"):
                continue
            u = ps[0].strip()
            v = ps[1].strip() if len(ps) >= 2 else ""
            st = ps[2].strip() if len(ps) >= 3 else ""
            if st == "confirmed" and v and v != "?":
                if v.startswith("^") and v[1:].isdigit():
                    cuts[u] = int(v[1:])
                else:
                    confirmed[u] = v
    return confirmed, cuts


def extract_frame_units():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    toks = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            toks.extend(s.split())

    packing = meta.get("packing", "4digit")
    out_units = []
    for seg_info in meta["segments"]:
        perm = [int(x) for x in seg_info["perm"]]
        rseg = toks[seg_info["token_start"] : seg_info["token_end"]]
        if packing == "5digit":
            norm_seg = [("?" + g if len(g) == 4 and "?" not in g and gi < len(rseg) - 1 else g) for gi, g in enumerate(rseg)]
            stream = "".join(norm_seg)
            r4 = [stream[i : i + 4] for i in range(0, len(stream) - 3, 4)]
        else:
            r4 = rseg
        for cu in r4:
            if "?" in cu or len(cu) != 4:
                mu = "".join("?" if (not c.isdigit()) else str(perm[int(c)]) for c in cu)
            else:
                mu = "".join(str(perm[int(c)]) for c in cu)
            out_units.append(mu)
    return out_units


def mechanical():
    confirmed, cuts = _load_key()
    units = extract_frame_units()
    mech = []
    i = 0
    while i < len(units):
        u = units[i]
        if "?" in u or len(u) != 4:
            mech.append((u, None))
            i += 1
            continue
        v = confirmed.get(u, "")
        if i + 1 < len(units) and "?" not in units[i + 1] and units[i + 1] in cuts:
            u2 = units[i + 1]
            cut_n = cuts[u2]
            if v and any(c.isalpha() for c in v):
                mech.append((f"{u}+{u2}", _enc(v[:cut_n])))
            else:
                mech.append((f"{u}+{u2}", None))
            i += 2
            continue
        if v and any(c.isalpha() for c in v):
            mech.append((u, _enc(v)))
        elif v and not any(c.isalpha() for c in v):
            i += 1
            continue
        else:
            mech.append((u, None))
        i += 1
    return [("L01", [mech])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = _enc(m.group(2).strip())
    return out
