"""Key replay for gonzalez1919_veracruz: key.tsv over transcription.txt, compared with reading.md (docs/_replay.py)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def key():
    return {a: b for a, b in (l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())}


def runs():
    """Cipher runs: the signs between the {clear} passages."""
    out, n = [], 0
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        for part in re.sub(r"\{[^}]*\}", "|", line).split("|"):
            if part.split():
                n += 1
                out.append((f"R{n:02d}", part.split()))
    return out


def mechanical():
    k = key()
    return [(r, [[(u, k.get(u)) for u in units]]) for r, units in runs()]


def reading():
    t = (HERE / "reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦([^⟧]*)⟧", t[t.index("\n## "):])
    rs = runs()
    assert len(spans) == len(rs), (len(spans), len(rs))
    return {r: s for (r, _), s in zip(rs, spans)}


if __name__ == "__main__":
    k = key()
    for r, units in runs():
        print(r + "\t" + "".join(k.get(u) or f"[{u}]" for u in units))
