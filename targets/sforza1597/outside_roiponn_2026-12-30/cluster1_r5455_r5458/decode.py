#!/usr/bin/env python3
"""Self-contained deterministic replay for Cluster 1: R5455 + R5458 (standard library only, relative paths)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DELIMS = {"/", ".", "..", "|", ","}
NOMENCLATORS = {"star", "cc"}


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


def replay(trans_path: Path, key: dict, out_path: Path) -> list:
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
                elif tok in NOMENCLATORS:
                    if cur:
                        words.append(cur)
                        cur = []
                    words.append([tok])
                else:
                    cur.append(tok)
            if cur:
                words.append(cur)
            dec = []
            for w in words:
                if w == ["star"]:
                    dec.append("[STAR]")
                elif w == ["cc"]:
                    dec.append("[CC]")
                else:
                    pt = "".join("" if key[t] == "_" else key[t] for t in w)
                    if pt:
                        dec.append(pt)
            out_lines.append(f"{lid}: " + " ".join(dec))
    out_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return out_lines


def main():
    key = load_key(HERE / "key.tsv")
    r55 = replay(HERE / "r5455_transcription.txt", key, HERE / "r5455_decryption.txt")
    r58 = replay(HERE / "r5458_transcription.txt", key, HERE / "r5458_decryption.txt")
    print("=== R5455 DETERMINISTIC REPLAY ===")
    for s in r55:
        print(" ", s)
    print("\n=== R5458 DETERMINISTIC REPLAY ===")
    for s in r58:
        print(" ", s)


if __name__ == "__main__":
    main()
