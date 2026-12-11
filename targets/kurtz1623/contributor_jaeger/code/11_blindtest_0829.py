"""Zweiter Blindtest: voll chiffriertes Original 29.08.1624 (Beilage 16240829b1) gegen die dechiffrierte Kanzleiabschrift
(16240829, erster Teil bis zur Datumsmarke 3.IX.).

Die blinde Abschrift (Lane E_0829) wird mit dem Schlüssel aus Abschrift A (12.12.1623) plus der in code/09 festgelegten
Erweiterung (Werte aus 23.12.1623) entschlüsselt und gegen die Kanzleiabschrift ausgerichtet. Da die Abschrift eine
Kanzleifassung mit eigener Orthographie ist, wird stark normalisiert (code/05: norm). Gemessen wird über die
Ausrichtung (difflib) der Anteil der Kanzleibuchstaben, die in der Entschlüsselung wiedergefunden werden, und die
Zeichengenauigkeit 1 - Levenshtein/Länge über den gemeinsam abgedeckten Bereich.
Aufruf: python3 11_blindtest_0829.py <lanebasis>
"""
import re, sys, pathlib, importlib.util, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod(name, f):
    s = importlib.util.spec_from_file_location(name, ROOT / "code" / f); m = importlib.util.module_from_spec(s)
    argv = sys.argv; sys.argv = sys.argv[:1]; s.loader.exec_module(m); sys.argv = argv; return m


bt = mod("bt", "05_schluessel_blindtest.py"); l9 = mod("l9", "09_lesung.py")
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else bt.LB
roh = (LB / "E_0829" / "abschrift.txt").read_text()
bl = {"1": {"chif": " ".join(l[5:] for l in roh.splitlines() if l.startswith("CHIF:")), "notiz": ""}}
dec_A = " ".join(bt.entschluessle(bt.tokens(v["chif"]), dict(bt.schluessel(bt.lies_A())[0])) for v in bl.values())
dec_K = " ".join(bt.entschluessle(bt.tokens(v["chif"]), l9.K) for v in bl.values())
t = (ROOT / "tei" / "16240829.xml").read_text()
body = t.split("<body", 1)[1]
body = re.sub(r"<note.*?</note>", " ", body, flags=re.S)
ref = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body))
ref = ref.split("3.IX.", 1)[-1] if False else ref
ref = re.sub(r"^\W*29\.VIII\.\s*3\.IX\.\s*4\.IX\.\s*", "", ref.lstrip("> "))
# Kanzleiabschrift enthält ggf. weitere Postskripte (3.IX., 4.IX.); Vergleich über lokale Ausrichtung


def cov(dec, ref):
    a = re.sub(r"[^a-z]", "", bt.norm(dec)); b = re.sub(r"[^a-z]", "", bt.norm(ref))
    sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
    blocks = sm.get_matching_blocks()
    treff = sum(m.size for m in blocks if m.size >= 3)
    # abgedeckter Referenzbereich: vom ersten bis zum letzten Treffer
    mb = [m for m in blocks if m.size >= 3]
    lo, hi = mb[0].a, mb[-1].a + mb[-1].size
    lo2, hi2 = mb[0].b, mb[-1].b + mb[-1].size
    zg = 1 - bt.lev(a[lo2:hi2], b[lo:hi]) / max(hi - lo, 1)
    return dict(buchst_chiffre=len(a), buchst_ref_bereich=hi - lo, treffer_ge3=treff,
                anteil_entschl_in_ref=round(treff / len(a), 3), zeichengenau_bereich=round(zg, 3))


if __name__ == "__main__":
    print("nur Schlüssel A :", cov(dec_A, ref))
    print("A + Erweiterung :", cov(dec_K, ref))
    print("\nEntschlüsselung (A + Erweiterung), Anfang:\n", dec_K[:1200])
    print("\nKanzleiabschrift, Anfang:\n", ref[:900])
