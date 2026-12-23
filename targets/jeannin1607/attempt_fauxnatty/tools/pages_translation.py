"""Cut the English of ff. 87v-88r and 112v-116v out of the two whole-letter translations into one file.

    python3 tools/pages_translation.py > translation_ff87v-88r_112v-116v.md

The two source files carry a page mark [f. ...] at every page break, set from the marks in the French readings.
A sentence that starts on the page before is given from its beginning, with the earlier words in italics."""
import re

HEAD = """# English translation of ff. 87v-88r and 112v-116v

BnF, Français 3516. These are the eleven pages whose signs and French reading are in `../rest/` (Brice Dudout, 22 Dec 2026).
The English is cut by `tools/pages_translation.py` from `translation_villeroy.md` and `translation_henri.md`, which hold the two whole
letters (ff. 86r-88r and 112r-116v). Change those two files, not this one.

- `[f. ...]` = a new page begins, as `== 87v` in `../rest/reading.txt`.
- `[word]` = the second reading (`reading_villeroy.md`, `reading_henri.md`) does not get this word in full from the signs. The reason for
  each is in `holes.tsv`. `../rest/reading.txt` marks its own doubtful words in its own way, and the two sets are not the same.
- Round brackets after one of Villeroy's cover names give its meaning from the gloss between the lines.
- Words in italics before the first page mark belong to the page before; they are there to complete the sentence.

The translation was made from the second reading. The two French readings were compared word by word on these pages, spelling aside.
They differ in sense in five places:

| Place | `../rest/reading.txt` | Second reading | English here |
|---|---|---|---|
| f. 112v, line 11 (193.11.15) | *retient* | *[retirent]*: the signs give *retient*, the gloss has *retirent* | "[withdraw]" |
| f. 113r, lines 16-17, plain writing | *iiie d'aoust*, *iiie de may* | *iiije* both times: three minims and a long j on the image | "4th of August", "4th of May" |
| f. 113v, line 14 (195.14.1) | *il descouvre* | *[je] descouvre*: the sign gives *il*, the gloss has *je* | "[I] uncover" |
| f. 114v, line 11, plain writing | *d'assegner* | *d'alleguer*, as the 1875 edition prints (*alléguer*) | "instead of pleading their forms" |
| f. 115v, lines 15-16 (199.15.23 to 199.16.2) | *le[s]ditz Espagnolz* | *[lesditz] roy d'Espagne*: the sign is the dotted 11 with two separate strokes, which has the gloss *roy d'Espagne* in three other places; here the gloss has *Espagnolz* | "by [the said] King of Spain and Archdukes"; with the gloss it would be "by the said Spaniards and Archdukes" |

The first, third and fifth are discussed in `differences_from_rest.md` or `holes.tsv`; the second and fourth are readings of the clerk's
plain writing."""

PARTS = [("Villeroy to Jeannin and his fellow envoys, Fontainebleau, 15 June 1607 (ff. 87v-88r)", "translation_villeroy.md", "[f. 87v]"),
         ("Henri IV to Jeannin, Buzanval and Russy, Paris, 8 July 1607 (ff. 112v-116v)", "translation_henri.md", "[f. 112v]")]


def cut(path, first):
    text = open(path, encoding="utf-8").read().split("## Translation", 1)[1].strip()
    paras = text.split("\n\n")
    n = next(i for i, p in enumerate(paras) if first in p)
    before, after = paras[n].split(first, 1)
    starts = [m.end() for m in re.finditer(r"[.;:] ", before)]          # the sentence or clause the page break falls in
    lead = before[starts[-1] if starts else 0:].strip()
    opening = (f"*... {lead}* " if lead else "") + first + after
    return "\n\n".join([opening] + paras[n + 1:])


if __name__ == "__main__":
    out = [HEAD]
    for title, path, first in PARTS:
        out += ["## " + title, cut(path, first)]
    print("\n\n".join(out))
