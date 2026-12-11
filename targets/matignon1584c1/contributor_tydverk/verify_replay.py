#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/matignon1584 (#2838 & #2840).

Verifies:
  1. key.tsv has 0 context-inferred entries (every entry has source == 'chart_bilingual').
  2. transcription.txt token streams match reading_words.tsv token concatenation exactly.
  3. Every row of reading_words.tsv replays literally through key.tsv with 0 mismatches.
  4. Reports all verification/RESULT_v*.json holdout outcomes.
"""

import glob
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key(path):
    key = {}
    non_att = 0
    with open(path, encoding="utf-8") as f:
        header = None
        for line in f:
            s = line.rstrip("\r\n")
            if not s.strip() or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            tok, val, src = parts[0], parts[1], parts[2]
            if src != "chart_bilingual":
                non_att += 1
            key[tok] = val
    return key, non_att


def decode_tokens(key, tok_str):
    return "".join(key.get(t, f"[{t}]") for t in tok_str.split())


def main():
    mismatches = 0
    key, non_att = load_key(os.path.join(HERE, "key.tsv"))
    print(f"key.tsv: {len(key)} entries, context-inferred={non_att}")
    mismatches += non_att

    trans_by_doc = {}
    trans_lines = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, ctoks = s.split("\t", 1)
            doc = lid.split("_", 1)[0]
            trans_by_doc.setdefault(doc, []).extend(ctoks.split())
            trans_lines += 1

    words_by_doc = {}
    cls_counts = Counter()
    by_doc_cls = {}
    tok_counts = Counter()
    tot_toks = read_toks = 0

    with open(os.path.join(HERE, "reading_words.tsv"), encoding="utf-8") as f:
        header = None
        for lineno, line in enumerate(f, 1):
            s = line.rstrip("\r\n")
            if not s.strip() or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            doc, ln, ctoks, expected_lit, wr, ge, cls = parts
            got = decode_tokens(key, ctoks)
            if got != expected_lit:
                print(f"DECODE MISMATCH line {lineno} ({doc} {ln}): expected={expected_lit!r} got={got!r}")
                mismatches += 1
            toks = ctoks.split()
            words_by_doc.setdefault(doc, []).extend(toks)
            cls_counts[cls] += 1
            by_doc_cls.setdefault(doc, Counter())[cls] += 1
            tot_toks += len(toks)
            if cls != "HOLE":
                read_toks += len(toks)
            tok_counts[doc] += len(toks)

    for doc, tlist in trans_by_doc.items():
        wlist = words_by_doc.get(doc, [])
        if tlist != wlist:
            print(f"TOKEN STREAM MISMATCH in {doc}: transcription={len(tlist)} vs reading_words={len(wlist)}")
            mismatches += 1

    tot_w = sum(cls_counts.values())
    read_w = cls_counts["W"] + cls_counts["W_typo"]
    print(f"transcription.txt: {trans_lines} lines, {tot_toks} tokens")
    print(
        f"reading_words.tsv: {tot_w} spans | W={cls_counts['W']} W_typo={cls_counts['W_typo']} "
        f"HOLE={cls_counts['HOLE']} | read={read_w}/{tot_w} ({100.0 * read_w / tot_w:.2f}%) | "
        f"tokens_in_read={read_toks}/{tot_toks} ({100.0 * read_toks / tot_toks:.2f}%)"
    )
    for doc, sc in by_doc_cls.items():
        st = sum(sc.values())
        sr = sc["W"] + sc["W_typo"]
        print(f"  {doc}: read={sr}/{st} ({100.0 * sr / st:.2f}%) [W={sc['W']}, W_typo={sc['W_typo']}, HOLE={sc['HOLE']}] ({tok_counts[doc]} tokens)")

    validated = 0
    for rp in sorted(glob.glob(os.path.join(HERE, "..", "verification", "RESULT_v*.json"))):
        with open(rp, encoding="utf-8") as f:
            res = json.load(f)
        if res.get("verdict") == "VALIDATED":
            validated += 1
        print(
            f"  {os.path.basename(rp)}: verdict={res['verdict']} score={res['score']} "
            f"best_ctrl={res['controls']['best']} z={res['z']} "
            f"at_or_above={res['controls']['at_or_above_real']}/{res['controls']['n']}"
        )
    print(f"holdout validated count: {validated}")
    print(f"MISMATCHES: {mismatches}")
    sys.exit(0 if mismatches == 0 else 1)


if __name__ == "__main__":
    main()
