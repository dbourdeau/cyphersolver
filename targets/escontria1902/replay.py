"""Key replay for escontria1902 (CEHM-Carso Fondo DLI, DLI.34.6727.1)."""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent

DIVIDED = False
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


def parse_line(rest):
    """Yield ('clear', text) or ('cipher', tok) from a transcription line."""
    for m in re.finditer(r"\{([^}]+)\}|(\S+)", rest):
        if m.group(1) is not None:
            yield ("clear", m.group(1))
        else:
            yield ("cipher", m.group(2))


def mechanical():
    key = load_key()
    units = []
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            _, rest = line.split(": ", 1)
            for kind, tok in parse_line(rest):
                if kind == "clear":
                    units.append((None, tok))
                else:
                    units.append((tok, key.get(tok)))
    return [("DLI.34.6727.1", [units])]


def reading():
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Text\s+(.+?)\Z", txt, re.S)
    body = m.group(1).strip() if m else txt.strip()
    return {"DLI.34.6727.1": body}


if __name__ == "__main__":
    key = load_key()
    out_lines = [
        "# Mechanical decryption of transcription.txt via key.tsv (escontria1902)",
        "# Clear Spanish words from the telegram form are shown in {braces}.",
        "",
    ]
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lid, rest = line.split(": ", 1)
            parts = []
            for kind, tok in parse_line(rest):
                if kind == "clear":
                    parts.append(" {" + tok + "} ")
                else:
                    parts.append(key.get(tok, f"[{tok}]"))
            dec = re.sub(r"\s+", " ", "".join(parts)).strip()
            out_lines.append(f"{lid}: {dec}")
    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("Wrote decryption.txt")
