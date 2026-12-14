"""adams1811: build the decryption, the reading, the token table and the 972-table proposals.

Inputs (repository paths):
  targets/adams1811/transcription_adams1811.txt   settled transcription of the code passages
  targets/adams1811/alignment_adams1811.tsv       hand alignment: each word of the reading with its code groups
  targets/armstrong/key972.js                     Daniel Bourdeau's 972 table, unchanged
Outputs (in targets/adams1811/):
  decryption_adams1811.txt   the table applied group by group, nothing corrected, unread groups as [number]
  reading_adams1811.txt      the code passages read as sentences
  tokens_adams1811.tsv       one row per code group: table value and grade, value in the reading, agreement
  proposals_972.tsv          values for the 972 table that this letter supplies or questions, with their evidence
Run: python targets/adams1811/scripts/build.py   (prints the counts; writes files with '\n' line endings)
"""
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPO = HERE.parent.parent
KEYFILE = REPO / "targets" / "armstrong" / "key972.js"


def load_key():
    s = KEYFILE.read_text(encoding="utf-8-sig")
    return json.loads(re.search(r"const KEY = (\{.*?\});", s, re.S).group(1))


def load_transcription():
    passages, cur = [], None
    for line in (HERE / "transcription_adams1811.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("# page"):
            cur = []
            passages.append((line[2:], cur))
            continue
        if not line or line.startswith("#"):
            continue
        cur.extend(t for t in line.split() if t not in ("{u", "u}"))
    return passages


def number(tok):
    """'849x_c/949x_c' -> '849'; '1325_2' -> '1325'; marks and clear words -> None."""
    m = re.match(r"(\d+)", tok)
    return str(int(m.group(1))) if m else None


def load_alignment():
    rows = []
    for line in (HERE / "alignment_adams1811.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        f = line.split("\t") + ["", "", ""]
        passage, word, groups, flag, note = f[0], f[1], f[2], f[3], f[4]
        toks = []
        for g in groups.split():
            if g in ("{u", "u}"):
                continue
            if g.startswith("["):
                toks.append((g, None))
                continue
            tok, _, val = g.rpartition("/")
            toks.append((tok, val))
        rows.append(dict(passage=passage, word=word, toks=toks, flag=flag, note=note))
    return rows


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def letters(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def main():
    K = load_key()
    trans = load_transcription()
    align = load_alignment()
    names = {"P1": "page 1, first block", "P2": "page 1, second block", "P3": "page 2", "P4": "page 5"}

    # 1. the alignment must reproduce the transcription token for token
    by_p = defaultdict(list)
    for r in align:
        by_p[r["passage"]].extend(t for t, _ in r["toks"])
    for (title, toks), p in zip(trans, ["P1", "P2", "P3", "P4"]):
        if toks != by_p[p]:
            for i, (a, b) in enumerate(zip(toks, by_p[p])):
                if a != b:
                    raise SystemExit(f"{p}: token {i}: transcription {a!r} != alignment {b!r}")
            raise SystemExit(f"{p}: lengths {len(toks)} != {len(by_p[p])}")

    # 2. decryption: the table alone, group by group
    out = ["# adams1811: the 972 table (targets/armstrong/key972.js, unchanged) applied to transcription_adams1811.txt group by group.",
           "# Nothing corrected. [n] = group not in the table; CAPITALS = clear word written by Adams; marks = - | kept as written; a trailing x is kept as written.",
           "# For a/b groups the first form is used. Written by scripts/build.py.", ""]
    for (title, toks), p in zip(trans, ["P1", "P2", "P3", "P4"]):
        words = []
        for t in toks:
            if t.startswith("["):
                words.append(t.strip("[]").upper())
            elif number(t) is None:
                words.append(t)
            else:
                n = number(t)
                x = "x" if "x" in t.split("/")[0] else ""
                words.append((K[n][0] if n in K else f"[{n}]") + x)
        out += [f"## {p} ({names[p]})", " ".join(words), ""]
    write(HERE / "decryption_adams1811.txt", "\n".join(out))

    # 3. tokens table and reading
    trows = ["passage\tword\tgroup_as_written\tnumber\ttable_value\ttable_grade\tvalue_here\tagreement\tword_in_period_decipherment"]
    reading = defaultdict(list)
    uses = defaultdict(list)  # number -> list of (value, word, passage, in_decipherment, kind)
    n_groups = 0
    code_words = 0
    for r in align:
        p, w = r["passage"], r["word"]
        in_dec = "no" if r["flag"] == "+" else "yes"
        clear = all(t.startswith("[") for t, _ in r["toks"])
        if not clear:
            code_words += 1
        shown = w if r["flag"] != "+" else "{+" + w + "}"
        if clear:
            shown = w.upper() if r["flag"] != "+" else "{+" + w.upper() + "}"
        reading[p].append(shown)
        for tok, val in r["toks"]:
            n = number(tok)
            if n is None:
                continue
            doubt = val.endswith("?")
            slip = val.endswith("!")
            val = val.rstrip("?!")
            if "=" in val:
                n, val = val.split("=", 1)
            n_groups += 1
            tv, tg = K.get(n, ["", ""])
            mine = val
            hooked = "_2" in tok
            plural = "x" in tok.split("/")[0]
            if val == "null":
                agree = "null"
            elif not tv:
                agree = "not in table"
            else:
                a, b = letters(mine), letters(tv)
                if plural and a.endswith("s") and a[:-1] == b:
                    a = b
                if a == b:
                    agree = "same"
                elif hooked and b.startswith(a):
                    agree = "shortened (hooked mark)"
                elif b == a + "s":
                    agree = "same but final s"
                else:
                    agree = "differs"
            trows.append(f"{p}\t{w}\t{tok}\t{n}\t{tv}\t{tg}\t{mine}{'?' if doubt else ''}{' (slip or conflict)' if slip else ''}\t{agree}\t{in_dec}")
            if agree in ("not in table", "differs", "same but final s"):
                v = letters(mine)
                if plural and v.endswith("ies"):
                    v = v[:-3] + "y"
                elif plural and v.endswith("s"):
                    v = v[:-1]
                if not slip:
                    uses[n].append((v, w, p, in_dec, doubt))
    write(HERE / "tokens_adams1811.tsv", "\n".join(trows) + "\n")

    rt = ["# adams1811: the code passages read (John Quincy Adams to Jonathan Russell, St Petersburg, 5 May 1811).",
          "# From the code groups (transcription_adams1811.txt) with the 972 table, and Russell's decipherment of the time (contemporary_adams1811.txt);",
          "# word by word in alignment_adams1811.tsv. {+word} = in the code but left out of Russell's decipherment. CAPITALS = clear word written by Adams.",
          "# Written by scripts/build.py.", ""]
    for p in ["P1", "P2", "P3", "P4"]:
        rt += [f"## {p} ({names[p]})", " ".join(reading[p]), ""]
    write(HERE / "reading_adams1811.txt", "\n".join(rt))

    # 4. proposals for the 972 table
    keyed = sorted((int(k), letters(v[0])) for k, v in K.items() if letters(v[0]) and not v[0].endswith("?"))

    def slot(n, v):
        lo = max(((k, x) for k, x in keyed if k < n), default=None)
        hi = min(((k, x) for k, x in keyed if k > n), default=None)
        fit = lo is not None and hi is not None and lo[1] <= v <= hi[1]
        return f"{lo[0]} {lo[1]} < {v} < {hi[0]} {hi[1]}", ("fits" if fit else "outside")

    prow = ["number\ttable_value\ttable_grade\tvalue_here\tkind\tuses_under_decipherment\tuses_context_only\twords\tslot (nearest table neighbours)\tslot_check\tstrength"]
    summary = defaultdict(int)
    for n in sorted(uses, key=int):
        tv, tg = K.get(n, ["", ""])
        vals = defaultdict(list)
        for v, w, p, in_dec, doubt in uses[n]:
            vals[v].append((w, p, in_dec, doubt))
        for v, us in vals.items():
            kind = "new value" if not tv else "possible correction"
            if tv and letters(tv) == v + "s":
                kind = "minor: table has a final s"
            dec = [u for u in us if u[2] == "yes"]
            ctx = [u for u in us if u[2] == "no"]
            firm = [u for u in dec if not u[3]]
            sl, fit = slot(int(n), v)
            if len(firm) >= 2:
                strength = "two or more uses under the decipherment"
            elif len(firm) == 1:
                strength = "one use under the decipherment"
            elif dec:
                strength = "under the decipherment, division of letters uncertain"
            else:
                strength = "context only"
            if len(vals) > 1:
                strength += "; this number takes other values here too"
            summary[(kind, strength.split(";")[0])] += 1
            words = "; ".join(f"{w} ({p}{'' if d == 'yes' else ', not in decipherment'})" for w, p, d, _ in us)
            prow.append(f"{n}\t{tv}\t{tg}\t{v}\t{kind}\t{len(dec)}\t{len(ctx)}\t{words}\t{sl}\t{fit}\t{strength}")
    hdr = ("# adams1811: values for the 972 table (targets/armstrong/key972.js) that this letter supplies or questions. Not applied to key972.js.\n"
           "# uses_under_decipherment = occurrences inside words that Russell's decipherment of the time gives (a period gloss);\n"
           "# uses_context_only = occurrences in words his decipherment leaves out. slot_check: whether the value falls alphabetically\n"
           "# between the nearest groups that have a value in the table (the code is alphabetical only within runs, so 'outside' does not refute).\n")
    write(HERE / "proposals_972.tsv", hdr + "\n".join(prow) + "\n")

    print("code groups", n_groups, "code words", code_words)
    for k in sorted(summary):
        print(k, summary[k])


if __name__ == "__main__":
    main()
