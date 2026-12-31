#!/usr/bin/env python3
"""Decode the 3 February 1865 Hampton Roads Peace Conference Book No. 2 telegram (beckwith1865) and verify decryption/."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

# Indicator Bashful (Union Cipher Book No. 2): 7 columns x 9 lines, 1 check word after each transmitted column.
# Route recovered from ciphertext in derive_key.py (rank 1/645,120):
ROUTE = [("down", 1), ("down", 6), ("up", 7), ("down", 2), ("up", 5), ("down", 3), ("up", 4)]
NCOLS = 7
NLINES = 9

# Book No. 2 grammatical inflection (Prospect = Command-ed-ing, mssEC 47 p. 20)
INFLECTIONS = {
    "prospecting": ("prospect", "Commanding"),
}

# Verbatim clerk spelling slip in ink (missing initial 'S' on Book No. 2 'Sexton' = Front, p. 21)
CLERK_SPELLINGS = {
    "exton": ("sexton", "Front"),
}

# Verbatim clerk slip in phonetic word ('Note I fry' for 'notify')
PHONETIC_SLIPS = {"fry"}

DOCS = ["657765546"]


def load_codewords():
    cw = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["kind"] == "codeword":
                cw[row["token"].lower()] = row["meaning"]
    return cw


def load_tokens(doc_id="657765546"):
    path = HERE / "transcription" / f"{doc_id}.txt"
    toks = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def decode_doc(doc_id="657765546", codewords=None):
    if codewords is None:
        codewords = load_codewords()
    toks = load_tokens(doc_id)
    indicator = toks[0]
    body = toks[1:]
    assert indicator.lower() == "bashful", f"unexpected indicator {indicator}"
    assert len(body) == NCOLS * (NLINES + 1), f"expected {NCOLS*(NLINES+1)} body words, got {len(body)}"

    grid = [[None] * NCOLS for _ in range(NLINES)]
    blinds = []
    pos = 0
    for direction, col1 in ROUTE:
        col = col1 - 1
        chunk = body[pos : pos + NLINES + 1]
        pos += NLINES + 1
        col_words = chunk[:NLINES]
        blinds.append((col1, direction, chunk[NLINES]))
        if direction == "up":
            col_words = col_words[::-1]
        for r in range(NLINES):
            grid[r][col] = col_words[r]

    flat_raw = [w for row in grid for w in row]
    decoded = []
    code_hits = 0
    slip_hits = 0
    for w in flat_raw:
        wl = w.lower()
        if wl in codewords:
            decoded.append((w, codewords[wl], "code"))
            code_hits += 1
        elif wl in INFLECTIONS:
            base, gloss = INFLECTIONS[wl]
            assert base in codewords
            decoded.append((w, gloss, "code"))
            code_hits += 1
        elif wl in CLERK_SPELLINGS:
            base, gloss = CLERK_SPELLINGS[wl]
            assert base in codewords
            decoded.append((w, gloss, "code_slip"))
            code_hits += 1
            slip_hits += 1
        elif wl in PHONETIC_SLIPS:
            decoded.append((w, w, "slip"))
            slip_hits += 1
        else:
            decoded.append((w, w, "clear"))

    return {
        "doc": doc_id,
        "indicator": indicator,
        "ncols": NCOLS,
        "nlines": NLINES,
        "cipher_words": len(body),
        "grid_words": len(flat_raw),
        "blinds": blinds,
        "grid": grid,
        "decoded": decoded,
        "code_hits": code_hits,
        "slip_hits": slip_hits,
    }


def render_decryption(res):
    lines = [
        f"# Mechanical Book No. 2 route + code decode for {res['doc']} (beckwith1865)",
        f"# Indicator: {res['indicator']} ({res['ncols']} columns x {res['nlines']} lines; {res['grid_words']} grid words + {len(res['blinds'])} pencil-underlined check words = {res['cipher_words']} cipher words)",
        "",
        "== Grid (reading order, raw words)",
    ]
    for i, row in enumerate(res["grid"], 1):
        lines.append(f"R{i}: " + " ".join(row))
    lines.append("")
    lines.append("== Pencil-underlined check words (one per transmitted column, in transmission order)")
    lines.append(" ".join(f"C{c}({d[0]}):{w}" for c, d, w in res["blinds"]))
    lines.append("")
    lines.append("== Decoded stream (Book No. 2 values in brackets; clerk/phonetic slips left visible)")
    stream = []
    for raw, val, kind in res["decoded"]:
        if kind in ("code", "code_slip"):
            stream.append(f"[{val}]")
        else:
            stream.append(raw)
    lines.append(" ".join(stream))
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    cw = load_codewords()
    res = decode_doc("657765546", cw)
    rendered = render_decryption(res)
    out_path = HERE / "decryption" / "657765546.txt"
    if check:
        if not out_path.exists():
            sys.exit(f"FAIL: missing {out_path}")
        if out_path.read_text(encoding="utf-8") != rendered:
            sys.exit(f"FAIL: {out_path} does not match mechanical decode")
        assert res["cipher_words"] == 70
        assert res["grid_words"] == 63
        assert res["code_hits"] == 13
        assert res["slip_hits"] == 2
        print("OK: beckwith1865 matches decryption/657765546.txt (70 cipher words: 63 grid + 7 underlined check words; 13 Book 2 code-word occurrences, 2 slips)")
    else:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
