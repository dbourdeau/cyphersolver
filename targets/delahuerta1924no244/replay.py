"""Replay the monoalphabetic simple substitution (74 letters) and audit the Spanish edition."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "reading.md"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def groups(name):
    return [t for line in text(name).splitlines() for t in line.partition("#")[0].split()]


def load_key():
    return json.loads(text("key.json"))


def decrypt(ciphertext, key):
    mp = key["cipher_to_plain"]
    return "".join(mp[c] for c in ciphertext)


def measure():
    key = load_key()
    ciphertext = "".join(groups("ciphertext.txt"))
    assert len(ciphertext) == key["length"] and re.fullmatch("[a-z]+", ciphertext)
    assert ciphertext == "".join(groups("page056.txt"))
    plain = decrypt(ciphertext, key)
    assert plain == "".join(groups("decryption.txt"))
    rows = list(csv.DictReader(text("alignment.tsv").splitlines(), delimiter="\t"))
    spanish = text("reading.md").split("## Cipher body\n\n")[1].split("\n## ")[0].split()
    assert spanish == [row["spanish"] for row in rows]
    offset = 0
    counts = Counter()
    for row in rows:
        raw, status, es = row["received"], row["status"], row["spanish"]
        assert int(row["offset"]) == offset
        assert plain[offset:offset + len(raw)] == raw
        offset += len(raw)
        marked = row["letters"]
        clean = re.sub(r"[\[\]]", "", marked)
        if status == "corrected":
            assert (raw != clean or "[" in marked) and es.startswith("[") and "]" in es
        else:
            assert status == "exact" and es and "[" not in es and raw == clean
        counts[status] += 1
    assert offset == len(plain)
    outcome = json.loads(text("profile.json"))["outcome"]
    entry, = outcome["texts"]
    holes = counts["corrected"]
    total = counts["exact"] + holes
    assert (entry["cipher_words"], entry["holes"]) == (total, holes)
    assert entry["read_share"] == round(counts["exact"] / total, 6)
    return rows, counts


def mechanical():
    key = load_key()
    ciphertext = "".join(groups("ciphertext.txt"))
    mp = key["cipher_to_plain"]
    for row in measure()[0]:
        i = int(row["offset"])
        n = len(row["received"])
        yield str(i), [[(ciphertext[i + j], mp[ciphertext[i + j]]) for j in range(n)]]


def reading():
    result = {}
    for row in measure()[0]:
        result[row["offset"]] = row["letters"]
    return result


if __name__ == "__main__":
    for line in text("SHA256SUMS.txt").splitlines():
        expected, name = line.split(maxsplit=1)
        assert hashlib.sha256(text(name).encode("utf-8")).hexdigest() == expected, name
    _, counts = measure()
    print(
        f"{load_key()['length']} letters re-enciphered. {counts['exact']} exact, "
        f"{counts['corrected']} corrected. Checksums match."
    )
