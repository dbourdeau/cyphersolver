#!/usr/bin/env python3
"""Decode Nicholas Fish's 7 December 1875 Berlin Quagmire III cipher telegram (nfish1875) and verify decryption."""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ["berlin-1875-12-07"]


def load_key():
    alph = None
    shifts = {}
    indicator = None
    key_letters = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["kind"] == "alphabet":
                alph = row["value"].strip().upper()
            elif row["kind"] == "indicator":
                indicator = row["value"].strip().upper()
            elif row["kind"] == "key_position":
                idx = int(row["index"])
                shifts[idx] = int(row["shift"])
                key_letters[idx] = row["value"].strip().upper()
    assert alph and len(alph) == 26
    pos = {c: i for i, c in enumerate(alph)}
    period = len(shifts)
    sh = [shifts[i] for i in range(period)]
    kw = indicator + "".join(key_letters[i] for i in range(period))
    # Verify algebraic identity shift[k] == (POS[key_letter] - POS[indicator]) mod 26
    for k in range(period):
        assert sh[k] == (pos[key_letters[k]] - pos[indicator]) % 26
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
    period = len(shifts)
    out = []
    idx = 0
    for g in groups:
        gl = re.sub(r"[^A-Za-z]", "", g).upper()
        pt = []
        for ch in gl:
            p = alph[(pos[ch] - shifts[idx % period]) % 26]
            pt.append(p)
            idx += 1
        out.append((g, "".join(pt)))
    return out


def format_decryption(doc_id, pairs, alph, shifts, kw):
    stream = "".join(p for _, p in pairs)
    lines = [
        f"# Mechanical Quagmire III decode for {doc_id}",
        f"# Mixed alphabet: {alph}",
        f"# Keyword: {kw} (index {kw[0]}, key {kw[1:]}, period-5 shifts {shifts})",
        f"# Ciphertext: {len(pairs)} groups, {len(stream)} letters",
        "",
        "== Group-by-group decode",
    ]
    for i in range(0, len(pairs), 4):
        chunk = pairs[i : i + 4]
        lines.append("  ".join(f"{c}->{p}" for c, p in chunk))
    lines.append("")
    lines.append("== Continuous decoded stream")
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
                n = sum(len(p) for _, p in pairs)
                print(f"OK {doc_id}: {len(pairs)} groups, {n} letters decoded with {kw} {shifts}")
        else:
            dec_path.write_text(out, encoding="utf-8")
            print(f"WROTE {dec_path}")
    if check and not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
