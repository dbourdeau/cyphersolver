"""Key replay for saintromain1668 (BnF Melanges de Colbert 149, ff. 116v-117r)."""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY = {"dr": ["o"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def load_key():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        next(f)
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            code, val, *_ = line.split("\t")
            key[code] = val
    return key


def mechanical():
    key = load_key()
    units = []
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, rest = line.split(": ", 1)
            for tok in rest.split():
                units.append((tok, key.get(tok)))
    return [("ff. 116v-117r", [units])]


def reading():
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Text\s+(.+?)\Z", txt, re.S)
    body = m.group(1).strip() if m else txt.strip()
    return {"ff. 116v-117r": body}


if __name__ == "__main__":
    key = load_key()
    out_lines = [
        "# Mechanical decryption of transcription.txt via key.tsv (saintromain1668)",
        "# Open codes not in key.tsv are shown as [code].",
        "",
    ]
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lid, rest = line.split(": ", 1)
            toks = rest.split()
            dec = "".join(key[t] if t in key else f"[{t}]" for t in toks)
            out_lines.append(f"{lid}: {dec}")
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("Wrote decryption.txt")
