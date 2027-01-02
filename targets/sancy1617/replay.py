"""Adapter for docs/_replay.py: the two key files on the sign lists, page by page, against the cipher passages.

words_<letter>.tsv ties each word of the reading to its signs. This script first checks that it holds every sign of
transcription_<letter>.txt in the same order, and that each value there is the key's value, or one of these:
  c                   p or o in the letters to the King and to Villeroy (two shapes under one name in those sign lists)
  18                  grand seigneur or le grand seigneur
  g, k,               faict or faire
  a sign for a word   with its last letter cut, or shared with the next word (que before a vowel = qu, de = d)
Signs marked ~ (next to a cancel sign) and ^ (left out of the reading; listed in NOTES.md) are not compared.
Words with no sign behind them are not compared either: figures (2, 3, cinq), and the words of f. 211v.1, which is
missing from the sign list. A word supplied in full, with no sign behind it, goes in as a hole [..].
"""
import importlib.util
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key_king_villeroy.tsv, key_puisieux.tsv", "transcription": "transcription_*.txt", "reading": "reading_*.txt (by words_*.tsv)"}
ALT = {"18": ("le grand seigneur",), "g,": ("faire",), "k,": ("faire",), "c": ("o",), "p,": ("frere",)}

_s = importlib.util.spec_from_file_location("sancy1617_decode", H / "decode.py")
_d = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_d)


def rows(doc):
    for l in (H / f"words_{doc}.tsv").read_text(encoding="utf-8").splitlines()[2:]:
        line, word, state, signs = l.split("\t")
        yield line, word, signs.split(), state.endswith("nosign")


def split(x):
    """'18=le_grand_seigneur' -> ('18', 'le grand seigneur')"""
    name, val = x.lstrip("~^").rsplit("=", 1)
    return name, val.replace("_", " ")


def check(doc):
    k = _d.key(_d.DOCS[doc])
    want = [t for _, ts in _d.lines(doc) for t in ts if _d.is_sign(t)]
    got = []
    for line, _, signs, _ in rows(doc):
        for x in signs:
            if x.endswith("?") and "=" not in x:
                got.append(x[:-1])
                continue
            name, val = split(x)
            got.append(name)
            v = _d.value(k, name)
            if v in ("null", "cancels", "doubles") or val in (v.split()[0], v.split(" or ")[0]) or not val:
                continue
            assert val == v or val in ALT.get(name, ()) or (len(v) > 1 and val and v.startswith(val)), (line, x, v)
    assert got == want, doc
    text = [w for p in _d.passages(doc) for w, _ in _d.words(p)]
    assert len(text) == sum(1 for _, w, _, _ in rows(doc) if w), doc


def pages():
    out = {}
    for doc in _d.DOCS:
        check(doc)
        k = _d.key(_d.DOCS[doc])
        for line, word, signs, nosign in rows(doc):
            units, text = out.setdefault(f"{doc} {line.split('.')[0]}", ([], []))
            for x in signs:
                if x[0] in "~^":
                    continue
                if x.endswith("?") and "=" not in x:
                    units.append((x[:-1], None))
                    continue
                name, val = split(x)
                v = _d.value(k, name)
                if v in ("null", "cancels"):
                    continue
                units.append((name, val))
            if nosign:
                units.append((None, re.sub(r"[^a-z]", "", word.lower())[len(signs):]))
            if word and not signs and not nosign and re.fullmatch(r"\[?[^\[\]]*\]?", word) and re.search(r"[\[\]]", word):
                text.append("[..]")
            elif word:
                text.append("[" * (word.find("]") > -1 and not 0 <= word.find("[") < word.find("]")) + word)
    return out


def mechanical():
    return [(p, [u]) for p, (u, _) in pages().items()]


def reading():
    return {p: " ".join(t) for p, (_, t) in pages().items()}
