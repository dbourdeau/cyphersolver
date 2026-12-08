#!/usr/bin/env python3
"""Stateful deterministic decoder for Adriaan Paets to Gaspar Fagel, 1-2 February 1673
(Nationaal Archief NL-HaNA 3.01.18 inv. 385, scans 0027R-0031R; catalogue 4332).

Reads key.tsv (four monoalphabetic letter tables switched by single-digit indicators 6, 3, 5, 9
plus 20 contemporarily glossed 3-digit nomenclator codes from the glossed original on scans 0021R-0027L)
and reproduces decryption_1673-02-01.txt byte-for-byte.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> tuple[dict[str, dict[str, str]], dict[str, str]]:
    alphabets: dict[str, dict[str, str]] = {}
    nomenclator: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("alphabet\t"):
            continue
        alph, code, value, kind, _status, _note = line.split("\t", 5)
        if kind == "nomenclator":
            nomenclator[code.strip()] = value.strip()
        elif kind == "letter":
            alphabets.setdefault(alph.strip(), {})[code.strip()] = value.strip()
    return alphabets, nomenclator


def main() -> None:
    alphabets, nomenclator = load_key(HERE / "key.tsv")
    out_lines = [
        "# Mechanical decryption of transcription_1673-02-01.txt via key.tsv",
        "# Indicators: <6>=10-32 forward, <3>=10-32 shifted, <5>=33-55 forward, <9>=77-56 reversed.",
        "# Ranges 33-55 and 56-77 are disjoint from 10-32 and decode unambiguously even when switched mid-page without an indicator.",
        "# Contemporarily glossed nomenclator codes (from original scans 0021R-0027L) appear in {braces}.",
        "",
    ]
    state10 = "6"
    runs = 0
    all_tokens: list[str] = []
    for raw in (HERE / "transcription_1673-02-01.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        rid, cue, nums = [x.strip() for x in raw.split("|", 2)]
        toks = [t for t in nums.replace(",", " ").split() if t]
        runs += 1
        all_tokens.extend(toks)
        dec_parts: list[str] = []
        for t in toks:
            if t in ("6", "3"):
                state10 = t
                dec_parts.append(f"<{t}>")
            elif t in ("5", "9"):
                dec_parts.append(f"<{t}>")
            elif t in nomenclator:
                dec_parts.append(nomenclator[t])
            elif t in alphabets["5"]:
                dec_parts.append(alphabets["5"][t])
            elif t in alphabets["9"]:
                dec_parts.append(alphabets["9"][t])
            elif t in alphabets[state10]:
                dec_parts.append(alphabets[state10][t])
            else:
                dec_parts.append(f"[{t}]")
        out_lines.append(f"{rid:6s} | {cue:32s} | {''.join(dec_parts)}")
    (HERE / "decryption_1673-02-01.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Decoded {runs} runs, {len(all_tokens)} tokens, {len(set(all_tokens))} distinct tokens.")


if __name__ == "__main__":
    main()
