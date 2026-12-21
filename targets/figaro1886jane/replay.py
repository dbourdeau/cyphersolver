"""Reapply shared key.tsv to both 1886 Jane notices (cat. 5939 and 5941)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SOURCES = dict(
    key="key.tsv",
    reading="notices/*/reading.md",
    transcription="notices/*/transcription.txt",
)
DIVIDED = False
POLYPHONY = {}
DOCS = ["5939", "5941"]


def load_key():
    key = {}
    for line in (ROOT / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def parse_lines(path):
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(L\d+):\s*(.*)$", line.strip())
        if m:
            out.append((m.group(1), m.group(2).split()))
    return out


def mechanical():
    key = load_key()
    res = []
    for doc in DOCS:
        for lbl, toks in parse_lines(ROOT / "notices" / doc / "transcription.txt"):
            res.append((f"{doc}:{lbl}", [[(t, key.get(t)) for t in toks]]))
    return res


def reading():
    out = {}
    for doc in DOCS:
        for line in (ROOT / "notices" / doc / "reading.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#\s*@(L\d+):\s*(.*)$", line.strip())
            if m:
                out[f"{doc}:{m.group(1)}"] = m.group(2).strip()
    return out


if __name__ == "__main__":
    key = load_key()
    for doc in DOCS:
        lines = parse_lines(ROOT / "notices" / doc / "transcription.txt")
        dec_lines = [f"{lbl}: " + "".join(key[t] for t in toks) for lbl, toks in lines]
        existing = (ROOT / "notices" / doc / "decryption.txt").read_text(encoding="utf-8").strip().splitlines()
        assert dec_lines == existing, f"Mismatch on {doc}: {dec_lines} != {existing}"
        print(f"{doc}: OK ({sum(len(t) for _, t in lines)} tokens)")
