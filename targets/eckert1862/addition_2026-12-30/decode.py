#!/usr/bin/env python3
"""Decode the three Fort Monroe Union Cipher Book No. 1 telegrams (NARA M504 roll 415) and verify decryption files."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

ROUTES = {
    "native": (10, 8, [("down", 6), ("down", 10), ("up", 1), ("down", 8), ("up", 2),
                       ("down", 4), ("up", 7), ("down", 3), ("up", 5), ("down", 9)]),
    "local":  (9, 7,  [("up", 5), ("down", 2), ("up", 9), ("down", 6), ("up", 1),
                       ("down", 3), ("up", 8), ("down", 4), ("up", 7)]),
    "kind":   (9, 3,  [("up", 5), ("down", 2), ("up", 9), ("down", 6), ("up", 1),
                       ("down", 3), ("up", 8), ("down", 4), ("up", 7)]),
}

# Standard Book 1 grammatical inflections attached to arbitrary code words
INFLECTIONS = {
    "weasler": ("weasel", "Steamer"),
    "pilgrims": ("pilgrim", "Captains"),
    "whimpers": ("whimper", "Transports"),
    "saints": ("saint", "Forces"),
    "weaning": ("wean", "Skirmishing"),
    "raymonds": ("raymond", "Engineers"),
}

# Single-letter clerk spellings of Book 1 code words (415-0363)
CLERK_SPELLINGS = {
    "banden": ("baden", "Roanoke"),
    "pesant": ("peasant", "By the way of"),
}

DOCS = ["415-0403", "415-0363", "415-0362"]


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


def decode_doc(doc_id, codewords):
    toks = load_tokens(doc_id)
    indicator = toks[0]
    body = toks[1:]
    ncols, nlines, route = ROUTES[indicator.lower()]
    assert len(body) == ncols * (nlines + 1), f"{doc_id}: got {len(body)} body words, expected {ncols*(nlines+1)}"
    grid = [[None] * ncols for _ in range(nlines)]
    blinds = []
    pos = 0
    for direction, col1 in route:
        col = col1 - 1
        chunk = body[pos : pos + nlines + 1]
        pos += nlines + 1
        col_words = chunk[:nlines]
        blinds.append((col1, direction, chunk[nlines]))
        if direction == "up":
            col_words = col_words[::-1]
        for r in range(nlines):
            grid[r][col] = col_words[r]

    flat_raw = [w for row in grid for w in row]
    decoded_tokens = []
    code_hits = 0
    for w in flat_raw:
        wl = w.lower()
        if wl in codewords:
            decoded_tokens.append((w, codewords[wl], True))
            code_hits += 1
        elif wl in INFLECTIONS:
            base, gloss = INFLECTIONS[wl]
            assert base in codewords
            decoded_tokens.append((w, gloss, True))
            code_hits += 1
        elif wl in CLERK_SPELLINGS:
            base, gloss = CLERK_SPELLINGS[wl]
            assert base in codewords
            decoded_tokens.append((w, gloss, True))
            code_hits += 1
        else:
            decoded_tokens.append((w, w, False))

    return {
        "doc": doc_id,
        "indicator": indicator,
        "ncols": ncols,
        "nlines": nlines,
        "cipher_words": len(body),
        "grid_words": len(flat_raw),
        "blinds": blinds,
        "grid": grid,
        "decoded": decoded_tokens,
        "code_hits": code_hits,
    }


def render_decryption(res):
    lines = [
        f"# Mechanical Book No. 1 route + code decode for {res['doc']}",
        f"# Indicator: {res['indicator']} ({res['ncols']} columns x {res['nlines']} lines; {res['grid_words']} grid words + {len(res['blinds'])} blinds = {res['cipher_words']} cipher words)",
        "",
        "== Grid (reading order, raw words)",
    ]
    for i, row in enumerate(res["grid"], 1):
        lines.append(f"R{i}: " + " ".join(row))
    lines.append("")
    lines.append("== Blinds (one per transmitted column, in transmission order)")
    lines.append(" ".join(f"{c}({d[0]}):{w}" for c, d, w in res["blinds"]))
    lines.append("")
    lines.append("== Decoded stream (Book No. 1 values substituted in brackets)")
    stream = []
    for raw, val, is_code in res["decoded"]:
        if is_code:
            stream.append(f"[{val}]")
        else:
            stream.append(raw)
    lines.append(" ".join(stream))
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    cw = load_codewords()
    total_cipher = 0
    total_codes = 0
    for doc_id in DOCS:
        res = decode_doc(doc_id, cw)
        total_cipher += res["cipher_words"]
        total_codes += res["code_hits"]
        rendered = render_decryption(res)
        out_path = HERE / "decryption" / f"{doc_id}.txt"
        if check:
            if not out_path.exists():
                sys.exit(f"FAIL: missing {out_path}")
            if out_path.read_text(encoding="utf-8") != rendered:
                sys.exit(f"FAIL: {out_path} does not match mechanical decode")
        else:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")
            print(f"Wrote {out_path} ({res['cipher_words']} cipher words, {res['code_hits']} Book 1 code words)")
    if check:
        assert total_cipher == 198, f"expected 198 cipher words, got {total_cipher}"
        assert total_codes == 50, f"expected 50 Book 1 code words, got {total_codes}"
        print(f"OK: eckert1862/addition_2026-12-30 all 3 telegrams match decryption/ ({total_cipher} cipher words, {total_codes} Book 1 code-word occurrences)")


if __name__ == "__main__":
    main()
