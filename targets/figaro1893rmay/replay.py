"""Replay the five R. and May notices (Le Figaro, 11-15 May 1893) through Sittler's Dictionnaire abréviatif chiffré.

Key setting: the first table of the dictionary is numbered 26, the next 27, and so on round to 25. Each printed
group of four figures abcd is read as page and row (PP LL): unchanged in 6003 and 6004 (headed "1", Sittler's first
form 8264), and as bcad in 6000-6002 (6002 is headed "4", Sittler's fourth form 6824). key.tsv gives the printed
entry at every page and row the notices use, and the value the replay compares with the reading.

Run directly (python replay.py) to check the decryptions, the counts in profile.json, validation.tsv and SHA256SUMS.txt.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
DOCS = ("6000", "6001", "6002", "6003", "6004")
FORM = {"6000": 4, "6001": 4, "6002": 4, "6003": 1, "6004": 1}
SOURCES = dict(key="key.tsv",
               transcription=", ".join(d + "_transcription.txt" for d in DOCS),
               reading=", ".join(d + "_reading.txt" for d in DOCS))
TOKEN = re.compile(r"(m')?⟦([^⟧]*)⟧([A-Za-z]*)")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8").replace("\r", "")


def key_rows():
    return list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


KEY = {r["code"]: r for r in key_rows()}
POLYPHONY = {code: r["alternatives"].split(";") for code, r in KEY.items() if r["alternatives"]}


def code(doc, group):
    """Printed group -> page and row, by the notice's form."""
    if FORM[doc] == 4:
        return group[1] + group[2] + group[0] + group[3]
    return group


def tokens(doc):
    """Printed cipher words of a notice: (clear prefix, [groups], clear suffix)."""
    out = []
    for m in TOKEN.finditer(read(doc + "_transcription.txt")):
        digits = re.sub(r"\s", "", m[2])
        assert digits.isdigit() and len(digits) % 4 == 0, (doc, m[0])
        out.append((m[1] or "", [digits[i:i + 4] for i in range(0, len(digits), 4)], m[3]))
    return out


def mechanical():
    """[(doc, [word])], word = [(unit, value)]; unit None is clear text printed next to the code."""
    result = []
    for doc in DOCS:
        words = []
        for prefix, groups, suffix in tokens(doc):
            word = [(None, "m")] if prefix else []
            word += [(code(doc, g), KEY[code(doc, g)]["value"]) for g in groups]
            if suffix:
                word.append((None, suffix))
            words.append(word)
        result.append((doc, words))
    return result


def spans(doc):
    return re.findall(r"⟦([^⟧]*)⟧", read(doc + "_reading.txt"))


def reading():
    return {doc: " ".join(spans(doc)) for doc in DOCS}


def measures(doc):
    """One span of the reading per printed cipher word. A hole is an unread or doubtful word: [?...] or [...]."""
    words = spans(doc)
    holes = sum(("[?" in w) or ("[…" in w) or ("[..." in w) for w in words)
    return dict(cipher_words=len(words), holes=holes, read_share=round(1 - holes / len(words), 6))


def entry_text(code_):
    e = KEY[code_]["entry"].rstrip(".")
    return re.sub(r"\s*\((syll\.|lettre)\)", "", e).upper()


def decrypt(doc):
    """The unedited key output: every cipher word replaced by its printed entries (joined by + inside a run)."""
    it = iter(tokens(doc))

    def repl(m):
        prefix, groups, suffix = next(it)
        parts = [entry_text(code(doc, g)) for g in groups]
        if "\n" in m[2]:                      # a run printed across a line break keeps the break
            cut = len(re.sub(r"\s", "", m[2].split("\n")[0]))
            parts[(cut - 1) // 4] += "\n"
        return prefix + "⟦" + "+".join(parts).replace("\n+", "\n") + "⟧" + suffix

    return TOKEN.sub(repl, read(doc + "_transcription.txt"))


def pairs():
    return [(u, v) for _, words in mechanical() for word in words for u, v in word if u is not None]


def check():
    prof = json.loads(read("profile.json"))
    entries = prof["outcome"]["texts"]
    total = holes = 0
    for entry, doc, (label, words) in zip(entries, prof["documents"], mechanical(), strict=True):
        assert entry["doc"] == doc["id"] == label
        counts = measures(label)
        assert counts["cipher_words"] == len(words), (label, counts, len(words))
        assert all(entry[k] == v for k, v in counts.items()), (label, counts)
        units = [u for w in words for u, _ in w if u is not None]
        assert (len(units), len(set(units))) == (doc["length"]["tokens"], doc["length"]["distinct"]), label
        assert read(entry["decryption"]) == decrypt(label), label
        total += counts["cipher_words"]
        holes += counts["holes"]
        print(label, counts, "groups", len(units))
    assert prof["outcome"]["fraction_read"] == round(1 - holes / total, 6)
    assert prof["system"]["distinct_symbols"] == len({u for u, _ in pairs()})
    assert [tuple(row.split("\t")) for row in read("validation.tsv").splitlines()
            if not row.startswith("#")] == pairs()
    for line in read("SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ", 1)
        assert hashlib.sha256(read(name).encode("utf-8")).hexdigest() == digest, name
    print(f"{total - holes}/{total} cipher words read; decryptions, counts, validation pairs and SHA-256 agree.")


if __name__ == "__main__":
    check()
