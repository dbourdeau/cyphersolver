"""Replay script for hopken1741_jul31_id2248 (Catalogue #2248, R0003636_00045 & R0003636_00047)."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY = {}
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
        # Strip bracketed cleartext before extracting cipher groups
        cipher_only = re.sub(r"\[[^\]]+\]", " ", body)
        for g in re.findall(r"\b\d{4}\b", cipher_only):
            units.append((g, key.get(g)))
    return [("cipher", [units])]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Continuous reading\s*\n+(.*?)(?:\n## |\Z)", text, re.S)
    body = m.group(1).strip() if m else text.strip()
    # Drop markdown subheadings and clear-text passages marked with ⟨...⟩
    body = "\n".join(ln for ln in body.splitlines() if not ln.lstrip().startswith("#"))
    body = re.sub(r"⟨[^⟩]*⟩", " ", body)
    # Strip inline 4-digit code labels inside editorial brackets: [1406: pa] -> [pa]
    body = re.sub(r"\[[a-z]*\d{4}:\s*([^\]]+)\]", r"[\1]", body)
    body = re.sub(r"\[cancelled:[^\]]+\]", "[fwerfa]", body)
    return {"cipher": re.sub(r"\s+", " ", body).strip()}


if __name__ == "__main__":
    sections = mechanical()
    units = sections[0][1][0]
    total = len(units)
    mapped = sum(1 for _, v in units if v is not None)
    print(f"Replay OK: {mapped}/{total} groups mapped ({100.0 * mapped / total:.2f}%).")
