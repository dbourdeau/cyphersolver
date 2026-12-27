"""Key replay for Athanasius Kircher's 12x12 syllable grid (APUG 563 ff. 179v & 181r, Cat. #478)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READING_TEXT = (
    "Serenissime Princeps, "
    "Tot tibi sint, Princeps, grates, quot sidera coelo, "
    "Quot pisces pelago, quot arenae in littore ponti, "
    "Quot coeli volucres, Cereris quot grana per arva, "
    "Pro donis, queis Musa tuum mea pandere mundo "
    "Magnae anima[e] meritum possit; sis quantus in orbe, "
    "Ingenio, libris quantus, virtutis honore "
    "Dux sit Augustus, libris mea Musa docebit. "
    "Vale, S. Romani Imperij decus. "
    "Serenita[ta]tis Vestrae humilis et devotus servus Athanasius."
)

def mechanical():
    nums = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["key_grid_f179v"]
    syls = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        syls.append(body.strip().split())
    pos = {}
    for r in range(12):
        for c in range(12):
            pos[nums[r][c]] = syls[r][c]
    units = []
    for n in range(1, 145):
        raw = pos[n]
        clean = raw.replace("=", "").replace("-", "").replace(".", "")
        units.append((str(n), clean))
    return [("apug563_179v_181r", [units])]

def reading():
    return {"apug563_179v_181r": READING_TEXT}
