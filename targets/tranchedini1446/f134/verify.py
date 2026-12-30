#!/usr/bin/env python3
"""Independent verification for BnF ital. 1583 f. 134 (DECODE R7905, 27 Nov 1446)."""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as dec  # noqa: E402

GLOSSES = {
    "R1_L02": "conte dolce in toscana",
    "R2_L03": "a le stantie",
    "R3_L05": "ia del duca",
    "R4_L05": "le gente d'arme in toscana non",
    "R5_L05": "per venetiani",
    "R6_L06": "le compagnie",
    "R7_L07": "fiorentini",
}


def norm(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower())


def count_cipher_words(reading_path: Path) -> tuple[int, int, list[str]]:
    raw = reading_path.read_text(encoding="utf-8")
    m = re.search(r"## Reading\s*\n(.*)", raw, re.S)
    body = m.group(1) if m else raw
    c_only = re.sub(r"\*[^*]+\*", " ", body)
    toks = re.findall(r"\[\?\]|\[\.\.\.\][A-Za-zÀ-ÿ]*|S\.V\.|[A-Za-zÀ-ÿ]+(?:'[A-Za-zÀ-ÿ]+)?", c_only)
    holes = [t for t in toks if t.startswith("[")]
    return len(toks) - len(holes), len(toks), holes


def main() -> None:
    key = dec.load_key(dec.find_key())
    expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
    actual = dec.decode_file(HERE / "transcription.txt", key)
    assert actual == expected, "MISMATCH between decode.py output and decryption.txt!"
    print("[PASS] Deterministic byte-for-byte replay of f134/decryption.txt")

    total_undamaged = 0
    matched_runs = 0
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^(R\d+_[^:]+):(.*)$", line)
        if not m:
            continue
        label = m.group(1)
        toks = [t for idx, ch in enumerate(m.group(2).split("|")) if idx % 2 == 1 for t in ch.strip().split()]
        undam = [t for t in toks if t != "HOLE_STAIN"]
        total_undamaged += len(undam)
        plain = "".join(dec.decode_token(t, key) for t in undam)
        g = GLOSSES[label]
        ok = norm(plain) == norm(g)
        if ok:
            matched_runs += 1
        print(f"  {label}: {len(undam)} undamaged signs -> '{plain.strip()}' vs gloss '{g}' [{'MATCH' if ok else 'DIFF'}]")

    assert matched_runs == len(GLOSSES), f"Only {matched_runs}/{len(GLOSSES)} runs matched glosses!"
    print(f"[PASS] All {matched_runs}/{len(GLOSSES)} runs ({total_undamaged}/{total_undamaged} = 100.0% undamaged signs) match contemporary interlinear glosses exactly.")

    sure_w, tot_w, hole_list = count_cipher_words(HERE / "reading_f134.md")
    print(f"[WORDS] Strict cipher-only word count: {sure_w}/{tot_w} ({100*sure_w/tot_w:.2f}% sure) | Physical damage holes ({len(hole_list)}): {hole_list}")


if __name__ == "__main__":
    main()
