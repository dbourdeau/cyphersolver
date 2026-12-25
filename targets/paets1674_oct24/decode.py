#!/usr/bin/env python3
"""Deterministic stateful decoder for paets1674_oct24 (Adriaan Paets to Gaspar Fagel, 24 Oct 1674 + 25 Oct addendum).

Reads key.tsv and transcription_1674-10-24.txt, decodes every cipher run deterministically,
and writes decryption_1674-10-24.txt.
"""

from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE / "key.tsv"
TRANS_PATH = HERE / "transcription_1674-10-24.txt"
OUT_PATH = HERE / "decryption_1674-10-24.txt"
ENCLOSURE = (HERE / "transcription_1674-10-25_enclosure.txt", HERE / "decryption_1674-10-25_enclosure.txt")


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


def corrected_groups(run_id, cipher):
    # Only this passage uses the old copy's 70 and 100–109 for 78 and 80–89.
    # Elsewhere a genuine 100 in E means z.
    if not "25R-06" <= run_id <= "25R-14":
        return cipher
    if run_id == "25R-06":
        cipher = re.sub(r"^1(?=\.)", "4", cipher)
    return re.sub(r"\b(70|10[0-9])\b", lambda m: "78" if m[0] == "70" else str(int(m[0]) - 20), cipher)


def decode_run(cipher_str: str, active: str, indicators, alphabets, nomenclator):
    words_out = []
    tokens = []
    raw_words = [w for w in re.split(r"[\s.]+", cipher_str.strip()) if w]
    for rw in raw_words:
        groups = [g for g in rw.split(",") if g]
        if len(groups) == 1 and groups[0] in indicators:
            active = indicators[groups[0]]
            tokens.append(groups[0])
            words_out.append(f"<{groups[0]}>")
            continue
        if len(groups) == 1 and len(groups[0]) == 3 and groups[0].isdigit() and groups[0] not in alphabets.get(active, {}):
            tok = groups[0]
            tokens.append(tok)
            words_out.append(nomenclator.get(tok, f"[{tok}]"))
            continue
        letters = []
        for g in groups:
            tokens.append(g)
            if g in alphabets.get(active, {}):
                letters.append(alphabets[active][g])
            elif g in nomenclator:
                letters.append(nomenclator[g])
            else:
                letters.append(f"[{g}]")
        words_out.append("".join(letters))
    joined = " ".join(words_out)
    joined = re.sub(r"<(\d+)>\s+", r"<\1>", joined)
    return joined, active, tokens


def main(trans_path=TRANS_PATH, out_path=OUT_PATH):
    indicators, alphabets, nomenclator = load_key(KEY_PATH)
    active = "A"
    out_lines = [
        f"# Mechanical decryption of {trans_path.name} via key.tsv",
        "# Indicators: <6>=10-32 forward (A), <3>=10-32 shifted (B), <5>=33-55 forward (C), <4>=78-100 (E, 25R-06 to 25R-14, after correcting the original copy).",
        "# Contemporarily glossed nomenclator codes appear in {braces}; unglossed 3-digit codes in [brackets].",
        "",
    ]
    all_tokens = []
    run_count = 0
    for raw in trans_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        run_id, ctx, cipher = [p.strip() for p in line.split("|", 2)]
        dec, active, toks = decode_run(corrected_groups(run_id, cipher), active, indicators, alphabets, nomenclator)
        all_tokens.extend(toks)
        run_count += 1
        out_lines.append(f"{run_id:<6} | {ctx:<45} | {dec}")

    distinct = len(set(all_tokens))
    out_lines.append("")
    out_lines.append(f"# Measured: runs={run_count}, tokens={len(all_tokens)}, distinct={distinct}")
    out_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Decoded {run_count} runs, {len(all_tokens)} tokens, {distinct} distinct tokens.")


if __name__ == "__main__":
    main()
    main(*ENCLOSURE)
