"""Reapply the Cappelli alphabet, retaining uncertain signs, code numbers and clear words."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parent

SOURCES = {"key": "key.tsv", "transcription": "august.tsv", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
# The key file gives u/v as one value; the reading spells it u or v, and the replay folds u and v together.
_VALUE = {"u/v": "u"}


def _key():
    with (root / "key.tsv").open(encoding="utf-8") as f:
        return {row["sign"]: row["value"] for row in csv.DictReader(f, delimiter="	")}


def mechanical():
    """One entry per cipher line: words of (sign, value). Code numbers and the open pair have no letter value (None);
    uncertain signs are returned in brackets; the clear words (marked =) are unit None, kept to anchor the alignment."""
    key = _key()
    out = []
    with (root / "august.tsv").open(encoding="utf-8") as f:
        for line in csv.DictReader(f, delimiter="	"):
            words = []
            for group in line["stream"].split("|"):
                word = []
                for sign in group.split():
                    if sign.startswith("="):
                        word.append((None, sign[1:]))
                    elif sign.startswith("?"):
                        name = sign[1:]
                        v = key[name]
                        word.append((sign, None if name == "OPEN" else "[" + v + "]"))
                    elif sign[0] == "N" and sign[1:].isdigit():
                        word.append((sign, None))
                    else:
                        v = key[sign]
                        word.append((sign, _VALUE.get(v, v)))
                words.append(word)
            out.append((line["line"], words))
    return out


def reading():
    """The Italian of reading.md, one line per cipher line; code numbers in braces carry no letters."""
    return {
        "1": "[...] {29} come di {31} intendere a [l]a giornata cose",
        "2": "strane c[h]iaritevi ora di tucto da {30} che non bisogna",
        "3": "avere tanti rispecti",
    }


if __name__ == '__main__':
    with (root/'key.tsv').open() as f:
        key={row['sign']:row['value'] for row in csv.DictReader(f,delimiter='\t')}
    with (root/'august.tsv').open() as f:
        for line in csv.DictReader(f,delimiter='\t'):
            words=[]
            for group in line['stream'].split('|'):
                values=[]
                for sign in group.split():
                    if sign.startswith('='):
                        values.append(' '+sign[1:])
                    elif sign.startswith('?'):
                        values.append('['+key[sign[1:]]+']')
                    else:
                        values.append(key[sign])
                words.append(''.join(values).strip())
            print(line['line']+'\t'+' '.join(words))
