"""Test PAR at every filed zz on ff. 151–152, leaving the source keys intact."""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Centers in the half-resolution Gallica details specified in NOTES.md.
SITES = {
    "R12": (36, 1700, 1372), "R17": (23, 1230, 1724),
    "R18": (18, 1091, 1796), "R22": (33, 1470, 121),
    "V13": (22, 1524, 1510), "V16": (38, 1991, 1728),
    "V17": (23, 1605, 1790), "V27": (6, 947, 2487),
    "V30": (35, 2041, 2754), "H1": (16, 759, 734),
}


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (640, 14*78), 255)
    draw = ImageDraw.Draw(out)
    panels = []
    for row, (index, x, y) in SITES.items():
        src = {"R": "r151", "V": "v151", "H": "h152"}[row[0]]
        panels.append((f"{row}.{index}", "rlow" if row == "R22" else src, x, y))
    panels.extend([("24 L06", "mat", 642, 755), ("clear 5", "plain", 800, 420),
                   ("24 L09", "mat", 420, 949), ("clear 7", "plain", 1410, 607)])
    for k, (label, name, x, y) in enumerate(panels):
        with Image.open(folder / (name+".jpg")) as im:
            out.paste(im.crop((x-253, y-36, min(x+307, im.width), y+36)), (76, k*78))
        draw.text((5, k*78+28), label, fill=0)
        draw.line((329, k*78+70, 329, k*78+77), fill=0)
    out.save(folder / "waves.png")


def main():
    key = table(ROOT / "key.tsv")
    assert key["zz"] == ""
    rows = {line.split(":")[0]: line.split()[1:] for line in
            (ROOT / "texts/transcription.txt").read_text().splitlines() if ":" in line}
    assert [(r, i) for r, ts in rows.items() for i, t in enumerate(ts, 1) if t == "zz"] == [
        (r, pos[0]) for r, pos in SITES.items()]
    # Explicit local hypotheses in addition to zz. No spell correction.
    edits = {"R12": {32: "m"}, "R17": {20: "m"}, "R18": {20: "l"},
             "V16": {35: "m"}, "V17": {20: "m", 26: "m"}, "V27": {11: "m"},
             "H1": {17: "m"}}
    spans = [
        ("R12", 32, 42, "montparleetdi"), ("R17", 20, 30, "moyparlionsau"),
        ("R18", 16, 23, "laparoleet"), ("R22", 29, 41, "plusparticulier"),
        ("V13", 22, 34, "parleplus?aultque"), ("V16", 35, 42, "malparceul"),
        ("V17", 20, 28, "mesparcemis"), ("V27", 6, 17, "parouilmemande"),
        ("V30", 32, 37, "sonparti"), ("H1", 15, 21, "aparmisde")]
    for row, start, end, expected in spans:
        def run(value):
            return "".join(value if t == "zz" else edits.get(row, {}).get(i, key[t])
                           for i, t in enumerate(rows[row], 1) if start <= i <= end)
        print(row, start, end, run(""), "->", run("par"))
        assert run("par") == expected
    kv = ROOT / "contributor_tydverk"
    k = table(kv / "key.tsv")
    assert k["WAV3"] == ""
    assert record(kv / "transcription_f151v.txt", "f151v_V30")[-3:] == ["WAV2", "SH", "INVT"]
    f24 = record(kv / "transcription.txt", "f24_L08")[-6:] + record(kv / "transcription.txt", "f24_L09")[:10]
    trial = "".join("par" if t == "WAV3" else k[t] for t in f24)
    print("f24", trial)
    assert trial == "pasantparcesteuile"
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
