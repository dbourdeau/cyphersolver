"""Schlüssel aus Abschrift A (12.12.1623, Stellen 1-24) und Blindtest an den blinden Abschriften.

1. Schlüssel: je Zeichen-ID der häufigste Klartextwert aus daten/abschrift_1212_A.txt (Blender '-', Wortzeichen {..}).
2. Blindtest: Die blinden Abschriften (Lanes B_*) kennen weder Schlüssel noch Auflösung. Sie werden mit dem Schlüssel
   entschlüsselt und gegen die zeitgenössische Auflösung der Edition verglichen.
   - echt zurückgehalten: 24.09.1623 (alle 27 Stellen) und 12.12.1623 Stellen 25-30 (nicht in Abschrift A).
   - Zusatz: 12.12. Stellen 1-24 mit Leave-one-out-Schlüssel (Stelle selbst aus dem Schlüssel genommen).
   Maß: Zeichengenauigkeit = 1 - Levenshtein/Länge nach Normalisierung (Kleinbuchstaben, u=v=ü, i=j=y? nein, ä->a,
   ö->o, ü->u, ß->ss, nur Buchstaben), sowie Wortgenauigkeit (Anteil Editionswörter, die normalisiert exakt
   wiedergefunden werden, über Ausrichtung).
Aufruf: python3 05_schluessel_blindtest.py <lanebasis>
Ausgabe: daten/schluessel.tsv, daten/blindtest.csv, daten/blindtest_zusammenfassung.txt
"""
import csv, json, re, sys, pathlib, difflib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
LB = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "daten" / "lanes"
st = {(r["brief"], str(r["nr"])): r for r in json.load(open(ROOT / "daten" / "stellen.json"))}


def lies_A():
    blocks = []; nr = k = None
    for l in open(ROOT / "daten" / "abschrift_1212_A.txt"):
        if l.startswith("# 1212/"):
            nr = l.split()[1].split("/")[1]
        elif l.startswith("KLAR:"):
            k = l[5:].strip()
        elif l.startswith("CHIF:"):
            toks = []
            for x in l[5:].split():
                if x in "|/":
                    continue
                v, i = x.split(":", 1)
                i = i.rstrip("?")
                if i == "??":
                    continue
                toks.append((v, i))
            blocks.append((nr, k, toks))
    return [b for b in blocks if not b[0].startswith("Z")]


def schluessel(blocks, ohne=None):
    c = defaultdict(Counter)
    for nr, k, toks in blocks:
        if nr == ohne:
            continue
        for v, i in toks:
            c[i][v] += 1
    return {i: c[i].most_common(1)[0][0] for i in c}, c


def lies_blind(path):
    res = {}
    if not path.exists():
        return res
    cur = None
    for l in open(path, encoding="utf8"):
        m = re.match(r"#\s*(\d{8}a?)/(\d+)", l)
        if m:
            cur = (m.group(1), m.group(2)); res[cur] = {"chif": "", "notiz": ""}
        elif l.startswith("CHIF:") and cur:
            res[cur]["chif"] += " " + l[5:].strip()
        elif l.startswith("NOTIZ:") and cur:
            res[cur]["notiz"] += l[6:].strip()
    return res


def tokens(chif):
    """Zerlegt eine blinde CHIF-Zeile in Zeichen-IDs; Unsicherheiten '?' entfernt, Alternativen 'a|b' -> erste."""
    out = []
    for x in re.findall(r"«[^»]*»|\[[^\]]+\][?]?(?:\|[^\s]+)?|[^\s/]+", chif):
        if x.startswith("«"):
            out.append(("KLAR", x.strip("«»")))
            continue
        x = x.split("|")[0].rstrip("?")
        if x in ("", "/"):
            continue
        out.append(("ID", x))
    return out


def entschluessle(toks, key):
    s = []
    for typ, x in toks:
        if typ == "KLAR":
            s.append(" " + x + " "); continue
        v = key.get(x)
        if v is None:
            s.append("·")  # unbekanntes Zeichen
        elif v == "-":
            s.append(" ")
        elif v.startswith("{"):
            s.append(" " + v.strip("{}").replace("_", " ") + " ")
        else:
            s.append(v)
    return re.sub(r"\s+", " ", "".join(s)).strip()


def norm(t):
    t = t.lower()
    for a, b in [("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss"), ("v", "u"), ("j", "i"), ("y", "i"), ("dt", "t"),
                 ("th", "t"), ("ck", "k"), ("kh", "k"), ("ff", "f"), ("ll", "l"), ("ss", "s"), ("tt", "t"), ("mb", "m")]:
        t = t.replace(a, b)
    t = re.sub(r"e\.\s*m(a|t)\w*\.?", " eurmaiestat ", t)
    t = t.replace("e may", "eurmaiestat").replace("eur maiestat", "eurmaiestat")
    t = re.sub(r"(.)\1+", r"\1", t)  # Doppelbuchstaben vereinheitlichen
    t = re.sub(r"h", "", t)  # Dehnungs-h und h-Schreibvarianten ausblenden
    t = re.sub(r"e(?=[rnl]\b)", "", t)  # Endsilbenvokal (visier/visir, eheisten)
    return t


def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def score(dec, ref):
    a = re.sub(r"[^a-z]", "", norm(dec)); b = re.sub(r"[^a-z]", "", norm(ref))
    zg = 1 - lev(a, b) / max(len(b), 1)
    # Wortgenauigkeit unabhängig von Wortgrenzen: ein Editionswort gilt als getroffen, wenn alle seine Buchstaben
    # in der Zeichenausrichtung (Editionsbuchstaben gegen Entschlüsselung, ohne Leerzeichen) übereinstimmen.
    wb = re.findall(r"[a-z]+", re.sub(r"[^a-z ]", " ", norm(ref)))
    sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
    ok = [False] * len(b)
    for m in sm.get_matching_blocks():
        for k in range(m.a, m.a + m.size):
            ok[k] = True
    treffer = 0; pos = 0
    for w in wb:
        if all(ok[pos:pos + len(w)]):
            treffer += 1
        pos += len(w)
    return max(zg, 0), treffer / max(len(wb), 1), len(b), len(wb)


if __name__ == "__main__":
    A = lies_A()
    key, cnt = schluessel(A)
    with open(ROOT / "daten" / "schluessel.tsv", "w") as f:
        f.write("ID\tWert\tBelege\tWerte_alle\n")
        for i in sorted(cnt, key=lambda i: -sum(cnt[i].values())):
            f.write(f"{i}\t{key[i]}\t{sum(cnt[i].values())}\t{dict(cnt[i])}\n")
    blind = {}
    for lane in ["B_1212a", "B_1212b", "B_0924"]:
        blind.update(lies_blind(LB / lane / "abschrift.txt"))
    rows = []
    for (b, nr), r in sorted(st.items(), key=lambda x: (x[0][0], int(x[0][1]))):
        if r["status"] != "aufgeloest":
            continue
        bl = blind.get((b, nr))
        if not bl:
            rows.append(dict(brief=b, nr=nr, gruppe="fehlt", ref=r["aufloesung"])); continue
        if b == "16231212" and int(nr) <= 24:
            k, _ = schluessel(A, ohne=nr); gruppe = "loo_1212_1-24"
        else:
            k = key; gruppe = "zurueckgehalten"
        toks = tokens(bl["chif"])
        dec = entschluessle(toks, k)
        zg, wg, nz, nw = score(dec, r["aufloesung"])
        unbek = sum(1 for t, x in toks if t == "ID" and x not in k)
        rows.append(dict(brief=b, nr=nr, gruppe=gruppe, zeichen=len(toks), unbekannt=unbek, zeichengenau=round(zg, 3),
                         wortgenau=round(wg, 3), n_buchst=nz, n_woerter=nw, entschluesselt=dec, ref=r["aufloesung"]))
    fn = list(rows[0].keys()) if rows else []
    allk = ["brief", "nr", "gruppe", "zeichen", "unbekannt", "zeichengenau", "wortgenau", "n_buchst", "n_woerter", "entschluesselt", "ref"]
    with open(ROOT / "daten" / "blindtest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=allk); w.writeheader(); w.writerows(rows)
    out = []
    for g in ["zurueckgehalten", "loo_1212_1-24"]:
        rr = [r for r in rows if r.get("gruppe") == g]
        if not rr:
            continue
        nb = sum(r["n_buchst"] for r in rr); nw = sum(r["n_woerter"] for r in rr)
        zg = sum(r["zeichengenau"] * r["n_buchst"] for r in rr) / nb
        wg = sum(r["wortgenau"] * r["n_woerter"] for r in rr) / nw
        out.append(f"{g}: {len(rr)} Stellen, {nb} Buchstaben, {nw} Wörter; Zeichengenauigkeit {zg:.3f}, Wortgenauigkeit {wg:.3f}, unbekannte Zeichen {sum(r['unbekannt'] for r in rr)}")
    out.append(f"fehlend: {sum(1 for r in rows if r.get('gruppe') == 'fehlt')}")
    (ROOT / "daten" / "blindtest_zusammenfassung.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))
