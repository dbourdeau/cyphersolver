"""Replay adapter for hopken1741_code2_bundle (Cat. #2247): parses reading.md directly against key.tsv + transcription.txt."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    k = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip().isdigit():
            k[parts[0].strip()] = parts[1].strip()
    return k


def _parse_transcription():
    lines = {}
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        lbl, body = s.split(":", 1)
        # Strip inline clear [...] so only cipher 4-digit groups enter mechanical()
        cipher_only = re.sub(r"\[[^\]]+\]", " ", body)
        groups = re.findall(r"\b\d{4}\b", cipher_only)
        if groups:
            lines[lbl.strip()] = groups
    return lines


def _parse_reading():
    out = {}
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d{3}[LR]\d{2}):\s*(.+)$", ln.strip())
        if not m:
            continue
        lbl, body = m.group(1), m.group(2)
        # Strip clear ⟨...⟩ passages; keep cipher words and bracketed open-code tokens
        cleaned = re.sub(r"⟨[^⟩]+⟩", " ", body)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        out[lbl] = cleaned
    return out


def mechanical():
    k = _load_key()
    for lbl, groups in _parse_transcription().items():
        # Emit all cipher groups on this line as one undivided stream (DIVIDED = False)
        yield lbl, [[(g, k.get(g)) for g in groups]]


def reading():
    return _parse_reading()


if __name__ == "__main__":
    k = _load_key()
    tr = _parse_transcription()
    rd = _parse_reading()
    assert set(tr.keys()) == set(rd.keys()), "Line mismatch between transcription.txt and reading.md"
    tot = sum(len(v) for v in tr.values())
    mp = sum(1 for v in tr.values() for g in v if g in k)
    print(f"Lines: {len(tr)}, groups: {mp}/{tot} ({100*mp/tot:.2f}%) mapped by frozen key_1742.tsv.")
