"""Mechanical replay for perezromero1918_once (catalogue #12996)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {"K3:j": ["e", "p"], "K5:j": ["o", "s"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

CLEAR = ("Tokio,", "Señor Presidente:", "M. Pérez", "No. 1033", "Sírvase usted aceptar")


def _letters():
    """The cipher passages of reading.md, one text per letter (the clear heading and closing lines left out)."""
    out, cur = {}, None
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## Letter "):
            cur = "L" + ln.split()[2]
            out[cur] = []
        elif cur and ln.startswith("> ") and not ln[2:].startswith(CLEAR):
            out[cur].append(ln[2:])
    return {k: " ".join(v) for k, v in out.items()}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    """Each letter as one run: the segments (split at the clerk's phase slips) are joined again, each with its own phase."""
    mp = load_key()
    segs = {}
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        sid, ph_s, ct = ln.split("\t", 2)
        ph = int(ph_s)
        pairs = []
        for i, ch in enumerate(ct.strip()):
            unit = f"K{((i + ph) % 5) + 1}:{ch}"
            pairs.append((unit, mp.get(unit, None)))
        segs.setdefault(sid.strip().split("_")[0], []).extend(pairs)
    for sid, pairs in segs.items():
        yield sid, [pairs]


def reading():
    return _letters()


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for _, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} cipher letters ({n_map} mapped, {n_tot - n_map} unmapped).")
