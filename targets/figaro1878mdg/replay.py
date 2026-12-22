"""Unified mechanical replay for all 4 Le Figaro M. D. G. / G. D. M. notices (#5710, #5711, #5713, #5834)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTICES = ["5710", "5711", "5713", "5834"]
SOURCES = {"key": "key.tsv", "transcription": "notices/*/transcription.txt", "reading": "notices/*/reading.md"}
DIVIDED = False
POLYPHONY = {}


def _load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("	")
        key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    for cid in NOTICES:
        p = HERE / "notices" / cid / "transcription.txt"
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            lbl, body = line.split(":", 1)
            toks = [t for t in body.replace("/", " ").split() if t]
            out.append((f"{cid}:{lbl.strip()}", [[(t, key.get(t)) for t in toks]]))
    return out


def reading():
    out = {}
    for cid in NOTICES:
        p = HERE / "notices" / cid / "reading.md"
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#\s*@(\S+):\s*(.+)$", line.strip())
            if m:
                out[f"{cid}:{m.group(1)}"] = m.group(2).strip()
    return out


if __name__ == "__main__":
    m = mechanical()
    r = reading()
    assert len(m) == len(r), f"Mismatch {len(m)} vs {len(r)}"
    print(f"figaro1878mdg replay OK: {len(m)} lines across {len(NOTICES)} notices")
