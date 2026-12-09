#!/usr/bin/env python3
"""Rebuild both readings from transcription.txt, edits.tsv and the key tables, and check them.

    python3 venetian-cifer-1624/verify.py            # exits non-zero if a reading or counts.json is stale
    python3 venetian-cifer-1624/verify.py --write    # rewrite decode.txt and counts.json

Checks: the frozen transcription's hash; that every cipher word of reading-*.txt is exactly what
the key gives for the groups under it; and the word counts. A cipher word is
  open      if it holds a group with no value or a supplied letter,
  probable  if any group under it has a grade I, P or U value, a digit any blind reader doubted
            (braces in the transcription, or doubts.tsv) and a person has not read the same
            (human.tsv), an edit, or a word stem with no raised
            ending, or the word is read otherwise than the cipher gives ({X>y}),
  sure      otherwise (every group read alike by the blind readers, value written by the codebreaker).
Standard library only.
"""
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
FROZEN = "3337dee487d1c364826aff05048a27969fc442f086b9e2391ef4756729864f5d"
ORDER = {"r664": [f"U{i}" for i in range(1, 12)] + [f"L{i}" for i in range(12, 46)],
         "r660": [f"L{i}" for i in range(1, 16)]}
ENDING = {"349": {"": "e"}, "369": {"": "o"}, "430": {"": "o"}, "467": {"": "o"}, "568": {"": "o"},
          "466": {"": "o"}, "540": {"": "a", "i": "oli"}}


def load_key(*names):
    key = {}
    for n in names:
        for l in (HERE / n).read_text().splitlines():
            if l.startswith("#") or l.startswith("group") or not l.strip():
                continue
            g, v, grade, _ = l.split("\t")
            key[g] = (v, grade)
    return key


def load_rows():
    raw = (HERE / "transcription.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN:
        sys.exit("transcription.txt differs from the frozen text")
    rows = {}
    for l in raw.decode().splitlines():
        if l.startswith("#"):
            continue
        k, row = l.split("\t")
        letter, line = k.split()
        toks = [t for t in re.findall(r'"[^"]*"|\S+', row) if not t.startswith('"') and re.search(r"\d", t)]
        rows[(letter, line)] = toks
    return rows


def load_edits():
    ed = {}
    for l in (HERE / "edits.tsv").read_text().splitlines():
        if l.startswith("#") or l.startswith("letter"):
            continue
        letter, line, tok, frozen, read, _ = l.split("\t")
        ed[(letter, line, int(tok))] = (frozen, read)
    return ed


def load_doubts():
    d = set()
    for l in (HERE / "doubts.tsv").read_text().splitlines():
        if l.startswith("#") or l.startswith("letter"):
            continue
        letter, line, tok = l.split("\t")[:3]
        d.add((letter, line, int(tok)))
    return d


def load_person():
    """Places where a person's full reading equals the reading taken: the digit doubt is settled there."""
    same = set()
    for l in (HERE / "human.tsv").read_text().splitlines():
        if l.startswith("#") or l.startswith("letter"):
            continue
        letter, line, tok, _, _, _, verdict = l.split("\t")
        if verdict == "same":
            same.add((letter, line, int(tok)))
    return same


DOUBTS = load_doubts()
PERSON = load_person()


def groups(letter, rows, edits, key):
    """Yield (line, group as read, value, flags) for every group of the letter that is not struck."""
    for line in ORDER[letter]:
        for i, t in enumerate(rows[(letter, line)], 1):
            flags = {"doubt"} if (letter, line, i) in DOUBTS else set()
            if (letter, line, i) in edits:
                frozen, read = edits[(letter, line, i)]
                if frozen != t:
                    sys.exit(f"edits.tsv: {letter} {line} token {i} is {t}, not {frozen}")
                t = read
                flags.add("edit")
            if t.startswith("~"):
                continue
            t = t.strip("()")
            base, _, sup = t.partition("^")
            if "{" in base:
                flags.add("doubt")
                base = re.sub(r"\{([^/}]*)[^}]*\}", r"\1", base)
            if (letter, line, i) in PERSON:
                flags.discard("doubt")
            if len(base) == 2:                      # a number written as a number (the date 26; #26 in the reading)
                yield line, t, "#" + base, flags
                continue
            if base not in key:
                yield line, t, f"‹{base}›", flags | {"open"}
                continue
            v, grade = key[base]
            if v.endswith("-"):
                e = ENDING.get(base, {})
                v = v[:-1] + e.get(sup, sup if sup else e.get("", ""))
                if not sup:
                    flags.add("ending")                # no raised letter: the ending is ours
            if grade in "IPU":
                flags.add("inferred")
            yield line, t, v.upper(), flags


def check(letter, key, rows, edits):
    gs = list(groups(letter, rows, edits, key))
    text = [l for l in (HERE / f"reading-{letter}.txt").read_text().splitlines() if not l.startswith("#")]
    words = re.sub(r"\{[UL]\d+\}", " ", " ".join(text)).split()
    gi, counts, listing = 0, {"sure": 0, "probable": 0, "open": 0}, []
    for w in words:
        emended = bool(re.search(r"\{[^>}]*>", w))
        lit = re.sub(r"\{([^>}]*)>[^}]*\}", r"\1", w)          # what the cipher gives
        lit = re.sub(r"\[[^\]]*\]", "", lit)
        stream = "".join(re.findall(r"‹\d+›|#\d+|[A-Z]", lit))
        if not stream:
            continue
        got, flags, used = "", set(), []
        while len(got) < len(stream):
            if gi >= len(gs):
                sys.exit(f"{letter}: reading runs past the cipher at {w}")
            line, g, v, f = gs[gi]
            gi += 1
            got += v
            flags |= f
            used.append(g)
        if got != stream:
            sys.exit(f"{letter} {line}: reading has {w!r} ({stream}), the key gives {got} for {' '.join(used)}")
        status = "open" if ("open" in flags or "[" in w) else "probable" if (flags or emended) else "sure"
        counts[status] += 1
        shown = re.sub(r"\{[^>}]*>([^}]*)\}", r"\1", w)
        listing.append(f"{line}\t{shown}\t{status}\t{' '.join(used)}")
    if gi != len(gs):
        sys.exit(f"{letter}: {len(gs) - gi} groups after the reading ends, from {gs[gi][0]} {gs[gi][1]}")
    return counts, listing, len(gs)


def main():
    rows, edits = load_rows(), load_edits()
    out, summary = [], {}
    for letter, names in (("r664", ["key.tsv"]), ("r660", ["key.tsv", "key-r660.tsv"])):
        counts, listing, n = check(letter, load_key(*names), rows, edits)
        total = sum(counts.values())
        summary[letter] = {"groups_under_the_reading": n, "cipher_words": total, **counts,
                           "sure_share": round(counts["sure"] / total, 3),
                           "sure_or_probable_share": round((counts["sure"] + counts["probable"]) / total, 3)}
        out += [f"# {letter}: line, cipher word as read, status, groups"] + listing
    decode, cj = "\n".join(out) + "\n", json.dumps(summary, indent=1) + "\n"
    if "--write" in sys.argv:
        (HERE / "decode.txt").write_text(decode)
        (HERE / "counts.json").write_text(cj)
    elif (HERE / "decode.txt").read_text() != decode or (HERE / "counts.json").read_text() != cj:
        sys.exit("decode.txt or counts.json is stale: run verify.py --write")
    for k, v in summary.items():
        print(k, v)


if __name__ == "__main__":
    main()
