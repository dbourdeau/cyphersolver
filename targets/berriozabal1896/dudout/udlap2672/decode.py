"""Apply key.tsv to folio 2672 and check the word division.

Usage:
    python decode.py           write ../../texts/2672_decryption.txt and ../../texts/2672_reading.md
    python decode.py --check   verify key, decryption, reading and words.tsv; print the counts
"""
import csv, pathlib, re, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
TEXTS = "../../texts"      # targets/berriozabal1896/texts
DOC = "2672"
# words with letters the key does not give; the clear minute (UDLAP folio 2649) has all four words
MINUTE = {"pro[y]ectado", "[v]ia[g]e", "[h]asta", "[y]o"}


def text(p):
    return (H / p).read_text(encoding="utf-8")


def rows(p):
    return list(csv.DictReader([l for l in text(p).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def tokens():
    s = " ".join(l for l in text(f"{TEXTS}/{DOC}_transcription.txt").splitlines() if not re.match(r"#( |$)", l))
    out = []
    for t in re.findall(r"\{[^}]*\}|\S+", s):
        if t[0] == "{":
            out.append((True, t[1:-1]))
        else:
            assert re.fullmatch(r"\d{1,2}\??|##", t), t
            out.append((False, t))
    return out


def bare(u):
    return u.rstrip("?")


def units():
    return [bare(t) for c, t in tokens() if not c]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def decryption():
    K, out = key(), []
    for c, t in tokens():
        if c:
            out.append((True, "{" + t + "}"))
        elif out and not out[-1][0]:
            out[-1] = (False, out[-1][1] + K.get(bare(t), "?"))
        else:
            out.append((False, K.get(bare(t), "?")))
    return (f"# Output of key.tsv on {DOC}_transcription.txt, nothing corrected. {{ }} = in clear on the sheet; ? = no value.\n"
            + "\n".join(t for _, t in out) + "\n")


def reading():
    W, i, left, out = rows("words.tsv"), 0, 0, []
    for c, t in tokens():
        if c:
            out.append(t)
            continue
        if not left:
            out.append(f"**{W[i]['reading']}**")
            left = len(W[i]["cipher"].split())
            i += 1
        left -= 1
    assert not left and i == len(W)
    return ("# President Porfirio Díaz to General Lauro Villar, Matamoros, 27 July 1910 (folio 2672)\n\n"
            "Bold = written in cipher. Letters in [ ] do not come from the key. The sense of the sentence suggested them first; "
            "the clear minute of the same telegram (UDLAP folio 2649) has the same words.\n\n"
            + " ".join(out).replace("** **", " ").replace(" =", ".") + "\n\n"
            "English, with the same marks: I have received your letter of this month. As a special favour, I shall be grateful if you will kindly "
            "suspend for now your pro[j]ected [j]ourney [u]ntil [I] let you know.\n")


def check():
    K, W, U = key(), rows("words.tsv"), units()
    assert text(f"{TEXTS}/{DOC}_decryption.txt") == decryption(), "decryption differs"
    assert text(f"{TEXTS}/{DOC}_reading.md") == reading(), "reading differs"
    assert [bare(u) for w in W for u in w["cipher"].split()] == U, "words.tsv does not cover the groups"
    for w in W:
        o, r = "".join(K.get(bare(u), "?") for u in w["cipher"].split()), w["reading"]
        if w["status"] == "key":
            assert o == fold(r) and "[" not in r, w
        else:
            assert w["status"] == "marked" and r in MINUTE and o == re.sub(r"\[[a-z]\]", "?", r), (w, o)
    n = sum(w["status"] == "key" for w in W)
    print(f"decode.py --check: {sum(u in K for u in U)} of {len(U)} groups have a value; {n} of {len(W)} cipher words straight from the key, "
          f"{len(W) - n} completed with the clear minute (folio 2649); {sum(w['measured'] == 'yes' for w in W)} of {len(W)} from the table as measured")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        (H / f"{TEXTS}/{DOC}_decryption.txt").write_text(decryption(), encoding="utf-8")
        (H / f"{TEXTS}/{DOC}_reading.md").write_text(reading(), encoding="utf-8")
        print("wrote decryption and reading")
