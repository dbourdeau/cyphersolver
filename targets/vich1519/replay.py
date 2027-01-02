"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. Text in clear only anchors the cipher.

    python replay.py    writes decryption.txt and validation.tsv, and prints the counts
"""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def key():
    """Only the values that stand against the clear text of the time; 'fuera' and 'sin valor' give none."""
    k = {}
    for x in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
        c = x.split("\t")
        if not x.startswith("#") and len(c) > 4 and c[4] in ("varias", "una vez"):
            k[c[0]] = c[1]
    return k


def lines():
    for x in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if x.strip() and not x.startswith("#"):
            loc, _, text = x.partition(" ")
            yield loc, [p for p in re.findall(r"\{[^}]*\}|[^\s{}]+", text)]


def mechanical():
    k = key()
    ps = [p for _, row in lines() for p in row]
    out = []
    for p, nxt in zip(ps, ps[1:] + [""]):
        v = k.get(p)
        if p == "nnide" and nxt == "E":
            v = "principe"      # 1.18: the group is followed by the sign for s; in 2.21 it stands alone for the plural
        out.append([(None, p[1:-1])] if p.startswith("{") else [(p, v)])
    return [("n74", out)]


def body():
    text = (H / "reading.md").read_text(encoding="utf-8")
    return text[text.index("Don hieronimo"):]


def reading():
    return {"n74": re.sub(r"[⟦⟧{}]", "", body()).replace("·", " [..] ")}


def words():
    """Cipher words, and signs without a value that stand alone. A word with a supplied letter or an unread sign is a hole."""
    out = []
    for a, b, c in re.findall(r"⟦([^⟧]*)⟧|\{([^}]*)\}|(\[\.\.\]|(?<!\S)·(?!\S))", body()):
        out += [(w, True) for w in a.split()] + [(w, False) for w in b.split()] + ([(c, False)] if c else [])
    return out


if __name__ == "__main__":
    k = key()
    out = ["# transcription.txt decoded with key.tsv by replay.py. Unedited. Text in clear in { }; - between values; ? = no value."]
    val = ["# model: es-golden-age-nospace", "# source: transcription.txt with key.tsv", "# note: cipher signs only; the clear text between them is left out"]
    n = none = 0
    for loc, ps in lines():
        row = []
        for p in ps:
            if p.startswith("{"):
                row.append(p)
            else:
                n += 1
                none += p not in k
                row.append("-" + k.get(p, "?").replace(" ", ""))
                val.append(p + "\t" + k.get(p, "?").replace(" ", ""))
        out.append(loc + " " + " ".join(row).replace(" -", "-"))
    for name, rows in (("decryption.txt", out), ("validation.tsv", val)):
        (H / name).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    w = words()
    print(n, "cipher signs,", none, "without a value;", sum(ok for _, ok in w), "of", len(w), "cipher words or open places whole")
