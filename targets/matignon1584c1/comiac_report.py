"""Audit the continuous V21.12–V30.37 trial against the filed stream.

Run directly for the alignment or pass --check to check the saved table.
All indices count the original signs before any changes.
"""
from pathlib import Path
import sys

from page_turn import ROOT, record, table

# Position: (expected original token, proposed value, reason).
# Empty value skips one filed token. Signs elsewhere keep their filed value.
EDITS = {
    21: {22: ("±", "a", "DBL"), 23: ("W", "", "no second omega"),
         25: ("PP", "[n]", "damaged, compare V26.41"),
         34: ("6", "m", "plain 6"), 36: ("6", "m", "plain 6")},
    22: {10: ("e", "", "one e before t"), 13: ("6^", "[x]", "dark lower bowl"),
         30: ("6", "x", "vingtz"), 31: ("D", "qui", "steep stroke")},
    23: {11: ("6", "m", "maison"), 21: ("6", "m", "Comiac"), 27: ("y", "q", "long return")},
    24: {8: ("D", "qui", "slant"), 9: ("6", "m", "plain 6"), 11: ("Dp", "ss", "Dx"),
         16: ("±", "a", "DBL"), 28: ("4|", "[a]", "link uncertain")},
    25: {3: ("Dp", "ss", "Dx"), 23: ("±", "[n]a", "dots and 4"),
         37: ("g3", "c", "Kvant car"), 38: ("±", "a", "DBL")},
    26: {9: ("6", "m", "plain 6"), 15: ("3", "", "one ui"), 16: ("7", "", "one ui"),
         21: ("w", "s", "linked pair"), 36: ("Dp", "d", "diamond")},
    27: {6: ("zz", "par", "waves"), 11: ("6", "m", "plain 6"),
         28: ("Dp", "r", "second pass R"), 33: ("D", "qui", "slant")},
    28: {25: ("3", "", "Kvant sequence"), 28: ("6", "x", "six"), 32: ("4", "g", "P4")},
    29: {3: ("6", "m", "plain 6")},
    30: {21: ("?", "[s]", "linked loops under blot"), 35: ("zz", "par", "waves")},
}

# End index and spaced trial. No normalization of royal code, u/v, i/j or names.
GROUPS = {
    21: [(20, "le sieur de"), (33, "sai[n]t suplice"), (40, "ma mande"), (42, "le")],
    22: [(8, "s courses"), (16, "et a[x]ces"), (25, "dont usent"), (37, "ceulx qui se sont")],
    23: [(6, "saisiz"), (18, "de sa maison de"), (32, "comiac en quercy"), (39, "ien feiz"), (44, "insan")],
    24: [(2, "ze"), (7, "au leroy hl"), (15, "qui masseura"), (27, "auoir escript"),
         (36, "[a] les faire")],
    25: [(5, "cesser"), (20, "toutefoys de cela"), (36, "il [n]a rien este faict"), (39, "car")],
    26: [(12, "presentement"), (23, "ie uiens de"), (37, "receuoir lres de"), (44, "saint su")],
    27: [(5, "plice"), (18, "par ou il me mande que"), (26, "au lien de"), (35, "trente quilz"), (40, "estoi")],
    28: [(3, "ent"), (18, "ilz sont a present"), (34, "plus de six uingtz"), (38, "dans")],
    29: [(8, "sa maison"), (19, "le sieur de la"), (32, "rochefoucault"), (40, "est arriu")],
    30: [(1, "e"), (10, "pres du leroy hl"), (20, "delibere de"), (25, "[s]uire"), (37, "du tout son parti")],
}


def render():
    key = table(ROOT / "key.tsv")
    output = ["line\tfirst\tlast\tfiled_tokens\tfiled_values\ttrial\tlocal_changes"]
    used = set()
    for n in range(21, 31):
        row = f"V{n}"
        tokens = record(ROOT / "texts/transcription.txt", row + ":")
        start = 12 if n == 21 else 1
        for stop, trial in GROUPS[n]:
            source, proposed, notes = [], [], []
            assert start <= stop <= len(tokens)
            for i in range(start, stop+1):
                t = tokens[i-1]
                source.append(key[t])
                if i in EDITS[n]:
                    expected, value, why = EDITS[n][i]
                    assert t == expected and key[t] != value
                    notes.append(f"{i} {t} -> {value or 'omit'} ({why})")
                    used.add((n, i))
                else:
                    value = key[t]
                proposed.append(value)
            assert "".join(proposed) == trial.replace(" ", ""), (row, start, proposed, trial)
            output.append("\t".join((row, str(start), str(stop), " ".join(tokens[start-1:stop]),
                                      "".join(source), trial, " / ".join(notes) or "-")))
            start = stop+1
        assert start == len(tokens)+1
    assert used == {(n, i) for n in EDITS for i in EDITS[n]}
    return "\n".join(output)+"\n"



def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("L", (1040, 345), 255)
    pen = ImageDraw.Draw(out)
    with Image.open(folder / "v151.jpg") as im:
        for j, (label, x, y) in enumerate([
            ("V21 name", 1565, 2076), ("V26 name", 1979, 2440),
            ("V22 axces", 1202, 2136), ("V28 six", 1737, 2591),
            ("V30 ?", 1499, 2735), ("V28 plus", 1542, 2586),
            ("V29 maison", 972, 2632), ("V30 R", 1345, 2718),
        ]):
            u, v = 520*(j % 2), 86*(j//2)
            pen.text((u+3, v+32), label, fill=0)
            out.paste(im.crop((x-188, y-40, x+232, y+39)), (u+88, v))
            pen.line((u+276, v+74, u+276, v+84), fill=0)
    out.save(folder / "report.png")

if __name__ == "__main__":
    text = render()
    if len(sys.argv) == 3 and sys.argv[1] == "--sheet":
        sheet(Path(sys.argv[2]))
    elif sys.argv[1:] == ["--check"]:
        assert (ROOT / "texts/comiac_report.tsv").read_text(encoding="utf8") == text
        print("V21.12 to end of V30 verified")
    else:
        print(text, end="")
