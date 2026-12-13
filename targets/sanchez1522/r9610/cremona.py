"""Compare the Cremona passage with all letter windows in the five primary texts."""
from collections import Counter
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from endings import compare
from enclosure import BASE, HERE, keyed, rows
from decode_lot2 import SIGN as LOT2
from decode_lot3 import SIGN as LOT3

RECORDS = (9607, 9610, 9614, 9640, 9647)


def letters(table, label):
    return table[label].replace("v", "u").strip("()").split("|")


def windows(word):
    for n in RECORDS:
        table = LOT2 if n in (9607, 9610) else LOT3
        for ref, seq in rows(n).items():
            for i in range(len(seq) - len(word) + 1):
                span = seq[i:i+len(word)]
                if all(t in table for t in span):
                    misses = [(i+j, t, char) for j, (t, char) in enumerate(zip(span, word), 1)
                              if char not in letters(table, t)]
                    yield n, ref, i+1, misses


def check():
    for word in ("piero", "pedro", "cinquenta", "longena", "longuiena"):
        found = list(windows(word))
        hist = Counter(len(x[-1]) for x in found)
        closest = [x for x in found if len(x[-1]) == min(hist)]
        print(word, len(found), sorted(hist.items()), closest[:5])
        if word == "piero":
            assert closest == [(9607, "65v.04", 25, [])]
        if word == "cinquenta":
            assert [(n, ref) for n, ref, _, _ in closest] == [
                (9607, "65v.04"), (9610, "133v.20"), (9647, "257v.30")]
            assert all(m == [(i+3, "g", "q")] for _, _, i, m in closest)
    may = rows(9607)
    assert may["65v.03"][-7:] == "Q # rug pag dal yag gam".split()
    assert may["65v.04"][12:19] == "req xig n g B n Q".split()
    assert may["65v.05"][:10] == "xig q # t4 oo m ai 3 t4 g".split()
    assert may["65v.05"][17:22] == "Q n g ai g".split()
    assert rows(9610, True)["133v.20"][:8] == "z ai & g mid Z Yo n".split()
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    assert [key[t] for t in ("rug", "pag", "re")] == ["la", "mente", "hombre"]
    assert "req" not in key and "s" in letters(LOT2, "q")
    for n in RECORDS:
        for ref, seq in rows(n).items():
            if "req" in seq or "dug" in seq:
                print(n, ref, *seq)
    print("March", *keyed("R9593_signs.txt", "")["27r.28"])


def produce(folder):
    compare(folder)
    src = (folder / "R9607_endings.txt").read_text()
    for old, new in [
        ("la{s} mente un capitan", "{solamente} un capitan"),
        ("<cinrvdnsa> <req>", "{cinquenta†} {hombres†}"),
        ("que se dize <pidro>", "que se dize {Piero}"),
        ("menda{do} <sarir>", "menda{do} {salir†}"),
        ("otra gente su{ya} que <dug> de", "otra gente su{ya}. Que {vituallas†} de"),
        ("sus {tierras}; no se havia {ardvado}", "sus {tierras} no se havia {levado†}"),
        ("de sus {tierras} de <dug>", "de sus {tierras} de {vituallas†}"),
        ("lo de la{s} <dug>", "lo de la{s} {vituallas†}"),
        ("el da{y} <dug>", "el {dar} {vituallas†}"),
    ]:
        assert src.count(old) == 1, old
        src = src.replace(old, new)
    (folder / "R9607_cremona.txt").write_text(src)
    return src


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(exist_ok=True, parents=True)
        produce(dest)
    else:
        with TemporaryDirectory() as tmp:
            assert produce(Path(tmp)) == (HERE/"R9607_cremona.txt").read_text()
