"""Apply the sign table and check both derivatives and the strict word count."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = False  # use reading words, including joined runs or abbreviations
POLYPHONY = {}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def lines():
    key = json.loads(text(SOURCES["key"]))
    for row in text(SOURCES["transcription"]).splitlines():
        if row and not row.startswith("#"):
            label, *signs = row.split()
            yield label, [(s, key[s]) for s in signs]


def mechanical():
    # One continuous message. A line end need not be a word boundary.
    return [("card", [pairs for _, pairs in lines()])]


def reading():
    return {"card": " ".join(row[2:].removesuffix("<br>") for row in
                             text(SOURCES["reading"]).splitlines() if row.startswith("> "))}


def derivatives():
    plain, table = [], ["# source: transcription.txt and key.json, all rows"]
    for label, pairs in lines():
        plain.append(label + " " + "".join(letter or "?" for _, letter in pairs))
        table.extend(sign + "\t" + (letter or "?") for sign, letter in pairs)
    return {"decryption.txt": "\n".join(plain) + "\n",
            "validation.tsv": "\n".join(table) + "\n"}


if __name__ == "__main__":
    for name, expected in derivatives().items():
        if text(name) != expected:
            raise SystemExit(f"{name} differs from the key applied to the transcription")
    profile = json.loads(text("profile.json"))
    outcome = profile["outcome"]
    entry = outcome["texts"][0]
    words = reading()["card"].split()
    holes = sum("[" in word for word in words)
    share = (len(words) - holes) / len(words)
    signs = [s for _, pairs in lines() for s, _ in pairs]
    length = profile["documents"][0]["length"]
    if (len(signs), len(set(signs))) != (length["tokens"], length["distinct"]):
        raise SystemExit("Sign counts differ from the profile")
    if (len(words), holes, share, share) != (entry["cipher_words"], entry["holes"],
                                             entry["read_share"], outcome["fraction_read"]):
        raise SystemExit("Word counts differ from the profile")
    print(f"{len(signs)} signs, {len(words) - holes}/{len(words)} words, holes = {holes}")
