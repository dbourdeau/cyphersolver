"""Apply the key to every cipher group and compare it with the German text.

    python targets/munichpostcard1914/replay.py          check the committed files and print the counts
    python targets/munichpostcard1914/replay.py --write  rewrite decryption.txt, validation.tsv, values.tsv, words.tsv

words.tsv has one line per group: the signs, the output with first values only, the word read, whether it is sure or
doubtful, the spellings the German word list knows among all listed values, whether Pavuk's notes already had it, and
how the solution published on Cipherbrain in May 2022 has it (PRIOR_ART.md).
"""
import collections
import gzip
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"transcription": "transcription.txt", "key": "key.json", "reading": "reading.md"}
DIVIDED = True

# Words in Pavuk's hcp-1080 notes, by row, counting tentative readings and spelling variants.
PAVUK = {
    "01": "mein verl", "02": "die mich sehr freute freue mich", "03": "mutti über erfreut über",
    "04": "man wohl nicht mehr reden ich tät mich", "05": "tod geniren an ihrer stelle mutti",
    "06": "ich morgen komme hier nur", "07": "bett", "08": "der kälte was", "09": "dein sah gestern die",
    "10": "das bildschön", "11": "vornehm samstag sahen wir", "12": "den der braunschweigs er",
    "13": "ist goldig sie halt eine", "14": "beide aber sehr symbathisch", "15": "schon seit jahren an einer",
    "17": "ich", "18": "viele bussis",
}

# Compare words, ignoring punctuation and case. Include the later amendments to Krauß's first pass.
CIPHERBRAIN = {
    "02.7": "wenn (#9)", "03.1": "Mutti (#9)", "03.3": "erfreudt (#5), erfreut (#9)",
    "03.5": "N/Val/z. (???) (#9)", "03.6": "kann (#9)", "04.1": "war (#5), man (#9)",
    "04.5": "reten (#5), reden (#9)", "05.2": "tot", "07.4": "Kirche(?) Kriegerl(?)",
    "09.6": "Dörring Kinder", "12.2": "Ei(?)lug (#5), Einzug (#7)",
    "12.4": "braun schweigts(?) (#5), Braunschweig’s (#7)",
    "13.6": "willi’er(?)", "13.7": "Natter", "14.4": "sympathisch",
    "15.7": "Herz(?)-Neurose", "16.1": "Rasch", "Margin.1": "Lmirnchi (#5), Zwirnchi (#6)",
}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


key = json.loads(read(SOURCES["key"]))
POLYPHONY = key["alternatives"]
values = key["literal"]
punct = ".,;!?'=„“"
CIPHER = re.compile(r"\{([^}]+)\}")          # text outside braces on the card is clear


def groups():
    """{row: [[(sign, value), ...], ...]}. A word stays on the row where it begins."""
    out = {}
    join = False
    for line in read(SOURCES["transcription"]).splitlines():
        if "{" not in line:
            continue
        label = line.split()[0]
        words = out[label] = []
        for run in " ".join(CIPHER.findall(line)).split():
            if not join:
                current = []
                words.append(current)
            current.extend((c, values[c]) for c in run if c not in punct)
            # = is the writer's hyphen. Herz/neurose (rows 15-16) has none.
            join = run.endswith("=") or (label == "15" and run == "8xh0")
    assert not join and len(out) == 19
    return out


def mechanical():
    return [(f"{n}.{i}", [word]) for n, words in groups().items() for i, word in enumerate(words, 1)]


def reading():
    body = read(SOURCES["reading"]).split("## Reading")[1].split("## Notes")[0]
    words = " ".join(re.findall(r"⟦(.+?)⟧", body, re.S)).split()
    labels = [label for label, _ in mechanical()]
    assert len(words) == len(labels), (len(words), len(labels))
    return dict(zip(labels, words))


def literal(match):
    return "{" + "".join(c if c in punct + " " else values[c] or "?" for c in match[1]) + "}"


def plain(word):
    return re.sub(r"[^a-zäöü]", "", word.lower())


def decryption():
    return CIPHER.sub(literal, read(SOURCES["transcription"]))


def validation():
    head = ("# model: de-modern\n# source: transcription.txt and key.json, in card order including the margin\n"
            "# note: First value of every sign throughout. Signs without a value remain gaps.\n")
    return head + "".join(f"{c}\t{v or '?'}\n" for _, (word,) in mechanical() for c, v in word)


def value_table():
    """List every occurrence for signs read in more than one way and for the two y signs."""
    text = reading()
    seen = collections.defaultdict(lambda: collections.defaultdict(list))
    for label, (word,) in mechanical():
        letters = plain(text[label])
        assert len(letters) == len(word), (label, letters, word)
        for (sign, first), letter in zip(word, letters):
            allowed = {first, *POLYPHONY.get(sign, [])} | ({"j"} if sign == ":" else set())
            assert first is None or letter in allowed, (label, sign, letter)
            seen[sign][letter].append(label)
    rows = ["sign\tfirst value\tletter read\ttimes\tgroups"]
    for sign in values:
        for letter, at in sorted(seen[sign].items(), key=lambda x: (x[0] != values[sign], x[0])):
            where = " ".join(at) if len(seen[sign]) > 1 or sign == "y" else "throughout"
            rows.append(f"{sign}\t{values[sign] or '-'}\t{letter}\t{len(at)}\t{where}")
    return "\n".join(rows) + "\n"


def spellings(word, lexicon):
    """The spellings of a group, over all listed values, that the repository's German word list has."""
    choices = [[first, *POLYPHONY.get(sign, [])] if first else [] for sign, first in word]
    if not all(choices):
        return []
    fold = str.maketrans({"ä": "a", "ö": "o", "ü": "u", "v": "u", "j": "i"})
    return sorted({"".join(c) for c in itertools.product(*choices) if "".join(c).translate(fold) in lexicon})


def word_table():
    path = HERE.parents[1] / "lang" / "lexicons" / "de.json.gz"
    with gzip.open(path, "rt", encoding="utf-8") as f:
        lexicon = json.load(f)
    text = reading()
    had = {row: words.split() for row, words in PAVUK.items()}
    rows = ["group\tsigns\tfirst values\tword read\tstate\tlisted spellings\tin hcp-1080\tCipherbrain 2022"]
    for label, (word,) in mechanical():
        row, w = label.split(".")[0], plain(text[label])
        prior = w in had.get(row, [])
        if prior:
            had[row].remove(w)
        rows.append("\t".join([label, "".join(c for c, _ in word), "".join(v or "?" for _, v in word), text[label],
                               "doubtful" if "[" in text[label] else "sure",
                               " ".join(spellings(word, lexicon)) or "-", "yes" if prior else "no",
                               CIPHERBRAIN.get(label, "same")]))
    assert not any(had.values()), had
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    made = {"decryption.txt": decryption(), "validation.tsv": validation(),
            "values.tsv": value_table(), "words.tsv": word_table()}
    for name, text in made.items():
        if "--write" in sys.argv:
            (HERE / name).write_text(text, encoding="utf-8", newline="\n")
        assert read(name) == text, name + " differs"
    table = [line.split("\t") for line in made["words.tsv"].splitlines()[1:]]
    doubtful = [t for t in table if t[4] == "doubtful"]
    first = [t for t in table if t[4] == "sure" and t[2] == plain(t[3])]
    print(f"{len(table) - len(doubtful)} of {len(table)} cipher groups sure, {len(doubtful)} doubtful, 0 left unread")
    print("Doubtful:", "; ".join(f"{t[0]} {t[3]}" for t in doubtful))
    print(f"{len(first)} sure groups use first values only, {len(table) - len(doubtful) - len(first)} need a second value")
    print("Sure groups with multiple listed spellings:", sum(t[4] == "sure" and len(t[5].split()) > 1 for t in table))
    print(f"{sum(t[6] == 'yes' for t in table)} groups have counterparts in Pavuk's notes, including tentative readings")
    print("Symbols:", sum(len(w) for _, (w,) in mechanical()))
