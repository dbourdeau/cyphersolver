"""Wortgenaue Zählung nach dem Cyphersolver-Maßstab (sure / probable / unresolved je Chiffrewort).

Ein Wort der Lesung gilt als sicher (sure), wenn seine Buchstaben unverändert in der Rohentschlüsselung beider
unabhängiger Abschriften x und y stehen (gleiche Reihenfolge, ohne Wortgrenzen; u/v, i/j/y, Umlaute und Groß-
schreibung angeglichen). Wörter, die erst durch einen Eingriff entstehen oder nur in einer Abschrift stehen, gelten
als wahrscheinlich (probable). Löcher ([?], erschlossene Wortzeichen) gelten als ungelöst (unresolved).
Wortzeichen mit gesichertem Wert aus dem Schlüssel (e. May., Bethlen, obristen visier) zählen als sicher, wenn beide
Rohfassungen sie enthalten. Der Zusatz „uber Venedig“ (16240427, nur einmal gelesen) zählt als wahrscheinlich.
Ausgabe: daten/wortzaehlung.json und stdout.
"""
import json, re, pathlib, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "daten"
roh = json.load(open(D / "lesung_roh2.json"))
alt = json.load(open(D / "althan_loesung.json"))["text"]
alt_y = json.load(open(D / "althan_loesung_D_rest_y.json"))["text"]


def norm(s):
    s = s.lower()
    for a, b in [("ä", "a"), ("ö", "o"), ("ü", "u"), ("v", "u"), ("j", "i"), ("y", "i"), ("ß", "ss")]:
        s = s.replace(a, b)
    return re.sub(r"[^a-z]", "", s)


def lies(brief):
    t = (D / f"lesefassung_{brief}.md").read_text()
    out = []
    for m in re.finditer(r"^## (\S+)/(\d+)\nLesung: (.*)$", t, re.M):
        out.append((m.group(2), m.group(3)))
    return out


def zaehle(lesung, x, y):
    toks = re.findall(r"\[Wortzeichen:[^\]]*\]|\{[^}]*\}|\S+", lesung)
    nx, ny = norm(x.replace("e.May.", "emay")), norm(y.replace("e.May.", "emay"))
    sure = prob = unres = 0
    lesbar = "".join(norm(t) for t in toks if not ("[?" in t or t.startswith("[Wortzeichen") or t.startswith("{")))
    # Ausrichtung der Lesung (ohne Löcher) auf x und y; ein Wort ist sicher, wenn alle seine Buchstaben in beiden
    # Ausrichtungen getroffen werden
    ok = []
    for r in (nx, ny):
        sm = difflib.SequenceMatcher(None, lesbar, r, autojunk=False)
        hit = [False] * len(lesbar)
        for b in sm.get_matching_blocks():
            for k in range(b.a, b.a + b.size):
                hit[k] = True
        ok.append(hit)
    pos = 0
    for t in toks:
        if "[?" in t or t.startswith("[Wortzeichen") or t.startswith("{"):
            unres += 1; continue
        w = norm(t)
        if not w:
            continue
        if all(ok[0][pos:pos + len(w)]) and all(ok[1][pos:pos + len(w)]):
            sure += 1
        else:
            prob += 1
        pos += len(w)
    return sure, prob, unres


res = {}
for brief in ["16231223a", "16240427", "16241008a"]:
    s = p = u = 0
    for nr, les in lies(brief):
        if brief == "16241008a":
            x, y = alt[int(nr) - 1], alt_y[int(nr) - 1]
        else:
            r = roh[f"{brief}/{nr}"]; x, y = r["x"], r["y"]
        a, b, c = zaehle(les, x, y); s += a; p += b; u += c
    if brief == "16240427":
        p += 2  # Zusatz „uber Venedig“
    n = s + p + u
    res[brief] = {"words": n, "sure": s, "probable": p, "unresolved": u, "sure_share": round(s / n, 4),
                  "read_share": round((s + p) / n, 4)}
json.dump(res, open(D / "wortzaehlung.json", "w"), indent=1)
print(json.dumps(res, indent=1))
