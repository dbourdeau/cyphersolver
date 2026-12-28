"""Key replay module for targets/pichon1900 (French Legation Peking, System 1, 4 June 1900)."""
import pathlib
import re

HERE = pathlib.Path(__file__).parent

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "decryption_473.txt, decryption_475.txt (code groups from George Lasry, ww1ciphers.com)",
    "reading": "reading_473.md, reading_475.md",
}


def _load_key():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        next(f)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2:
                key[parts[0]] = parts[1]
    return key


def mechanical():
    key = _load_key()
    out = []
    for label, fname in (("img473", "decryption_473.txt"), ("img475", "decryption_475.txt")):
        words = []
        with open(HERE / fname, encoding="utf-8") as f:
            for line in f:
                if line.startswith("#") or not line.strip():
                    continue
                parts = line.rstrip("\n").split("\t")
                code = parts[1]
                val = key.get(code)
                if val == ".":
                    # Punctuation unit carries no letters; skip so word alignment matches fold()
                    continue
                if val is None:
                    words.append([(code, None)])
                else:
                    # Multi-word code group splits into individual reading words
                    toks = re.findall(r"[A-Za-zÀ-ÿ0-9]+", val)
                    for idx, tok in enumerate(toks):
                        u = code if idx == 0 else f"{code}.{idx+1}"
                        words.append([(u, tok)])
        out.append((label, words))
    return out


def _extract_reading(fname):
    text = (HERE / fname).read_text(encoding="utf-8")
    m = re.search(r"## Reading\n\n(.*?)\n\n## Unread", text, flags=re.S)
    assert m, f"Could not find ## Reading section in {fname}"
    body = m.group(1).strip()
    # Replace apostrophes and hyphens with spaces so multi-word tokens like l'Amiral / Ta-kou align 1:1 with mechanical()
    body = re.sub(r"['’\-]", " ", body)
    return body


def reading():
    return {
        "img473": _extract_reading("reading_473.md"),
        "img475": _extract_reading("reading_475.md"),
    }
