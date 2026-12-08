"""Lesung der ungelesenen Stellen mit erweitertem Schlüssel.

Erweiterung des Schlüssels aus Abschrift A um die in den blinden Abschriften neu benannten Zeichen. Die Werte stammen
aus dem Sprachmodell-Hill-Climbing (code/08, daten/neue_zeichen_werte.json) und aus dem Abgleich der beiden
unabhängigen Abschriften (gleiche Bildstelle, andere ID), festgelegt in ERWEITERUNG unten mit Begründung.
Ausgabe: daten/lesung_<brief>.md mit Kontext, beiden Abschriften entschlüsselt und Abweichungen.
Aufruf: python3 09_lesung.py <lanebasis>
"""
import json, re, sys, pathlib, importlib.util, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


bt = mod("bt", "05_schluessel_blindtest.py")
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else bt.LB
key, _ = bt.schluessel(bt.lies_A())

# Werte neu benannter Zeichen. Quelle: LM = Hill-Climbing mit Delta; ABGL = andere Abschrift liest dieselbe Stelle
# mit bekannter ID; FORM = Formgleichheit mit bekanntem Zeichen laut Beschreibung.
ERWEITERUNG = {
    "[NEU_60]": "ss",          # LM Delta 39-77 in vier Lanes; „gro-60-en“ = großen
    "[NEU_C_DOPPEL]": "o",     # LM Delta 8-25; Spiegelbild von [E_REV] (o)
    "[NEU_CDOPPEL]": "o",
    "[NEU_E]": "o",            # D_rest, LM Delta 4.8, 24 Belege; Formbeschreibung prüfen
    "[NEU_XI]": "z",           # LM in p1 und D; ABGL: y liest dieselben Stellen als [NEU_ZHAKEN]/[NEU_DREI_STRICH]
    "[NEU_ZHAKEN]": "z",
    "[NEU_ZACKE]": "z",
    "[NEU_ZED]": "z",
    "[NEU_DREI_STRICH]": "z",
    "[NEU_ZZ]": "z",           # D_0810, LM Delta 9.5
    "[NEU_DREI_BALKEN]": "mm", # LM Delta 3.2; „su-X-a gelts“ = summa; y liest dieselben Stellen als m
    "[NEU_D_FLACH]": "n",      # ABGL: y liest alle Belege als [D] (n); „den friden“, „mitln“
    "[NEU_2STRICHE]": "-",     # Beizeichen (Umlautstriche) über einem Zeichen, LM Delta 23.9
    "[NEU_TAU_HAKEN]": "h",    # ABGL: y liest [TAU] (h); LM schwach
    "[NEU_46]": "t",           # D_0810, LM Delta 5.4
    "[NEU_6]": "t",            # D, LM Delta 1.9-11.7
    "[NEU_GAMMA]": "t",
    "[NEU_Z]": "-",            # D_rest, LM Delta 13.9 für Blender
    "[NEU_HALBKREIS]": "{SULTAN?}",  # großes Einzelzeichen wie [ZWINGE]/[DREI_GROSS]; Stellung „von dem X an e. May.“
    "[NEU_LANGSCHLINGE]": "{?}",
}
K = dict(key); K.update(ERWEITERUNG)

if __name__ == "__main__":
    st = json.load(open(ROOT / "daten" / "stellen.json"))
    les = {}
    for lane in sorted(p.name for p in LB.iterdir() if p.is_dir() and p.name[0] in "CDE"):
        var = "y" if lane.endswith("_y") else "x"
        for k, v in bt.lies_blind(LB / lane / "abschrift.txt").items():
            if v["chif"].strip() in ("", "-"):
                continue  # Lane hatte kein Bild für diese Stelle
            les.setdefault(k, {})[var] = v
    briefe = sorted({r["brief"] for r in st if r["status"] == "ungelesen"})
    alle = {}
    for b in briefe:
        md = [f"# Rohlesung {b}\n"]
        for r in [r for r in st if r["brief"] == b and r["status"] == "ungelesen"]:
            L = les.get((b, str(r["nr"])), {})
            md.append(f"## {b}/{r['nr']} ({r['seite']})\nvor: …{r['kontext_vor'][-140:]}\n")
            for var in sorted(L):
                toks = bt.tokens(L[var]["chif"])
                dec = bt.entschluessle(toks, K)
                unb = sorted({x for t, x in toks if t == "ID" and x not in K})
                md.append(f"{var}: {dec}" + (f"   [unbekannt: {', '.join(unb)}]" if unb else ""))
                alle.setdefault(f"{b}/{r['nr']}", {})[var] = dec
                if L[var]["notiz"]:
                    md.append(f"   NOTIZ {var}: {L[var]['notiz'][:400]}")
            md.append(f"nach: {r.get('kontext_nach', '')[:140]}…\n")
        (ROOT / "daten" / f"lesung_{b}.md").write_text("\n".join(md))
    json.dump(alle, open(ROOT / "daten" / "lesung_roh2.json", "w"), ensure_ascii=False, indent=1)
    print("geschrieben:", briefe)
