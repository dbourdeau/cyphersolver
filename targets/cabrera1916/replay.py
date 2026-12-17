"""Replay the Cabrera-Amador key against the transcriptions and the marked Spanish readings of telegrams 5782, 5754 and
5765, and measure them.

    python3 targets/cabrera1916/replay.py            check everything and print the counts
    python3 targets/cabrera1916/replay.py --write    regenerate decryption.txt, decryption.tsv, slips.tsv, validation.tsv
    python3 docs/_replay.py cabrera1916 --check      the project's key replay (uses mechanical() and reading())

The key (key.tsv): the 24 letters of the reciprocal Cabrera-Amador key published by akmathes (Allen Matheson) in
PR #1893 (targets/fapecft1916_more/keys/cabrera_amador.json, head 5d54f583), and the pair j/k, the one pair those
24 letters leave, added here.

Transcription marks (transcription.txt): `<...>` clear words; a bare letter is the cipher letter on the sheet;
`[x>y]` the sheet shows x and the reading needs y; `[?>y]` the sign is not legible on the scan; `[>y]` nothing on
the sheet. A cipher run is a maximal stretch of cipher letters between clear words (line and page breaks do not end
a run).

Reading marks (reading.md, inside the cipher spans): a plain letter must be the key's letter for the next sign as
read on the sheet; `[x]` replaces the next sign, which must be slipped or illegible in the transcription; `[+x]` is a
letter supplied where the transcription has `[>y]`; a word bracketed as a whole (`[más]`) is read from its signs with
a sign left out, and the letters it keeps must be the key's letters. Every sign of a run is used exactly once.

Telegrams 5754 and 5765 (telegrams/<id>/, added 17 Dec 2026 from PR #1893, akmathes): transcription.txt keeps the
five-letter groups of the sheet (`?` an unread sign, `# PDF p. N` page lines); decryption.txt is the key's letter for
every sign (`?` for `?`), written by --write; reading.md marks every letter that is not the key's output with square
brackets and a gap with `[...]`. Their cipher words are the words inside the reading's cipher spans; a word touched by
a bracket is a hole; `[...]` (extent unknown) is not counted. docs/_replay.py checks their letters against the key.

Counting (README Conventions, "The read share counts cipher words only", "Only sure words count as read"): every word
of a cipher span is one cipher word; a word with any bracket is a hole. The clear words are not counted.

Checks: SHA256SUMS (carriage returns stripped, so a CRLF checkout still verifies); key.tsv against the 24 published
letters plus j/k; decryption.txt, decryption.tsv, slips.tsv and validation.tsv against the transcription and the key;
every letter of the reading against the key output; the counts in profile.json against the measured counts.
"""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = "5782"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
# PR #1893, targets/fapecft1916_more/keys/cabrera_amador.json at 5d54f583 (akmathes): 24 letters, reciprocal
PUBLISHED = {"a": "v", "b": "r", "c": "q", "d": "p", "e": "y", "f": "x", "g": "o", "h": "m", "i": "s", "l": "u",
             "m": "h", "n": "z", "o": "g", "p": "d", "q": "c", "r": "b", "s": "i", "t": "w", "u": "l", "v": "a",
             "w": "t", "x": "f", "y": "e", "z": "n"}
ADDED = {"j": "k", "k": "j"}
TELEGRAMS = ("5754", "5765")
HEADER = ("# 5782 decryption, line by line: the unedited output of key.tsv on the transcription.\n"
          "# T = transcription line; D = the key's letter for each cipher letter as read on the sheet, with ? for a sign\n"
          "# not legible on the scan and nothing where the sheet has nothing; clear words in angle brackets.\n")


def text(name):
    return (HERE / name).read_text(encoding="utf-8").replace("\r", "")


def key():
    with (HERE / "key.tsv").open(encoding="utf-8", newline="") as f:
        return {r["cipher"]: r["plain"] for r in csv.DictReader(f, delimiter="\t")}


KEY = key()


def lines():
    """(page, line number on the page, raw line, tokens); a token is ('clear', words), ('space',) or
    ('sign', sheet, need): sheet '' = nothing on the sheet, '?' = not legible."""
    out, page, n = [], None, 0
    for raw in text("transcription.txt").split("\n"):
        if raw.startswith("# page"):
            page, n = raw.split()[2], 0
            continue
        if raw.startswith("#") or not raw.strip():
            continue
        n += 1
        toks, i = [], 0
        while i < len(raw):
            ch = raw[i]
            if ch == "<":
                j = raw.index(">", i)
                toks.append(("clear", raw[i + 1:j]))
                i = j + 1
            elif ch == "[":
                j = raw.index("]", i)
                a, b = raw[i + 1:j].split(">")
                if len(b) != 1 or len(a) > 1:
                    raise ValueError(f"bad mark in {raw!r}")
                toks.append(("sign", a.lower(), b.lower()))
                i = j + 1
            elif ch.isalpha():
                toks.append(("sign", ch.lower(), ch.lower()))
                i += 1
            elif ch == " ":
                toks.append(("space",))
                i += 1
            else:
                raise ValueError(f"unexpected character {ch!r} in {raw!r}")
        out.append((page, n, raw, toks))
    return out


def runs():
    """Cipher runs: [(sheet, need, page, line), ...] between clear words."""
    out, cur = [], []
    for page, n, _, toks in lines():
        for t in toks:
            if t[0] == "sign":
                cur.append((t[1], t[2], page, n))
            elif t[0] == "clear" and cur:
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    return out


def flag(sign):
    sheet, need = sign[0], sign[1]
    return "omitted" if sheet == "" else "illegible" if sheet == "?" else "exact" if sheet == need else "slip"


def spans():
    return re.findall(r"⟦([^⟦⟧]*)⟧", re.sub(r"<!--.*?-->", "", text("reading.md"), flags=re.S))


def tg_text(ident, name):
    return text(f"telegrams/{ident}/{name}")


def tg_signs(ident):
    """Every sign of the transcription of telegram ident, in order ('?' = unread)."""
    return [c for line in tg_text(ident, "transcription.txt").split("\n") if not line.startswith("#")
            for group in line.split() for c in group.lower()]


def tg_decryption(ident):
    out = []
    for line in tg_text(ident, "transcription.txt").split("\n"):
        out.append(line if line.startswith("#") or not line.strip() else
                   " ".join("".join(KEY.get(c, "?") for c in group.lower()) for group in line.split()))
    return "\n".join(out)


def tg_spans(ident):
    return re.findall(r"⟦([^⟦⟧]*)⟧", re.sub(r"<!--.*?-->", "", tg_text(ident, "reading.md"), flags=re.S))


def tg_measure(ident):
    """-> (cipher words, holes): words of the cipher spans; a word touched by a bracket is a hole; [...] not counted."""
    words = holes = depth = 0
    for span in tg_spans(ident):
        for tok in span.split():
            if tok.strip(".,;:") in ("[...]", "[…]") or not fold(tok.replace("[...]", "")) and "[" not in tok:
                continue
            touched = depth > 0 or "[" in tok or "]" in tok
            depth += tok.count("[") - tok.count("]")
            words += 1
            holes += touched
    return words, holes


def mechanical():
    for i, run in enumerate(runs(), 1):
        yield f"{DOC}.{i}", [[(f"CA/{s}", None if s == "?" else KEY[s]) for s, _, _, _ in run if s != ""]]
    for ident in TELEGRAMS:
        yield ident, [[(f"CA/{c}", KEY.get(c)) for c in tg_signs(ident)]]


def reading():
    found = spans()
    if len(found) != len(runs()):
        raise ValueError(f"{len(found)} cipher spans in reading.md for {len(runs())} cipher runs")
    out = {f"{DOC}.{i}": s for i, s in enumerate(found, 1)}
    out.update({ident: " ".join(tg_spans(ident)) for ident in TELEGRAMS})
    return out


def fold(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s.lower()))


def walk(run, span):
    """Check one span letter by letter against its run. -> [(word, sheet letters, key output, hole?, events)]."""
    pos, words = 0, []
    for raw in span.split():
        if not fold(raw):
            continue
        start, hole, events = pos, False, []
        core = raw.strip(".,;:")
        if re.fullmatch(r"\[[^\]+]+\]", core) and len(fold(core)) > 1:      # a word bracketed as a whole
            want, hole = fold(core), True
            for ch in want:
                while pos < len(run) and not (flag(run[pos]) == "exact" and KEY[run[pos][0]] == ch):
                    if flag(run[pos]) != "exact":
                        raise ValueError(f"{raw!r}: a whole-word bracket may only leave out signs read as written")
                    events.append(("left out", pos))
                    pos += 1
                if pos >= len(run):
                    raise ValueError(f"{raw!r}: runs past the end of the cipher run")
                pos += 1
            if not events:
                raise ValueError(f"{raw!r}: bracketed as a whole but the key gives it as written")
        else:
            for supplied, sub, plain in re.findall(r"\[\+([^\]]+)\]|\[([^\]+]+)\]|([^\[\]])", raw):
                if supplied:
                    hole = True
                    for ch in fold(supplied):
                        if pos >= len(run) or flag(run[pos]) != "omitted" or run[pos][1] != KEY_INV[ch]:
                            raise ValueError(f"[+{ch}] in {raw!r} does not match an omission in the transcription")
                        events.append(("omitted", pos))
                        pos += 1
                    continue
                if sub:
                    hole = True
                    for ch in fold(sub):
                        if pos >= len(run) or flag(run[pos]) not in ("slip", "illegible") or KEY[run[pos][1]] != ch:
                            raise ValueError(f"[{ch}] in {raw!r} does not match a slipped or illegible sign")
                        events.append((flag(run[pos]), pos))
                        pos += 1
                    continue
                for ch in fold(plain):
                    if pos >= len(run) or flag(run[pos]) != "exact" or KEY[run[pos][0]] != ch:
                        got = "end of run" if pos >= len(run) else f"{run[pos]!r}"
                        raise ValueError(f"unmarked difference in {raw!r}: reading {ch!r}, sheet {got}")
                    pos += 1
        seg = run[start:pos]
        sheet = "".join(s if s else "-" for s, _, _, _ in seg)
        out = "".join("?" if s == "?" else KEY[s] if s else "-" for s, _, _, _ in seg)
        words.append((core, sheet, out, hole, events, seg))
    if pos != len(run):
        raise ValueError(f"the reading uses {pos} of {len(run)} signs of the run")
    return words


KEY_INV = {v: k for k, v in KEY.items()}


def all_words():
    rd = reading()
    return [(i, w) for i, run in enumerate(runs(), 1) for w in walk(run, rd[f"{DOC}.{i}"])]


def build():
    """-> {file: content} for the generated files."""
    txt = [HEADER]
    for page, n, raw, toks in lines():
        d = []
        for t in toks:
            if t[0] == "clear":
                d.append("<" + t[1] + ">")
            elif t[0] == "space":
                d.append(" ")
            else:
                d.append("?" if t[1] == "?" else KEY[t[1]] if t[1] else "")
        txt.append(f"T {page}.{n} {raw}\n")
        txt.append(f"D {page}.{n} {''.join(d)}\n")
    tsv = ["# one row per cipher word of reading.md; sheet: letters as transcribed (? not legible, - nothing on the sheet);\n"
           "# key_output: the key's letters for them; class: exact, or hole (a letter replaced, supplied or left out)\n",
           "run\tpage.line\tsheet\tkey_output\treading\tclass\n"]
    for i, (w, sheet, out, hole, _, seg) in all_words():
        tsv.append(f"{i}\t{seg[0][2]}.{seg[0][3]}\t{sheet}\t{out}\t{w}\t{'hole' if hole else 'exact'}\n")
    sl = ["# every cipher position the reading does not take as the key's letter for the sign as read on the sheet\n",
          "page.line\tkind\tsheet\tkey_output\treading_letter\tword\n"]
    for i, (w, _, _, _, events, seg) in all_words():
        for kind, p in events:
            s, need, pg, ln = runs()[i - 1][p]
            sl.append(f"{pg}.{ln}\t{kind}\t{s or '-'}\t{'?' if s == '?' else KEY[s] if s else '-'}\t"
                      f"{'-' if kind == 'left out' else KEY[need]}\t{w}\n")
    val = ["# model: es-modern\n", "# source: transcription.txt and telegrams/5754, 5765 under key.tsv (the 24 letters of PR #1893 and j/k)\n",
           "# note: every sign of every cipher run as read on the sheet, with the key's letter for it, unedited; "
           "a sign not legible on the scan is unread (?); letters missing from the sheet are left out\n"]
    val += [f"{s}\t{'?' if s == '?' else KEY[s]}\n" for run in runs() for s, _, _, _ in run if s != ""]
    val += [f"{c}\t{KEY.get(c, '?')}\n" for i in TELEGRAMS for c in tg_signs(i)]
    out = {"decryption.txt": "".join(txt), "decryption.tsv": "".join(tsv), "slips.tsv": "".join(sl),
           "validation.tsv": "".join(val)}
    out.update({f"telegrams/{i}/decryption.txt": tg_decryption(i) for i in TELEGRAMS})
    return out


def measure():
    ws = all_words()
    signs = Counter(flag(s) for run in runs() for s in run)
    left = sum(1 for _, w in ws for k, _ in w[4] if k == "left out")
    jk = [w[0] for _, w in ws if any(s in ADDED for s, _, _, _ in w[5])]
    jk_exact = [w[0] for _, w in ws if not w[3] and any(s in ADDED for s, _, _, _ in w[5])]
    return {"cipher_words": len(ws), "holes": sum(1 for _, w in ws if w[3]),
            "exact_words": sum(1 for _, w in ws if not w[3]), "runs": len(runs()),
            "sheet_signs": sum(v for k, v in signs.items() if k != "omitted"),
            "read_as_written": signs["exact"] - left, "left_out": left, "slips": signs["slip"],
            "illegible": signs["illegible"], "omitted": signs["omitted"],
            "words_with_j_or_k": len(jk), "exact_words_with_j_or_k": len(jk_exact),
            "jk_words": sorted(Counter(fold(w) for w in jk).items())}


def verify():
    for line in text("SHA256SUMS").splitlines():
        digest, name = line.split(maxsplit=1)
        if hashlib.sha256(text(name.strip()).encode("utf-8")).hexdigest() != digest:
            raise ValueError(f"{name.strip()} differs from SHA256SUMS")
    if KEY != {**PUBLISHED, **ADDED} or any(KEY[KEY[c]] != c for c in KEY):
        raise ValueError("key.tsv differs from the 24 published letters plus j/k, or is not reciprocal")
    for name, want in build().items():
        if text(name) != want:
            raise ValueError(f"{name} differs from the transcription and the key (run with --write)")
    m = measure()
    prof = json.loads(text("profile.json"))
    texts = {t["doc"]: t for t in prof["outcome"]["texts"]}
    counted = {DOC: (m["cipher_words"], m["holes"]), **{i: tg_measure(i) for i in TELEGRAMS}}
    for doc, (w, h) in counted.items():
        t = texts[doc]
        if (t["cipher_words"], t["holes"]) != (w, h):
            raise ValueError(f"{doc}: profile.json records {t['cipher_words']}/{t['holes']}, measured {w}/{h}")
        if round(t["read_share"], 4) != round((w - h) / w, 4):
            raise ValueError(f"{doc}: read_share differs from the measured counts")
    share = round(m["exact_words"] / m["cipher_words"], 4)
    tw, th = sum(w for w, _ in counted.values()), sum(h for _, h in counted.values())
    if round(prof["outcome"]["fraction_read"], 4) != round((tw - th) / tw, 4):
        raise ValueError("fraction_read differs from the measured counts")
    print(f"5782: {m['runs']} cipher runs, {m['sheet_signs']} cipher signs on the sheets ({m['read_as_written']} read as "
          f"written, {m['slips']} slipped, {m['illegible']} not legible, {m['left_out']} left out) and {m['omitted']} "
          f"letters missing from the sheet; {m['exact_words']} of {m['cipher_words']} cipher words read exactly, "
          f"{m['holes']} holes ({share:.1%}); {m['words_with_j_or_k']} words use the added pair j/k "
          f"({m['exact_words_with_j_or_k']} of them exact): {m['jk_words']}")
    for i in TELEGRAMS:
        w, h = counted[i]
        print(f"{i}: {len(tg_signs(i))} signs; {w - h} of {w} cipher words read exactly, {h} holes ({(w - h) / w:.1%})")
    print(f"all three: {tw - th} of {tw} cipher words ({(tw - th) / tw:.1%})")
    print("result: ok")
    return m


if __name__ == "__main__":
    if "--write" in sys.argv[1:]:
        for name, want in build().items():
            (HERE / name).write_text(want, encoding="utf-8", newline="\n")
        print("wrote " + ", ".join(build()))
    elif "--measure" in sys.argv[1:]:
        print(json.dumps(measure(), ensure_ascii=False, indent=1))
    else:
        verify()
