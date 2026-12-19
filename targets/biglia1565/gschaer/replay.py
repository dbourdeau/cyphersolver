"""Replay the Biglia 1565 reading from this folder's files alone (Python 3.9+, standard library only).

    python replay.py            check each letter whose files are here, print the counts
    python replay.py --write    also rewrite its decryption_letterN.txt

Inputs: key.tsv (K5d pairs, the bare consonants added here, the word codes), transcription_letter{1,2}.txt
(digits as written, ' after a dotted digit, ~...~ struck by the clerk, = at the end of a line whose last word runs
on) and readings_letter{1,2}.tsv (one row per cipher word: digits, the key's output, the reading, its category).

What is checked, for every cipher word:
  1. the transcription, cut by the rules below, gives exactly the digits of the readings table, in order;
  2. the key output given for the word is one the key can make from those digits;
    3. a word in the category "certain" reads as an exact key output (or a dotted prefix code, 59/69/79, then key
     values); whether it makes sense in context is the reader's call, and words that do not are "doubtful";
  4. a word in the category "code" is a word code of key.tsv with status "sure" and that value, carries its dot
     (except 9 = e and the written 30/40), and its key output is #value; the dot column matches the transcription;
     the line column matches the line of its first digit.
Words in the categories "code?", "probable", "doubtful", "restored" and "unread" are holes on the read bar.

Cutting rules: "00" ends a word and zeros beyond "00" belong to the next word; a 3 or 4 (questo, quel), or a dotted
one-digit word, followed by three or more zeros keeps one of them (30, 40, 90); a line end is a word break unless
the line ends with "=", and a line ending in 0 followed by a line starting with 0 has its separator split over the
line end; struck digits are dropped, and a struck word between two separators leaves one separator.
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORD = re.compile(r"0*[1-9?x](?:[1-9?x]|0(?!0))*")
LETTERS = ("1", "2")
CATEGORIES = {"certain", "code", "code?", "probable", "doubtful", "restored", "unread"}
READ = {"certain", "code"}


def load_key(path: Path) -> tuple[dict[str, list[str]], dict[str, str], dict[str, str]]:
    """(letter and syllable values by code, word codes, prefix codes)."""
    key, words, prefixes = {}, {}, {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        code, values, kind = line.split("\t")[:3]
        if kind == "word":
            words[code] = (values, line.split("\t")[3])
        elif kind == "prefix":
            prefixes[code] = values
        else:
            key[code] = values.split("/")
    return key, words, prefixes


def norm(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower().replace("v", "u").replace("j", "i"))


def key_makes(digits: str, plain: str, key: dict[str, list[str]]) -> bool:
    """Can the key turn these digits into this plain text (cutting the digits into 1- and 2-digit codes)?"""
    plain = norm(plain)

    @lru_cache(maxsize=None)
    def go(i: int, j: int) -> bool:
        if i == len(digits):
            return j == len(plain)
        for n in (2, 1):
            code = digits[i:i + n]
            if len(code) == n and code in key:
                for v in map(norm, key[code]):
                    if plain.startswith(v, j) and go(i + n, j + len(v)):
                        return True
        return False

    return go(0, 0)


def prefixed(core: str, dot: bool, plain: str, key, prefixes: dict[str, str]) -> bool:
    """A dotted word that starts with a special code (59 qua-, 69 que-, 79 qui-) followed by key values."""
    pre = norm(prefixes.get(core[:2], ""))
    return bool(dot and pre and len(core) > 2 and norm(plain).startswith(pre) and key_makes(core[2:], norm(plain)[len(pre):], key))


def read_transcription(path: Path) -> tuple[list[str], list[str], set[int]]:
    """The letter as one digit string, the line of each digit, and the indices of dotted digits."""
    lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.startswith("#"):
            ref, digits = raw.split("\t")[:2]
            lines.append((ref, digits.strip()))
    text: list[str] = []
    where: list[str] = []
    dotted: set[int] = set()
    for n, (ref, s) in enumerate(lines):
        runs_on = s.endswith("=")
        s = s.rstrip("=")
        struck = after_strike = False
        skip = 0
        for i, ch in enumerate(s):
            if ch == "~":
                struck = not struck
                after_strike = after_strike or not struck
                continue
            if struck:
                continue
            if ch == "'":
                dotted.add(len(text) - 1)
                continue
            if after_strike and s[i:i + 2] == "00" and text[-2:] == ["0", "0"]:
                skip = 2
            after_strike = False
            if skip:
                skip -= 1
                continue
            text.append(ch)
            where.append(ref)
        nxt = lines[n + 1][1].replace("~", "") if n + 1 < len(lines) else ""
        split_sep = text[-1:] == ["0"] and nxt.startswith("0")  # a 00 split over the line end
        if nxt and not runs_on and not split_sep and "".join(text[-2:]) != "00" and not nxt.startswith("00"):
            text += ["0", "0"]
            where += [ref, ref]
    return text, where, dotted


def cut(text: list[str], where: list[str], dotted: set[int]) -> list[tuple[str, str, bool]]:
    """(line, digits, dotted) for each cipher word."""
    s = "".join(text)
    spans, pos = [], 0
    while pos < len(s):
        m = WORD.match(s, pos)
        if not m:  # trailing zeros
            spans.append([pos, len(s)])
            break
        spans.append([m.start(), m.end()])
        pos = m.end() + (2 if s.startswith("00", m.end()) else 0)
    for n in range(len(spans) - 1):
        a, b = spans[n]
        w = s[a:b]
        x0 = w in ("3", "4") or (len(w) == 1 and (a in dotted or b in dotted))
        if x0 and s[spans[n + 1][0]] == "0" and s[b:b + 3] == "000":
            spans[n][1] += 1
            spans[n + 1][0] += 1
    return [(where[a], s[a:b], any(x in dotted for x in range(a, b))) for a, b in spans]


def check(letter: str, key, words, prefixes, write: bool = False) -> tuple[int, int, list[str]]:
    text, where, dotted = read_transcription(HERE / f"transcription_letter{letter}.txt")
    got = cut(text, where, dotted)
    rows = [r.split("\t") for r in (HERE / f"readings_letter{letter}.tsv").read_text(encoding="utf-8-sig").splitlines()[1:] if r.strip()]
    errors = []
    if [g[1] for g in got] != [r[1] for r in rows]:
        for n, (g, r) in enumerate(zip(got, rows)):
            if g[1] != r[1]:
                errors.append(f"word {n} ({g[0]}): transcription gives {g[1]}, readings table has {r[1]}")
                break
        else:
            errors.append(f"{len(got)} words in the transcription, {len(rows)} in the readings table")
        return 0, len(rows), errors
    sure = 0
    for (line, digits, dot), (rline, _, rdot, keyout, reading, cat, *_) in zip(got, rows):
        core = digits.lstrip("0")
        if cat not in CATEGORIES:
            errors.append(f"{line} {digits}: unknown category '{cat}'")
        if rline != line:
            errors.append(f"{digits}: the transcription puts it on {line}, the readings table on {rline}")
        if bool(rdot) != dot:
            errors.append(f"{line} {digits}: dot column '{rdot}' but the transcription {'has' if dot else 'has no'} dot")
        if cat in ("code", "code?"):
            value, status = words.get(core, (None, None))
            if value is None:
                errors.append(f"{line} {digits}: no word code {core} in key.tsv")
            elif keyout != "#" + value:
                errors.append(f"{line} {digits}: key output '{keyout}' is not #{value}")
            if cat == "code" and status != "sure":
                errors.append(f"{line} {digits}: counted as read but code {core} is '{status}' in key.tsv")
            written = core == "9" or (core in ("30", "40") and digits == core)
            if not (dot or written):
                errors.append(f"{line} {digits}: a word code without its dot")
            if digits != core and not dot:
                errors.append(f"{line} {digits}: leading zeros on an undotted code")
        if "?" not in digits and "x" not in digits and not keyout.startswith("<"):
            if cat in ("code", "code?"):
                pass
            elif not (key_makes(digits, keyout, key) or prefixed(core, dot, keyout, key, prefixes)):
                errors.append(f"{line} {digits}: the key cannot make '{keyout}'")
        if cat == "certain":
            if not (key_makes(digits, reading, key) or prefixed(core, dot, reading, key, prefixes)):
                errors.append(f"{line} {digits}: '{reading}' is marked certain but is not a key output")
            sure += 1
        elif cat == "code":
            if words.get(core, (None,))[0] != reading:
                errors.append(f"{line} {digits}: '{reading}' is not the value of code {core} in key.tsv")
            sure += 1
    if write:
        by_line: dict[str, list[str]] = {}
        for (line, digits, dot), r in zip(got, rows):
            by_line.setdefault(line, []).append(f"{digits}{chr(39) if dot else ''}={r[3]}")
        out = [f"# Letter {letter}: the key applied to transcription_letter{letter}.txt, word by word, nothing edited.",
               "# digits=key output; ' after the digits = the word carries a dot; #value = a word code of key.tsv.",
               "# Where the key gives several outputs, the one shown is the reading's when the key makes it, else the best by a word list."]
        out += [f"{line}\t" + " ".join(ws) for line, ws in by_line.items()]
        with open(HERE / f"decryption_letter{letter}.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
    return sure, len(rows), errors


def main() -> int:
    key, words, prefixes = load_key(HERE / "key.tsv")
    bad = 0
    for letter in [x for x in LETTERS if (HERE / f"transcription_letter{x}.txt").exists()]:
        sure, n, errors = check(letter, key, words, prefixes, write="--write" in sys.argv)
        for e in errors:
            print(f"letter {letter}: {e}")
        bad += len(errors)
        print(f"letter {letter}: {n} cipher words, {sure} read from the key or a sure word code = {sure / n:.1%}"
              f"; {n - sure} holes; {len(errors)} errors")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
