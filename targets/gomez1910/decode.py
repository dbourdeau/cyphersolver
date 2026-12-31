"""Apply key.tsv to the five transcriptions and check the word division.

Usage:
    python decode.py           write texts/<folio>_decryption.txt and texts/<folio>_reading.md
    python decode.py --check   verify key, decryptions, readings and words.tsv; print the counts
"""
import csv, pathlib, re, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import derive_key

DOCS = ["1673", "1750", "2501", "4190", "5083"]
HEAD = {
    "1673": "Miguel V. Gómez, Orizaba, to President Porfirio Díaz, 11 June 1910 (folios 1673-1674)",
    "1750": "President Porfirio Díaz to Miguel V. Gómez, Orizaba, 13 June 1910 (folio 1750)",
    "2501": "President Porfirio Díaz to Miguel V. Gómez, Orizaba, 16 July 1910 (folio 2501)",
    "4190": "President Porfirio Díaz to Miguel V. Gómez, Orizaba, probably 21 November 1910 (folio 4190)",
    "5083": "President Porfirio Díaz to Miguel V. Gómez, Orizaba, 25 November 1910 (folio 5083)",
}
BROKEN = {("inten", "taba"), ("presuncio", "nes"), ("al", "boroto"), ("es", "pera"), ("docu", "mentos"), ("es", "timacion")}


def text(p):
    return (H / p).read_text(encoding="utf-8")


def rows(p):
    return list(csv.DictReader([l for l in text(p).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def tokens(doc):
    """[(True, clear words) or (False, group)]; a group keeps its ? mark."""
    s = " ".join(l for l in text(f"texts/{doc}_transcription.txt").splitlines() if l[:1] != "#" or l[:2] == "##")
    out = []
    for t in re.findall(r"\{[^}]*\}|\S+", s):
        if t[0] == "{":
            out.append((True, t[1:-1]))
        else:
            assert re.fullmatch(r"\d\d\??|##", t), (doc, t)
            out.append((False, t))
    return out


def bare(u):
    return u.rstrip("?")


def units(doc):
    return [bare(t) for c, t in tokens(doc) if not c]


def words(doc):
    return [w for w in rows("words.tsv") if w["document"] == doc]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def decryption(doc):
    K, out = key(), []
    for c, t in tokens(doc):
        if c:
            out.append((True, "{" + t + "}"))
        elif out and not out[-1][0]:
            out[-1] = (False, out[-1][1] + K.get(bare(t), "?"))
        else:
            out.append((False, K.get(bare(t), "?")))
    return (f"# Output of key.tsv on {doc}_transcription.txt, nothing corrected. {{ }} = in clear on the sheet; ? = no value.\n"
            + "\n".join(t for _, t in out) + "\n")


def reading(doc):
    W, i, left, out = words(doc), 0, 0, []
    for c, t in tokens(doc):
        if c:
            a = out[-1].split()[-1] if out else ""
            b, _, rest = t.partition(" ")
            if (a, b) in BROKEN:
                out[-1] += t
            else:
                out.append(t)
            continue
        if not left:
            out.append(f"**{W[i]['reading']}**")
            left = len(W[i]["cipher"].split())
            i += 1
        left -= 1
    assert not left and i == len(W), doc
    return (f"# {HEAD[doc]}\n\nBold = written in cipher. Letters in [ ] do not come from the key: they are set from the clear text of the time "
            f"({'1644' if doc == '1673' else doc}_contemporary.txt). [...] = group without a value. No accent or punctuation is added.\n\n"
            + " ".join(out).replace("** **", " ") + "\n")


def out_of(w, K):
    return "".join(K.get(bare(u), "?") for u in w["cipher"].split())


def check():
    K, tot = key(), [0] * 6
    for d in DOCS:
        assert text(f"texts/{d}_decryption.txt") == decryption(d), f"{d}: decryption differs"
        assert text(f"texts/{d}_reading.md") == reading(d), f"{d}: reading differs"
        W, U = words(d), units(d)
        assert [bare(u) for w in W for u in w["cipher"].split()] == U, f"{d}: words.tsv does not cover the groups"
        for w in W:
            o, r = out_of(w, K), w["reading"]
            if w["status"] == "key":
                assert o == fold(r) and "[" not in r, (d, w)
            elif w["status"] == "hole":
                assert "?" in o and "[...]" in r, (d, w)
            else:                                    # everything outside [ ] is the key's output, in order
                assert w["status"] == "marked", (d, w)
                assert re.fullmatch(re.sub(r"\[[a-z]+\]", ".?", r).replace(".?", "[a-z?]{0,2}"), o), (d, w, o)
        n = [len(U), sum(u in K for u in U), len(W)] + [sum(w["status"] == s for w in W) for s in ("key", "marked", "hole")]
        tot = [a + b for a, b in zip(tot, n)]
        print(f"  {d}: {n[1]} of {n[0]} groups have a value; {n[3]} of {n[2]} cipher words straight from the key, {n[4]} with a letter set from the clear, {n[5]} with a hole")
    print(f"decode.py --check: {len(DOCS)} of {len(DOCS)} telegrams replay; {tot[1]} of {tot[0]} groups have a value; "
          f"{tot[3]} of {tot[2]} cipher words straight from the key, {tot[4]} marked, {tot[5]} with a hole")


if __name__ == "__main__":
    if "--check" in sys.argv:
        rows_ = derive_key.build(["4787", "4408", "4581"])
        assert text("key.tsv") == derive_key.key_tsv(rows_), "key.tsv differs from the witnesses"
        check()
    else:
        for d in DOCS:
            (H / f"texts/{d}_decryption.txt").write_text(decryption(d), encoding="utf-8")
            (H / f"texts/{d}_reading.md").write_text(reading(d), encoding="utf-8")
        print("wrote decryptions and readings")
