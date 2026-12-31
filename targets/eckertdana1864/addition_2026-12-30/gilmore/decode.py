#!/usr/bin/env python3
"""Decode the Union Cipher Book No. 2 telegram of gilmore1865 (362-0964) and verify decryption files."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = ["362-0964"]

# Union Cipher Book No. 2 (Huntington mssEC 47, p. 8 '8 Volunteers Columns' -> p. 7 8-column route,
# 'Plenty' = 8 lines): up 6, down 7, up 2, down 1, up 8, down 5, up 3, down 4.
ROUTE_8 = [
    ("up", 6), ("down", 7), ("up", 2), ("down", 1),
    ("up", 8), ("down", 5), ("up", 3), ("down", 4),
]

# Standard grammatical inflection attached to a Book No. 2 code word
INFLECTIONS = {
    "watsons": ("watson", "Reports"),
}

# Overwritten clerk spelling of a Book No. 2 code word (4th letter overwritten d/n)
CLERK_SPELLINGS = {
    "handah": ("hannah", "1. P.M."),
}

# Proper names that coincide with Book No. 2 entries but are used in clear here
CLEAR_PROPER_NAMES = {"taylor", "richard"}


def load_codewords():
    cw = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["kind"] == "codeword":
                cw[row["token"].lower()] = row["meaning"]
    return cw


def load_tokens(doc_id):
    path = HERE / "transcription" / f"{doc_id}.txt"
    toks = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def partition_362_0964(body):
    """Split the 71 uncancelled body tokens into the 8 Book No. 2 columns (8 lines + 1 blind each),
    documenting the three visible sheet irregularities:
      - Col 7 (down): 7 message cells + trailing filler 'govia' at R8 C7, no separate 9th blind word (8 tokens).
      - Col 1 (down): R7 C1 was cancelled/smudged out on line 7 after 'W.', leaving 7 uncancelled cells + blind 'quick' (8 tokens).
      - Col 5 (down): '&' precedes 'richard' in R3 C5 (paired in one grid cell), giving 10 tokens (8 cells + blind 'from').
    """
    assert len(body) == 71, f"expected 71 body tokens, got {len(body)}"
    col_chunks = [
        (body[0:8],   body[8]),     # up 6: Bargain..lonesome | blind: town
        (body[9:17],  None),        # down 7: yacht..govia | no separate blind (govia fills R8 C7)
        (body[17:25], body[25]),    # up 2: yawl..handah | blind: maria
        (body[26:32] + ["[cancelled]"] + [body[32]], body[33]),  # down 1: hunter..W., [cancelled], receipt | blind: quick
        (body[34:42], body[42]),    # up 8: ot..shark | blind: face
        ([body[43], body[44], body[45] + " " + body[46], body[47], body[48], body[49], body[50], body[51]], body[52]),  # down 5 | blind: from
        (body[53:61], body[61]),    # up 3: ed...luke | blind: saw
        (body[62:70], body[70]),    # down 4: Knapp..townsend | blind: house
    ]
    return col_chunks


def decode_token(tok, cw):
    if tok == "[cancelled]":
        return ("[cancelled]", False)
    if " " in tok:
        # '& richard': ampersand + clear proper name Richard (Richard S. McCulloh)
        return (tok, False)
    wl = tok.lower().strip(".,")
    if wl in CLEAR_PROPER_NAMES:
        return (tok, False)
    if wl in cw:
        return (cw[wl], True)
    if wl in INFLECTIONS:
        return (INFLECTIONS[wl][1], True)
    if wl in CLERK_SPELLINGS:
        return (CLERK_SPELLINGS[wl][1], True)
    return (tok, False)


def decode_doc(doc_id, cw):
    toks = load_tokens(doc_id)
    col_ind, line_ind = toks[0], toks[1]
    assert col_ind.lower() == "volunteers" and line_ind.lower() == "plenty"
    body = toks[2:]
    chunks = partition_362_0964(body)
    ncols, nlines = 8, 8
    grid = [[None] * ncols for _ in range(nlines)]
    blinds = []
    for (direction, col1), (cells, blind) in zip(ROUTE_8, chunks):
        col = col1 - 1
        assert len(cells) == nlines
        ordered = list(reversed(cells)) if direction == "up" else list(cells)
        for r, w in enumerate(ordered):
            grid[r][col] = w
        blinds.append((col1, direction[0], blind if blind is not None else "-"))

    decoded = []
    for r in range(nlines):
        for c in range(ncols):
            raw = grid[r][c]
            val, is_code = decode_token(raw, cw)
            decoded.append((raw, val, is_code))
    return {
        "doc": doc_id,
        "col_indicator": col_ind,
        "line_indicator": line_ind,
        "ncols": ncols,
        "nlines": nlines,
        "body_tokens": len(body),
        "grid": grid,
        "blinds": blinds,
        "decoded": decoded,
    }


def format_decryption(res):
    lines = [
        f"# Mechanical Book No. 2 route + code decode for {res['doc']}",
        f"# Indicators: {res['col_indicator']} (8 columns, mssEC 47 p. 8 -> p. 7 route) + {res['line_indicator']} (8 lines, p. 7)",
        f"# Body tokens: {res['body_tokens']} uncancelled ink tokens (62 message cells + 2 trailing fillers + 7 column blinds; '&' paired with 'richard' in R3 C5; R7 C1 cancelled on sheet)",
        "",
        "== Grid (reading order, raw words)",
    ]
    for r, row in enumerate(res["grid"], 1):
        lines.append(f"R{r}: " + " | ".join(row))
    lines.append("")
    lines.append("== Blinds (one per transmitted column, in transmission order)")
    lines.append(" ".join(f"{c}({d}):{b}" for c, d, b in res["blinds"]))
    lines.append("")
    lines.append("== Decoded stream (Book No. 2 values substituted in brackets)")
    stream = []
    for raw, val, is_code in res["decoded"]:
        if raw == "[cancelled]":
            stream.append("[cancelled]")
        elif is_code:
            stream.append(f"[{val}]")
        else:
            stream.append(raw)
    lines.append(" ".join(stream))
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    cw = load_codewords()
    ok = True
    for doc_id in DOCS:
        res = decode_doc(doc_id, cw)
        out = format_decryption(res)
        dec_path = HERE / "decryption" / f"{doc_id}.txt"
        if check:
            cur = dec_path.read_text(encoding="utf-8")
            if cur != out:
                print(f"MISMATCH in {dec_path}", file=sys.stderr)
                ok = False
            else:
                n_cw = sum(1 for _, _, is_code in res["decoded"] if is_code)
                print(f"OK {doc_id}: {res['body_tokens']} cipher words, {n_cw} Book No. 2 code-word occurrences resolved")
        else:
            dec_path.write_text(out, encoding="utf-8")
            print(f"WROTE {dec_path}")
    if check and not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
