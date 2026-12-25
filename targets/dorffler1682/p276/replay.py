"""Replay script for dorffler1682oct04 (Catalogue #1772, R0003594_00276R-00277L)."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for line in (HERE / "../key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and re.fullmatch(r"\d+", parts[0].strip()):
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    units = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        body = line.split(":", 1)[1] if ":" in line else line
        body = re.sub(r"\[[^\]]*\]", " ", body)
        for g in re.findall(r"\b\d+\b", body):
            units.append((g, key.get(g)))
    return [("cipher", [units])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Continuous reading\s*\n+(.*?)(?:\n## |\Z)", text, re.S)
    body = m.group(1).strip() if m else text.strip()
    body = re.sub(r"⟨[^⟩]*⟩", " ", body)
    return {"cipher": re.sub(r"\s+", " ", body).strip()}


if __name__ == "__main__":
    sections = mechanical()
    units = sections[0][1][0]
    mapped = sum(1 for _, v in units if v is not None)
    print(f"Replay OK: {mapped}/{len(units)} groups mapped ({100.0 * mapped / len(units):.2f}%).")
