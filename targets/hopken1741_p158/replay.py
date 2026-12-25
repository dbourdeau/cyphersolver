"""Key replay for Höpken & Carlson R0003635_00158 (early 1741, Cat. #2247)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key_1742.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {
    "158L_01": "wändening att köpa sk[inn]waror måtte få gå til",
    "158L_02": "de ryskae sedan att befred de ryskae ej måtte få ha",
    "158L_03": "fwa någon com[..]nication med persianerne",
    "158L_04": "i går har ibrahim effend[i] translaterat",
    "158L_05": "grefwen [..]s memorial samt satt i ordning alt hvad",
    "158L_06": "som vore dragne förut discourerat på det att ha",
    "158L_07": "n måtte kunna gifwa al[..]sammans på en",
    "158L_08": "gång til storvizirenen men han hand ej blifwa fä",
    "158L_09": "rdig för än storvizirenen blef af sultan efterskic",
    "158L_10": "kad",
    "158R_01": "det försäkras att storvizirenen redan låtit sä",
    "158R_02": "ga ho[no]m att om han ej wile komma med",
    "158R_03": "all modestie och skicckelighet så gior",
    "158R_04": "de han bättre att wända om tilbakars",
    "158R_05": "hvar äst han är kommen [..]rån"
}

def load_key():
    mp = {}
    for line in (HERE / "key_1742.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) >= 2 and p[0].strip().isdigit():
            mp[p[0].strip()] = p[1].strip()
    return mp

def mechanical():
    mp = load_key()
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        label, body = [x.strip() for x in line.split("|", 1)]
        units = []
        for tok in body.split():
            if tok.startswith("<") and tok.endswith(">"):
                units.append((None, tok[1:-1]))
            else:
                units.append((tok, mp.get(tok)))
        out.append((label, [units]))
    return out

def reading():
    return dict(READINGS)
