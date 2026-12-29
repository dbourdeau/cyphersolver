"""Apply key.tsv to transcription.txt, write decryption.txt, reading.md, and validation.tsv, and check counts.

Usage:
    python decode.py           writes decryption.txt, reading.md, and validation.tsv
    python decode.py --check   verifies derive_key.py, words.tsv, decryption.txt, reading.md,
                               validation.tsv, and prints measured counts
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOC = "182 p. 205-206"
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
            parts.append("".join(fold(K.get(u, "?")) or "?" for u in p.split()))
    return (
        "# Mechanical output of key.tsv on transcription.txt, unedited. { } = in clear on the forms.\n"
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
            run_words.append(w["reading"])
            i += 1
        assert n == 0, (doc, p)
        if run_words:
            txt.append("**" + " ".join(run_words) + "**")
    s = " ".join(txt)
    s = s.replace("**sesenta y cinco** Quiere", "**sesenta y cinco.** Quiere")
    return (
        "# Major J. M. Valdés (Mexico City) to Lic. José G. Aguilar (Cuernavaca), 6 December 1916. AHSEDENA XI/481.5/182, PDF pp. 205-206 (stamped 157-158).\n"
        "# Clear Spanish on the handwritten forms is in roman; deciphered text is in **bold**; [ ] marks the single slip departing from key.tsv ([l]iquidar, 82 for 87).\n"
        "# Telegraph service headers are omitted here and kept in transcription.txt.\n\n"
        + s
        + "\n"
    )


def validation_tsv(doc=DOC):
    K = key()
    lines = [
        "# model: es-modern",
        "# source: words.tsv (rows with status read); hole word [l]iquidar left out (?)",
        "# note: generated mechanically by decode.py from key.tsv and words.tsv",
    ]
    for w in words(doc):
        toks = w["cipher"].split()
        if w["status"] == "read":
            for u in toks:
                lines.append(f"{u}\t{fold(K[u])}")
        else:
            for u in toks:
                lines.append(f"{u}\t?")
    return "\n".join(lines) + "\n"


def counts(doc=DOC):
    W = words(doc)
    n_tot = len(W)
    n_read = sum(1 for w in W if w["status"] == "read")
    n_doubt = sum(1 for w in W if w["status"] == "read" and "doubtful sign" in w["note"])
    n_hole = sum(1 for w in W if w["status"] == "hole")
    n_u = len(units(doc))
    K = key()
    n_u_map = sum(1 for u in units(doc) if u in K)
    return n_u, n_u_map, n_tot, n_read, n_hole, n_doubt


if __name__ == "__main__":
    check = "--check" in sys.argv
    if check:
        assert subprocess.run([sys.executable, str(H / "derive_key.py"), "--check"]).returncode == 0, "derive_key.py"
    K = key()
    if not check:
        (H / "decryption.txt").write_text(decryption(), encoding="utf-8")
        (H / "reading.md").write_text(reading(), encoding="utf-8")
        (H / "validation.tsv").write_text(validation_tsv(), encoding="utf-8")
        print("Wrote decryption.txt, reading.md, validation.tsv")
    else:
        assert text("decryption.txt") == decryption(), "decryption.txt differs"
        assert text("reading.md") == reading(), "reading.md differs"
        assert text("validation.tsv") == validation_tsv(), "validation.tsv differs"
        W = words()
        assert [u for w in W for u in w["cipher"].split()] == units(), "words.tsv does not cover transcription.txt"
        for w in W:
            o, r = out(w["cipher"], K), w["reading"]
            if w["status"] == "read":
                assert o == fold(r) and "[" not in r, (w, o)
            else:
                assert w["status"] == "hole" and "[" in r, (w, o)
        n_u, n_u_map, n_tot, n_read, n_hole, n_doubt = counts()
        print(
            f"{DOC}: {n_u} cipher groups ({n_u_map} mapped); {n_tot} cipher words: "
            f"{n_read} read ({n_read/n_tot:.1%}; {n_read - n_doubt}/{n_tot} = {(n_read - n_doubt)/n_tot:.1%} from image alone), {n_hole} hole."
        )
