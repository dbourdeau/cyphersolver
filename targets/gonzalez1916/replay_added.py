"""The telegrams added on 15 December 2026 (telegrams/<id>/, listed in telegrams.tsv), staged in gonzalez1916-fapecft
by Craig Vander Galien. replay.py adds them to the original 5760 for docs/_replay.py.

    python targets/gonzalez1916/replay_added.py    check every run and recount the words and holes

The table: four rows of signs, 01-26, 27-52, 53-78 and 79-00, each counting forward through A-Z (with wraparound)
from the letter in TABLE. 00 is the 100th sign when ZERO_IS_100, else it has no value.

Checks: every SHA256SUMS line under frozen/ folders; key.tsv against the row rule (and the frozen fit where one is
kept); each run of decryption.tsv against the transcription and the key; each word audit against the literal; the
words outside brackets in the audit against the words outside brackets in the reading; the counts recorded in
profile.json and telegrams.tsv against the counts measured here; validation.tsv against the key output.

Counting (README Conventions, "Holes are counted by words"): every unit of a word audit is one word, except a unit
written "+..." (it continues the word of the previous unit across a page break, a torn edge or a clear-text
boundary); a bracketed unit is a hole, and counts as many words as its bracketed reading has (at least one).
A bracket whose audit says "read from the retransmission" is a word the
signed second copy gives exactly: it counts as read. Losses of unknown extent (the [gap] marks of a transcription, and [...] outside the cipher spans of a reading) are
not counted; NOTES.md lists them as "extent unknown".
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent
TABLE = "QJSV"
ZERO_IS_100 = False
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "telegrams/<id>/transcription.txt", "reading": "telegrams/<id>/reading.md"}
ONE_RUN_PER_LINE = "# Format: one cipher run per line."


def rows(path):
    path = Path(path)
    with (path if path.is_absolute() else HERE / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def telegrams():
    return rows("telegrams.tsv")


def sheets():
    return [HERE / "telegrams" / t["catalogue"] for t in telegrams()]


def transcript(path):
    """One run per non-comment line (the frozen numerical transcriptions)."""
    return [line.split() for line in Path(path).read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


def source_parts(text):
    """Yield clear passages, explicit losses, page breaks and runs of two-digit signs."""
    signs = []
    for line in text.splitlines():
        if line.startswith("#"):
            if not re.fullmatch(r"# f\.\d+|# page .+", line.strip()):
                continue
            parts = [line.strip()]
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
            elif part.startswith("# "):
                yield "page", part[2:]
            else:
                raise ValueError(f"Unexpected transcription token {part!r}")
    if signs:
        yield "cipher", signs


def runs_of(path):
    text = Path(path).read_text(encoding="utf-8")
    if text.startswith(ONE_RUN_PER_LINE):
        return transcript(path)
    return [v for kind, v in source_parts(text) if kind == "cipher"]


def runs(doc):
    """Cipher runs of the frozen transcription of a telegram (verify_controls_1861.py)."""
    return runs_of(HERE / "frozen" / "transcriptions" / (doc["catalogue"] + ".txt"))


def value(sign):
    if "?" in sign or (sign == "00" and not ZERO_IS_100):
        return None
    band, offset = divmod((int(sign) or 100) - 1, 26)
    return chr(97 + (ord(TABLE[band]) - 65 + offset) % 26)


def normalize(word):
    return re.sub(r"[^a-z?]", "", unicodedata.normalize("NFKD", word.lower()))


def decryption(d):
    return rows(d / "decryption.tsv")


def mechanical():
    for d in sheets():
        for r in decryption(d):
            yield f"{d.name}.{r['run']}", [[(f"{TABLE}/{s}", value(s)) for s in r["signs"].split()]]


def spans(d):
    return re.findall(r"⟦([^⟦⟧]*)⟧", (d / "reading.md").read_text(encoding="utf-8"))


def reading():
    out = {}
    for d in sheets():
        found = spans(d)
        if len(found) != len(decryption(d)):
            raise ValueError(f"{d.name}: {len(found)} Spanish spans for {len(decryption(d))} cipher runs")
        out.update({f"{d.name}.{i}": s for i, s in enumerate(found, 1)})
    return out


def units(audit):
    return re.findall(r"\[[^\]]+\]|\S+", audit)


def measure(d):
    """-> (cipher words, holes, exact units) for one telegram, from its word audit and reading."""
    words = holes = exact = 0
    last_hole = False
    for r, span in zip(decryption(d), spans(d), strict=True):
        groups = re.findall(r"\[[^\]]*\]", span)
        g = iter(groups)
        for u in units(r["word_audit"]):
            bracketed = u.startswith("[")
            cont = (u[1:] if bracketed else u).startswith("+")
            if not bracketed:
                if not cont:
                    words += 1
                    exact += 1
                    last_hole = False
                continue
            shown = next(g)
            n = max(1, len([w for w in shown[1:-1].split() if normalize(w).strip("?")]))
            if "read from the retransmission" in u:   # settled by the signed second copy: read, not a hole
                words += n
                exact += n
                last_hole = False
                continue
            if cont:
                if not last_hole:          # the first part of the word was read: the word becomes a hole
                    holes += 1
                    exact -= 1
                n -= 1
            words += n
            holes += n
            last_hole = True
    return words, holes, exact


def verify():
    for sums in sorted(HERE.rglob("SHA256SUMS")):
        if "frozen" not in sums.parts:
            continue
        for line in sums.read_text(encoding="utf-8").splitlines():
            digest, name = line.split(maxsplit=1)
            if hashlib.sha256((sums.parent / name.strip()).read_bytes()).hexdigest() != digest:
                raise ValueError(f"Frozen file changed: {sums.parent / name}")
    key = dict(line.split("\t")[:2] for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()
               if line.strip() and not line.startswith("#"))
    rule = {f"{s:02d}": value(f"{s:02d}") for s in range(100)}
    rule = {s: v for s, v in rule.items() if v}
    if key != rule:
        raise ValueError("key.tsv differs from the row rule")
    for fit in sorted((HERE / "frozen" / "keys").glob("*.json")) if (HERE / "frozen" / "keys").exists() else []:
        frozen = json.loads(fit.read_text(encoding="utf-8"))["disk"]
        if frozen["heads"] != TABLE or [("?" if v < 0 else chr(97 + v)) for v in frozen["key"]] != [value(f"{s:02d}") or "?" for s in range(100)]:
            raise ValueError(f"key.tsv differs from the frozen fit {fit.name}")
    printed = reading()
    profile = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    texts = {t["doc"]: t for t in profile["outcome"]["texts"]}
    index = {t["catalogue"]: t for t in telegrams()}
    if [d["id"] for d in profile["documents"] if d["id"] in index] != list(index):
        raise ValueError("profile.json documents differ from telegrams.tsv")
    pairs = []
    total = [0, 0]
    for d in sheets():
        published = runs_of(d / "transcription.txt")
        table = decryption(d)
        if [r["signs"].split() for r in table] != published:
            raise ValueError(f"{d.name}: decryption.tsv runs differ from transcription.txt")
        if (d / "corrections.tsv").exists():
            frozen = d / "frozen" / "VERIFIED_PASSAGES.txt"
            frozen = frozen if frozen.exists() else d / "frozen" / "TRANSCRIPTION.txt"
            flat = [s for row in transcript(frozen) for s in row]
            for c in rows(d / "corrections.tsv"):
                i = int(c["sign_one_based"]) - 1
                if flat[i] != c["original"]:
                    raise ValueError(f"{d.name}: correction {i + 1} disagrees with the frozen sign")
                flat[i] = c["reviewed"]
            if flat != [s for row in published for s in row]:
                raise ValueError(f"{d.name}: transcription.txt differs from the frozen signs plus corrections.tsv")
        for r in table:
            signs = r["signs"].split()
            literal = "".join(value(s) or "?" for s in signs)
            audit = units(r["word_audit"])
            audited = "".join(normalize(w[1:-1].split("|")[0] if w.startswith("[") else w) for w in audit)
            if literal != r["literal"] or audited != literal:
                raise ValueError(f"Literal or word audit disagrees at {d.name}.{r['run']}")
            exact = [normalize(w) for w in audit if not w.startswith("[")]
            outside = re.sub(r"\[[^\]]*\]", " ", printed[f"{d.name}.{r['run']}"])
            if [normalize(w) for w in outside.split() if normalize(w)] != exact:
                raise ValueError(f"Unmarked editorial change at {d.name}.{r['run']}")
            pairs.extend(f"{s}\t{value(s) or '?'}" for s in signs)
        words, holes, _ = measure(d)
        t = texts[d.name]
        if (t.get("cipher_words"), t.get("holes")) != (words, holes):
            raise ValueError(f"{d.name}: profile.json records {t.get('cipher_words')}/{t.get('holes')}, measured {words}/{holes}")
        if round(t["read_share"], 4) != round((words - holes) / words, 4):
            raise ValueError(f"{d.name}: read_share differs from the measured counts")
        if (int(index[d.name]["cipher_words"]), int(index[d.name]["holes"])) != (words, holes):
            raise ValueError(f"{d.name}: telegrams.tsv counts differ from the measured counts")
        total[0] += words
        total[1] += holes
    expected = [l for l in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    if pairs != expected[-len(pairs):]:
        raise ValueError("validation.tsv differs from the transcriptions and the key")
    every = [t for t in profile["outcome"]["texts"] if t.get("state") != "decoded, not read"]
    words = sum(t["cipher_words"] for t in every)
    if round(profile["outcome"]["fraction_read"], 4) != round((words - sum(t["holes"] for t in every)) / words, 4):
        raise ValueError("outcome.fraction_read differs from the recorded counts")
    print(f"{len(index)} telegrams, {len(printed)} cipher runs, {len(pairs)} signs, table {TABLE}: "
          f"{total[0] - total[1]} of {total[0]} cipher words read, {total[1]} holes "
          f"({(total[0] - total[1]) / total[0]:.1%})")


if __name__ == "__main__":
    verify()
