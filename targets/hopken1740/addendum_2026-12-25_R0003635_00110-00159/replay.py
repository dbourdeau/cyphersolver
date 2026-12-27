"""Replay adapter for hopken1740/addendum_2026-12-25_R0003635_00110-00159 (Cat. #2247):
parses continuous per-image Swedish reading from reading.md against ../key_1742.tsv and transcription.txt."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE.parent / "key_1742.tsv"
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key_1742.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}
IMAGES = ("00110", "00111", "00112", "00159")


def _load_key():
    k = {}
    for ln in KEY_FILE.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2 and re.match(r"^\d{4}$", parts[0].strip()):
            k[parts[0].strip()] = parts[1].strip()
    return k


def _parse_transcription():
    by_img = {img: [] for img in IMAGES}
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        lbl, body = s.split(":", 1)
        m = re.match(r"^(\d{3})[LRS]\d{2}$", lbl.strip())
        if not m:
            continue
        img = "00" + m.group(1)
        cipher_only = re.sub(r"\[[^\]]+\]", " ", body)
        by_img[img].extend(re.findall(r"\b\d{4}\b", cipher_only))
    return by_img


def _parse_reading():
    out = {}
    cur = None
    buf = []
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+Image\s+`R0003635_(\d{5})`", ln.strip())
        if m:
            if cur is not None:
                out[cur] = " ".join(buf)
            cur = m.group(1)
            buf = []
            continue
        if cur is not None and ln.strip():
            # Strip inline clear ⟨...⟩ passages; leave cipher text and bracketed marks intact
            cleaned = re.sub(r"⟨[^⟩]+⟩", " ", ln.strip())
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
            if cleaned:
                buf.append(cleaned)
    if cur is not None:
        out[cur] = " ".join(buf)
    return out


def mechanical():
    k = _load_key()
    by_img = _parse_transcription()
    return [(img, [[(g, k.get(g)) for g in by_img[img]]]) for img in IMAGES]


def reading():
    return _parse_reading()


if __name__ == "__main__":
    k = _load_key()
    tr = _parse_transcription()
    rd = _parse_reading()
    assert set(tr.keys()) == set(rd.keys()) == set(IMAGES)
    for img in IMAGES:
        tot = len(tr[img])
        mp = sum(1 for g in tr[img] if g in k)
        print(f"{img}: {mp}/{tot} ({100*mp/tot:.2f}%) groups in ../key_1742.tsv")
