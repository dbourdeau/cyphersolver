"""glaz1920 (First Cavalry Army numerical cipher 'Głaz' № 51, Cat. 7068, 23 June 1920).
Contemporary Polish Cipher Bureau translation: CAW-WBH I.301.8.639/4 p. 81 (28 June 1920, Rupniewski).
Run directly to verify Cat. 7068, both strict (48=ы: 16/35) and merged (48=ы/и/й: 24/35) counts,
profile.json sync, and SHA256SUMS.txt, or with --write to regenerate derived projections.
Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for docs/_replay.py.
"""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).absolute().parent
DIVIDED = False
SOURCES = {
    "key": "key.tsv and key.json",
    "transcription": "texts/7068/cipher.txt",
    "reading": "texts/7068/division.tsv -> texts/7068/ru.txt",
}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def norm_ru(s):
    return s.lower().replace("ё", "е").replace("і", "и").replace("й", "и").replace("ъ", "ь")


def load_key_table():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(rows) == 100, len(rows)
    prim = {}
    all_vals = {}
    for idx, r in enumerate(rows):
        assert int(r["cell"]) == idx, (idx, r)
        c = f"{idx:02d}"
        prim[c] = r["primary"]
        all_vals[c] = [v for v in r["all_bureau_values"].split("|") if v]
    return prim, all_vals


PRIMARY, ALL_VALS = load_key_table()
KEY = json.loads(read("key.json"))

# Bijective 2-letter Latin encoding for Russian letters (avoids i/j and u/v folding collisions in _replay.py)
ALPHA = sorted({ch for vs in ALL_VALS.values() for v in vs for ch in norm_ru(v) if ch.isalpha()})
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA)
}


def transport(s):
    out = []
    for ch in norm_ru(s):
        if ch == "?":
            out.append("#")
        elif ch in LATIN_ENC:
            out.append(LATIN_ENC[ch])
    return "".join(out)


# Declared polyphony: cell 48 is inked 'ы' on both Bureau sheets (631/2 p.32, 631/5 p.47)
# and used by the encoder for ы, и, and й throughout Cat. 7068.
POLYPHONY = {}
for _c, _vs in ALL_VALS.items():
    _p = PRIMARY[_c]
    if not _p:
        continue
    _tp = transport(_p)
    _alts = [transport(_v) for _v in _vs if _v != _p and len(transport(_v)) == len(_tp)]
    if _alts:
        POLYPHONY[f"c{_c}"] = _alts


def raw_runs(rel_path):
    """Parse cipher.txt into contiguous numeric runs separated by clear-text comments."""
    runs = []
    cur = []
    for line in read(rel_path).splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            if cur:
                runs.append(cur)
                cur = []
            continue
        cur.extend(s.split())
    if cur:
        runs.append(cur)
    return runs


def decode_7068():
    """Decode all 90 numeric groups of Cat. 7068 across the 6 clear-delimited runs."""
    spec = KEY["wires"]["7068"]
    runs = raw_runs("texts/7068/cipher.txt")
    assert len(runs) == 6, len(runs)
    assert sum(len(r) for r in runs) == spec["total_tokens"]

    # Map each run to its exact digit stream and phase, matching key.json
    run_specs = [
        ("Run0", runs[0], 0, 4, None),   # 20 digits: 8 letter pairs + 00 00 zero pad
        ("Run1", runs[1], 1, 0, None),   # 59 digits (starts with 4-digit 2612 -> 1 dropped leading digit, ph=1 -> 29 pairs)
        ("Run2", runs[2], 0, 0, None),   # 30 digits -> 15 pairs
        ("Run3", runs[3], 0, 0, None),   # 60 digits -> 30 pairs
        ("Run4", runs[4], 0, 1, None),   # 135 digits -> 67 pairs + 1 trailing '0' pad before clear zpt
        ("Run5", runs[5], 0, 0, 120),    # 145 digits: 60 pairs (120 digits) up to '29', then unshown 1-digit drop '3' at digit 120 (inside 34427), then 12 pairs (44 + 27 + 10 pairs = 12 pairs -> 'я' + 'безпрестанн')
    ]

    trace = []
    pos = 0
    g_global = 0
    for rid, gl, phase, trail_pad, slip_idx in run_specs:
        # Track digit -> (global_group_idx, group_str)
        dig_src = []
        for g in gl:
            g_global += 1
            for ch in g:
                dig_src.append((g_global, g, ch))
        digits = "".join(x[2] for x in dig_src)
        eff_end = len(digits) - trail_pad

        pairs = []
        if slip_idx is None:
            for i in range(phase, eff_end - 1, 2):
                pairs.append((rid, phase, dig_src[i][0], dig_src[i][1], digits[i:i+2]))
        else:
            # Run5a before unshown 1-digit drop '3' at index 120 (inside 34427)
            for i in range(phase, slip_idx, 2):
                pairs.append(("Run5a", 0, dig_src[i][0], dig_src[i][1], digits[i:i+2]))
            # Skip single dropped digit '3' at slip_idx (120); remaining 24 digits = 12 pairs (44 + 27 12 ... 13)
            assert digits[slip_idx] == "3", digits[slip_idx-2:slip_idx+4]
            for i in range(slip_idx + 1, eff_end - 1, 2):
                sub_r = "Run5a" if i == slip_idx + 1 else "Run5b"
                pairs.append((sub_r, 1, dig_src[i][0], dig_src[i][1], digits[i:i+2]))

        for sub_r, ph, g_idx, g_str, cell in pairs:
            pos += 1
            val_strict = PRIMARY.get(cell, "")
            val_merged = "и" if cell == "48" else val_strict
            trace.append({
                "pos": pos,
                "run": sub_r,
                "phase": ph,
                "group_idx": g_idx,
                "group": g_str,
                "cell": cell,
                "val_token": f"c{cell}",
                "output_strict": val_strict or "?",
                "output_merged": val_merged or "?",
            })
    return trace


def state_of(counts):
    strict_merged = counts["cipher_words"] - counts["holes"]
    if strict_merged * 5 < counts["cipher_words"] * 3:
        return "decoded, not read"
    if counts["read_share"] >= 0.95:
        return "read"
    return "read in part"


def project(rel_path, content, write):
    if write:
        (ROOT / rel_path).write_bytes(content.encode("utf-8"))
    else:
        assert read(rel_path) == content, f"Mismatch in {rel_path}"


def audit(write=False):
    trace = decode_7068()
    literal_strict = "".join(t["output_strict"] for t in trace)
    project("texts/7068/literal.txt", literal_strict + "\n", write)

    pair_lines = ["pos\trun\tphase\tgroup_idx\tgroup\tcell\toutput_strict_48y\toutput_merged_48i"]
    val_lines = [
        "# model: ru-caw",
        "# source: Cat. 7068 (CAW-WBH I.301.8.628/4 pp. 91-92) under Bureau Głaz table (631/2 p. 32, 631/5 p. 47); single-value projection c48=и (majority of encoder 48=ы/и/й in 7068; strict c48=ы scores -3.755, z=7.1 random keys / z=0.4 shuffled refit)",
    ]
    for t in trace:
        pair_lines.append(
            f"{t['pos']}\t{t['run']}\t{t['phase']}\t{t['group_idx']}\t{t['group']}\t{t['cell']}\t{t['output_strict']}\t{t['output_merged']}"
        )
        val_lines.append(f"{t['val_token']}\t{t['output_merged']}")
    project("texts/7068/pairs.tsv", "\n".join(pair_lines) + "\n", write)

    div_rows = list(csv.DictReader(read("texts/7068/division.tsv").splitlines(), delimiter="\t"))
    assert "".join(r["mechanical"] for r in div_rows) == literal_strict, "Division mismatch in 7068"

    ru_lines = [l for l in read("texts/7068/ru.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    en_lines = [l for l in read("texts/7068/en.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    assert ru_lines[0] == en_lines[0] and ru_lines[-1] == en_lines[-1]
    ru_body = "\n".join(ru_lines[1:-1]).strip()
    en_body = "\n".join(en_lines[1:-1]).strip()
    expected_ru = " ".join(r["reading"] for r in div_rows)
    assert ru_body == expected_ru, f"ru.txt mismatch:\nGOT: {ru_body}\nEXP: {expected_ru}"
    assert not re.search(r"[А-Яа-яЁё]", en_body), "Untranslated Cyrillic in texts/7068/en.txt"
    for marker in ("[…]", "[?"):
        assert ru_body.count(marker) == en_body.count(marker), (marker, ru_body.count(marker), en_body.count(marker))

    idx = 0
    n_words = n_strict = n_poly48 = n_holes = wno = 0
    words_ledger = ["doc\tword_no\tcells\tmechanical_strict_48y\tkind\treading"]
    for r in div_rows:
        nc = int(r["cells"])
        chunk = trace[idx:idx + nc]
        idx += nc
        kind = r["kind"]
        mech = r["mechanical"]
        disp = r["reading"]
        assert kind in ("literal", "poly48", "hole", "clear"), r
        if kind == "clear":
            assert nc == 0 and mech == ""
            continue
        assert "".join(t["output_strict"] for t in chunk) == mech, r
        target_norm = "".join(c for c in norm_ru(disp) if c.isalpha())
        if kind == "literal":
            assert "?" not in mech and "[" not in disp, r
            assert norm_ru(mech) == target_norm, (disp, mech, target_norm)
            n_words += 1
            n_strict += 1
            wno += 1
            words_ledger.append(f"7068\t{wno}\t{nc}\t{mech}\tliteral\t{disp}")
        elif kind == "poly48":
            assert "?" not in mech and "[" not in disp, r
            assert any(t["cell"] == "48" for t in chunk), r
            poss = [""]
            for t in chunk:
                vs = [norm_ru(v) for v in ALL_VALS[t["cell"]]]
                poss = [a + b for a in poss for b in vs]
            assert target_norm in poss, (disp, target_norm, poss[:10])
            n_words += 1
            n_poly48 += 1
            wno += 1
            words_ledger.append(f"7068\t{wno}\t{nc}\t{mech}\tpoly48\t{disp}")
        elif kind == "hole":
            assert disp.startswith("["), r
            n_words += 1
            n_holes += 1
            wno += 1
            words_ledger.append(f"7068\t{wno}\t{nc}\t{mech}\thole\t{disp}")
    assert idx == len(trace), (idx, len(trace))

    assert (n_words, n_strict, n_poly48, n_holes) == (35, 16, 8, 11), (n_words, n_strict, n_poly48, n_holes)
    share_merged = round((n_strict + n_poly48) / n_words, 6)
    share_strict = round(n_strict / n_words, 6)

    spec = KEY["wires"]["7068"]
    cat_lines = [
        "doc\tcatalogue\tshelfmark\tdate\troute\tindicator\tgroups\twords\tholes_merged_48\tread_share_merged_48\tstrict_48y_words\tread_share_strict_48y\tstate",
        f"7068\t{spec['catalogue']}\t{spec['shelfmark']}\t{spec['iso_date']}\t{spec['route']}\t{spec['indicator']}\t{spec['total_tokens']}\t{n_words}\t{n_holes}\t{share_merged}\t{n_strict}\t{share_strict}\tread in part",
    ]
    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    counts = {
        "7068": {
            "cipher_words": n_words,
            "strict_48y": n_strict,
            "poly48": n_poly48,
            "holes": n_holes,
            "read_share": share_merged,
            "read_share_strict_48y": share_strict,
        }
    }

    if not write:
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        assert [t["doc"] for t in out["texts"]] == ["7068"]
        t0 = out["texts"][0]
        assert (t0["cipher_words"], t0["holes"], t0["read_share"]) == (n_words, n_holes, share_merged)
        assert out["fraction_read"] == share_merged
        if (ROOT / "SHA256SUMS.txt").exists():
            for line in read("SHA256SUMS.txt").splitlines():
                if not line.strip():
                    continue
                h, rel = line.split("  ", 1)
                assert rel not in ("profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"), rel
                assert digest(rel) == h, f"SHA256 mismatch for {rel}"
    return counts


def mechanical():
    """Return [(label, [word, ...])] for docs/_replay.py using bijective Latin transport."""
    trace = decode_7068()
    div_rows = list(csv.DictReader(read("texts/7068/division.tsv").splitlines(), delimiter="\t"))
    words = []
    idx = 0
    for r in div_rows:
        nc = int(r["cells"])
        if r["kind"] == "clear":
            continue
        chunk = trace[idx:idx + nc]
        idx += nc
        w = []
        for t in chunk:
            val = None if t["output_strict"] == "?" else transport(t["output_strict"])
            w.append((t["val_token"], val))
        words.append(w)
    return [("7068", words)]


def reading():
    """Return {label: text} for docs/_replay.py using bijective Latin transport."""
    div_rows = list(csv.DictReader(read("texts/7068/division.tsv").splitlines(), delimiter="\t"))
    words_out = []
    for r in div_rows:
        if r["kind"] == "clear":
            continue
        if r["kind"] in ("literal", "poly48"):
            letters = transport("".join(c for c in r["reading"] if c.isalpha()))
            words_out.append(letters)
        else:
            mech = r["mechanical"]
            parts = ["#" if ch == "?" else "#" * len(transport(ch)) for ch in mech]
            words_out.append("[" + "".join(parts) + "]")
    return {"7068": " ".join(words_out)}


if __name__ == "__main__":
    counts = audit(write="--write" in sys.argv)
    c = counts["7068"]
    print(
        f"7068: {c['strict_48y'] + c['poly48']}/{c['cipher_words']} merged 48=ы/и/й "
        f"({100*c['read_share']:.2f}%, {c['holes']} holes); "
        f"{c['strict_48y']}/{c['cipher_words']} strict 48=ы ({100*c['read_share_strict_48y']:.2f}%) -> {state_of(c)}"
    )
