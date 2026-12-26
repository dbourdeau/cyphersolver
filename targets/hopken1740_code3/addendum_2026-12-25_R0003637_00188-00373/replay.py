"""Replay adapter for hopken1742_code3_bundle2 (Catalogue #2244, R0003637: 00188, 00371, 00372, 00373).

Reads key.tsv (byte-identical to targets/hopken1740_code3/key.tsv), transcription_*.txt,
and parses reading.md directly (no hardcoded readings table).
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SPREADS = ["00188", "00371", "00372", "00373"]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv",
    "transcription": "transcription_00188.txt, transcription_00371.txt, transcription_00372.txt, transcription_00373.txt",
    "reading": "reading.md",
}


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
