"""Apply key.tsv to transcription.txt, write decryption.txt and reading.md, and check counts.

Usage:
    python decode.py           writes decryption.txt, reading.md, and validation.tsv
    python decode.py --check   verifies derive_key.py, words.tsv, decryption.txt, reading.md,
                               validation.tsv, and prints measured counts
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOC = "96-7 p. 85-86"
NICE = {
    "359 LAREDO TEXAS 401/210 LCR DEC 14 1914 SR VENUSTIANO CARRANZA VERACRUZ SIRVASE DECIRME SI":
        "Sr. Venustiano Carranza, Veracruz.\n\nSírvase decirme si",
    "EN": "en",
    "VA": "Va",
    "DE": "de",
    "ESTA": "esta",
    "DEFINITIVAMENTE": "definitivamente",
    "SALUDOLO GRAL A I VILLARREAL SALUDOLO EL GOB MILITAR DE NL A I VILLAREAL":
        "Salúdolo.\n\nGral. A. I. Villarreal. Salúdolo, el Gobernador Militar de N. L., A. I. Villareal.",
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
        "# Mechanical output of key.tsv on transcription.txt, unedited. { } = in clear on the forms; ? = unmapped (47, 69).\n"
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
    s = s.replace("cor[r]eos Gral.", "cor[r]eos. Gral.")
    s = s.replace("**Charo** Va**rios**", "**Charo.** Va**rios**")
    s = s.replace("México hoy", "México. Hoy")
    s = s.replace("**qué pasa** Salúdolo.", "**qué pasa.** Salúdolo.")
    return (
        "# Gen. Antonio I. Villarreal, Laredo, Texas, to Venustiano Carranza, Veracruz, 14 December 1914. AHSEDENA XI/481.5/96, tomo 7, PDF pp. 85-86 (stamped 1582).\n"
        "# Clear Spanish on the delivery forms is in roman; deciphered text is in **bold**; [ ] marks letters departing from key.tsv\n"
        "# (four single-digit telegraph/clerk slips, unmapped singleton 47 in cor[r]eos, and unsettled singleton word code 69).\n"
        "# Telegraph service lines are left out here and kept in transcription.txt.\n\n"
        + s
        + "\n"
    )


def validation_tsv(doc=DOC):
    K = key()
    lines = [
        "# model: es-modern",
        "# source: words.tsv (rows with status read); hole words are left out (?)",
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
    n_hole = sum(1 for w in W if w["status"] == "hole")
    n_u = len(units(doc))
    K = key()
    n_u_map = sum(1 for u in units(doc) if u in K)
    return n_u, n_u_map, n_tot, n_read, n_hole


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
        n_u, n_u_map, n_tot, n_read, n_hole = counts()
        print(
            f"{DOC}: {n_u} cipher groups ({n_u_map} mapped, {n_u - n_u_map} unmapped); "
            f"{n_tot} cipher words: {n_read} straight from key ({n_read/n_tot:.1%}), {n_hole} holes."
        )
