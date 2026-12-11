#!/usr/bin/env python3
"""Stateful deterministic decoder for Adriaan Paets to Gaspar Fagel, 27 March 1675
(Nationaal Archief NL-HaNA 3.01.18 inv. 385, scans 0154-0157; catalogue 4340).

Reads key.tsv (three monoalphabetic tables switched by single-digit indicators 6, 3, 5
plus 5 contemporarily glossed 3-digit nomenclator codes from sibling letters in inv. 385)
and reproduces decryption_1675-03-27.txt byte-for-byte.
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
        "# Mechanical decryption of transcription_1675-03-27.txt via key.tsv",
        "# Indicators: <6>=10-32 forward, <3>=10-32 shifted, <5>=33-55 forward.",
        "# Contemporarily glossed nomenclator codes appear in {braces}; unglossed 3-digit codes in [brackets].",
        "",
    ]
    state: str | None = None
    runs = 0
    all_tokens: list[str] = []
    for raw in (HERE / "transcription_1675-03-27.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        rid, cue, nums = [x.strip() for x in raw.split("|", 2)]
        runs += 1
        words_out: list[str] = []
        for w in nums.split():
            parts: list[str] = []
            for t in [x for x in w.split(",") if x]:
                all_tokens.append(t)
                if t in alphabets:
                    state = t
                    parts.append(f"<{t}>")
                elif t in nomenclator:
                    parts.append(nomenclator[t])
                elif state and t in alphabets[state]:
                    parts.append(alphabets[state][t])
                else:
                    parts.append(f"[{t}]")
            words_out.append("".join(parts))
        out_lines.append(f"{rid:6s} | {cue:41s} | {' '.join(words_out)}")
    (HERE / "decryption_1675-03-27.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Decoded {runs} runs, {len(all_tokens)} tokens, {len(set(all_tokens))} distinct tokens.")


if __name__ == "__main__":
    main()
