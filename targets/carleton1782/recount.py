#!/usr/bin/env python3
"""Count the cipher units/words of carleton1782 twice: by the strict rule of 20 Dec 2026
(measure_strict.py + Haldimand 65/66 + Clinton 1779 220/232 = 817/857, unchanged) and with the
four contemporary clear-copy text files on disk (clear_words_2026-12-30.tsv).
carleton_1782-09-06 stays at its strict count (105/109 = 0.963, 4 holes) because no standalone
clear-copy transcript is filed in this folder. Verify every mended word in its clear-copy file
and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/carleton1782/recount.py
    python3 targets/carleton1782/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def norm_prose(s):
    s = re.sub(r"[^A-Za-z0-9'\s]+", " ", s)
    return " ".join(s.split()).lower()


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_strict_holes():
    # Compute the exact holes for clinton_1782-02-22 and carleton_1782-09-25 using measure_strict.py's rule.
    key = {}
    for l in (HERE / "key/armylist_titlepage_1778.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l and not l.startswith("#"):
            n, s = l.split("\t", 1)
            key[int(n)] = "".join(c.lower() for c in s if c.isalpha() or c == "&")

    def spell(t):
        try:
            return "".join(key[int(a)][int(b) - 1] for a, b in (v.split("-") for v in t.split()))
        except (KeyError, IndexError):
            return "?"

    norm = lambda s: "".join(c for c in s.lower() if c.isalpha()).replace("j", "i")
    VALUE, CONFLICTED = {}, set()
    for r in csv.DictReader((HERE / "key/word_codes.tsv").open(encoding="utf-8"), delimiter="\t"):
        VALUE[r["code"]] = r["value_20dec"].split("|")
        if r["conflict"] == "yes":
            CONFLICTED.add(r["code"])

    EMEND = {
        "16-12 16-15 16-16 16-8 16-8 16-8 16-12 16-11 16-14 16-15 16-16": "16-12 16-15 16-16 16-3 16-8 16-8 16-12 16-11 16-14 16-15 16-16",
        "18-2 18-6 19-1 2-12 11-1 11-3 7-10": "18-2 18-6 19-1 2-12 11-2 11-3 7-10",
        "20-8 20-6 20-9 20-15 20-14 20-8": "20-8 20-6 20-9 20-15 20-13 20-8",
        "18-5 6-1 6-1 18-9 18-6 18-6 18-3": "18-1 6-1 6-1 18-9 18-6 18-6 18-3",
        "13-10 13-3 13-18": "13-10 13-3 13-10",
        "26-10 26-9 26-20 26-8 26-12 26-15 26-10 26-12 26-28 26-15": "26-10 26-9 26-20 26-8 26-13 26-15 26-10 26-12 26-28 26-15",
        "26-15 26-8 26-15 26-9 26-8 26-7 26-4 26-19 26-28 26-28 26-19 26-4": "26-15 26-8 26-15 26-8 26-8 26-7 26-4 26-19 26-28 26-28 26-19 26-4",
    }
    SPELLING = {"wabache": "wabashe"}

    def read20(kind, toks, clear, note):
        if kind == "U":
            return False
        if kind == "W":
            v = [norm(x) for x in VALUE[toks]]
            if v == ["hole"]:
                return False
            if toks not in CONFLICTED:
                return True
            c = norm(clear)
            return c in v or ("written" in note and any(c.startswith(x) for x in v))
        out = norm(spell(EMEND.get(toks, toks)))
        out = SPELLING.get(out, out)
        c = norm(clear)
        return out == c or out == c.replace("q", "u")

    holes = {}
    # 1. clinton_1782-02-22
    cl_rows = list(csv.DictReader((HERE / "clinton_1782-02-22/alignment.tsv").open(encoding="utf-8"), delimiter="\t"))
    cl_n = cl_g = 0
    for idx, r in enumerate(cl_rows, 1):
        if r["kind"] not in ("W", "S", "U"):
            continue
        cl_n += 1
        if read20(r["kind"], r["tokens"], r["clear"], r["note"]):
            cl_g += 1
        else:
            ref = str(r.get("unit") or r.get("order") or idx)
            holes[("clinton_1782-02-22", ref)] = (r["kind"], r["tokens"], r["clear"])
    assert (cl_g, cl_n) == (251, 268), (cl_g, cl_n)

    # 2. carleton_1782-09-25
    fix = {
        int(r["unit"]): r["now"].split(" (")[0]
        for r in csv.DictReader((HERE / "posttest/corrections.tsv").open(encoding="utf-8"), delimiter="\t")
        if r["letter"] == "carleton_1782-09-25" and r["tokens"] != "22-19"
    }
    s25_rows = list(csv.DictReader((HERE / "posttest/clear_alignment_25sep.tsv").open(encoding="utf-8"), delimiter="\t"))
    s25_n = s25_g = 0
    for r in s25_rows:
        o, k, c, t = int(r["order"]), r["kind"], r["clear_p102"], fix.get(int(r["order"]), r["tokens"])
        if o in (7, 194):
            c = c[:-1]
        if o in (8, 195):
            k = "S"
        if o == 1:
            c = "duplicate"
        if o in (66, 67, 68):
            c = {66: "to", 67: "pines", 68: "creek"}[o]
        if o == 19:
            c = "principal"
        if k not in ("W", "S", "U"):
            continue
        s25_n += 1
        if read20(k, t, c, r["note"]):
            s25_g += 1
        else:
            holes[("carleton_1782-09-25", str(o))] = (k, t, c)
    assert (s25_g, s25_n) == (176, 182), (s25_g, s25_n)

    # 3. haldimand_1782-03-16 (65/66; row 45 wi?l)
    h_rows = (HERE / "haldimand_1782-03-16/alignment.tsv").read_text(encoding="utf-8").splitlines()
    for ln in h_rows:
        parts = ln.split("\t")
        if parts and parts[0] == "45":
            assert parts[2] == "14.3 14.5 14.21 15.4" and parts[3] == "wi?l" and parts[6] == "will", parts
            holes[("haldimand_1782-03-16", "45")] = ("S", parts[2], "will")

    # 4. clinton_1779-10-22 (220/232; 12 holes in decryption_key3.tsv)
    d79 = (HERE / "clinton_1779-10-22/decryption_key3.tsv").read_text(encoding="utf-8").splitlines()[1:]
    assert len(d79) == 233, len(d79)  # 232 cipher units + 1 clear date [19th_July]
    expected_79 = {
        37: ("tee", "the"),
        52: ("h?icers", "Officers"),
        73: ("thrr", "three"),
        89: ("thae", "than"),
        95: ("conhoy", "Convoy"),
        145: ("anyphausen", "Knyphausen"),
        163: ("eyposed", "exposed"),
        172: ("?aving", "having"),
        212: ("move", "movements"),
        224: ("ibthe", "in the"),
        227: ("havl", "have"),
        233: ("defianca", "Defiance"),
    }
    for row_num, (dec_tok, clear_w) in expected_79.items():
        cols = d79[row_num - 1].split("\t")
        assert cols[3] == dec_tok, (row_num, cols, dec_tok)
        holes[("clinton_1779-10-22", str(row_num))] = ("S", cols[2], clear_w)

    return holes


def main():
    holes = load_strict_holes()
    cw_rows = load_clear_words()

    clear_cache = {}
    mended = {}
    seen = set()
    for row in cw_rows:
        key = (row["doc"], row["ref"])
        assert key in holes, f"{key} is not a strict hole"
        assert key not in seen, f"duplicate {key}"
        seen.add(key)
        k, toks, cw_exp = holes[key]
        assert row["kind"] == k and row["tokens"] == toks, (key, row, (k, toks))
        assert row["clear word"].lower() == cw_exp.lower(), (key, row["clear word"], cw_exp)

        sf = row["source file"]
        if sf not in clear_cache:
            clear_cache[sf] = norm_prose((HERE / sf).read_text(encoding="utf-8"))
        ctx = norm_prose(row["context in clear copy"])
        assert ctx in clear_cache[sf], f"context not in {sf}: {ctx!r}"
        assert norm_prose(row["clear word"]) in ctx, (row["clear word"], ctx)
        mended[row["doc"]] = mended.get(row["doc"], 0) + 1

    strict = {
        "clinton_1782-02-22": (251, 268),
        "carleton_1782-09-06": (105, 109),
        "carleton_1782-09-25": (176, 182),
        "haldimand_1782-03-16": (65, 66),
        "clinton_1779-10-22": (220, 232),
    }

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    by_doc = {t["doc"]: t for t in prof["outcome"]["texts"]}

    tot_strict = tot_new = tot_cw = 0
    for doc, (sr, cw) in strict.items():
        add = mended.get(doc, 0)
        nr = sr + add
        hl = cw - nr
        tot_strict += sr
        tot_new += nr
        tot_cw += cw
        print(f"carleton1782 {doc:20s}: strict {sr}/{cw} ({sr/cw:.3f}), "
              f"with clear copy {nr}/{cw} ({nr/cw:.3f}), holes left {hl}")
        t = by_doc[doc]
        assert (t["cipher_words"], t["holes"], t["read_share"]) == (cw, hl, round(nr / cw, 3)), (doc, t)

    assert (tot_strict, tot_new, tot_cw) == (817, 853, 857), (tot_strict, tot_new, tot_cw)
    assert prof["outcome"]["fraction_read"] == round(tot_new / tot_cw, 3), prof["outcome"]["fraction_read"]
    print(f"carleton1782 pooled (5 letters): strict {tot_strict}/{tot_cw} ({tot_strict/tot_cw:.3f}), "
          f"with clear copies {tot_new}/{tot_cw} ({tot_new/tot_cw:.3f}), holes left {tot_cw - tot_new} "
          f"(all 4 on carleton_1782-09-06; 852/857 = 0.994 if 1779 move/movements stays open)")
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with all four clear-copy files")


if __name__ == "__main__":
    main()
