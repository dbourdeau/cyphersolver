#!/usr/bin/env python3
"""Deterministic stateful decoder for Adriaan Paets to Gaspar Fagel, 12 February 1675 (NL-HaNA 3.01.18 inv. 385, scans 0152R-0153R).

Uses key.tsv (Alphabets A and B switched by 1-digit indicators 8/6 -> A, 3 -> B + glossed nomenclator codes 137, 194, 255).
Unglossed 3-digit nomenclator codes remain as [NNN].
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path):
    alphabets = {"A": {}, "B": {}}
    indicators = {}
    nom = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("alphabet\t"):
            continue
        alpha, code, val = [x.strip() for x in line.split("\t")[:3]]
        if alpha == "IND":
            indicators[code] = val.split("_", 1)[1]
        elif alpha == "NOM":
            nom[code] = val
        else:
            alphabets[alpha][code] = val
    return alphabets, indicators, nom


def main() -> None:
    alphabets, indicators, nom = load_key(HERE / "key.tsv")
    active = "A"
    out_lines = [
        "# Mechanical decryption of transcription_1675-02-12.txt via key.tsv",
        "# Indicators 8/6 -> A, 3 -> B; glossed codes in {braces}; unglossed 3-digit codes in [brackets].",
        "",
    ]
    total_tokens = 0
    distinct_tokens = set()
    for raw in (HERE / "transcription_1675-02-12.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        rid, cue, body = [x.strip() for x in raw.split("|", 2)]
        words = []
        for grp in body.split():
            w = []
            for tok in grp.split(","):
                tok = tok.strip()
                if not tok:
                    continue
                total_tokens += 1
                distinct_tokens.add(tok)
                if tok in indicators and rid != "R09":
                    active = indicators[tok]
                elif tok in nom:
                    w.append(nom[tok])
                elif tok in alphabets[active]:
                    w.append(alphabets[active][tok])
                else:
                    w.append(f"[{tok}]")
            if w:
                words.append("".join(w))
        out_lines.append(f"{rid:4s} | {active} | {cue:36s} | {' '.join(words)}")
    (HERE / "decryption_1675-02-12.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines))
    print(f"\n# Measured: tokens={total_tokens}, distinct={len(distinct_tokens)}")


if __name__ == "__main__":
    main()
