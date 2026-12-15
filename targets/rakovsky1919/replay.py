"""Replay of catalogue 7064 (People's Commissariat for Foreign Affairs, Budapest, to Rakovsky, Kiev, 7 July 1919): columnar key against the
transcription and the marked reading, and the measured read share.

    python3 targets/rakovsky1919/replay.py            check everything and print the counts
    python3 targets/rakovsky1919/replay.py --write    regenerate cells.tsv and decryption.txt from the transcription,
                                                 fit.tsv and key.json
    python3 docs/_replay.py rakovsky1919 --check      the project's key replay (uses mechanical() and reading())

Standard library only; no network.

Cells. The typed log has groups of four, five and six letters, a group not received, and fewer letters than the
stated count. Every group stands for five cells of the transmitted text: fit.tsv gives the five cells of each group
that is not five letters, and '?' is a cell with no letter on the copy. Cells after the last group, up to the stated
count in key.json, are '?'.

Key. Single columnar transposition over a complete rectangle (key.json): the cells are written into the columns in
the order sent, each column top to bottom; column k of the cells (0-based) is plaintext column order[k]. The
decryption is the plaintext rectangle read row by row: decryption.txt, one row per line, as the key gives it, with
nothing corrected.

Reading marks (reading.md, between ⟦ and ⟧, in the wire spelling of the decryption): a plain letter is the key's
letter for the next cell; [x] is the reading's letter where the key gives another letter or none (a '?' cell): it is
an emendation and makes its word a hole; "(?)" after a word marks it doubtful, also a hole; [...] at the end is an
unread stretch and takes the remaining cells. Every cell must be used exactly once.

Counting (README Conventions, "Only sure words count as read", "Holes are counted by words"): every word of the
cipher reading is one cipher word, except the separator x (it marks names and the end, like a quotation mark); a
word with any bracket or "(?)" is a hole; "stop" counts as a word.

Checks: SHA256SUMS (carriage returns stripped, so a CRLF checkout still verifies); the cell stream against fit.tsv;
cells.tsv and decryption.txt against the transcription and the key; the key re-encrypts the decryption into the
cells; every letter of the reading against the key output; the counts in profile.json against the measured counts.
"""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = "7064"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}
SEPARATOR = "x"
HEADER = ("# 7064 decryption: the cells (transcription.txt fitted by fit.tsv) under the key of key.json, one plaintext\n"
          "# row per line, as the key gives them; nothing corrected. ? = a cell with no letter on the copy.\n")


def text(name):
    return (HERE / name).read_text(encoding="utf-8").replace("\r", "")


def key():
    return json.loads(text("key.json"))


def body_lines():
    return [l for l in text("transcription.txt").splitlines() if l.strip() and not l.startswith("#")]


def groups():
    """Cipher tokens in order: (group number from 1, body line from 1, typed). Clear text in braces is skipped."""
    out = []
    for li, line in enumerate(body_lines(), 1):
        for tok in re.findall(r"\{[^}]*\}|<[^>]*>|\S+", line):
            if tok.startswith("{"):
                continue
            if not (tok.startswith("<") or re.fullmatch(r"[a-z-]+", tok)):
                raise ValueError(f"unexpected token {tok!r} on line {li}")
            out.append((len(out) + 1, li, tok))
    return out


def fit_rows():
    with (HERE / "fit.tsv").open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t")]


def cells():
    """The cell stream: [(letter or '?', group number or None, typed)]."""
    fit = {}
    for r in fit_rows():
        if r["group"] == "end":
            continue
        fit[int(r["group"])] = r
    out = []
    for g, li, tok in groups():
        if g in fit:
            r = fit.pop(g)
            if r["typed"] != tok or int(r["line"]) != li:
                raise ValueError(f"fit.tsv row for group {g} says {r['typed']!r} on line {r['line']}, the transcription has {tok!r} on line {li}")
            five = r["cells"]
        elif len(tok) == 5 and tok.isalpha():
            five = tok
        else:
            raise ValueError(f"group {g} ({tok!r}) is not five letters and has no row in fit.tsv")
        if not re.fullmatch(r"[a-z?]{5}", five):
            raise ValueError(f"group {g}: fitted cells {five!r} are not five letters or ?")
        out += [(c, g, tok) for c in five]
    if fit:
        raise ValueError(f"fit.tsv rows with no group: {sorted(fit)}")
    k = key()
    end = [r for r in fit_rows() if r["group"] == "end"]
    pad = k["letters"] - len(out)
    if pad < 0 or (pad and (len(end) != 1 or end[0]["cells"] != "?" * pad)):
        raise ValueError(f"{len(out)} cells from the groups for {k['letters']} stated; fit.tsv 'end' row must give {pad} '?'")
    out += [("?", None, "")] * pad
    return out


def plain_index(i, k):
    rows, order = k["rows"], k["order"]
    col, row = divmod(i, rows)
    return row * k["width"] + order[col]


def decrypt(stream, k):
    plain = [None] * len(stream)
    for i, c in enumerate(stream):
        plain[plain_index(i, k)] = c
    return "".join(plain)


def encrypt(plain, k):
    w, order = k["width"], k["order"]
    return "".join(plain[order[col]::w] for col in range(w))


def build():
    """-> (cells.tsv, decryption.txt) as they should be."""
    k = key()
    cs = cells()
    per_group = {}
    rows = []
    for i, (c, g, tok) in enumerate(cs):
        n = per_group[g] = per_group.get(g, 0) + 1
        p = plain_index(i, k)
        rows.append((p, f"{p}\t{p // k['width']}\t{p % k['width']}\t{c}\t{i}\t{i // k['rows']}\t{g or '-'}\t{n if g else '-'}\t{tok or '-'}\n"))
    tsv = ["# 7064: every cell in plaintext order. plain = index in the plaintext rectangle (row by row); cell = index in\n"
           "# the fitted cell stream (cells.tsv order sent); column_sent = cell // rows; group, place = the typed group and the\n"
           "# cell's place in it after fitting (fit.tsv); typed = the group as typed. ? = no letter on the copy.\n",
           "plain\trow\tcol\tletter\tcell\tcolumn_sent\tgroup\tplace\ttyped\n"] + [r for _, r in sorted(rows)]
    plain = decrypt("".join(c for c, _, _ in cs), k)
    w = k["width"]
    dec = HEADER + "".join(plain[r:r + w] + "\n" for r in range(0, len(plain), w))
    return "".join(tsv), dec


def plain_text():
    k = key()
    return decrypt("".join(c for c, _, _ in cells()), k)


def spans():
    return re.findall(r"⟦([^⟦⟧]*)⟧", text("reading.md"))


def mechanical():
    """For docs/_replay.py: the decryption in reading order, one unit per cell (value None where the copy has no letter)."""
    k = key()
    cs = cells()
    plain = [None] * len(cs)
    for i, (c, _, _) in enumerate(cs):
        plain[plain_index(i, k)] = (f"{DOC}/c{i}", None if c == "?" else c)
    yield DOC, [plain]


def reading():
    found = spans()
    if len(found) != 1:
        raise ValueError(f"{len(found)} cipher spans in reading.md, expected 1")
    return {DOC: found[0]}


def fold(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s.lower()))


def walk():
    """Check the reading letter by letter against the decryption. -> [(word, key letters, hole?, doubtful?, marks)]."""
    lit = plain_text()
    span = reading()[DOC]
    pos, words = 0, []
    for raw in span.split():
        start, hole, doubtful, marks = pos, False, "(?)" in raw, []
        for bracket, plain in re.findall(r"\[([^\]]*)\]|([^\[\]])", raw.replace("(?)", "")):
            if bracket:
                hole = True
                if bracket.strip() in ("...", "…"):
                    marks.append(("unread", lit[pos:]))
                    pos = len(lit)
                    continue
                for ch in fold(bracket):
                    if pos >= len(lit):
                        raise ValueError(f"[{bracket}] in {raw!r} runs past the end of the decryption")
                    if lit[pos] == ch:
                        raise ValueError(f"[{ch}] in {raw!r} marks a letter the key already gives (cell {pos})")
                    marks.append((lit[pos], ch))
                    pos += 1
                continue
            for ch in fold(plain):
                if pos >= len(lit) or lit[pos] != ch:
                    raise ValueError(f"unmarked difference in {raw!r} at plaintext {pos}: reading {ch!r}, key "
                                     f"{lit[pos] if pos < len(lit) else 'end'!r}")
                pos += 1
        if not fold(raw) and not marks:
            continue
        words.append((raw.strip(".,;:"), lit[start:pos], hole or doubtful, doubtful, marks))
    if pos != len(lit):
        raise ValueError(f"the reading uses {pos} of {len(lit)} cells")
    return words


def measure():
    counted = [w for w in walk() if fold(w[0]) != SEPARATOR]
    return len(counted), sum(1 for w in counted if w[2]), counted


def verify():
    for line in text("SHA256SUMS").splitlines():
        digest, name = line.split(maxsplit=1)
        got = hashlib.sha256(text(name.strip()).encode("utf-8")).hexdigest()
        if got != digest:
            raise ValueError(f"{name.strip()} differs from SHA256SUMS")
    k = key()
    if sorted(k["order"]) != list(range(k["width"])) or k["width"] * k["rows"] != k["letters"]:
        raise ValueError("key.json: order is not a permutation of the columns, or width x rows != letters")
    if [k["order"].index(c) + 1 for c in range(k["width"])] != k["key_numbers_left_to_right"]:
        raise ValueError("key.json: key_numbers_left_to_right do not match order")
    for name, want in zip(("cells.tsv", "decryption.txt"), build()):
        if text(name) != want:
            raise ValueError(f"{name} differs from the transcription, fit.tsv and the key (run with --write)")
    stream = "".join(c for c, _, _ in cells())
    plain = decrypt(stream, k)
    if encrypt(plain, k) != stream:
        raise ValueError("the key does not re-encrypt the decryption into the cells")
    words, holes, counted = measure()
    prof = json.loads(text("profile.json"))
    t = [x for x in prof["outcome"]["texts"] if x["doc"] == DOC][0]
    if (t["cipher_words"], t["holes"]) != (words, holes):
        raise ValueError(f"profile.json records {t['cipher_words']}/{t['holes']}, measured {words}/{holes}")
    share = round((words - holes) / words, 4)
    if round(t["read_share"], 4) != share or round(prof["outcome"]["fraction_read"], 4) != share:
        raise ValueError(f"read_share or fraction_read differs from the measured {share}")
    marks = [m for w in counted for m in w[4] if m[0] != "unread"]
    supplied = sum(1 for m in marks if m[0] == "?")
    unread = sum(len(m[1]) for w in counted for m in w[4] if m[0] == "unread")
    print(f"{DOC}: {len(stream)} cells ({stream.count('?')} with no letter on the copy), {len(groups())} typed groups; "
          f"{words - holes} of {words} cipher words read, {holes} holes ({share:.1%}); "
          f"{len(marks) - supplied} letters corrected, {supplied} supplied, {unread} cells unread; "
          f"marked doubtful: {sum(1 for w in counted if w[3])}")


if __name__ == "__main__":
    if "--write" in sys.argv[1:]:
        for name, want in zip(("cells.tsv", "decryption.txt"), build()):
            (HERE / name).write_text(want, encoding="utf-8", newline="\n")
        print("wrote cells.tsv, decryption.txt")
    else:
        verify()
