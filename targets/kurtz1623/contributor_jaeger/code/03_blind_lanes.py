"""Richtet isolierte Arbeitsordner für die blinden Abschriften ein (außerhalb des Projektbaums, ohne Schlüssel).

Jede Lane erhält: Bilder der nötigen Briefe, Beispielseiten 12.12.1623, neutrale Zeichenliste (ohne Klartextwerte),
Zeichentafel, stellen.txt (ohne zeitgenössische Auflösung), auftrag.md. Ausgabe: Pfadliste der Lanes.
Aufruf: python3 03_blind_lanes.py <zielbasis>
"""
import json, shutil, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
base = pathlib.Path(sys.argv[1]); base.mkdir(parents=True, exist_ok=True)
st = json.load(open(ROOT / "daten" / "stellen.json"))
vorlage = (ROOT / "prompts" / "B_blind_vorlage.md").read_text()


def zeile(r):
    return (f"- {r['brief']}/{r['nr']}: Bildseite {r['seite'] or 'unbekannt, selbst suchen'} "
            f"(Zeilenmarke der Edition {r['zeile_start']}, weitere im Segment {r['zeilen_im_seg']}). "
            f"Klartext davor: „…{r['kontext_vor'][-110:]}“ | Klartext danach: „{r['kontext_nach'][:80]}…“")


def sel(brief, nrs=None, seiten=None):
    out = []
    for r in st:
        if r["brief"] != brief:
            continue
        if nrs and r["nr"] not in nrs:
            continue
        if seiten and r["seite"] not in seiten:
            continue
        out.append(r)
    return out


lanes = {
    "B_1212a": sel("16231212", range(1, 13)),
    "B_1212b": sel("16231212", range(13, 31)),
    "B_0924": sel("16230924"),
    "C_1223_p1_x": sel("16231223a", seiten={"facs_1"}),
    "C_1223_p23_x": sel("16231223a", seiten={"facs_2", "facs_3"}),
    "C_1223_p47_x": sel("16231223a", seiten={"facs_4", "facs_5", "facs_6", "facs_7"}),
    "C_1223_p1_y": sel("16231223a", seiten={"facs_1"}),
    "C_1223_p23_y": sel("16231223a", seiten={"facs_2", "facs_3"}),
    "C_1223_p47_y": sel("16231223a", seiten={"facs_4", "facs_5", "facs_6", "facs_7"}),
    "D_0810": sel("16240810"),
    "D_rest": sum((sel(b) for b in ["16240318", "16240427", "16240525", "16240903", "16241003a", "16241008", "16241008a"]), []),
}
REST = ["16240318", "16240427", "16240525", "16240903", "16241003a", "16241008", "16241008a"]
lanes["D_0810_y"] = sel("16240810")
lanes["D_rest_y"] = sum((sel(b) for b in REST), [])
lanes["D_fehlend_x"] = sum((sel(b) for b in ["16240903", "16241008", "16241008a"]), [])
nur = sys.argv[2:]
for name, rows in lanes.items():
    if nur and name not in nur:
        continue
    d = base / name
    if d.exists():
        shutil.rmtree(d)
    (d / "bilder").mkdir(parents=True); (d / "crops").mkdir()
    briefe = {r["brief"] for r in rows} | {"16231212"}
    for b in briefe:
        for f in (ROOT / "bilder").glob(f"{b}_*.jpg"):
            shutil.copy(f, d / "bilder" / f.name)
    shutil.copy(ROOT / "daten" / "zeichenliste_neutral.md", d / "zeichenliste.md")
    shutil.copy(ROOT / "crops" / "A" / "zeichentafel.jpg", d / "zeichentafel.jpg")
    (d / "stellen.txt").write_text("\n".join(zeile(r) for r in rows) + "\n")
    (d / "auftrag.md").write_text(vorlage)
    print(name, len(rows), d)
