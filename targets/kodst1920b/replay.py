"""Key replay for kodst1920b (113 Polish General Staff Kod St I dispatches, Batches 69-77).

    python3 docs/_replay.py kodst1920b --check
    python3 targets/kodst1920b/replay.py
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ('6256', '6257', '6259', '6266', '6269', '6271', '6288', '6291', '6292', '6293', '6294', '6296', '6299', '6300', '6301', '6319', '6320', '6321', '6362', '6373', '6374', '6379', '6380', '6382', '6383', '6384', '6392', '6404', '6413', '6414', '6415', '6416', '6421', '6422', '6424', '6430', '6431', '6436', '6438', '6440', '6441', '6468', '6469', '6470', '6475', '6498', '6499', '6502', '6506', '6507', '6513', '6514', '6552', '6556', '6561', '6562', '6564', '6565', '6574', '6575', '6577', '6582', '6586', '6589', '6648', '6650', '6663', '6664', '6667', '6688', '6689', '6726', '6727', '6728', '6729', '6734', '6735', '6737', '6738', '6740', '6741', '6746', '6748', '6755', '6790', '6791', '6792', '6793', '6794', '6797', '6803', '6805', '6810', '6837', '6838', '6840', '6842', '6845', '6848', '7007', '7018', '7023', '7026', '7027', '7028', '7031', '7040', '7055', '7059', '7062', '7164', '7165', '7167')
DIVIDED = False
POLYPHONY = {}
DISPUTED = {"9588", "1016", "5763", "4683"}
SOURCES = {"key": "key.tsv, sheet_keys.tsv", "transcription": "texts/<doc>_sheet.txt", "reading": "texts/<doc>_reading.md"}


def _read(name):
    return open(os.path.join(HERE, name), encoding="utf-8").read().replace("\r", "")


def _enc(s):
    return s.replace("ł", "l").replace("Ł", "L")


def _load_key():
    confirmed = {}
    cuts = {}
    rows = [l.split("\t") for l in _read("key.tsv").split("\n") if l.strip() and not l.startswith("#")]
    hdr = rows[0]
    u_i = hdr.index("unit")
    v_i = hdr.index("value")
    g_i = hdr.index("grade")
    for r in rows[1:]:
        if len(r) <= max(u_i, v_i, g_i):
            continue
        u, v, g = r[u_i].strip(), r[v_i].strip(), r[g_i].strip()
        if u in DISPUTED or g not in ("A", "B") or not v or v == "?":
            continue
        if v.startswith("^") and v[1:].isdigit():
            cuts[u] = int(v[1:])
        else:
            confirmed[u] = v
    return confirmed, cuts


def _lasry_overlay():
    """Values of George Lasry (ww1ciphers, 30 Dec 2026) verified in lasry_verification.tsv, applied to their doc only."""
    path = os.path.join(HERE, "lasry_verification.tsv")
    out = {}
    if not os.path.exists(path):
        return out
    rows = [l.split("\t") for l in _read("lasry_verification.tsv").split("\n") if l.strip() and not l.startswith("#")]
    hdr = rows[0]
    for r in rows[1:]:
        d = dict(zip(hdr, r))
        if d["verdict"] in ("key", "consistency"):
            out.setdefault(d["doc"], {})[d["frame_unit"]] = d["his_value"]
    return out


def _sheet_segments():
    rows = [l.split("\t") for l in _read("sheet_keys.tsv").split("\n") if l.strip() and not l.startswith("#")]
    hdr = rows[0]
    by_doc = {}
    for r in rows[1:]:
        d = dict(zip(hdr, r))
        base = d["doc"].split(".")[0]
        by_doc.setdefault(base, []).append(d)
    return by_doc


def _extract_units(doc, segs):
    toks = []
    for ln in _read(f"texts/{doc}_sheet.txt").split("\n"):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    out_units = []
    for seg in segs:
        perm = [int(x) for x in seg["tau"]]
        ts, te = int(seg["token_start"]), int(seg["token_end"])
        rseg = toks[ts:te]
        if seg["packing"] == "5digit":
            norm_seg = [("?" + g if len(g) == 4 and "?" not in g and gi < len(rseg) - 1 else g) for gi, g in enumerate(rseg)]
            stream = "".join(norm_seg)
            r4 = [stream[i : i + 4] for i in range(0, len(stream) - 3, 4)]
        else:
            r4 = [g for g in rseg if len(g) == 4]
        for cu in r4:
            if "?" in cu or not cu.isdigit():
                mu = "".join("?" if (not c.isdigit()) else str(perm[int(c)]) for c in cu)
            else:
                mu = "".join(str(perm[int(c)]) for c in cu)
            out_units.append(mu)
    return out_units


def mechanical():
    base, cuts = _load_key()
    overlay = _lasry_overlay()
    by_doc = _sheet_segments()
    out = []
    for doc in DOCS:
        confirmed = dict(base, **overlay.get(doc, {}))
        units = _extract_units(doc, by_doc[doc])
        mech = []
        i = 0
        while i < len(units):
            u = units[i]
            if "?" in u:
                mech.append((u, None))
                i += 1
                continue
            v = confirmed.get(u, "")
            if i + 1 < len(units) and units[i + 1] in cuts:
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
        out.append((doc, [mech]))
    return out


def reading_text(doc):
    t = _read(f"texts/{doc}_reading.md")
    m = re.search(r"^## Reading[^\n]*\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    return m.group(1).strip()


def reading():
    return {doc: _enc(reading_text(doc)) for doc in DOCS}


def count(text):
    holes = words = 0
    in_br = False
    for tok in text.split():
        has_open = "[" in tok
        has_close = "]" in tok
        if has_open or in_br:
            holes += 1
        else:
            words += len(re.findall(r"[^\W\d_]+", tok))
        if has_open and not has_close:
            in_br = True
        elif has_close:
            in_br = False
    return words + holes, holes


def check():
    bad = []
    for l in _read("SHA256SUMS.txt").split("\n"):
        if not l.strip():
            continue
        h, name = l.split(None, 1)
        got = hashlib.sha256(_read(name).encode("utf-8")).hexdigest()
        if got != h:
            bad.append(f"hash differs: {name}")
    prof = json.loads(_read("profile.json"))
    texts = {t["doc"]: t for t in prof["outcome"]["texts"]}
    tw = th = 0
    for doc in DOCS:
        w, h = count(reading_text(doc))
        tw += w
        th += h
        t = texts[doc]
        if (t["cipher_words"], t["holes"]) != (w, h) or abs(t["read_share"] - round((w - h) / w, 3)) > 0.0005:
            bad.append(f"{doc}: counts differ from profile.json")
    fr = round((tw - th) / tw, 3)
    if abs(prof["outcome"]["fraction_read"] - fr) > 0.0005:
        bad.append(f"fraction_read {prof['outcome']['fraction_read']} != {fr}")
    print(f"all {len(DOCS)} sheets: {tw - th} / {tw} exact ({fr}), holes={th}")
    for b in bad:
        print("PROBLEM:", b)
    print("result:", "ok" if not bad else f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(check())
