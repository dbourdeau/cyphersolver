"""Apply key.tsv to transcriptions/<doc>.txt, write decryption/reading files, and check counts.

Usage:
    python decode.py           writes key.tsv, texts/<doc>_decryption.txt, texts/<doc>_reading.md
    python decode.py --check   verifies derive_key.py, words.tsv, all decryption/reading files,
                               and prints measured counts per telegram and overall
"""
import csv, pathlib, re, subprocess, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1670", "1855", "2821", "3574", "3575", "4084", "4191", "4517", "4552", "4555", "4782"]

HEADERS = {
    "1670": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 11 June 1910 (Folio 1670).",
    "1855": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 16 June 1910 (Folio 1855).",
    "2821": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 6 August 1910 (Folio 2821).",
    "3574": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 19 September 1910 (Folio 3574).",
    "3575": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 15 September 1910 (Folio 3575).",
    "4084": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 22 October 1910 (Folio 4084, pp. 1–2).",
    "4191": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 3 November 1910 (Folio 4191).",
    "4517": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 18 November 1910 (Folio 4517).",
    "4552": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 19 November 1910 (Folio 4552).",
    "4555": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 19 November 1910 (Folio 4555).",
    "4782": "President Porfirio Díaz, Mexico City, to Gov. Lic. Jesús del Valle, Saltillo, 21 November 1910 (Folio 4782).",
}

SIGNERS = {"Porfirio Díaz.", "Porfirio Diaz."}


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
            if p in SIGNERS:
                txt.append("\n\n" + p)
            elif p.startswith("= ") and p[2:] in SIGNERS:
                txt[-1] += ".\n\n" + p[2:]
            elif p.startswith('" = ') and p[4:] in SIGNERS:
                txt[-1] += '".\n\n' + p[4:]
            elif p in (",", ";", "."):
                txt[-1] += p
            elif p == "=":
                txt[-1] += "."
            elif p.endswith(" ="):
                txt.append(p[:-2] + ".")
            elif p.startswith("= "):
                txt[-1] += ". " + p[2:]
            elif any(p.endswith(" " + sg) for sg in SIGNERS):
                for sg in SIGNERS:
                    if p.endswith(" " + sg):
                        pre = p[: -len(sg) - 1].rstrip()
                        if pre.endswith(" ="):
                            pre = pre[:-2] + "."
                        txt.append(pre + "\n\n" + sg)
                        break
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
            if txt and txt[-1].endswith('"'):
                txt[-1] += "**" + " ".join(run_words) + "**"
            else:
                txt.append("**" + " ".join(run_words) + "**")
    s = " ".join(txt).replace(" \n\n", "\n\n")
    s = re.sub(r"\.\.", ".", s)
    for sg in SIGNERS:
        s = re.sub(r"(\*{2})\n\n" + re.escape(sg), r"\1.\n\n" + sg, s)
        s = re.sub(r"([^.\*\"\-])\n\n" + re.escape(sg), r"\1.\n\n" + sg, s)
    nh = sum(1 for w in W if w["status"] == "hole")
    hnote = "Every cipher word comes straight from key.tsv with zero holes." if nh == 0 else f"{len(W)-nh} of {len(W)} cipher words come straight from key.tsv ({nh} bracketed hole{'s' if nh != 1 else ''})."
    return (
        f"# {HEADERS[doc]}\n"
        f"# UDLAP, Sala de Archivos y Colecciones Especiales (SACE), Archivo Porfirio Díaz, Telegramas 1910, Folio {doc}.\n"
        f"# Clear Spanish on the sheet is in roman; deciphered text is in **bold**. {hnote}\n\n"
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
            print(f"  {doc}: {nr}/{nw} words ({100*nr/nw:.1f}%, {nh} holes), {num}/{nu} groups mapped")
        print(f"OK: {tot_r}/{tot_w} cipher words exact ({100*tot_r/tot_w:.1f}%, {tot_h} holes), {tot_um}/{tot_u} groups mapped across {len(DOCS)} bare telegrams.")
