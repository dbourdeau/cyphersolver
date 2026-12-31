#!/usr/bin/env python3
"""Decode the 10 August 1863 St. Louis to Fort Leavenworth cipher telegram (schofield1863) and verify decryption/."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

# Indicator Africa: 5 columns x 13 message rows (R1..R13) + 1 bottom check-word row (R14)
# Transmission route: up 1, down 4, up 3, down 5, up 2.
# Each column carries 14 tokens except final Col 2 (13 tokens; pre-message cell R1 C2 omitted).
# Bottom check words sit at R14 of every column (first token of each UP column, last token of each DOWN column).
# Message begins at R1 C4 ("for H."); R1 C1 ("him") and R1 C3 ("Gallahas") occupy the pre-message slots of Row 1.
ROUTE = [("up", 1), ("down", 4), ("up", 3), ("down", 5), ("up", 2)]
NCOLS = 5
NROWS = 13  # R1..R13 (excluding R14 bottom check row)

# Verbatim clerk/telegraphic slips in ink (tracked separately; never silently overwritten in transcription)
CLERK_SLIPS = {
    "see": "so",
    "mayaville": "Maysville",
}

DOCS = ["657753670"]


def load_codewords():
    cw = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["kind"] == "codeword":
                cw[row["token"].lower()] = row["meaning"]
    return cw


def load_tokens(doc_id="657753670"):
    path = HERE / "transcription" / f"{doc_id}.txt"
    toks = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def decode_doc(doc_id="657753670", codewords=None):
    if codewords is None:
        codewords = load_codewords()
    toks = load_tokens(doc_id)
    indicator = toks[0]
    body = toks[1:]
    assert indicator.lower() == "africa", f"unexpected indicator {indicator}"
    assert len(body) == 69, f"expected 69 body words, got {len(body)}"

    # Split into 5 chunks: four of 14 tokens, final Col 2 of 13 tokens (missing R1 C2)
    chunks = [
        body[0:14],
        body[14:28],
        body[28:42],
        body[42:56],
        body[56:69] + [None],
    ]

    grid = [[None] * NCOLS for _ in range(NROWS)]
    bottom_blinds = []
    for ch, (direction, col1) in zip(chunks, ROUTE):
        col = col1 - 1
        if direction == "up":
            bottom_blinds.append((col1, direction, ch[0]))
            col_words = ch[1:][::-1]  # R1..R13
        else:
            bottom_blinds.append((col1, direction, ch[13]))
            col_words = ch[:13]       # R1..R13
        for r in range(NROWS):
            grid[r][col] = col_words[r]

    # Separate R1 pre-message boundary cells (R1 C1 = him, R1 C2 = omitted, R1 C3 = Gallahas) from the 62 message cells
    r1_boundary = [(1, grid[0][0]), (3, grid[0][2])]
    msg_cells = [grid[0][3], grid[0][4]] + [w for row in grid[1:] for w in row]
    assert len(msg_cells) == 62

    decoded = []
    code_hits = 0
    slip_hits = 0
    for w in msg_cells:
        wl = w.lower()
        if wl in codewords:
            decoded.append((w, codewords[wl], "code"))
            code_hits += 1
        elif wl in CLERK_SLIPS:
            decoded.append((w, CLERK_SLIPS[wl], "slip"))
            slip_hits += 1
        else:
            decoded.append((w, w, "clear"))

    return {
        "doc": doc_id,
        "indicator": indicator,
        "ncols": NCOLS,
        "nrows": NROWS,
        "cipher_words": len(body),
        "message_words": len(msg_cells),
        "bottom_blinds": bottom_blinds,
        "r1_boundary": r1_boundary,
        "grid": grid,
        "decoded": decoded,
        "code_hits": code_hits,
        "slip_hits": slip_hits,
    }


def render_decryption(res):
    lines = [
        f"# Mechanical route + code decode for {res['doc']} (schofield1863)",
        f"# Indicator: {res['indicator']} ({res['ncols']} columns x {res['nrows']} message rows + R14 bottom check row; 62 message words + 5 bottom blinds + 2 R1 pre-message cells = {res['cipher_words']} cipher words)",
        "",
        "== Grid (reading order, raw words; R1 C2 omitted at end of transmission)",
    ]
    for i, row in enumerate(res["grid"], 1):
        rendered_row = [w if w is not None else "[omitted]" for w in row]
        lines.append(f"R{i:2d}: " + " ".join(rendered_row))
    lines.append("")
    lines.append("== Bottom check row R14 (one per column, in transmission order)")
    lines.append(" ".join(f"C{c}({d[0]}):{w}" for c, d, w in res["bottom_blinds"]))
    lines.append("")
    lines.append("== Pre-message R1 boundary cells (Cols 1 and 3; Col 2 omitted)")
    lines.append(" ".join(f"R1C{c}:{w}" for c, w in res["r1_boundary"]))
    lines.append("")
    lines.append("== Decoded message stream (R1 C4 through R13 C5; codewords in brackets, slips left verbatim)")
    stream = []
    for raw, val, kind in res["decoded"]:
        if kind == "code":
            stream.append(f"[{val}]")
        else:
            stream.append(raw)
    lines.append(" ".join(stream))
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    cw = load_codewords()
    res = decode_doc("657753670", cw)
    rendered = render_decryption(res)
    out_path = HERE / "decryption" / "657753670.txt"
    if check:
        if not out_path.exists():
            sys.exit(f"FAIL: missing {out_path}")
        if out_path.read_text(encoding="utf-8") != rendered:
            sys.exit(f"FAIL: {out_path} does not match mechanical decode")
        assert res["cipher_words"] == 69
        assert res["message_words"] == 62
        assert res["code_hits"] == 3
        assert res["slip_hits"] == 2
        print("OK: schofield1863 matches decryption/657753670.txt (69 cipher words: 62 message + 5 bottom blinds + 2 R1 boundary; 3 codewords, 2 slips)")
    else:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
