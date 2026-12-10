#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/medici1460_2353/.

Mechanically replays transcription.txt through key.tsv (47 strictly attested
entries, 0 context-inferred), checks exact agreement with decryption.txt and
reading_words.tsv, and prints word-level and token-level statistics.
"""
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if lineno == 1 or parts[0] == "code":
                continue
            code, val = parts[0].strip(), parts[1].strip()
            if code in key:
                raise SystemExit(f"Duplicate code in key.tsv: {code}")
            key[code] = val
    return key


def load_transcription(path: Path) -> list[tuple[str, list[str]]]:
    lines: list[tuple[str, list[str]]] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lbl, rest = line.split(":", 1)
            lines.append((lbl.strip(), rest.strip().split()))
    return lines


def decode_tokens(toks: list[str], key: dict[str, str]) -> str:
    return "".join(key[t] if t in key else f"[{t}]" for t in toks)


def main() -> int:
    key = load_key(HERE / "key.tsv")
    lines = load_transcription(HERE / "transcription.txt")

    mismatches = 0
    # 1. Replay line-by-line against decryption.txt
    dec_expected: dict[str, str] = {}
    with (HERE / "decryption.txt").open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            lbl, rest = line.split(":", 1)
            dec_expected[lbl.strip()] = rest.strip()

    replayed_stream_parts = []
    all_toks: list[str] = []
    for lbl, toks in lines:
        all_toks.extend(toks)
        got = decode_tokens(toks, key)
        replayed_stream_parts.append(got)
        exp = dec_expected.get(lbl)
        if got != exp:
            print(f"MISMATCH on {lbl}: got={got!r} expected={exp!r}")
            mismatches += 1
    full_stream = "".join(replayed_stream_parts)

    # 2. Replay word-by-word against reading_words.tsv
    word_tokens: list[str] = []
    word_decoded_parts: list[str] = []
    status_counts: Counter[str] = Counter()
    total_words = 0
    with (HERE / "reading_words.tsv").open(encoding="utf-8") as f:
        header = f.readline()
        assert header.startswith("word_id\t"), "Bad reading_words.tsv header"
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            wid, lstr, tok_str, raw_dec, reading, status, note = line.split("\t")
            toks = tok_str.split()
            got = decode_tokens(toks, key)
            if got != raw_dec:
                print(f"MISMATCH on word {wid} ({lstr}): got={got!r} expected={raw_dec!r}")
                mismatches += 1
            word_tokens.extend(toks)
            word_decoded_parts.append(got)
            status_counts[status] += 1
            total_words += 1

    if word_tokens != all_toks:
        print(f"MISMATCH: reading_words.tsv tokens ({len(word_tokens)}) != transcription.txt ({len(all_toks)})")
        mismatches += 1
    if "".join(word_decoded_parts) != full_stream:
        print("MISMATCH: reading_words.tsv concatenated stream != decryption.txt stream")
        mismatches += 1

    mapped_toks = sum(1 for t in all_toks if t in key)
    unmapped_toks = len(all_toks) - mapped_toks
    w_strict = status_counts["W"]
    w_typo = status_counts["W_typo"]
    w_hole = status_counts["HOLE"]

    print(f"Lines: {len(lines)}")
    print(f"Key entries: {len(key)} (0 context-inferred)")
    print(f"Tokens: {len(all_toks)} total | {mapped_toks} mapped ({100*mapped_toks/len(all_toks):.1f}%) | {unmapped_toks} unmapped ({100*unmapped_toks/len(all_toks):.1f}%)")
    print(f"Words: {total_words} total | W={w_strict} ({100*w_strict/total_words:.1f}%) | W_typo={w_typo} ({100*w_typo/total_words:.1f}%) | HOLE={w_hole} ({100*w_hole/total_words:.1f}%) | W+W_typo={w_strict+w_typo} ({100*(w_strict+w_typo)/total_words:.1f}%)")
    print(f"MISMATCHES: {mismatches}")
    return 0 if mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
