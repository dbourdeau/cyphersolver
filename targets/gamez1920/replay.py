#!/usr/bin/env python3
"""Deterministic replay and docs/_replay.py adapter for gamez1920 (FAPECFT CFCC_0020_2821)."""

from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def load_key(path: Path = HERE / "key.tsv") -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("cipher\t"):
            continue
        parts = line.split("\t")
        key[parts[0]] = parts[1]
    return key


def decode_text(ct: str, key: dict[str, str]) -> str:
    return "".join(key.get(ch, ch) if ch.isalpha() else ch for ch in ct.lower())


def mechanical():
    key = load_key()
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        pid, ct = line.split("\t", 1)
        words = []
        for w in ct.strip().split():
            words.append([(ch, key.get(ch)) for ch in w.lower() if ch.isalpha()])
        out.append((pid, words))
    return out


def reading():
    return {
        "P1": "jefe del dep de inteli gencia de este lugar",
        "P2": "este señor me ruega que nose dijera que él daba esta información",
    }


def main() -> None:
    key = load_key()
    out_lines = []
    total_letters = 0
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        pid, ct = line.split("\t", 1)
        pt = decode_text(ct, key)
        n = sum(ch.isalpha() for ch in ct)
        total_letters += n
        out_lines.append(f"{pid}\t{pt}")
        print(f"{pid} ({n} letters):")
        print(f"  CT: {ct}")
        print(f"  PT: {pt}")
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"\nTotal cipher letters decoded: {total_letters} across {len(out_lines)} passages.")


if __name__ == "__main__":
    main()
