#!/usr/bin/env python3
"""Deterministic mechanical replay of key_danish_chancery_1655_1667.tsv on transcription.txt."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        code, val = line.split("\t", 1)
        key[code.strip()] = val.strip()
    return key

def main():
    key = load_key(HERE / "key_danish_chancery_1655_1667.tsv")
    lines = (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
    out = []
    tot = dec = unk = 0
    for line in lines:
        if not line.startswith("P"):
            continue
        pid, body = line.split(":", 1)
        toks = body.strip().split()
        vals = []
        for t in toks:
            if t == "?":
                vals.append("[DEL]")
                continue
            tot += 1
            if t in key:
                dec += 1
                vals.append(key[t])
            else:
                unk += 1
                vals.append(f"[{t}]")
        out.append(f"{pid}: " + " ".join(vals))
    print(f"Mechanical replay: {dec}/{tot} ({100*dec/tot:.2f}%) decoded, {unk} residual")
    for o in out:
        print(" ", o)
    dec_path = HERE / "decryption.txt"
    expected = "\n".join(out) + "\n"
    if dec_path.exists():
        actual = "\n".join(l for l in dec_path.read_text(encoding="utf-8").splitlines() if l.startswith("P")) + "\n"
        assert actual == expected, "decryption.txt mismatch!"
        print("OK: decryption.txt matches mechanical replay byte-for-byte.")

if __name__ == "__main__":
    main()
