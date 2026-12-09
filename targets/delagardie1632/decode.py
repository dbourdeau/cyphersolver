#!/usr/bin/env python3
"""Deterministic decoder and count verifier for delagardie1632 (catalogue #2567)."""

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE / "key.tsv"
TRANS_FILE = HERE / "transcription_1632-03-26.txt"
OUT_FILE = HERE / "decryption_1632-03-26.txt"


def load_key(path: pathlib.Path) -> dict[str, tuple[str, str]]:
    key: dict[str, tuple[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        code, kind, val = parts[0], parts[1], parts[2]
        key[code] = (kind, val)
    return key


def decode_runs(trans_path: pathlib.Path, key: dict[str, tuple[str, str]]) -> tuple[str, dict]:
    lines = [
        "# Mechanical decryption of Jakob De la Gardie to Gustav II Adolf, 26 March 1632 (catalogue #2567)",
        "# Generated deterministically by decode.py from key.tsv and transcription_1632-03-26.txt.",
        "# Format: <run_id>\\t<scan_ref>\\t<raw token-by-token decode> | <joined letters/words (nulls dropped)>",
        "",
    ]
    total_runs = 0
    total_tokens = 0
    distinct_tokens: set[str] = set()
    used_key_codes: set[str] = set()
    unmapped_tokens = 0
    current_id = ""
    current_ref = ""

    for raw in trans_path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("# RUN:"):
            meta = [p.strip() for p in s[len("# RUN:"):].split("|")]
            current_id = meta[0]
            current_ref = meta[1] if len(meta) > 1 else ""
            continue
        if s.startswith("#"):
            continue
        toks = s.split()
        total_runs += 1
        total_tokens += len(toks)
        distinct_tokens.update(toks)

        raw_out = []
        joined_parts: list[str] = []
        letter_buf: list[str] = []

        def flush_letters():
            if letter_buf:
                joined_parts.append("".join(letter_buf))
                letter_buf.clear()

        for tok in toks:
            if tok not in key:
                raw_out.append(f"[{tok}]")
                flush_letters()
                joined_parts.append(f"[{tok}]")
                unmapped_tokens += 1
                continue
            used_key_codes.add(tok)
            kind, val = key[tok]
            if kind == "null":
                raw_out.append("(null)")
            elif kind == "letter":
                raw_out.append(val)
                letter_buf.append(val)
            else:
                if val.startswith("[") and val.endswith("]"):
                    unmapped_tokens += 1
                raw_out.append(val)
                flush_letters()
                joined_parts.append(val)
        flush_letters()

        lines.append(f"{current_id}\t{current_ref}\t{' '.join(raw_out)} | {' '.join(joined_parts)}")

    unused = sorted(set(key.keys()) - used_key_codes)
    stats = {
        "runs": total_runs,
        "tokens": total_tokens,
        "distinct": len(distinct_tokens),
        "unmapped_tokens": unmapped_tokens,
        "unused_key_codes": unused,
    }
    return "\n".join(lines) + "\n", stats


def main() -> int:
    key = load_key(KEY_FILE)
    output, stats = decode_runs(TRANS_FILE, key)
    if "--check" in sys.argv:
        existing = OUT_FILE.read_text(encoding="utf-8")
        if existing != output:
            print("MISMATCH: decryption_1632-03-26.txt differs from decode.py output", file=sys.stderr)
            return 1
        print("OK: decryption_1632-03-26.txt matches decode.py byte-for-byte")
    else:
        OUT_FILE.write_text(output, encoding="utf-8")
    print(f"Stats: {stats}")
    assert not stats["unused_key_codes"], f"Unused key codes in key.tsv: {stats['unused_key_codes']}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
