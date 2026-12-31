#!/usr/bin/env python3
"""Decode Rear Admiral William Reynolds's 31 January 1877 Bangkok cipher cable (reynolds1877) and verify decryption."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ["bangkok-1877-01-31"]


def load_key():
    alph = None
    shifts = {}
    letters = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["kind"] == "alphabet":
                alph = row["value"].strip().upper()
            elif row["kind"] == "key_position":
                idx = int(row["index"])
                shifts[idx] = int(row["shift"])
                letters[idx] = row["value"].strip().upper()
    assert alph == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    pos = {c: i for i, c in enumerate(alph)}
    period = len(shifts)
    sh = [shifts[i] for i in range(period)]
    kw = "".join(letters[i] for i in range(period))
    for k in range(period):
        assert sh[k] == pos[letters[k]]
    return alph, pos, sh, kw


def load_groups(doc_id):
    path = HERE / "transcription" / f"{doc_id}.txt"
    groups = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        groups.extend(s.split())
    return groups


def decrypt_groups(groups, alph, pos, shifts):
    """Decrypt each received group at its fixed 5-letter transmission phase (5*g + j) mod period.

    Each group originally held 5 ciphertext letters (4 in the closing group G35). Fixing each
    group's starting phase at (5 * g) mod 4 prevents telegraphic drops/insertions in G03 (4 letters),
    G22 (4 letters), and G25 (6 letters) from throwing later groups out of phase. Gutter-clipped
    slots ('?') advance the index by 1 and emit '?'.
    """
    period = len(shifts)
    out = []
    for g_idx, g in enumerate(groups):
        base = 5 * g_idx
        pt = []
        for j, ch in enumerate(g):
            cu = ch.upper()
            if cu in pos:
                pt.append(alph[(pos[cu] - shifts[(base + j) % period]) % 26])
            elif ch == "?":
                pt.append("?")
        out.append((g, "".join(pt)))
    return out


def format_decryption(doc_id, pairs, alph, shifts, kw):
    stream = "".join(p for _, p in pairs)
    vis = sum(1 for c in stream if c.isalpha())
    clipped = stream.count("?")
    lines = [
        f"# Mechanical group-aligned Vigenere decode for {doc_id}",
        f"# Alphabet: {alph}",
        f"# Keyword: {kw} (period-{len(shifts)} shifts {shifts}; group g starts at phase (5*g) mod {len(shifts)})",
        f"# Received text: {len(pairs)} groups, {vis} visible letters + {clipped} gutter-clipped slots ({len(stream)} slots)",
        "",
        "== Group-by-group decode",
    ]
    for i in range(0, len(pairs), 5):
        chunk = pairs[i : i + 5]
        lines.append("  ".join(f"{c}->{p}" for c, p in chunk))
    lines.append("")
    lines.append("== Continuous decoded stream (fixed 5-letter group phase)")
    lines.append(stream)
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    alph, pos, shifts, kw = load_key()
    ok = True
    for doc_id in DOCS:
        groups = load_groups(doc_id)
        pairs = decrypt_groups(groups, alph, pos, shifts)
        out = format_decryption(doc_id, pairs, alph, shifts, kw)
        dec_path = HERE / "decryption" / f"{doc_id}.txt"
        if check:
            cur = dec_path.read_text(encoding="utf-8")
            if cur != out:
                print(f"MISMATCH in {dec_path}", file=sys.stderr)
                ok = False
            else:
                vis = sum(1 for _, p in pairs for c in p if c.isalpha())
                print(f"OK {doc_id}: {len(pairs)} groups, {vis} visible letters decoded with {kw} {shifts}")
        else:
            dec_path.write_text(out, encoding="utf-8")
            print(f"WROTE {dec_path}")
    if check and not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
