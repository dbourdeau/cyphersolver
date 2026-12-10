"""Strict word count of the four readings: words resting on a probable or guess value are holes.

count_words.py (kept unchanged; its COUNTS.json is the earlier count, an upper bound) counts as holes only unread,
doubtful and supplied words. Under the repository's read bar a word that rests on a value graded probable or guess,
or on a probable second value, is a hole too. This script finds those words from the signs, not by hand:

1. Each manuscript line of transcription_<rec>.txt is decoded with key.json (frozen values, then post_freeze values;
   pairs 2+o and 2+w = u/v; transcription_corrections.tsv applied first, see below).
2. Each line of reading_<rec>.md is aligned with those signs by an edit-distance alignment: a reading letter matches a
   sign giving that letter as its first value or as its second value (key.json second_values); {+x} letters are
   supplied; «X» is a sign left out; [·] one unread sign; [...] any number of unread signs; points, nulls and
   divider strokes may stand anywhere.
3. A word is a PROBABLE hole when any sign inside it (a) gives its letter by a post_freeze value graded probable or
   guess, (b) gives its letter by a second value, (c) is a sign left out as a null whose null value is graded
   probable (H, phi), or (d) is a sign left out («X») that has a letter value in key.json or no value at all (a
   change to what is written, or a null assumed by the reader; damage, «#», is not a sign). A letter that matches no
   value of its sign and is not marked {+x} is an UNMARKED change and is reported (it also makes the word a hole).
4. The readings mark PROBABLE holes as [?word] (the repository's mark for a guessed word); count_words.py does not
   see the mark, so COUNTS.json stays as it was. Words already holes under count_words.py are not marked again.

Holes = count_words.py holes + PROBABLE holes. cipher_words and the other rules are those of count_words.py.

transcription_corrections.tsv: signs re-read on the image after the frozen tests (the frozen transcription files are
left as they are, since test/verify_freeze.py checks them); each row gives record, line, sign position (1-based,
counting the tokens of the line), the frozen label and the corrected label.

Usage (from this folder or anywhere):
  python count_words_strict.py          print, write COUNTS_strict.json and probable_words.tsv
  python count_words_strict.py --mark   also rewrite the [?word] marks in reading_*.md from the alignment
  python count_words_strict.py --check  fail if COUNTS_strict.json, probable_words.tsv or the marks differ
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECS = ("R5535", "R5537", "R5520", "R5541")
EDGE = '.,;:'


# ---------------------------------------------------------------- key and signs
def load_key():
    k = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    val = {s: (v, "frozen") for s, v in k["frozen_key"]["values"].items()}
    for s, d in k["post_freeze"].items():
        val[s] = (d["value"], d["grade"])
    second = dict(k.get("second_values", {}))
    second_grade = dict(k.get("second_values_grade", {}))  # absent = probable
    return val, second, second_grade


def load_corrections():
    p = HERE / "transcription_corrections.tsv"
    out = {}
    if not p.exists():
        return out
    for ln in p.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("record\t"):
            continue
        rec, line, pos, old, new = ln.split("\t")[:5]
        out[(rec, line, int(pos))] = (old, new)
    return out


def sign_lines(rec, val, second, corr):
    """{line: [sign dict]}; a sign dict: labels, first, second, grade."""
    out = {}
    for ln in (HERE / f"transcription_{rec}.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(L\d\d) (.*)", ln)
        if not m:
            continue
        lid = m.group(1)
        toks = re.sub(r"\{[^}]*\}", " ", m.group(2)).replace("|", " ").split()
        for i in range(len(toks)):
            c = corr.get((rec, lid, i + 1))
            if c:
                assert toks[i].rstrip("?") == c[0] or toks[i] == c[0], (rec, lid, i + 1, toks[i], c)
                toks[i] = c[1]
        labs = [t if t == "?" else t.rstrip("?") for t in toks]
        signs, k = [], 0
        while k < len(labs):
            t = labs[k]
            v, g = val.get(t, (None, None))
            if t in ("sl", "#", "?", ""):
                v, g = ("", "sure") if t == "sl" else (None, "none")
            if g == "frozen":
                g = "sure"
            signs.append({"labels": [t], "first": v, "second": second.get(t, ""), "grade": g})
            k += 1
        out[lid] = signs
    return out


# ---------------------------------------------------------------- reading units
def norm(ch):
    ch = unicodedata.normalize("NFD", ch.lower())[0]
    return {"j": "i", "v": "u", "y": "i", "k": "c"}.get(ch, ch)


def reading_lines(rec):
    out = []
    for ln in (HERE / f"reading_{rec}.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(L\d\d) (.*)", ln)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


TOKEN_RE = re.compile(r"\{\+[^}]*\}|\{[^}]*\}|«[^»]*»|\[\.\.\.\d*\]|\[·\]|\[\?|\]|[A-Za-zÀ-ÿ]|\S|\s")


def units(text):
    """Units of a reading line with word numbers. Word boundaries: whitespace (and clear text)."""
    us = []
    for word, wtok in enumerate(word_tokens(text)):
        for tok in TOKEN_RE.findall(wtok):
            add_unit(us, tok, word)
    return us


def add_unit(us, tok, word):
    if True:
        if tok in ("[?", "]") or (len(tok) == 1 and not tok.isalpha()):
            return                        # punctuation, apostrophes, hyphens, marks
        if tok.startswith("{+"):
            for ch in tok[2:-1]:
                us.append(("SUP", norm(ch), word))
        elif tok.startswith("«"):
            us.append(("NULL", tok[1:-1], word))
        elif tok == "[·]":
            us.append(("UNREAD1", "", word))
        elif tok.startswith("[..."):
            us.append(("SPAN", "", word))
        else:
            us.append(("LET", norm(tok), word))


# ---------------------------------------------------------------- alignment
def free_skip(s):
    return s["first"] in ("", "·", ".") and s["grade"] in ("sure",)


def align(us, ss):
    """Edit-distance alignment of units us with signs ss. Returns list of (unit index or None, sign index, tag)."""
    INF = 1e9
    n, m = len(us), len(ss)
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0

    def skipcost(s):
        if free_skip(s):
            return 0.0
        if s["grade"] != "sure" and s["first"] == "":
            return 0.3                     # probable null
        return 1.0

    for i in range(n + 1):
        for j in range(m + 1):
            d = D[i][j]
            if d >= INF:
                continue
            if j < m:                       # leave sign j unaligned (null, point, divider) or within a span
                c, tag = skipcost(ss[j]), "skip"
                if i > 0 and us[i - 1][0] == "SPAN" and c > 0.05:
                    c, tag = 0.05, "spanskip"
                if d + c < D[i][j + 1]:
                    D[i][j + 1] = d + c; B[i][j + 1] = (tag, i, j)
            if i < n:
                kind, x, _ = us[i]
                if kind == "SPAN":          # a span may cover no sign
                    if d + 0.05 < D[i + 1][j]:
                        D[i + 1][j] = d + 0.05; B[i + 1][j] = ("span0", i, j)
                if kind == "SUP" and d + 0.2 < D[i + 1][j]:
                    D[i + 1][j] = d + 0.2; B[i + 1][j] = ("ins", i, j)
                if kind == "LET" and d + 1.0 < D[i + 1][j]:
                    D[i + 1][j] = d + 1.0; B[i + 1][j] = ("ins", i, j)
                if kind == "NULL" and d + 1.0 < D[i + 1][j]:
                    D[i + 1][j] = d + 1.0; B[i + 1][j] = ("ins", i, j)
                if j < m:
                    s = ss[j]
                    if (kind == "LET" and x == "u" and s["labels"] == ["2"] and j + 1 < m
                            and ss[j + 1]["labels"][0] in ("o", "w") and d < D[i + 1][j + 2]):
                        D[i + 1][j + 2] = d; B[i + 1][j + 2] = ("pair", i, j)   # 2+o, 2+w = u/v (sure)
                    if kind == "LET":
                        f, sc = s["first"], s["second"]
                        if f and len(f) == 1 and norm(f) == x:
                            c, tag = 0.0, "first"
                        elif sc and norm(sc) == x:
                            c, tag = 0.0, "second"
                        else:
                            c, tag = 1.0, "unmarked"
                        if d + c < D[i + 1][j + 1]:
                            D[i + 1][j + 1] = d + c; B[i + 1][j + 1] = (tag, i, j)
                    elif kind == "SUP":
                        if d + 0.2 < D[i + 1][j + 1]:
                            D[i + 1][j + 1] = d + 0.2; B[i + 1][j + 1] = ("supplied", i, j)
                    elif kind == "UNREAD1":
                        if d < D[i + 1][j + 1]:
                            D[i + 1][j + 1] = d; B[i + 1][j + 1] = ("unread", i, j)
                        if (s["labels"] == ["2"] and j + 1 < m and ss[j + 1]["labels"][0] in ("o", "w")
                                and d < D[i + 1][j + 2]):
                            D[i + 1][j + 2] = d; B[i + 1][j + 2] = ("pair", i, j)   # an unread u/v pair
                    elif kind == "SPAN":
                        if d + 0.05 < D[i + 1][j + 1]:
                            D[i + 1][j + 1] = d + 0.05; B[i + 1][j + 1] = ("span", i, j)
                        if d + 0.05 < D[i][j + 1]:   # span continues over further signs
                            D[i][j + 1] = d + 0.05; B[i][j + 1] = ("spanmore", i, j)
                    elif kind == "NULL":
                        # a left-out sign: one to three signs whose labels make the mark's label
                        for k in (1, 2, 3):
                            if j + k > m:
                                break
                            lab = "".join("".join(t["labels"]) for t in ss[j:j + k])
                            if lab == x or "".join(ss[j]["labels"]) == x:
                                if d < D[i + 1][j + k]:
                                    D[i + 1][j + k] = d; B[i + 1][j + k] = ("null%d" % k, i, j)
                                break
    # trace back
    i, j, path = n, m, []
    while (i, j) != (0, 0):
        tag, pi_, pj = B[i][j]
        if tag == "skip":
            path.append((None, pj, "skip"))
        elif tag in ("ins", "span0"):
            path.append((pi_, None, tag))
        elif tag == "spanmore":
            path.append((pi_, pj, "span"))
        elif tag == "spanskip":
            path.append((pi_ - 1, pj, "span"))
        elif tag == "pair":
            path.append((pi_, pj, "pair")); path.append((pi_, pj + 1, "pair"))
        elif tag.startswith("null"):
            for t in range(int(tag[4:])):
                path.append((pi_, pj + t, "null"))
        else:
            path.append((pi_, pj, tag))
        i, j = pi_, pj
    return path[::-1], D[n][m]


# ---------------------------------------------------------------- words
def word_tokens(text):
    """The whitespace tokens of a reading line (clear text removed), as count_words.py splits them."""
    text = re.sub(r"\{(?!\+)[^}]*\}", " ", text)
    text = re.sub(r"\[\.\.\. (\d+)\]", r"[...\1]", text)
    return text.split()


def is_old_hole(core):
    return (re.match(r"^\[\.\.\.(\d*)\]$", core) or "[·]" in core or core.endswith("?") or "{+" in core)


def analyse(rec, val, second, corr):
    sl = sign_lines(rec, val, second, corr)
    rows, problems = [], []
    lines = reading_lines(rec)
    for lid, text in lines:
        us = units(text)
        ss = sl[lid]
        path, cost = align(us, ss)
        flags = {}   # word -> list of reasons
        last_word = {}
        for ui, sj, tag in path:
            if ui is not None:
                w = us[ui][2]
            else:
                w = None
            if sj is None:
                if tag == "ins" and us[ui][0] == "LET":
                    flags.setdefault(w, []).append("unmarked: letter %r with no sign" % us[ui][1])
                continue
            s = ss[sj]
            lab = "+".join(s["labels"])
            if tag == "first" and s["grade"] in ("probable", "guess"):
                flags.setdefault(w, []).append("%s = %s (%s)" % (lab, s["first"], s["grade"]))
            elif tag == "second":
                flags.setdefault(w, []).append("%s = %s (second value, probable)" % (lab, s["second"]))
            elif tag == "null" and s["grade"] in ("probable", "guess") and s["first"] == "":
                flags.setdefault(w, []).append("%s = null (%s)" % (lab, s["grade"]))
            elif tag == "null" and s["first"] and s["first"] not in ("·", "."):
                # a sign with a letter value left out of the word: a change to what is written
                flags.setdefault(w, []).append("left out: %s (key value %s)" % (lab, s["first"]))
            elif tag == "null" and s["first"] is None and lab != "#":
                # a sign with no value in key.json taken as a null: the reader's assumption, not the key
                flags.setdefault(w, []).append("left out: %s (no value in key.json)" % lab)
            elif tag == "unmarked":
                flags.setdefault(w, []).append("unmarked: %s read %r" % (lab, us[ui][1]))
        # signs skipped between two units of one word that are probable nulls
        seq = [(ui, sj, tag) for ui, sj, tag in path]
        for k, (ui, sj, tag) in enumerate(seq):
            if tag == "skip" and ss[sj]["grade"] in ("probable", "guess") and ss[sj]["first"] == "":
                prev = next((seq[t][0] for t in range(k - 1, -1, -1) if seq[t][0] is not None), None)
                nxt = next((seq[t][0] for t in range(k + 1, len(seq)) if seq[t][0] is not None), None)
                if prev is not None and nxt is not None and us[prev][2] == us[nxt][2]:
                    flags.setdefault(us[prev][2], []).append("%s = null (%s)" % ("+".join(ss[sj]["labels"]), ss[sj]["grade"]))
            if tag == "skip" and not free_skip(ss[sj]) and not (ss[sj]["grade"] != "sure" and ss[sj]["first"] == ""):
                prev = next((seq[t][0] for t in range(k - 1, -1, -1) if seq[t][0] is not None), None)
                inside_sup = prev is not None and any(u[0] == "SUP" and u[2] == us[prev][2] for u in us)
                problems.append("%s %s sign %d (%s) gives no letter of the reading%s" % (
                    rec, lid, sj + 1, "+".join(ss[sj]["labels"]),
                    " (inside a word with supplied or changed letters, already a hole)" if inside_sup else " (CHECK)"))
        toks = word_tokens(text)
        for w, tok in enumerate(toks):
            rows.append({"rec": rec, "line": lid, "w": w, "tok": tok, "flags": flags.get(w, [])})
    return rows, problems


def strip_mark(tok):
    """Remove a [?word] mark (also the halves of a marked word split across lines), keep [...] and [·]."""
    tok = tok.replace("[?", "")
    return re.sub(r"(?<![.·\d])\](?=[.,;:]*$)", "", tok)


def counted_words(rows):
    """Join split words as count_words.py does and decide each word: read, old hole, probable hole."""
    words = []
    for r in rows:
        core = strip_mark(r["tok"]).strip(EDGE)
        if not core:
            continue
        cont = words and words[-1]["core"].endswith("-") and core.startswith("-") and r["w"] == 0
        if cont:
            words[-1]["core"] = words[-1]["core"][:-1] + core[1:]
            words[-1]["parts"].append(r)
            words[-1]["flags"] += r["flags"]
        else:
            words.append({"core": core, "parts": [r], "flags": list(r["flags"])})
    out = []
    for wd in words:
        core = wd["core"]
        m = re.match(r"^\[\.\.\.(\d*)\]$", core)
        n = int(m.group(1) or 1) if m else 1
        if re.fullmatch(r"(«[^»]*»)+", core):
            continue
        old = bool(is_old_hole(core))
        prob = (not old) and bool(wd["flags"])
        out.append({"core": core, "n": n, "old": old, "prob": prob, "flags": wd["flags"], "parts": wd["parts"]})
    return out


def main():
    val, second, _ = load_key()
    corr = load_corrections()
    result, tsv, problems, marks = {}, ["record\tline\tword\treasons"], [], {}
    for rec in RECS:
        rows, probs = analyse(rec, val, second, corr)
        problems += probs
        ws = counted_words(rows)
        total = sum(w["n"] for w in ws)
        old = sum(w["n"] for w in ws if w["old"])
        prob = sum(1 for w in ws if w["prob"])
        unmarked = sum(1 for w in ws if any(f.startswith("unmarked") for f in w["flags"]) and not w["old"])
        result[rec] = {"cipher_words": total, "holes": old + prob, "holes_count_words": old,
                       "holes_probable": prob, "of_which_unmarked_change": unmarked,
                       "read_words": total - old - prob, "read_share": round((total - old - prob) / total, 3)}
        for w in ws:
            if w["prob"]:
                tsv.append("%s\t%s\t%s\t%s" % (rec, w["parts"][0]["line"], w["core"], "; ".join(dict.fromkeys(w["flags"]))))
                for p in w["parts"]:
                    marks[(rec, p["line"], p["w"])] = True
    tot = {k: sum(r[k] for r in result.values()) for k in ("cipher_words", "holes", "holes_count_words",
                                                          "holes_probable", "of_which_unmarked_change", "read_words")}
    tot["read_share"] = round(tot["read_words"] / tot["cipher_words"], 3)
    result["all"] = tot
    text = json.dumps(result, indent=2) + "\n"
    tsvtext = "\n".join(tsv) + "\n"
    print(text, end="")
    for p in problems:
        print("note:", p)
    if "--mark" in sys.argv:
        write_marks(marks)
    if "--check" in sys.argv:
        ok = ((HERE / "COUNTS_strict.json").read_text(encoding="utf-8") == text and
              (HERE / "probable_words.tsv").read_text(encoding="utf-8") == tsvtext and check_marks(marks))
        print("COUNTS_strict.json, probable_words.tsv and the marks match" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    with open(HERE / "COUNTS_strict.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(HERE / "probable_words.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write(tsvtext)


def mark_token(tok):
    # [?word] inside any closing punctuation; a word split across lines keeps its hyphen outside the bracket
    m = re.match(r"^(.*?)([.,;:]*)$", tok)
    body, punct = m.group(1), m.group(2)
    if body.endswith("-"):
        return "[?" + body + punct if not body.startswith("-") else body + punct
    if body.startswith("-"):
        return body + "]" + punct
    return "[?" + body + "]" + punct


def rewrite(rec, marks):
    p = HERE / f"reading_{rec}.md"
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines(keepends=True):
        m = re.match(r"(L\d\d) (.*?)(\n?)$", ln, re.S)
        if not m:
            out.append(ln); continue
        lid, text, nl = m.groups()
        # remove old marks, keep other brackets
        text = re.sub(r"\[\?([^\]\s]*)\]", r"\1", text)
        text = re.sub(r"\[\?(\S*-)(?=\s|$)", r"\1", text)
        text = re.sub(r"(?<=\s)(-\S*?)\](?=[.,;:]*(\s|$))", r"\1", " " + text)[1:]
        text = text.replace("[... ", "[...\x01")
        # word numbers follow word_tokens(): clear text {...} counts as a gap, so tokens are found on a copy of the
        # line with clear text blanked out, and the marks are put in at the same positions of the line itself
        clear = re.sub(r"\{(?!\+)[^}]*\}", lambda mm: " " * len(mm.group(0)), text)
        spans = [mm.span() for mm in re.finditer(r"\S+", clear)]
        new, last = [], 0
        for w, (a, b) in enumerate(spans):
            new.append(text[last:a])
            tok = text[a:b]
            new.append(mark_token(tok) if marks.get((rec, lid, w)) else tok)
            last = b
        new.append(text[last:])
        out.append(lid + " " + "".join(new).replace("[...\x01", "[... ") + nl)
    return "".join(out)


def write_marks(marks):
    for rec in RECS:
        text = rewrite(rec, marks)          # read before the file is opened for writing
        with open(HERE / f"reading_{rec}.md", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def check_marks(marks):
    return all((HERE / f"reading_{rec}.md").read_text(encoding="utf-8") == rewrite(rec, marks) for rec in RECS)


if __name__ == "__main__":
    main()
