"""Replay script for hopken1742_code3_bundle (Catalogue #2244, R0003637_00201/00202/00248/00249)."""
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

SECTIONS = [
    ("R0003637_00201", "transcription_00201.txt"),
    ("R0003637_00202", "transcription_00202.txt"),
    ("R0003637_00248", "transcription_00248.txt"),
    ("R0003637_00249", "transcription_00249.txt"),
]


def _load_key():
    key = {}
    for line in (HERE / "../key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    for sec_name, fname in SECTIONS:
        units = []
        for line in (HERE / fname).read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            body = line.split(":", 1)[1] if ":" in line else line
            cipher_only = re.sub(r"\[[^\]]+\]", " ", body)
            for g in re.findall(r"\b\d{4}\b", cipher_only):
                units.append((g, key.get(g)))
        out.append((sec_name, [units]))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    out = {}
    for sec_name, _ in SECTIONS:
        m = re.search(rf"### {re.escape(sec_name)}\s*\n+(.*?)(?:\n### |\n## |\Z)", text, re.S)
        body = m.group(1).strip() if m else ""
        body = re.sub(r"⟨[^⟩]*⟩", " ", body)
        body = re.sub(r"\[\d{4}:\s*([^\]]+)\]", r"[\1]", body)
        out[sec_name] = re.sub(r"\s+", " ", body).strip()
    return out


if __name__ == "__main__":
    sections = mechanical()
    tot = mapped = 0
    for name, runs in sections:
        u = runs[0]
        m = sum(1 for _, v in u if v is not None)
        tot += len(u)
        mapped += m
        print(f"{name}: {m}/{len(u)} ({100.0 * m / len(u):.2f}%)")
    print(f"Total: {mapped}/{tot} ({100.0 * mapped / tot:.2f}%)")
