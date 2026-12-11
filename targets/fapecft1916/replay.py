"""Replay the seven numeric tables against the transcriptions and marked Spanish."""
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "frozen/transcriptions/", "reading": "telegrams/"}


def rows(path):
    with (HERE / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def source_parts(text):
    """Yield clear passages, explicit losses, page breaks and runs of two-digit signs."""
    signs = []
    for line in text.splitlines():
        if line.startswith("#"):
            if not re.fullmatch(r"# f\.\d+", line):
                continue
            parts = [line]
        else:
            parts = re.findall(r"\{[^}]*\}|\[gap\]|\S+", line)
        for part in parts:
            if re.fullmatch(r"[0-9?]{2}", part):
                signs.append(part)
                continue
            if signs:
                yield "cipher", signs
                signs = []
            if part.startswith("{") and part.endswith("}"):
                yield "clear", part[1:-1]
            elif part == "[gap]":
                yield "loss", part
            elif part.startswith("# f."):
                yield "folio", part[4:]
            else:
                raise ValueError(f"Unexpected transcription token {part!r}")
    if signs:
        yield "cipher", signs


def telegrams():
    return rows("telegrams.tsv")


def runs(doc):
    source = HERE / "frozen" / "transcriptions" / (doc["catalogue"] + ".txt")
    return [value for kind, value in source_parts(source.read_text()) if kind == "cipher"]


def mechanical():
    key = {r["token"]: r["value"] for r in rows("key.tsv")}
    for doc in telegrams():
        for n, signs in enumerate(runs(doc), 1):
            units = []
            for sign in signs:
                token = doc["family"] + "/" + sign
                value = None if "?" in sign else key[token]
                units.append((token, None if value == "?" else value))
            yield f"{doc['catalogue']}.{n}", [units]


def reading():
    found = {}
    for doc in telegrams():
        text = (HERE / "telegrams" / doc["catalogue"] / "reading.md").read_text()
        spans = re.findall(r"⟦([^⟦⟧]*)⟧", text)
        if len(spans) != len(runs(doc)):
            raise ValueError(f"Missing or extra Spanish span in {doc['catalogue']}")
        for n, span in enumerate(spans, 1):
            found[f"{doc['catalogue']}.{n}"] = span
    return found


def normalize(word):
    return re.sub("[^a-z?]", "", unicodedata.normalize("NFKD", word.lower()))


def verify():
    for line in (HERE / "frozen/SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        if hashlib.sha256((HERE / "frozen" / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Frozen file changed: {name}")
    frozen = json.loads((HERE / "frozen/frozen_keys.json").read_text())
    for entry in rows("key.tsv"):
        family, number = entry["token"].split("/")
        value = frozen[family]["disk"]["key"][int(number)]
        if entry["value"] != ("?" if value < 0 else chr(97 + value)):
            raise ValueError(f"Key differs from the freeze: {entry}")
    totals = {}
    pairs = []
    spans = reading()
    for (label, words), r in zip(mechanical(), rows("passages.tsv"), strict=True):
        doc, run = label.split(".")
        if (doc, run) != (r["catalogue"], r["run"]):
            raise ValueError(f"Run mismatch: {label}")
        raw = "".join(v or "?" for _, v in words[0])
        audit = r["word_audit"].split()
        audited = "".join(w[1:-1].split("|")[0] if w.startswith("[") else normalize(w) for w in audit)
        if raw != r["literal"] or audited != raw:
            raise ValueError(f"Literal or strict-word audit disagrees at {label}")
        exact_words = [normalize(w) for w in audit if not w.startswith("[")]
        printed = re.sub(r"\[[^]]*\]", " ", spans[label])
        printed_words = [normalize(w) for w in printed.split() if normalize(w)]
        if printed_words != exact_words:
            raise ValueError(f"Unmarked words changed at {label}")
        actual_signs = [token.split("/")[1] for token, _ in words[0]]
        if actual_signs != r["signs"].split():
            raise ValueError(f"Sign sequence differs at {label}")
        totals[doc] = totals.get(doc, 0) + sum(not w.startswith("[") for w in audit)
        pairs.extend(f"{token}\t{value or '?'}" for token, value in words[0])
    blind = (HERE / "blind_5755.txt").read_text().splitlines()
    second = re.findall(r"(?<!\d)\d{2}(?!\d)", " ".join(line for line in blind if not line.startswith("#")))
    source = next(d for d in telegrams() if d["catalogue"] == "5755")
    if second != [s for row in runs(source) for s in row]:
        raise ValueError("Blind transcription of 5755 differs")
    print(f"5755 f.33: all {len(second)} independently transcribed signs match")
    expected = {d["catalogue"]: int(d["strict_words"]) for d in telegrams()}
    if totals != expected:
        raise ValueError("Per-telegram word totals disagree")
    audit_by_doc = {}
    for passage in rows("passages.tsv"):
        audit_by_doc.setdefault(passage["catalogue"], []).append({
            key: passage[key] for key in ("run", "folio", "signs", "literal")
        })
    for doc, audited in audit_by_doc.items():
        if rows(f"telegrams/{doc}/decryption.tsv") != audited:
            raise ValueError(f"Published decryption differs from replay: {doc}")
    published = [line for line in (HERE / "validation.tsv").read_text().splitlines() if not line.startswith("#")]
    if pairs != published:
        raise ValueError("Validation pairs differ from the transcription and key")
    print(f"{len(totals)} telegrams, {len(spans)} cipher intervals, {len(pairs)} signs, {sum(totals.values())} strict words")


if __name__ == "__main__":
    verify()
