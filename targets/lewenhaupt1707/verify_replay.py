#!/usr/bin/env python3
"""verify_replay.py - Replay key.tsv over all transcriptions of lewenhaupt1707 and verify exact match."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        code, val = line.split("\t", 1)
        key[code.strip()] = val.strip()
    return key


def replay_file(key: dict[str, str], transcr: pathlib.Path) -> str:
    out = []
    for i, ln in enumerate(transcr.read_text(encoding="utf-8").splitlines(), 1):
        parts = []
        for t in ln.split():
            if t == "|":
                parts.append(" | ")
            elif t == "?":
                parts.append("[?]")
            elif t in key:
                v = key[t]
                if v == "":
                    parts.append("·")
                else:
                    parts.append(f" {v} " if int(t) >= 400 else v)
            else:
                parts.append(f" [{t}] ")
        out.append(f"L{i:02d}: " + "".join(parts).strip())
    return "\n".join(out) + "\n"


def main() -> int:
    k_top = (HERE / "key.tsv").read_text(encoding="utf-8")
    k_frozen = (HERE / "verification" / "key_v1.tsv").read_text(encoding="utf-8")
    if k_top != k_frozen:
        print("FAIL: key.tsv differs from verification/key_v1.tsv", file=sys.stderr)
        return 1

    key = load_key(HERE / "key.tsv")
    for name in ("00182", "00183", "00185"):
        got = replay_file(key, HERE / f"transcription_{name}.txt")
        want = (HERE / f"decryption_{name}.txt").read_text(encoding="utf-8")
        if got != want:
            print(f"FAIL: decryption_{name}.txt differs from replay", file=sys.stderr)
            return 1
        print(f"OK {name}: exact mechanical replay match")

    print(f"PASS: key.tsv ({len(key)} entries) == verification/key_v1.tsv; all 3 replays verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
