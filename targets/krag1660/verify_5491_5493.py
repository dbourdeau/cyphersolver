#!/usr/bin/env python3
"""Deterministic replay and integrity verifier for krag1660 unit 261380 dispatches (#5491, #5492, #5493)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent

DOCS = [
    ("5491", "transcription_5491.txt", "decryption_5491.txt"),
    ("5492", "transcription_5492.txt", "decryption_5492.txt"),
    ("5493", "transcription_5493.txt", "decryption_5493.txt"),
]

NEW_S1 = {
    "66": "z",
}

NEW_S2 = {
    "267": "churfürst",
    "590": "englischen",
    "1080": "käyser",
    "1422": "pohlen",
    "1703": "schwedische",
}


def load_tsv(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        k, v = ln.split("\t", 1)
        out[k.strip()] = v.strip()
    return out


def tokenize_line(rest: str) -> list[str]:
    return re.findall(r"\{[^}]*\}|\S+", rest)


def decode_doc(tr_path: Path, key: dict[str, str]) -> tuple[str, int, int, int]:
    out_lines: list[str] = []
    tokens = 0
    distinct: set[str] = set()
    unread = 0
    for ln in tr_path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            out_lines.append(ln)
            continue
        lid, rest = ln.split(" ", 1)
        dec_parts: list[str] = []
        for tok in tokenize_line(rest):
            if tok.startswith("{") and tok.endswith("}"):
                dec_parts.append(tok)
            elif tok.isdigit():
                tokens += 1
                distinct.add(tok)
                if tok in key:
                    val = key[tok]
                    if val == "-":
                        continue
                    if int(tok) >= 100:
                        dec_parts.append(f"[{val}]")
                    else:
                        dec_parts.append(val)
                else:
                    unread += 1
                    dec_parts.append(f"[?{tok}]")
            else:
                dec_parts.append(tok)
        out_lines.append(f"{lid} " + " ".join(dec_parts))
    return "\n".join(out_lines) + "\n", tokens, len(distinct), unread


def main() -> int:
    write_mode = "--write" in sys.argv[1:]
    base_key = load_tsv(HERE / "key.tsv")
    ext_key = load_tsv(HERE / "key_5491_5493.tsv")

    # 1. Verify zero conflicts with original key.tsv
    for k, v in base_key.items():
        assert ext_key.get(k) == v, f"Conflict on original key entry {k}: {v} vs {ext_key.get(k)}"
    assert len(ext_key) == len(base_key) + len(NEW_S1) + len(NEW_S2), (
        f"Unexpected key_5491_5493.tsv size: {len(ext_key)} vs {len(base_key) + len(NEW_S1) + len(NEW_S2)}"
    )
    for k, v in {**NEW_S1, **NEW_S2}.items():
        assert ext_key.get(k) == v, f"Missing or altered new code {k}"

    # 2. Verify alphabetical order bounds against base_key entries
    assert base_key["64"] == "y" and base_key["65"] == "-" and base_key["68"] == "a"
    assert base_key["206"] == "at" and base_key["500"] == "-"
    assert base_key["589"] == "england" and base_key["591"] == "engelske"
    assert base_key["1077"] == "kand" and base_key["1084"] == "komme"
    assert base_key["1375"] == "os" and base_key["1441"] == "paa"
    assert base_key["1702"] == "sverrig" and base_key["1704"] == "suenske"

    # 3. Replay all three dispatches
    summary = []
    for cid, tr_name, dec_name in DOCS:
        dec_text, n_tok, n_dist, n_unr = decode_doc(HERE / tr_name, ext_key)
        assert n_unr == 0, f"Unread code groups in #{cid}: {n_unr}"
        dec_path = HERE / dec_name
        if write_mode:
            dec_path.write_text(dec_text, encoding="utf-8")
        else:
            assert dec_path.is_file(), f"Missing {dec_name} (run with --write first)"
            actual = dec_path.read_text(encoding="utf-8").replace("\r\n", "\n")
            assert actual == dec_text, f"Replay mismatch in {dec_name}"
        summary.append(f"#{cid}: {n_tok} groups ({n_dist} distinct, 0 unread)")

    print("verify_5491_5493.py PASS: " + "; ".join(summary) + f"; {len(ext_key)} key entries (0 conflicts).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
