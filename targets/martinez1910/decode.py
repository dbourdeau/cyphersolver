"""Apply key.tsv to transcriptions/<doc>.txt, write decryption/reading files, and check counts.

Usage:
    python decode.py           writes key.tsv, texts/<doc>_decryption.txt, texts/<doc>_reading.md
    python decode.py --check   verifies derive_key.py, words.tsv, all decryption/reading files,
                               and prints measured counts per telegram and overall
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOCS = ["2502", "3645", "4649", "4970", "5146", "5148"]

HEADERS = {
    "2502": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 16 July 1910 (Folio 2502).",
    "3645": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 26 September 1910 (Folio 3645).",
    "4649": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 20 November 1910 (Folio 4649).",
    "4970": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 24 November 1910 (Folio 4970).",
    "5146": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 26 November 1910 (Folio 5146, pp. 1-2).",
    "5148": "President Porfirio Díaz, Mexico City, to Gov. Gen. Mucio P. Martínez, Puebla, 26 November 1910 (Folio 5148).",
}


def text(rel):
    return (H / rel).read_text(encoding="utf-8")


def rows(rel):
    return list(csv.DictReader([l for l in text(rel).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def body(doc):
    return "\n".join(l for l in text(f"transcriptions/{doc}.txt").splitlines() if l.strip() and l[:1] != "#")


def segments(doc):
    s = body(doc).replace("\n", " ")
    return [(p[:1] == "{", p[1:-1] if p[:1] == "{" else p) for p in re.split(r"(\{[^}]*\})", s) if p.strip()]


def units(doc):
    return [u for c, p in segments(doc) if not c for u in p.split()]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def out(nums, K):
    return "".join(fold(K.get(u, "?")) or "?" for u in nums.split())


def words(doc):
    return [w for w in rows("words.tsv") if w["document"] == doc]


def decryption(doc):
    K = key()
    parts = []
    for c, p in segments(doc):
        if c:
            parts.append("{" + p + "}")
        else:
            parts.append("".join(K.get(u, "?") for u in p.split()))
    return (
        f"# Mechanical output of key.tsv on transcriptions/{doc}.txt, unedited. {{ }} = in clear on the form.\n"
        + " ".join(parts)
        + "\n"
    )


def reading(doc):
    W = words(doc)
    i = 0
    txt = []
    for c, p in segments(doc):
        if c:
            if p == "Porfirio Díaz.":
                txt.append("\n\nPorfirio Díaz.")
            elif p.startswith(",") or p.startswith(";") or p.startswith("."):
                txt[-1] += p
            elif p == "=":
                txt[-1] += "."
            else:
                txt.append(p)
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
    s = " ".join(txt).replace(" \n\n", "\n\n")
    s = re.sub(r"(\*\*)\n\nPorfirio Díaz\.", r".\1\n\nPorfirio Díaz.", s)
    return (
        f"# {HEADERS[doc]}\n"
        f"# UDLAP, Sala de Archivos y Colecciones Especiales (SACE), Archivo Porfirio Díaz, Telegramas 1910, Folio {doc}.\n"
        f"# Clear Spanish on the sheet is in roman; deciphered text is in **bold**. Every cipher word comes straight from key.tsv with zero holes.\n\n"
        + s
        + "\n"
    )


def counts(doc):
    W = words(doc)
    n_tot = len(W)
    n_read = sum(1 for w in W if w["status"] == "read")
    n_hole = sum(1 for w in W if w["status"] == "hole")
    u_list = units(doc)
    K = key()
    n_u_map = sum(1 for u in u_list if u in K)
    return len(u_list), n_u_map, n_tot, n_read, n_hole


if __name__ == "__main__":
    check = "--check" in sys.argv
    if check:
        assert subprocess.run([sys.executable, str(H / "derive_key.py"), "--check"]).returncode == 0, "derive_key.py"
    else:
        assert subprocess.run([sys.executable, str(H / "derive_key.py")]).returncode == 0, "derive_key.py"

    if not check:
        for doc in DOCS:
            (H / "texts" / f"{doc}_decryption.txt").write_text(decryption(doc), encoding="utf-8")
            (H / "texts" / f"{doc}_reading.md").write_text(reading(doc), encoding="utf-8")
        print(f"Wrote {len(DOCS)} decryption and reading files.")
    else:
        K = key()
        tot_u = tot_um = tot_w = tot_r = tot_h = 0
        for doc in DOCS:
            assert text(f"texts/{doc}_decryption.txt") == decryption(doc), f"{doc} decryption differs"
            assert text(f"texts/{doc}_reading.md") == reading(doc), f"{doc} reading differs"
            W = words(doc)
            assert [u for w in W for u in w["cipher"].split()] == units(doc), f"{doc} words.tsv mismatch"
            for w in W:
                o, r = out(w["cipher"], K), w["reading"]
                if w["status"] == "read":
                    assert o == fold(r) and "[" not in r, (doc, w, o)
                else:
                    assert w["status"] == "hole" and "[" in r, (doc, w, o)
            nu, num, nw, nr, nh = counts(doc)
            tot_u += nu; tot_um += num; tot_w += nw; tot_r += nr; tot_h += nh
            print(f"  {doc}: {nu:3d} groups ({num:3d} mapped), {nw:2d} cipher words: {nr:2d} exact ({nr/nw:.1%}), {nh} holes")
        print(
            f"TOTAL ({len(DOCS)} bare docs): {tot_u} groups ({tot_um} mapped, {tot_u - tot_um} unmapped); "
            f"{tot_w} cipher words: {tot_r} straight from key ({tot_r/tot_w:.1%}), {tot_h} holes."
        )
