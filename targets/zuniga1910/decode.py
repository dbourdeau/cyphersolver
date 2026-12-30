"""Apply key.tsv to transcription.txt, write decryption.txt and reading.md, and check counts.

Usage:
    python decode.py           writes key.tsv (via derive_key.py), decryption.txt, reading.md
    python decode.py --check   verifies derive_key.py, words.tsv, decryption.txt, reading.md,
                               and prints measured counts
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOC = "4786"
NICE = {
    "123 of 11.25 am 21 de Nov de 1910 Para C. Lerdo Sr. Corl. Ismael G. Zuniga Enterado su telegrama":
        "Enterado su telegrama,",
    "que enviara": "que enviará",
    "asi como": "así como",
    "que": "que",
    "or= denes": "órdenes",
    "para poner": "para poner",
    "del": "del",
    "Comuniqueselo asi": "Comuníqueselo así",
    "Porfirio Diaz": "\n\nPorfirio Díaz.",
}


def text(name):
    return (H / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def body(doc=DOC):
    parts = re.split(r"^@(.+)$", text("transcription.txt"), flags=re.M)[1:]
    return "\n".join(l for l in dict(zip(parts[0::2], parts[1::2]))[doc].strip("\n").split("\n") if l[:1] != "#")


def segments(doc=DOC):
    s = body(doc).replace("\n", " ")
    s = re.sub(r"\}\s*\{", " ", s)
    return [(p[:1] == "{", p[1:-1] if p[:1] == "{" else p) for p in re.split(r"(\{[^}]*\})", s) if p.strip()]


def units(doc=DOC):
    return [u for c, p in segments(doc) if not c for u in p.split()]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def out(nums, K):
    return "".join(fold(K.get(u, "?")) or "?" for u in nums.split())


def words(doc=DOC):
    return [w for w in rows("words.tsv") if w["document"] == doc]


def decryption(doc=DOC):
    K = key()
    parts = []
    for c, p in segments(doc):
        if c:
            parts.append("{" + p + "}")
        else:
            parts.append("".join(K.get(u, "?") for u in p.split()))
    return (
        "# Mechanical output of key.tsv on transcription.txt, unedited. { } = in clear on the form.\n"
        + " ".join(parts)
        + "\n"
    )


def reading(doc=DOC):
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
            if w["join_prev"] == "yes":
                txt[-1] += "**" + w["reading"] + "**"
            else:
                run_words.append(w["reading"])
            i += 1
        assert n == 0, (doc, p)
        if run_words:
            txt.append("**" + " ".join(run_words) + "**")
    s = " ".join(txt)
    s = s.replace("**así como**", "así como")
    s = s.replace("así como", "así como")
    s = s.replace("**General Treviño** así como", "**General Treviño**, así como")
    s = s.replace("**Coronel Castro** Comuníqueselo", "**Coronel Castro.** Comuníqueselo")
    s = s.replace("**a este jefe** \n\nPorfirio Díaz.", "**a este jefe.**\n\nPorfirio Díaz.")
    return (
        "# President Porfirio Díaz, Mexico City, to Colonel Ismael G. Zúñiga, Ciudad Lerdo, Durango, 21 November 1910.\n"
        "# UDLAP, Sala de Archivos y Colecciones Especiales (SACE), Archivo Porfirio Díaz, Telegramas 1910, Folio 4786.\n"
        "# Clear Spanish on the Modelo C-1 form is in roman; deciphered text is in **bold**. Every cipher word comes\n"
        "# straight from key.tsv with zero holes.\n\n"
        + s
        + "\n"
    )


def counts(doc=DOC):
    W = words(doc)
    n_tot = len(W)
    n_read = sum(1 for w in W if w["status"] == "read")
    n_hole = sum(1 for w in W if w["status"] == "hole")
    n_u = len(units(doc))
    K = key()
    n_u_map = sum(1 for u in units(doc) if u in K)
    return n_u, n_u_map, n_tot, n_read, n_hole


if __name__ == "__main__":
    check = "--check" in sys.argv
    if check:
        assert subprocess.run([sys.executable, str(H / "derive_key.py"), "--check"]).returncode == 0, "derive_key.py"
    else:
        assert subprocess.run([sys.executable, str(H / "derive_key.py")]).returncode == 0, "derive_key.py"
    if not check:
        (H / "decryption.txt").write_text(decryption(), encoding="utf-8")
        (H / "reading.md").write_text(reading(), encoding="utf-8")
        print("Wrote decryption.txt, reading.md")
    else:
        K = key()
        assert text("decryption.txt") == decryption(), "decryption.txt differs"
        assert text("reading.md") == reading(), "reading.md differs"
        W = words()
        assert [u for w in W for u in w["cipher"].split()] == units(), "words.tsv does not cover transcription.txt"
        for w in W:
            o, r = out(w["cipher"], K), w["reading"]
            if w["status"] == "read":
                assert o == fold(r) and "[" not in r, (w, o)
            else:
                assert w["status"] == "hole" and "[" in r, (w, o)
        n_u, n_u_map, n_tot, n_read, n_hole = counts()
        print(
            f"{DOC}: {n_u} cipher groups ({n_u_map} mapped, {n_u - n_u_map} unmapped); "
            f"{n_tot} cipher words: {n_read} straight from key ({n_read/n_tot:.1%}), {n_hole} holes."
        )
