"""Extrahiert alle Chiffrestellen (aufgelöst und ungelesen) aus den TEI-Dateien der QhoD-Edition Kurtz von Senftenau.

Ausgabe: daten/stellen.json mit je Stelle: brief, nr, seite (facs), zeilen (lb-facs-IDs), aufloesung (Klartext der
zeitgenössischen Dechiffrierung oder leer), kontext_vor, kontext_nach (Editionstext), status.
Aufruf: python3 01_stellen.py <tei-ordner> <ausgabe.json>
"""
import json, re, sys, pathlib

tei_dir, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
res = []
for f in sorted(tei_dir.glob("*.xml")):
    t = f.read_text(encoding="utf8")
    if "<body" not in t:
        continue
    body = t.split("<body", 1)[1]
    # Token-Strom: pb, lb, seg encrypted, Text
    pos = 0; seite = None; zeile = None
    plain = []  # (text) für Kontext
    nr = 0
    tok = re.compile(r'<pb[^>]*facs="#(facs_\d+)"[^>]*/>|<lb[^>]*facs="#([^"]+)"[^>]*/>|<seg rend="encrypted">(.*?)</seg>|\[chiffre\]|<[^>]+>|[^<\[]+|\[', re.S)
    for m in tok.finditer(body):
        if m.group(1):
            seite = m.group(1)
        elif m.group(2):
            zeile = m.group(2); plain.append(" ")
        elif m.group(3) is not None:
            seg = m.group(3)
            reg = re.search(r'<reg[^>]*type="decoding"[^>]*>(.*?)</reg>', seg, re.S)
            lbs = re.findall(r'<lb[^>]*facs="#([^"]+)"', seg)
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", reg.group(1))).strip() if reg else ""
            nr += 1
            res.append(dict(brief=f.stem, nr=nr, seite=seite, zeile_start=zeile, zeilen_im_seg=lbs,
                            aufloesung=txt, status="aufgeloest" if reg else "ungelesen",
                            kontext_vor=re.sub(r"\s+", " ", "".join(plain))[-160:].strip(), idx=len(res)))
            plain.append(f" [C{nr}] ")
            if lbs:
                zeile = lbs[-1]
        elif m.group(0) == "[chiffre]":
            nr += 1
            res.append(dict(brief=f.stem, nr=nr, seite=seite, zeile_start=zeile, zeilen_im_seg=[], aufloesung="",
                            status="ungelesen", kontext_vor=re.sub(r"\s+", " ", "".join(plain))[-160:].strip(), idx=len(res)))
            plain.append(f" [C{nr}] ")
        elif not m.group(0).startswith("<"):
            plain.append(m.group(0))
    full = re.sub(r"\s+", " ", "".join(plain))
    for r in res:
        if r["brief"] == f.stem:
            i = full.find(f"[C{r['nr']}]")
            r["kontext_nach"] = full[i + len(f"[C{r['nr']}]"): i + 160].strip()
out.write_text(json.dumps(res, ensure_ascii=False, indent=1))
from collections import Counter
print(Counter((r["brief"], r["status"]) for r in res))
