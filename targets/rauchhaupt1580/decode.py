#!/usr/bin/env python3
"""Deterministic decoder and count verifier for rauchhaupt1580 (catalogue #4590)."""

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE / "key.tsv"
TRANS_FILE = HERE / "transcription_1580.txt"
OUT_FILE = HERE / "decryption_1580.txt"


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        key[parts[0]] = parts[2]
    return key


def decode_lines(trans_path: pathlib.Path, key: dict[str, str]) -> tuple[str, dict]:
    out_lines = [
        "# Mechanical decryption of Hauptstaatsarchiv Dresden, Loc. 8485/4, fol. 61r (catalogue #4590)",
        "# Generated deterministically by decode.py from key.tsv and transcription_1580.txt.",
        "# Word boundaries follow the manuscript slashes '/' recorded in transcription_1580.txt.",
        "",
    ]
    total_tokens = 0
    total_words = 0
    distinct_tokens: set[str] = set()
    used_key: set[str] = set()
    unmapped = 0
    pending_lens: list[int] = []
    pending_label = ""
    pending_crossed_after: int | None = None

    for raw in trans_path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("# L"):
            pending_label = s[2:5]
            pending_lens = [int(m) for m in re.findall(r"W\d+\((\d+)\)", s)]
            pending_crossed_after = 2 if "[crossed-out]" in s else None
            continue
        if s.startswith("#"):
            continue
        toks = s.split()
        assert sum(pending_lens) == len(toks), (
            f"{pending_label}: word lengths {pending_lens} sum to {sum(pending_lens)}, got {len(toks)} tokens"
        )
        total_tokens += len(toks)
        distinct_tokens.update(toks)

        words_out = []
        pos = 0
        for wi, wlen in enumerate(pending_lens):
            if pending_crossed_after is not None and wi == pending_crossed_after:
                words_out.append("[crossed-out]")
            chunk = toks[pos : pos + wlen]
            pos += wlen
            chars = []
            for t in chunk:
                if t in key:
                    used_key.add(t)
                    chars.append(key[t])
                else:
                    unmapped += 1
                    chars.append(f"[{t}]")
            words_out.append("".join(chars))
            total_words += 1
        out_lines.append(f"{pending_label}: " + " / ".join(words_out))

    unused = sorted(set(key.keys()) - used_key)
    stats = {
        "lines": 19,
        "words": total_words,
        "tokens": total_tokens,
        "distinct": len(distinct_tokens),
        "unmapped_tokens": unmapped,
        "unused_key_codes": unused,
    }
    return "\n".join(out_lines) + "\n", stats


def main() -> int:
    key = load_key(KEY_FILE)
    output, stats = decode_lines(TRANS_FILE, key)
    if "--check" in sys.argv:
        existing = OUT_FILE.read_text(encoding="utf-8")
        if existing != output:
            print("MISMATCH: decryption_1580.txt differs from decode.py output", file=sys.stderr)
            return 1
        print("OK: decryption_1580.txt matches decode.py byte-for-byte")
    else:
        OUT_FILE.write_text(output, encoding="utf-8")
    print(f"Stats: {stats}")
    assert not stats["unused_key_codes"], f"Unused key codes in key.tsv: {stats['unused_key_codes']}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
