#!/usr/bin/env python3
"""Self-contained deterministic replay for R5450 (standard library only, relative paths)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DELIMS = {"/", ".", ","}


def load_key(path: Path) -> dict:
    key = {}
    with path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("glyph"):
                continue
            g, pt, _ = ln.split("\t")
            key[g] = pt
    return key


def replay(trans_path: Path, key: dict) -> list:
    out_lines = []
    with trans_path.open(encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split()
            lid = parts[0]
            words, cur = [], []
            for tok in parts[1:]:
                if tok in DELIMS:
                    if cur:
                        words.append(cur)
                        cur = []
                else:
                    cur.append(tok)
            if cur:
                words.append(cur)
            dec = []
            for w in words:
                if len(w) == 1 and w[0].startswith("{"):
                    dec.append(w[0])
                else:
                    dec.append("".join(key[t] for t in w))
            out_lines.append(f"{lid}: " + " ".join(dec))
    return out_lines


def main():
    key = load_key(HERE / "key.tsv")
    out_lines = replay(HERE / "r5450_transcription.txt", key)
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("=== R5450 DETERMINISTIC REPLAY ===")
    for s in out_lines:
        print(" ", s)


if __name__ == "__main__":
    main()
