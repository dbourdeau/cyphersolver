"""Replay table ZZZR against the transcription and the marked Spanish reading of telegram 5771, and measure it.

    python3 targets/calles1916/replay.py            check everything and print the counts
    python3 targets/calles1916/replay.py --write    regenerate decryption.txt, decryption.tsv and validation.tsv
    python3 docs/_replay.py calles1916 --check      the project's key replay (uses mechanical() and reading())

The table: four rows of signs, 01-26, 27-52, 53-78 and 79-99, each counting forward through A-Z (with wraparound)
from the letter in TABLE. 00 is the 100th sign when ZERO_IS_100, else it has no value (00 does not occur in 5771).

Reading marks (reading.md): inside the cipher spans, a plain letter must be the table's letter for the next group;
"[x]" replaces the letter the next group gives (a faulty group, so the group's letter must differ); "[+x]" is a letter
supplied where the sheet has no group (it uses no group). Every group must be used exactly once.

Counting (README Conventions, "Holes are counted by words"; "The read share counts cipher words only"): every word of
a cipher span is one cipher word; a word with any bracket is a hole. The clear words are not counted.

Checks: SHA256SUMS (with carriage returns stripped, so a CRLF checkout still verifies); key.tsv against the row rule;
decryption.txt, decryption.tsv and validation.tsv against the transcription and the key; every letter of the reading
against the key output; the counts in profile.json against the measured counts.
"""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = "5771"
TABLE = "ZZZR"
ZERO_IS_100 = False
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
HEADER = ("# 5771 decryption, line by line: the unedited output of table ZZZR (01-26 from Z, 27-52 from Z, 53-78 from Z,\n"
          "# 79-99 from R). T = transcription line, D = the letter of each group under the table; clear words in braces.\n")


def text(name):
    return (HERE / name).read_text(encoding="utf-8").replace("\r", "")


def value(sign):
    if "?" in sign or (sign == "00" and not ZERO_IS_100):
        return None
    band, offset = divmod((int(sign) or 100) - 1, 26)
    return chr(97 + (ord(TABLE[band]) - 65 + offset) % 26)


def lines():
    """(physical line, tokens) for the transcription; a token is ('clear', words) or ('sign', 'NN')."""
    out = []
    for line in text("transcription.txt").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        toks = []
        for part in re.findall(r"\{[^}]*\}|\S+", line):
            if part.startswith("{"):
                toks.append(("clear", part[1:-1]))
            elif re.fullmatch(r"\d\d", part):
                toks.append(("sign", part))
            else:
                raise ValueError(f"unexpected transcription token {part!r}")
        out.append((line, toks))
    return out


def runs():
    """Cipher runs: maximal sequences of groups between clear passages (line breaks do not end a run)."""
    out, cur = [], []
    for _, toks in lines():
        for kind, v in toks:
            if kind == "sign":
                cur.append(v)
            elif cur:
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    return out


def spans():
    return re.findall(r"⟦([^⟦⟧]*)⟧", text("reading.md"))


def mechanical():
    for i, run in enumerate(runs(), 1):
        yield f"{DOC}.{i}", [[(f"{TABLE}/{s}", value(s)) for s in run]]


def reading():
    found = spans()
    if len(found) != len(runs()):
        raise ValueError(f"{len(found)} cipher spans in reading.md for {len(runs())} cipher runs")
    return {f"{DOC}.{i}": s for i, s in enumerate(found, 1)}


def fold(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s.lower()))


def walk(run, span):
    """Check one span letter by letter against its run. -> list of (word, literal letters, hole?, faults)."""
    literal = "".join(value(s) for s in run)
    pos, words = 0, []
    for raw in span.split():
        start, hole, faults = pos, False, []
        for supplied, sub, plain in re.findall(r"\[\+([^\]]+)\]|\[([^\]+]+)\]|([^\[\]])", raw):
            if supplied:
                hole = True
                faults.append({"kind": "letter supplied", "needs": fold(supplied)})
                continue
            if sub:
                for ch in fold(sub):
                    if literal[pos] == ch:
                        raise ValueError(f"[{ch}] in {raw!r} marks a letter the table already gives")
                    faults.append({"kind": "faulty group", "at": pos, "sheet": run[pos], "decodes": literal[pos], "needs": ch})
                    pos += 1
                hole = True
                continue
            for ch in fold(plain):
                if pos >= len(literal) or literal[pos] != ch:
                    raise ValueError(f"unmarked difference in {raw!r}: reading {ch!r}, table "
                                     f"{literal[pos] if pos < len(literal) else 'end of run'!r}")
                pos += 1
        if not fold(raw):
            continue
        words.append((raw.strip(".,;:"), literal[start:pos], hole, faults))
    if pos != len(literal):
        raise ValueError(f"the reading uses {pos} of {len(literal)} groups of the run")
    return words


def build():
    """-> (decryption.txt, decryption.tsv, validation.tsv) as they should be."""
    txt = [HEADER]
    for line, toks in lines():
        txt.append("T " + line + "\n")
        txt.append("D " + " ".join("{" + v + "}" if k == "clear" else value(v) for k, v in toks) + "\n")
    rd = reading()
    tsv = ["run\tsigns\tliteral\tword_audit\n"]
    for i, run in enumerate(runs(), 1):
        audit = " ".join(f"[{lit}|{fold(w)}]" if hole else fold(w) for w, lit, hole, _ in walk(run, rd[f"{DOC}.{i}"]))
        tsv.append(f"{i}\t{' '.join(run)}\t{''.join(value(s) for s in run)}\t{audit}\n")
    val = ["# model: es-modern\n", "# source: transcription.txt under key.tsv (ZZZR)\n",
           "# note: every group of every cipher run, with the letter the table gives it\n"]
    val += [f"{TABLE}/{s}\t{value(s)}\n" for run in runs() for s in run]
    return "".join(txt), "".join(tsv), "".join(val)


def measure():
    rd = reading()
    words = holes = 0
    faults = []
    for i, run in enumerate(runs(), 1):
        for w, _, hole, f in walk(run, rd[f"{DOC}.{i}"]):
            words += 1
            holes += hole
            faults += [dict(x, word=w) for x in f]
    return words, holes, faults


def verify():
    for line in text("SHA256SUMS").splitlines():
        digest, name = line.split(maxsplit=1)
        got = hashlib.sha256(text(name.strip()).encode("utf-8")).hexdigest()
        if got != digest:
            raise ValueError(f"{name.strip()} differs from SHA256SUMS")
    with (HERE / "key.tsv").open(encoding="utf-8", newline="") as f:
        key = {r["token"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}
    rule = {f"{TABLE}/{s:02d}": value(f"{s:02d}") or "?" for s in range(100)}
    if key != rule:
        raise ValueError("key.tsv differs from the row rule")
    for name, want in zip(("decryption.txt", "decryption.tsv", "validation.tsv"), build()):
        if text(name) != want:
            raise ValueError(f"{name} differs from the transcription and the key (run with --write)")
    words, holes, faults = measure()
    prof = json.loads(text("profile.json"))
    t = prof["outcome"]["texts"][0]
    if (t["cipher_words"], t["holes"]) != (words, holes):
        raise ValueError(f"profile.json records {t['cipher_words']}/{t['holes']}, measured {words}/{holes}")
    share = round((words - holes) / words, 4)
    if round(t["read_share"], 4) != share or round(prof["outcome"]["fraction_read"], 4) != share:
        raise ValueError("read_share or fraction_read differs from the measured counts")
    signs = sum(map(len, runs()))
    bad = sum(1 for f in faults if f["kind"] == "faulty group")
    print(f"5771, table {TABLE}: {len(runs())} cipher runs, {signs} groups; {words - holes} of {words} cipher words "
          f"read, {holes} holes ({share:.1%}); {bad} faulty groups and "
          f"{sum(1 for f in faults if f['kind'] == 'letter supplied')} supplied letter marked in the reading")
    return faults


if __name__ == "__main__":
    if "--write" in sys.argv[1:]:
        for name, want in zip(("decryption.txt", "decryption.tsv", "validation.tsv"), build()):
            (HERE / name).write_text(want, encoding="utf-8", newline="\n")
        print("wrote decryption.txt, decryption.tsv, validation.tsv")
    else:
        verify()
