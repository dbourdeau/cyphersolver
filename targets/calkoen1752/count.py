#!/usr/bin/env python3
"""Strict word and unit counter for calkoen1752."""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as _d
sys.path.remove(str(HERE))


def load_slips():
    slips = {}
    with open(HERE / "slips.tsv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            slips[(r["line"], r["written"])] = r
    return slips


def count_all():
    key = _d.load_key()
    slips = load_slips()
    src = HERE / "1752aug09_transcription.txt"

    total_tokens = 0
    word_code_tokens = 0
    word_code_exact = 0
    word_code_slips = 0
    letter_runs = 0
    letter_tokens = 0
    switch_tokens = 0
    distinct_codes = set()
    open_distinct_codes = set()

    # Count individual Dutch words encoded by cipher tokens
    # Each exact word/phrase token contributes len(value.split()) words;
    # each slip contributes len(intended_value.split()) words;
    # each open letter run contributes 1 word (verified against clear copy).
    strict_words_read = 0
    clear_confirmed_slip_words = 0
    open_letter_words = 0
    unit_read_strict = 0
    unit_total = 0

    for raw in src.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^([0-9]+-[0-9]+[RL]\.[0-9]+):\s*(.*)$", s)
        if not m:
            continue
        label, body = m.group(1), m.group(2)
        for tok in _d.parse_line(body):
            if tok.startswith('"'):
                continue
            if tok == "284":
                switch_tokens += 1
                total_tokens += 1
                distinct_codes.add("284")
                open_distinct_codes.add("284")
                continue
            if "," in tok:
                parts = tok.split(",")
                letter_runs += 1
                letter_tokens += len(parts)
                total_tokens += len(parts)
                for p in parts:
                    distinct_codes.add("L:" + p)
                    open_distinct_codes.add("L:" + p)
                open_letter_words += 1
                unit_total += 1
                continue
            total_tokens += 1
            word_code_tokens += 1
            unit_total += 1
            base = tok.split("+", 1)[0]
            distinct_codes.add(base)
            if (label, tok) in slips:
                word_code_slips += 1
                clear_confirmed_slip_words += len(slips[(label, tok)]["intended_value"].split())
            else:
                val = key[base]
                word_code_exact += 1
                unit_read_strict += 1
                strict_words_read += len(val.split())

    total_words = strict_words_read + clear_confirmed_slip_words + open_letter_words

    # Cross-check reading.md brackets inside ⟦...⟧
    rd = (HERE / "1752aug09_reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦(.*?)⟧", rd, flags=re.S)
    rd_tokens = []
    for sp in spans:
        rd_tokens.extend(re.findall(r"\[[^\]]+\]|[A-Za-zÀ-ÿ]+", sp))
    rd_holes = [t for t in rd_tokens if t.startswith("[")]
    rd_plain = [t for t in rd_tokens if not t.startswith("[")]

    assert len(rd_tokens) == total_words, f"reading words {len(rd_tokens)} != {total_words}"
    assert len(rd_plain) == strict_words_read, f"reading plain {len(rd_plain)} != {strict_words_read}"
    assert len(rd_holes) == clear_confirmed_slip_words + open_letter_words, (
        f"reading holes {len(rd_holes)} != {clear_confirmed_slip_words + open_letter_words}"
    )

    return {
        "total_tokens": total_tokens,
        "distinct_symbols": len(distinct_codes),
        "open_distinct_codes": len(open_distinct_codes),
        "open_code_tokens": switch_tokens + letter_tokens,
        "switch_tokens": switch_tokens,
        "word_code_tokens": word_code_tokens,
        "word_code_exact": word_code_exact,
        "word_code_slips": word_code_slips,
        "letter_runs": letter_runs,
        "letter_tokens": letter_tokens,
        "strict_words_read": strict_words_read,
        "clear_confirmed_slip_words": clear_confirmed_slip_words,
        "words_read_with_slips": strict_words_read + clear_confirmed_slip_words,
        "open_letter_words": open_letter_words,
        "total_words": total_words,
        "strict_word_share": strict_words_read / total_words,
        "with_clear_slips_share": (strict_words_read + clear_confirmed_slip_words) / total_words,
        "unit_read_strict": unit_read_strict,
        "unit_total": unit_total,
        "unit_share_strict": unit_read_strict / unit_total,
    }


def main():
    r = count_all()
    print(
        f"1752aug09: {r['words_read_with_slips']}/{r['total_words']} cipher words read "
        f"({r['with_clear_slips_share']:.3f}; {r['open_letter_words']} open letter-run words) "
        f"| {r['strict_words_read']}/{r['total_words']} ({r['strict_word_share']:.3f}) strictly from codebook alone "
        f"({r['open_letter_words']} open letter-run words + {r['clear_confirmed_slip_words']} clear-confirmed slips = "
        f"{r['open_letter_words'] + r['clear_confirmed_slip_words']} bracketed words)"
    )
    print(
        f"  By code units: {r['unit_read_strict']}/{r['unit_total']} ({r['unit_share_strict']:.3f}); "
        f"word-code tokens exact: {r['word_code_exact']}/{r['word_code_tokens']} ({r['word_code_exact']/r['word_code_tokens']:.3f})"
    )
    print(
        f"  Total tokens: {r['total_tokens']} ({r['word_code_tokens']} word/name + {r['switch_tokens']} switch + "
        f"{r['letter_tokens']} letter-table in {r['letter_runs']} runs); "
        f"distinct symbols: {r['distinct_symbols']} (open: {r['open_distinct_codes']} distinct / {r['open_code_tokens']} tokens)"
    )
    if "--check" in sys.argv:
        assert r["strict_words_read"] == 78 and r["words_read_with_slips"] == 80 and r["total_words"] == 86
        assert r["word_code_exact"] == 60 and r["word_code_tokens"] == 62
        assert r["total_tokens"] == 94 and r["distinct_symbols"] == 87
        assert r["open_distinct_codes"] == 31 and r["open_code_tokens"] == 32
        print("OK count.py --check")


if __name__ == "__main__":
    main()
