"""Replay adapter for hopken1740_code3/addendum_2026-12-25_R0003637_00231-00244.

Reads ../key.tsv (targets/hopken1740_code3/key.tsv, unchanged), transcription_*.txt,
and parses reading.md directly.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE.parent / "key.tsv"
SPREADS = ["00231", "00236", "00240", "00244"]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv",
    "transcription": "transcription_00231.txt, transcription_00236.txt, transcription_00240.txt, transcription_00244.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for line in KEY_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    for sp in SPREADS:
        units = []
        for line in (HERE / f"transcription_{sp}.txt").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            body = line.split(":", 1)[1] if ":" in line else line
            for g in re.findall(r"\b\d{4}\b", body):
                units.append((g, key.get(g)))
        out.append((f"R0003637_{sp}", [units]))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    out = {}
    for sp in SPREADS:
        sec_id = f"R0003637_{sp}"
        m = re.search(rf"## Spread {sec_id}\s*\n+(.*?)(?:\n## |\Z)", text, re.S)
        assert m, f"Missing section ## Spread {sec_id} in reading.md"
        body = m.group(1).strip()
        body = re.sub(r"⟨[^⟩]*⟩", " ", body)
        body = re.sub(r"\[\d{4}:\s*\?\]", "[..]", body)
        body = re.sub(r"\[\d{4}:\s*([^\]]+)\]", r"[\1]", body)
        out[sec_id] = re.sub(r"\s+", " ", body).strip()
    return out


if __name__ == "__main__":
    tot_u = tot_m = 0
    for sec_id, blocks in mechanical():
        units = blocks[0]
        m = sum(1 for _, v in units if v is not None)
        print(f"{sec_id}: {m}/{len(units)} groups mapped ({100.0*m/len(units):.2f}%)")
        tot_u += len(units); tot_m += m
    print(f"TOTAL: {tot_m}/{tot_u} groups mapped ({100.0*tot_m/tot_u:.2f}%)")
