"""Replay script for hopken1740_feb09_p54 (Catalogue #2246, R0003628_00054)."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY = {"1159": ["gon", "gen"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    units = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        body = line.split(":", 1)[1] if ":" in line else line
        cipher_only = re.sub(r"\[[^\]]+\]", " ", body)
        for g in re.findall(r"\b\d{4}\b", cipher_only):
            units.append((g, key.get(g)))
    return [("cipher", [units])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Continuous reading\s*\n+(.*?)(?:\n## |\Z)", text, re.S)
    body = m.group(1).strip() if m else text.strip()
    body = re.sub(r"⟨[^⟩]*⟩", " ", body)
    body = re.sub(r"\[\d{4}:\s*([^\]]+)\]", r"[\1]", body)
    return {"cipher": re.sub(r"\s+", " ", body).strip()}


if __name__ == "__main__":
    sections = mechanical()
    units = sections[0][1][0]
    mapped = sum(1 for _, v in units if v is not None)
    print(f"Replay OK: {mapped}/{len(units)} groups mapped ({100.0 * mapped / len(units):.2f}%).")
