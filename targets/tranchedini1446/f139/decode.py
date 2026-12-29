#!/usr/bin/env python3
"""Deterministic decoder for DECODE R7908 (BnF ital. 1583 f. 139) using key.tsv."""

import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
KEY_PATH = BASE / "key.tsv"
TRANS_PATH = BASE / "transcription.txt"


def load_key(path: Path = KEY_PATH) -> dict[str, tuple[str, str]]:
    key: dict[str, tuple[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        gid, sec, val = parts[0], parts[1], parts[2]
        if gid in key:
            raise ValueError(f"Duplicate glyph_id in key: {gid}")
        key[gid] = (sec, val)
    return key


def decode_token(tok: str, key: dict[str, tuple[str, str]]) -> str:
    if tok == "?" or tok.startswith("?"):
        return f"{{{tok}}}"
    if tok.startswith("{") and tok.endswith("}"):
        return tok  # physical damage / lacuna
    if tok not in key:
        return f"<{tok}>"
    sec, val = key[tok]
    if sec == "null":
        return ""
    if sec == "nom":
        return f" [{val}] "
    if "/" in val:
        # True polyphone on R5318: output explicit bracketed alternatives without contextual bias
        return f"[{val}]"
    if sec == "misc" and val in ("non", "et", "che", "per", "con", "como"):
        return f" {val} "
    return val


def decode_line(line: str, key: dict[str, tuple[str, str]]) -> tuple[str, int, int]:
    """Decode cipher runs enclosed in [[ ... ]] while preserving cleartext."""
    total_tokens = 0
    unknown_tokens = 0

    def repl(m: re.Match) -> str:
        nonlocal total_tokens, unknown_tokens
        tokens = m.group(1).strip().split()
        out = []
        for t in tokens:
            total_tokens += 1
            if t not in key and not (t.startswith("{") and t.endswith("}")):
                unknown_tokens += 1
            out.append(decode_token(t, key))
        raw = "".join(out)
        raw = re.sub(r"\s+", " ", raw).strip()
        return f"«{raw}»"

    decoded = re.sub(r"\[\[(.*?)\]\]", repl, line)
    return decoded, total_tokens, unknown_tokens


def decode_document(trans_path: Path = TRANS_PATH, key_path: Path = KEY_PATH) -> tuple[str, int, int]:
    key = load_key(key_path)
    out_lines = []
    tot = 0
    unk = 0
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            out_lines.append(line)
            continue
        dec, t, u = decode_line(line, key)
        tot += t
        unk += u
        out_lines.append(dec)
    return "\n".join(out_lines) + "\n", tot, unk


def main():
    trans_path = Path(sys.argv[1]) if len(sys.argv) > 1 else TRANS_PATH
    if not trans_path.exists():
        print(f"Transcription file not found: {trans_path}", file=sys.stderr)
        sys.exit(1)
    text, tot, unk = decode_document(trans_path, KEY_PATH)
    sys.stdout.write(text)
    print(f"\n# Total cipher tokens: {tot}, unknown: {unk}", file=sys.stderr)


if __name__ == "__main__":
    main()
