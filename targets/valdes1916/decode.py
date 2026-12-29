"""Apply key.tsv to transcription.txt for both Clave No 11 telegrams, write outputs, and check counts.

Usage:
    python decode.py           writes texts/t1_*, texts/t2_*, and validation.tsv
    python decode.py --check   verifies derive_key.py, words.tsv, outputs, validation.tsv, and prints counts
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOCS = [
    ("182 p. 205-206", "t1"),
    ("183 p. 61", "t2"),
]
NICE = {
    "No 3 Mexico D.F. 6 Dic 916 125 palabras Lic. Jose G. Aguilar Srio. de Gob. Clave No 11 = Direccion Ferrocarriles":
        "Lic. José G. Aguilar, Secretario de Gobierno, Cuernavaca.\n\nDirección Ferrocarriles",
    "a setenta y cinco": "á setenta y cinco",
    "Cada uno. Dice no poder": "cada uno. Dice no poder",
    "Mas que a": "más que á",
    "Quiere saber si hubo arreglo especial y con quien = Suplicole decirme si":
        "Quiere saber si hubo arreglo especial y con quién. Suplícole decirme si",
    "Sesenta y cinco, asi como a quien ocurro por gastos = Estimarele repita esta via a Gobernacion oficio provisiones relativas. Saludolo atte = El Mayor de E. M. = J. M. Valdes.":
        "sesenta y cinco, así como a quién ocurro por gastos. Estimaréle repita esta vía á Gobernación oficio provisiones relativas. Salúdolo atentamente.\n\nEl Mayor de Estado Mayor, J. M. Valdés.",
    "TELEGRAMAS.- Enero 26 de 1917. Al C. Tte. Corl. Pedro Alcala, J.D.E.M. de la 2a. D. de O. Av. Juarez 97.- Mexico. Ya mandare listas de revista. Gestione con General Carlos Garcia se me mande =Clave 11-":
        "Al C. Tte. Corl. Pedro Alcalá, J.D.E.M. de la 2a. D. de O., Av. Juárez 97, México.\n\nYa mandaré listas de revista. Gestione con General Carlos García se me mande",
    "Saludolo afectuosamente. El Gob y Comte. Mitr. Gral. D. Carreon.":
        "Salúdolo afectuosamente.\n\nEl Gob. y Comte. Mitr., Gral. D. Carreón.",
}
HEADERS = {
    "t1": (
        "# Major J. M. Valdés (Mexico City) to Lic. José G. Aguilar (Cuernavaca), 6 December 1916. AHSEDENA XI/481.5/182, PDF pp. 205-206 (stamped 157-158).\n"
        "# Clear Spanish on the handwritten forms is in roman; deciphered text is in **bold**; [ ] marks the single slip departing from key.tsv ([l]iquidar, 82 for 87).\n"
        "# Telegraph service headers are omitted here and kept in transcription.txt.\n\n"
    ),
    "t2": (
        "# Gen. D. Carreón (Cuernavaca) to Lt. Col. Pedro Alcalá (Mexico City), 26 January 1917. AHSEDENA XI/481.5/183, PDF p. 61 (upper telegram, stamped 49/50).\n"
        "# Clear Spanish on the typed copy is in roman; deciphered text is in **bold**; [ ] marks omitted letters (trei[n]ta, completamen[te]) and open singleton word codes ([36], [44]).\n"
        "# Date and key indicator (=Clave 11-) are omitted here and kept in transcription.txt.\n\n"
    ),
}


def text(name):
    return (H / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def body(doc):
    parts = re.split(r"^@(.+)$", text("transcription.txt"), flags=re.M)[1:]
    return "\n".join(l for l in dict(zip(parts[0::2], parts[1::2]))[doc].strip("\n").split("\n") if l[:1] != "#")


def segments(doc):
    s = body(doc).replace("\n", " ")
    s = re.sub(r"\}\s*\{", " ", s)
    return [(p[:1] == "{", p[1:-1] if p[:1] == "{" else p) for p in re.split(r"(\{[^}]*\})", s) if p.strip()]


def units(doc):
    return [u for c, p in segments(doc) if not c for u in p.split()]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def out(nums, K):
    return "".join(fold(K.get(u, "?")) or "?" for u in nums.split())


def words(doc=None):
    all_w = rows("words.tsv")
    return all_w if doc is None else [w for w in all_w if w["document"] == doc]


def decryption(doc):
    K = key()
    parts = []
    for c, p in segments(doc):
        if c:
            parts.append("{" + p + "}")
        else:
            parts.append("".join(fold(K.get(u, "?")) or "?" for u in p.split()))
    return (
        f"# Mechanical output of key.tsv on transcription.txt ({doc}), unedited. {{ }} = in clear on the sheet.\n"
        + " ".join(parts)
        + "\n"
    )


def reading(doc, tag):
    W = words(doc)
    i = 0
    txt = []
    for c, p in segments(doc):
        if c:
            txt.append(NICE.get(p, p))
            continue
        n = len(p.split())
        run_words = []
        while n > 0:
            w = W[i]
            n -= len(w["cipher"].split())
            run_words.append(w["reading"])
            i += 1
        assert n == 0, (doc, p)
        if run_words:
            txt.append("**" + " ".join(run_words) + "**")
    s = " ".join(txt)
    if tag == "t1":
        s = s.replace("**sesenta y cinco** Quiere", "**sesenta y cinco.** Quiere")
    elif tag == "t2":
        s = s.replace("agotado** Salúdolo", "agotado.** Salúdolo")
    return HEADERS[tag] + s + "\n"


def validation_tsv():
    K = key()
    lines = [
        "# model: es-modern",
        "# source: words.tsv (rows with status read across t1 and t2); hole words left out (?)",
        "# note: generated mechanically by decode.py from key.tsv and words.tsv",
    ]
    for doc, _ in DOCS:
        for w in words(doc):
            toks = w["cipher"].split()
            if w["status"] == "read":
                for u in toks:
                    lines.append(f"{u}\t{fold(K[u])}")
            else:
                for u in toks:
                    lines.append(f"{u}\t?")
    return "\n".join(lines) + "\n"


def counts(doc=None):
    W = words(doc)
    n_tot = len(W)
    n_read = sum(1 for w in W if w["status"] == "read")
    n_doubt = sum(1 for w in W if w["status"] == "read" and "doubtful sign" in w["note"])
    n_hole = sum(1 for w in W if w["status"] == "hole")
    us = units(doc) if doc else [u for d, _ in DOCS for u in units(d)]
    K = key()
    n_u_map = sum(1 for u in us if u in K)
    return len(us), n_u_map, n_tot, n_read, n_hole, n_doubt


if __name__ == "__main__":
    check = "--check" in sys.argv
    if check:
        assert subprocess.run([sys.executable, str(H / "derive_key.py"), "--check"]).returncode == 0, "derive_key.py"
    K = key()
    if not check:
        (H / "texts").mkdir(exist_ok=True)
        for doc, tag in DOCS:
            (H / "texts" / f"{tag}_decryption.txt").write_text(decryption(doc), encoding="utf-8")
            (H / "texts" / f"{tag}_reading.md").write_text(reading(doc, tag), encoding="utf-8")
        (H / "validation.tsv").write_text(validation_tsv(), encoding="utf-8")
        print("Wrote texts/t1_*, texts/t2_*, and validation.tsv")
    else:
        for doc, tag in DOCS:
            assert text(f"texts/{tag}_decryption.txt") == decryption(doc), f"{tag}_decryption.txt differs"
            assert text(f"texts/{tag}_reading.md") == reading(doc, tag), f"{tag}_reading.md differs"
            W = words(doc)
            assert [u for w in W for u in w["cipher"].split()] == units(doc), f"words.tsv mismatch for {doc}"
            for w in W:
                o, r = out(w["cipher"], K), w["reading"]
                if w["status"] == "read":
                    assert o == fold(r) and "[" not in r, (w, o)
                else:
                    assert w["status"] == "hole" and "[" in r, (w, o)
            n_u, n_u_map, n_tot, n_read, n_hole, n_doubt = counts(doc)
            extra = f"; {n_read - n_doubt}/{n_tot} = {(n_read - n_doubt)/n_tot:.1%} from image alone" if n_doubt else ""
            print(f"  {tag} ({doc}): {n_u} groups ({n_u_map} mapped); {n_read}/{n_tot} words read ({n_read/n_tot:.1%}{extra}), {n_hole} hole(s).")
        assert text("validation.tsv") == validation_tsv(), "validation.tsv differs"
        n_u, n_u_map, n_tot, n_read, n_hole, n_doubt = counts(None)
        print(
            f"TOTAL: {n_u} cipher groups ({n_u_map} mapped); {n_read}/{n_tot} cipher words read "
            f"({n_read/n_tot:.1%}; {n_read - n_doubt}/{n_tot} = {(n_read - n_doubt)/n_tot:.1%} from image alone), {n_hole} holes."
        )
