"""Write validation.tsv (cell TAB reading letter; '?' in unread words) from the reading key with the red-ink corrections.
usage: python3 -I make_validation.py"""
from pathlib import Path
here = Path(__file__).resolve().parent
# reuse decode.py's parsing without printing
src = (here / "decode.py").read_text(encoding="utf-8").split("out = []")[0]
ns = {"__file__": str(here / "decode.py")}
exec(src, ns)
c = ns["cells"](True)
key = ns["key"]
WORDS = "EDE UND HAHHAH OHNE ZWISCHAL EINGETROFEN SANDTE TELEGRAM DJEFALSADEH ANGEBLICH ACHTZIG KOSAKEN ZWEI KANONEN NACH TURBAT VORGERUCKT ICH ZIEHE ERKUNDIGUNGEN EIN HIER ALLES IN ORDNUNG FISCHER KAIN".split()
UNREAD = {"EDE", "HAHHAH", "DJEFALSADEH"}
text = "".join(key[x] for x in c)
assert text == "".join(WORDS), (text, "".join(WORDS))
rows, i = [], 0
for w in WORDS:
    for ch in w:
        rows.append((c[i], "?" if w in UNREAD else ch)); i += 1
with open(here / "validation.tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("# model: de-modern\n# source: decode.py (reading key, with the two red-ink corrections); reading.md word division\n")
    f.write("# note: unread words EDE, HAHHAH, DJEFALSADEH given as ?\n")
    for a, b in rows:
        f.write(f"{a}\t{b}\n")
print(len(rows), "rows,", sum(b != "?" for _, b in rows), "read")
