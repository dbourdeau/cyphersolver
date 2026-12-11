"""Replay the numerical signs and reconcile the Spanish edition with its strict word audit."""
import csv
import hashlib
import json
from itertools import chain
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "telegrams/", "reading": "telegrams/"}


def rows(path):
    return list(csv.DictReader(path.read_text().splitlines(), delimiter="\t"))


def sheets():
    return sorted((HERE / "telegrams").iterdir())


def transcript(path):
    return [line.split() for line in path.read_text().splitlines() if line.strip() and not line.startswith("#")]


def numbers(folder):
    excerpt = folder / "frozen/VERIFIED_PASSAGES.txt"
    runs = transcript(excerpt if excerpt.exists() else folder / "frozen/TRANSCRIPTION.txt")
    ledger = folder / "corrections.tsv"
    if not ledger.exists():
        return runs
    flat = list(chain.from_iterable(runs))
    for correction in rows(ledger):
        index = int(correction["sign_one_based"]) - 1
        if flat[index] != correction["original"]:
            raise ValueError(f"{folder.name}: correction disagrees with original sign {index+1}")
        flat[index] = correction["reviewed"]
    corrected = iter(flat)
    return [[next(corrected) for _ in row] for row in runs]


def value(heads, zero, sign):
    if "?" in sign or sign == "00" and not zero:
        return None
    band, offset = divmod((int(sign) or 100) - 1, 26)
    return chr(97 + (ord(heads[band]) - 65 + offset) % 26)


def normalize(word):
    return re.sub(r"[^a-z?]", "", unicodedata.normalize("NFKD", word.lower()))


def mechanical():
    key = {r["token"]: r["value"] for r in rows(HERE / "key.tsv")}
    for d in sheets():
        table = json.loads((d / "edition.json").read_text())["table"]
        for i, signs in enumerate(numbers(d), 1):
            units = []
            for sign in signs:
                token = f"{table}/{sign}"
                letter = "?" if "?" in sign else key[token]
                units.append((token, None if letter == "?" else letter))
            yield f"{d.name}.{i}", [units]


def reading():
    result = {}
    for d in sheets():
        spans = re.findall(r"⟦([^⟦⟧]*)⟧", (d / "reading.md").read_text())
        if len(spans) != len(numbers(d)):
            raise ValueError(f"Missing Spanish interval in {d.name}")
        result.update({f"{d.name}.{i}": span for i, span in enumerate(spans, 1)})
    return result


def verify():
    printed = reading()
    pairs, names = [], []
    total = credited_letters = 0
    without_overtyped = 0
    profile = json.loads((HERE / "profile.json").read_text())
    for d in sheets():
        names.append(d.name)
        for line in (d / "frozen/SHA256SUMS").read_text().splitlines():
            digest, name = line.split()
            if hashlib.sha256((d / "frozen" / name).read_bytes()).hexdigest() != digest:
                raise ValueError(f"Frozen input changed: {d.name}/{name}")
        ed = json.loads((d / "edition.json").read_text())
        if (d / "corrections.tsv").exists() and transcript(d / "transcription.txt") != numbers(d):
            raise ValueError(f"{d.name}: corrected transcript disagrees with the correction ledger")
        key = ed["table"]
        word_count = 0
        alternate_exact = 0
        overtyped_words = 0
        sign_offset = 0
        corrections = rows(d / "corrections.tsv") if (d / "corrections.tsv").exists() else []
        overtyped_positions = {int(r["sign_one_based"]) - 1 for r in corrections if r["note"] == "overtyped"}
        for i, (row, signs) in enumerate(zip(rows(d / "decryption.tsv"), numbers(d), strict=True), 1):
            letters = [value(key, ed["zero_is_100"], s) for s in signs]
            literal = "".join(v or "?" for v in letters)
            words = re.findall(r"\[[^\]]+\]|\S+", row["word_audit"])
            audited = "".join(normalize(w[1:-1].split("|")[0] if w.startswith("[") else w) for w in words)
            if (row["run"], row["signs"], row["literal"], audited) != (str(i), " ".join(signs), literal, literal):
                raise ValueError(f"Literal or word audit disagrees at {d.name}.{i}")
            exact = [normalize(w) for w in words if not w.startswith("[")]
            outside = re.sub(r"\[[^\]]*\]", " ", printed[f"{d.name}.{i}"])
            if [normalize(w) for w in outside.split() if normalize(w)] != exact:
                raise ValueError(f"Unmarked editorial change at {d.name}.{i}")
            start = 0
            for word in words:
                bracketed = word.startswith("[")
                raw = normalize(word[1:-1].split("|")[0] if bracketed else word)
                end = start + len(raw)
                if not bracketed:
                    if any(sign_offset + j in overtyped_positions for j in range(start, end)):
                        overtyped_words += 1
                    if d.name in ("5525", "5509"):
                        heads, zero = ("BZBK", True) if d.name == "5525" else ("DTOR", False)
                        other = "".join(value(heads, zero, s) or "?" for s in signs[start:end])
                        alternate_exact += other == raw
                start = end
            sign_offset += len(signs)
            word_count += len(exact)
            credited_letters += sum(map(len, exact))
            pairs.extend(f"{key}/{s}\t{v or '?'}" for s, v in zip(signs, letters, strict=True))
        if word_count != ed["strict_words"]:
            raise ValueError(f"Strict count disagrees for {d.name}")
        if d.name == "5525" and (alternate_exact, overtyped_words) != (10, 1):
            raise ValueError("5525: published BZBK or overtype count differs")
        if d.name == "5509" and alternate_exact != word_count:
            raise ValueError("5509: a credited word changes under the June DTOR table")
        without_overtyped += word_count - overtyped_words
        total += word_count
    if names != [doc["id"] for doc in profile["documents"]]:
        raise ValueError("Profile inventory differs from telegram directories")
    expected = [l for l in (HERE / "validation.tsv").read_text().splitlines() if not l.startswith("#")]
    if pairs != expected:
        raise ValueError("Validation file differs from the original signs and four-row settings")
    calculated = [f"{token}\t{v or '?'}" for _, (run,) in mechanical() for token, v in run]
    if calculated != expected:
        raise ValueError("Published key.tsv differs from the stated row starts")
    if round(credited_letters / len(pairs), 6) != profile["outcome"]["fraction_read"]:
        raise ValueError("Strict coverage differs from the profile")
    print(f"{len(names)} telegrams, {len(printed)} intervals, {len(pairs)} checked signs, {total} strict words ({without_overtyped} excluding overtyped signs)")


if __name__ == "__main__":
    verify()
