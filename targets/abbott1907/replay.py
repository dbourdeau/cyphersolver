"""Reapply shared Caesar +1 key.tsv across the 7 postcards (cat. 7198, 7200-7204, and HCPortal 1400)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SOURCES = dict(
    key="key.tsv",
    reading="cards/*/reading.md",
    transcription="cards/*/transcription.txt",
)
DIVIDED = True
POLYPHONY = {}
DOCS = ["7200", "7201", "7202", "7203", "7204", "7198", "hcp1400"]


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
            groups = [g.split() for g in re.split(r"\s{2,}", m.group(2).strip()) if g.strip()]
            out.append((m.group(1), groups))
    return out


def mechanical():
    key = load_key()
    res = []
    for doc in DOCS:
        for lbl, groups in parse_lines(ROOT / "cards" / doc / "transcription.txt"):
            res.append((f"{doc}:{lbl}", [[(t, key.get(t)) for t in g] for g in groups]))
    return res


def reading():
    out = {}
    for doc in DOCS:
        for line in (ROOT / "cards" / doc / "reading.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#\s*@(L\d+):\s*(.*)$", line.strip())
            if m:
                out[f"{doc}:{m.group(1)}"] = m.group(2).strip()
    return out


if __name__ == "__main__":
    key = load_key()
    for doc in DOCS:
        lines = parse_lines(ROOT / "cards" / doc / "transcription.txt")
        dec_lines = [f"{lbl}: " + " ".join("".join(key[t] for t in g) for g in groups) for lbl, groups in lines]
        existing = (ROOT / "cards" / doc / "decryption.txt").read_text(encoding="utf-8").strip().splitlines()
        assert dec_lines == existing, f"Mismatch on {doc}: {dec_lines} != {existing}"
        print(f"{doc}: OK ({sum(len(g) for _, gs in lines for g in gs)} letters)")
