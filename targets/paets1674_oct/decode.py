#!/usr/bin/env python3
"""Deterministic stateful decoder for paets1674_oct (Adriaan Paets to Gaspar Fagel, 10 Oct 1674).

Reads key.tsv and transcription_1674-10-10.txt, decodes every cipher run deterministically,
and writes decryption_1674-10-10.txt.
"""

from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE / "key.tsv"
TRANS_PATH = HERE / "transcription_1674-10-10.txt"
OUT_PATH = HERE / "decryption_1674-10-10.txt"


def load_key(path: Path):
    indicators = {}
    alphabets = {}
    nomenclator = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "alphabet":
            continue
        alpha, code, value, kind, status, *_ = parts
        if kind == "indicator":
            indicators[code] = value.replace("SWITCH_", "")
        elif kind == "letter":
            alphabets.setdefault(alpha, {})[code] = value
        elif kind == "nomenclator":
            nomenclator[code] = value
    return indicators, alphabets, nomenclator


def decode_run(cipher_str: str, active: str, indicators, alphabets, nomenclator):
    words_out = []
    tokens = []
    # Split on whitespace/period boundaries separating words
    raw_words = [w for w in re.split(r"[\s.]+", cipher_str.strip()) if w]
    for rw in raw_words:
        groups = [g for g in rw.split(",") if g]
        if len(groups) == 1 and groups[0] in indicators:
            active = indicators[groups[0]]
            tokens.append(groups[0])
            words_out.append(f"<{groups[0]}>")
            continue
        if len(groups) == 1 and len(groups[0]) == 3 and groups[0].isdigit():
            tok = groups[0]
            tokens.append(tok)
            words_out.append(nomenclator.get(tok, f"[{tok}]"))
            continue
        letters = []
        for g in groups:
            tokens.append(g)
            if g in nomenclator:
                letters.append(nomenclator[g])
            elif g in alphabets.get(active, {}):
                letters.append(alphabets[active][g])
            else:
                letters.append(f"[{g}]")
        words_out.append("".join(letters))
    # Attach indicator tag directly to following word for readability
    joined = " ".join(words_out)
    joined = re.sub(r"<(\d+)>\s+", r"<\1>", joined)
    return joined, active, tokens


def main():
    indicators, alphabets, nomenclator = load_key(KEY_PATH)
    active = "A"
    out_lines = [
        "# Mechanical decryption of transcription_1674-10-10.txt via key.tsv",
        "# Indicators: <6>=10-32 forward (A), <3>=10-32 shifted (B), <5>=33-55 forward (C), <9>=77-56 reversed (D).",
        "# Contemporarily glossed nomenclator codes appear in {braces}; unglossed 3-digit codes in [brackets].",
        "",
    ]
    all_tokens = []
    run_count = 0
    for raw in TRANS_PATH.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        run_id, ctx, cipher = [p.strip() for p in line.split("|", 2)]
        dec, active, toks = decode_run(cipher, active, indicators, alphabets, nomenclator)
        all_tokens.extend(toks)
        run_count += 1
        out_lines.append(f"{run_id:<6} | {ctx:<45} | {dec}")

    distinct = len(set(all_tokens))
    out_lines.append("")
    out_lines.append(f"# Measured: runs={run_count}, tokens={len(all_tokens)}, distinct={distinct}")
    OUT_PATH.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Decoded {run_count} runs, {len(all_tokens)} tokens, {distinct} distinct tokens.")


if __name__ == "__main__":
    main()
