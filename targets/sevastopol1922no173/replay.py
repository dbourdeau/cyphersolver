"""sevastopol1922no173 (Catalogue 6961, CAW-WBH I.301.8.654/6 p. 98, 7 Feb 1922).
Key found by the Cyphersolver maintainers' hunt of 23 December 2026 (wbh_x3, replayed in wbh_x4)
from the Polish Cipher Bureau's gloss on 654/6 p. 117 plus 7 context-supplied values.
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
    "key": "key.tsv and key.json",
    "transcription": "texts/6961/cipher.txt",
    "reading": "texts/6961/division.tsv -> ru.txt",
}

ODD_SEQ = [10 * t + u for t in range(1, 10) for u in (1, 3, 5, 7, 9)]
EVEN_SEQ = [10 * t + u for t in range(1, 10) for u in (2, 4, 6, 8)]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def norm_ru(s):
    return s.lower().replace("ё", "е").replace("э", "е").replace("й", "и").replace("ъ", "ь")


def load_key_table():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(rows) == 81, len(rows)
    tbl = {}
    srcs = {}
    for r in rows:
        code = int(r["base_code"])
        if r["value"]:
            tbl[code] = r["value"]
        srcs[code] = r["source"]
    return tbl, srcs


TABLE, SOURCES_MAP = load_key_table()
KEY = json.loads(read("key.json"))
SHIFTS5 = KEY["shifts_5col"]

ALPHA = sorted({v for v in TABLE.values()})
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


def parity_shift(code, shift):
    seq = ODD_SEQ if code % 2 == 1 else EVEN_SEQ
    return seq[(seq.index(code) - shift) % len(seq)]


def parity_unshift(base, shift):
    seq = ODD_SEQ if base % 2 == 1 else EVEN_SEQ
    return seq[(seq.index(base) + shift) % len(seq)]


def raw_tokens(rel_path):
    toks = []
    for line in read(rel_path).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        toks.extend(line.split())
    return toks


def decode_6961():
    grps = raw_tokens("texts/6961/cipher.txt")
    spec = KEY["wires"]["6961"]
    assert len(grps) == spec["total_groups"], (len(grps), spec["total_groups"])
    assert grps[0] == spec["indicator"], grps[0]
    body = "".join(grps[1:])
    assert len(body) == 335 and body[-1] == spec["trailing_digit"]

    trace = []
    for idx in range(167):
        raw_pair = int(body[2 * idx:2 * idx + 2])
        col = idx % 5
        shift = SHIFTS5[col]
        base = parity_shift(raw_pair, shift)
        assert parity_unshift(base, shift) == raw_pair
        val = TABLE.get(base, "?")
        src = SOURCES_MAP[base]
        trace.append({
            "pos": idx + 1,
            "col": col,
            "shift": shift,
            "raw_pair": f"{raw_pair:02d}",
            "base_code": f"{base:02d}",
            "val_token": f"b{base:02d}",
            "source": src,
            "output": val,
        })
    return trace


def project(rel_path, content, write):
    if write:
        (ROOT / rel_path).write_bytes(content.encode("utf-8"))
    else:
        assert read(rel_path) == content, f"Mismatch in {rel_path}"


def audit(write=False):
    trace = decode_6961()
    literal = "".join(t["output"] for t in trace)
    project("texts/6961/literal.txt", literal + "\n", write)

    pair_lines = ["pos\tcol\tshift\traw_pair\tbase_code\tsource\toutput"]
    val_lines = [
        "# model: ru-caw",
        "# source: Cat. 6961 (CAW 654/6 p. 98), de-shifted odd/even base code -> Cyrillic letter (digits and unmapped codes omitted)",
    ]
    for t in trace:
        pair_lines.append(f"{t['pos']}\t{t['col']}\t{t['shift']}\t{t['raw_pair']}\t{t['base_code']}\t{t['source']}\t{t['output']}")
        if t["output"] != "?" and not t["output"].isdigit():
            val_lines.append(f"{t['val_token']}\t{t['output']}")
        elif t["output"] == "?":
            val_lines.append(f"{t['val_token']}\t?")
    project("texts/6961/pairs.tsv", "\n".join(pair_lines) + "\n", write)

    div_rows = list(csv.DictReader(read("texts/6961/division.tsv").splitlines(), delimiter="\t"))
    assert "".join(r["mechanical"] for r in div_rows) == literal, "Division mismatch in 6961"

    ru_lines = [l for l in read("texts/6961/ru.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    en_lines = [l for l in read("texts/6961/en.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    assert ru_lines[0] == en_lines[0] and ru_lines[-1] == en_lines[-1]
    ru_body = "\n".join(ru_lines[1:-1]).strip()
    en_body = "\n".join(en_lines[1:-1]).strip()
    assert ru_body == " ".join(r["reading"] for r in div_rows)
    assert not re.search(r"[А-Яа-яЁё]", en_body)
    for marker in ("[…]", "[?"):
        assert ru_body.count(marker) == en_body.count(marker), (marker, ru_body.count(marker), en_body.count(marker))

    words_ledger = ["doc\tword_no\tpairs\tmechanical\tkind\treading\tuses_wbh_x3"]
    idx = 0
    n_words = n_holes = n_bureau_only = 0
    for wno, r in enumerate(div_rows, 1):
        npairs = int(r["pairs"])
        chunk = trace[idx:idx + npairs]
        idx += npairs
        mech = r["mechanical"]
        disp = r["reading"]
        kind = r["kind"]
        assert "".join(t["output"] for t in chunk) == mech
        uses_x3 = any(t["source"] == "wbh_x3_hunt_2026_12_23" for t in chunk)
        if kind == "literal":
            assert "?" not in mech and "[" not in disp
            assert norm_ru("".join(c for c in disp if c.isalnum())) == norm_ru(mech), (disp, mech)
            n_words += 1
            if not uses_x3:
                n_bureau_only += 1
        elif kind == "hole":
            assert disp.startswith("[")
            n_words += 1
            n_holes += 1
        else:
            raise AssertionError(kind)
        words_ledger.append(f"6961\t{wno}\t{npairs}\t{mech}\t{kind}\t{disp}\t{int(uses_x3)}")
    assert idx == len(trace)
    assert (n_words - n_holes, n_words, n_bureau_only) == (23, 34, 10), (n_words - n_holes, n_words, n_bureau_only)

    share = round((n_words - n_holes) / n_words, 6)
    cat_lines = [
        "doc\tcatalogue\tshelfmark\tdate\troute\tindicator\tgroups\twords\tholes\tread_share\tstate",
        f"6961\t6961\t{KEY['wires']['6961']['shelfmark']}\t1922-02-07\t{KEY['wires']['6961']['route']}\t96125\t68\t{n_words}\t{n_holes}\t{share}\tread in part",
    ]
    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    if not write:
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        t = out["texts"][0]
        assert (t["cipher_words"], t["holes"], t["read_share"]) == (n_words, n_holes, share)
        assert out["fraction_read"] == share
        if (ROOT / "SHA256SUMS.txt").exists():
            for line in read("SHA256SUMS.txt").splitlines():
                exp_hash, rel_name = line.split("  ", 1)
                assert rel_name not in ("profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"), rel_name
                assert digest(rel_name) == exp_hash, f"Hash mismatch: {rel_name}"
    return {"cipher_words": n_words, "holes": n_holes, "read_share": share, "bureau_only": n_bureau_only}


def mechanical():
    trace = decode_6961()
    units = []
    for t in trace:
        if t["output"] == "?":
            units.append((t["val_token"], None))
        else:
            units.append((t["val_token"], transport(t["output"])))
    return [("6961", [units])]


def reading():
    audit(write=False)
    div_rows = list(csv.DictReader(read("texts/6961/division.tsv").splitlines(), delimiter="\t"))
    words_out = []
    for r in div_rows:
        if r["kind"] == "literal":
            words_out.append(transport("".join(c for c in r["reading"] if c.isalnum())))
        else:
            parts = ["#" if ch == "?" else "#" * len(transport(ch)) for ch in r["mechanical"]]
            words_out.append("[" + "".join(parts) + "]")
    return {"6961": " ".join(words_out)}


if __name__ == "__main__":
    c = audit(write="--write" in sys.argv)
    print(f"6961: {c['cipher_words'] - c['holes']}/{c['cipher_words']} strict words ({c['holes']} holes, {100*c['read_share']:.2f}%) [Bureau gloss only: {c['bureau_only']}/{c['cipher_words']}]")
