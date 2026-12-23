#!/usr/bin/env python3
"""Deterministic replay for targets/oxenstierna1635 (Axel Oxenstierna, Worms 12 Feb 1635).

Replays two strictly separated key layers against transcription.txt:
  1. key_oxenstierna1635_rosetta.tsv (663 entries): extracted strictly from sibling
     glossed documents in R0001378 (00175-00178, 00191-00192, 00198-00199, 00214)
     with zero peeking at Worms (00133-00136) or its Translat (00137R-00141L).
  2. key_oxenstierna1635.tsv (937 entries): extends the Rosetta baseline with
     nomenclator values recovered from the contemporary Stockholm Translat
     (R0001378, fols. 58r-60r, images 00137R-00141L).
"""

from __future__ import annotations

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROSETTA_TSV = HERE / "key_oxenstierna1635_rosetta.tsv"
COMPLETE_TSV = HERE / "key_oxenstierna1635.tsv"
TRANSCRIPTION = HERE / "transcription.txt"
OUT_ROSETTA = HERE / "decryption_rosetta.txt"
OUT_COMPLETE = HERE / "decryption.txt"

SKIP_TOKS = {"(", ")", "(:", ":)", ":", ";", ",", ".", "I°", "II°", "III°", "?", "1622"}


def load_key(path: pathlib.Path) -> dict[str, tuple[str, str]]:
    out: dict[str, tuple[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        code, kind, val, *_ = line.split("\t")
        out[code] = (kind, val)
    return out


def parse_transcription(path: pathlib.Path):
    lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        m = re.match(r"^(\S+)\s+(.*)$", raw)
        if not m:
            continue
        lid, body = m.group(1), m.group(2)
        items = []
        pos = 0
        for cm in re.finditer(r"⟨([^⟩]*)⟩", body):
            pre = body[pos : cm.start()].strip()
            if pre:
                for tok in pre.split():
                    items.append((False, tok))
            items.append((True, cm.group(1)))
            pos = cm.end()
        tail = body[pos:].strip()
        if tail:
            for tok in tail.split():
                items.append((False, tok))
        lines.append((lid, items))
    return lines


def decode_lines(parsed, key: dict[str, tuple[str, str]]):
    total_cipher = 0
    known = 0
    nulls = 0
    unknown_toks: list[str] = []
    out_lines: list[str] = []

    for lid, items in parsed:
        parts: list[str] = []
        buf_letters: list[str] = []

        def flush_letters():
            nonlocal buf_letters
            if buf_letters:
                parts.append("".join(buf_letters))
                buf_letters = []

        for is_clear, tok in items:
            if is_clear:
                flush_letters()
                parts.append(f"⟨{tok}⟩")
                continue
            if tok in SKIP_TOKS:
                flush_letters()
                parts.append(tok)
                continue
            clean_tok = tok.rstrip(";:,.")
            if not clean_tok or clean_tok in SKIP_TOKS:
                flush_letters()
                parts.append(tok)
                continue
            suffix = ""
            if "^" in clean_tok:
                clean_tok, suffix = clean_tok.split("^", 1)
            total_cipher += 1
            entry = key.get(clean_tok)
            if entry is None:
                flush_letters()
                unknown_toks.append(clean_tok)
                parts.append(f"<{clean_tok}>" + suffix)
                continue
            kind, val = entry
            known += 1
            if kind == "null":
                nulls += 1
                continue
            if kind == "letter":
                buf_letters.append(val)
            else:
                flush_letters()
                parts.append("{" + val + "}" + suffix)
        flush_letters()
        out_lines.append(f"{lid} " + " ".join(parts))

    return {
        "total_cipher": total_cipher,
        "known": known,
        "nulls": nulls,
        "unknown": len(unknown_toks),
        "unknown_distinct": sorted(set(unknown_toks)),
        "coverage": known / total_cipher if total_cipher else 0.0,
        "text": "\n".join(out_lines) + "\n",
    }


def main() -> int:
    write_mode = "--write" in sys.argv[1:]
    parsed = parse_transcription(TRANSCRIPTION)
    rosetta = load_key(ROSETTA_TSV)
    complete = load_key(COMPLETE_TSV)

    res_ros = decode_lines(parsed, rosetta)
    res_all = decode_lines(parsed, complete)

    print(
        f"Rosetta baseline ({len(rosetta)} entries): "
        f"{res_ros['known']}/{res_ros['total_cipher']} ({res_ros['coverage']*100:.2f}%) | "
        f"nulls={res_ros['nulls']} | unknown={res_ros['unknown']}"
    )
    print(
        f"Complete key     ({len(complete)} entries): "
        f"{res_all['known']}/{res_all['total_cipher']} ({res_all['coverage']*100:.2f}%) | "
        f"nulls={res_all['nulls']} | unknown={res_all['unknown']} ({len(res_all['unknown_distinct'])} distinct)"
    )

    if write_mode:
        OUT_ROSETTA.write_text(res_ros["text"], encoding="utf-8")
        OUT_COMPLETE.write_text(res_all["text"], encoding="utf-8")
        print("Wrote decryption_rosetta.txt and decryption.txt.")
    else:
        assert OUT_ROSETTA.read_text(encoding="utf-8") == res_ros["text"], "decryption_rosetta.txt drift!"
        assert OUT_COMPLETE.read_text(encoding="utf-8") == res_all["text"], "decryption.txt drift!"
        print("Replay matches decryption_rosetta.txt and decryption.txt byte-for-byte.")

    assert res_ros["total_cipher"] == 2572, f"unexpected token count {res_ros['total_cipher']}"
    assert res_ros["coverage"] >= 0.79, "Rosetta coverage below 79%"
    assert res_all["coverage"] >= 0.98, "Complete key coverage below 98%"
    print("OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
