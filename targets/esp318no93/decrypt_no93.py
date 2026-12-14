#!/usr/bin/env python3
"""Deterministic zero-polyphony decoder for BnF Espagnol 318 no. 93 (f. 118r-v, 24 Feb 1504)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key(path: Path = HERE / "key_no93.tsv") -> dict[str, tuple[str, str, str]]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or (line.startswith("#") and "\t" not in line):
            continue
        tok, kind, val, _cnt, status, *_ = line.split("\t")
        key[tok] = (kind, val, status)
    return key


def decode_file(
    ct_path: Path = HERE / "transcription_no93_recheck.txt",
    key_path: Path = HERE / "key_no93.tsv",
) -> str:
    key = load_key(key_path)
    cipher_lines = []
    for raw in ct_path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s and not s.startswith("#"):
            cipher_lines.append(s)

    out = [
        "# Unedited mechanical decryption of BnF Espagnol 318 no. 93 (f. 118r-v, 24 Feb 1504)",
        "# Source transcription: transcription_no93_recheck.txt | Key: key_no93.tsv (zero polyphony)",
        "# Notation: {word} = firm nomenclator group; [?abc] = open sign or nomenclator group; nulls (Z, %, Zc) omitted in P:",
        "",
        "## f118r",
    ]
    for idx, line in enumerate(cipher_lines, 1):
        if idx == 34:
            out.append("## f118v")
        p_parts = []
        for tok in line.split():
            kind, val, status = key[tok]
            if kind == "null" or val == "-":
                continue
            if status == "open" or val == "?":
                p_parts.append(f"[?{tok}]")
            elif kind == "code":
                p_parts.append(f"{{{val}}}")
            else:
                p_parts.append(val)
        out.append(f"L{idx:02d} C: {line}")
        out.append(f"L{idx:02d} P: {''.join(p_parts)}")
        out.append("")
    out.append("# clear (end of f118v): de venecia xxiiij de febrero de IUDiiij°")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (HERE / "decryption_no93.txt").write_text(decode_file(), encoding="utf-8")
