#!/usr/bin/env python3
"""reading_no5.md from the clear text and the word check of align_key2.py (words2.json)."""
import json
import re

import align_key2 as K

HERE = K.HERE
# words of the clear text that the copied cipher does not hold (the copyist's two skips)
SKIPS = [("f043.01", "f043.02", "à la ville ou il n y a quasi".split()),
         ("f045.06", "f045.07", "qu il y a grandes et infinyes".split())]
HEAD = """# No. 5: the letter read against the clear text of the same volume

BnF NAF 6638, Gallica images 47-55 (cipher) and 41-46 (clear text). The words, spelling and punctuation are those of the
clear text (`clear_no4_f041-f046.tsv`), a text of the time that the 19th-century copyist wrote out before the cipher.
Each word was checked against `key_from_clear.tsv` applied to `transcription2_f047-f055.tsv` (`alignment2.tsv`):

- a plain word: the cipher signs give every letter of it;
- `word~`: the signs give the word in another spelling (y for i, au for aul, a single letter for a double one), or give
  all but one letter of a word of four letters or more;
- `[?word]`: the signs do not give the word, because of a slip in the copy, other wording, or a doubtful sign;
- `(word)`: not in the copied cipher. The copyist skipped from "bu|tin" to "nu|lle" (f049.01) and from "asseu|ree" to
  "ric|hesses" (f052.29).

Counts: @@COUNTS@@ The words were known before the check: this measures how far the signs bear out the clear
text, not a blind reading. The rule on other spellings was added after the first count, which is the first figure.

"""


def spell(s):
    """Spelling levelled: y = i, aul = au, doubled letters single."""
    s = s.replace("y", "i").replace("aul", "au")
    return re.sub(r"(.)\1+", r"\1", s)


def main():
    text, owner, words, a, b = K.texts()
    w = {int(k): v for k, v in json.loads((HERE / "words2.json").read_text(encoding="utf-8")).items()}
    first = min(w)
    skipped = set()
    for lo, hi, seq in SKIPS:
        i = next(i for i in range(len(words)) if words[i][0] == lo and [x[1] for x in words[i:i + len(seq)]] == seq)
        assert words[i + len(seq) - 1][0] in (lo, hi)
        skipped |= set(range(i, i + len(seq)))
    n = {"full": 0, "spelt": 0, "near": 0, "no": 0, "skip": 0}
    out, i = [], 0
    for lid, raw in K.A.load_tsv("clear_no4_f041-f046.tsv"):
        parts = re.split(r"([\s'{}]+)", raw)
        line = []
        for p in parts:
            if not K.A.norm(p):
                line.append(p.replace("{", "").replace("}", ""))
                continue
            assert words[i][1] == p
            k, i = i, i + 1
            if k < first:
                continue
            m = re.match(r"^(\W*)(.*?)(\W*)$", p)
            pre, core, post = m.groups()
            v, given = w[k]
            if k in skipped:
                core, kind = f"({core})", "skip"
            elif all(v):
                kind = "full"
            elif spell(given) == spell(K.A.norm(p)):
                core, kind = core + "~", "spelt"
            elif len(v) >= 4 and sum(v) == len(v) - 1:
                core, kind = core + "~", "near"
            else:
                core, kind = f"[?{core}]", "no"
            n[kind] += 1
            line.append(pre + core + post)
        s = "".join(line).strip() if i > first else ""
        if s:
            out.append((lid, s))
    body = " ".join(s for _, s in out)
    # words that the clear text cuts at a line end
    for x, y in (("asseu~ rement", "asseurement~"), ("fortiffica~ tion~", "fortiffication~"), ("jus ques", "jusques"),
                 ("cha lupes", "chalupes"), ("pre mierement", "premierement"), ("Le vant", "Levant"),
                 ("main tiennent", "maintiennent")):
        assert x in body, x
        body = body.replace(x, y)
    paras, cur = [], ""
    for sent in re.split(r"(?<=[.;:])\s+", body):
        cur = (cur + " " + sent).strip()
        if len(cur) > 420 and cur[-1] in ".;":
            paras.append(cur)
            cur = ""
    if cur:
        paras.append(cur)
    held = n["full"] + n["spelt"] + n["near"] + n["no"]
    read = n["full"] + n["spelt"]
    counts = (f"{held} words of the clear text stand in the copied cipher; {n['full']} are given in full by the signs "
              f"({n['full'] / held:.1%}), {n['spelt']} more in another spelling ({read / held:.1%} together), {n['near']} but for one letter, "
              f"{n['no']} are not; {n['skip']} words were skipped by the copyist. A word cut at a line end of the clear text "
              f"counts as two.")
    (HERE / "reading_no5.md").write_text(HEAD.replace("@@COUNTS@@", counts) + "\n\n".join(paras) + "\n", encoding="utf-8")
    (HERE / "reading_counts.json").write_text(json.dumps({**n, "held": held, "share_full": round(n["full"] / held, 4),
                                                          "share_full_or_other_spelling": round(read / held, 4)}, indent=1) + "\n")
    print(counts)


if __name__ == "__main__":
    main()
