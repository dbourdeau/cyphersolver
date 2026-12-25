"""Replay script for abbott1907jul22 (Catalogue #7198, W. Abbott postcard, 22 July 1907)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SOURCES = dict(
    key="key.tsv",
    reading="reading.md",
    transcription="transcription.txt",
)
DIVIDED = True
POLYPHONY = {}


def load_key():
    key = {}
    for line in (ROOT / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = load_key()
    res = []
    for line in (ROOT / "transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(L\d+):\s*(.*)$", line.strip())
        if m:
            groups = [g.split() for g in re.split(r"\s{2,}", m.group(2).strip()) if g.strip()]
            res.append((m.group(1), [[(t, key.get(t)) for t in g] for g in groups]))
    return res


def reading():
    out = {}
    for line in (ROOT / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#\s*@(L\d+):\s*(.*)$", line.strip())
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


if __name__ == "__main__":
    secs = mechanical()
    units = [u for _, ws in secs for w in ws for u in w]
    mapped = sum(1 for _, v in units if v is not None)
    print(f"Replay OK: {mapped}/{len(units)} letters mapped ({100.0 * mapped / len(units):.1f}%).")
