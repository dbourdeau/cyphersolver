#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/matignon1584c1/contributor_tydverk (#2838 & #2840).

Verifies:
  1. key.tsv has 0 context-inferred entries (every entry has source == 'chart_bilingual').
  2. transcription.txt (f.24 & f.151r), transcription_f151v.txt (f.151v), and transcription_f152r.txt (f.152r)
     token streams match their reading_*_words.tsv token concatenations exactly.
  3. Every row of reading_words.tsv, reading_f151v_words.tsv, reading_f152r_words.tsv, and f24_word_alignment.tsv
     replays literally through key.tsv with 0 mismatches.
  4. Reports all ../verification/RESULT_v*.json holdout outcomes.
"""

import csv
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


def verify_pair(key, trans_file, words_file):
    mismatches = 0
    trans_by_doc = {}
    trans_lines = 0
    with open(os.path.join(HERE, trans_file), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, ctoks = s.split("\t", 1)
            doc = lid.split("_", 1)[0]
            trans_by_doc.setdefault(doc, []).extend(ctoks.split())
            trans_lines += 1

    words_by_doc = {}
    by_doc_cls = {}
    tok_counts = Counter()

    with open(os.path.join(HERE, words_file), encoding="utf-8") as f:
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
                print(f"DECODE MISMATCH {words_file} line {lineno} ({doc} {ln}): expected={expected_lit!r} got={got!r}")
                mismatches += 1
            toks = ctoks.split()
            words_by_doc.setdefault(doc, []).extend(toks)
            by_doc_cls.setdefault(doc, Counter())[cls] += 1
            tok_counts[doc] += len(toks)

    for doc, tlist in trans_by_doc.items():
        wlist = words_by_doc.get(doc, [])
        if tlist != wlist:
            print(f"TOKEN STREAM MISMATCH in {doc} ({trans_file} vs {words_file}): transcription={len(tlist)} vs words={len(wlist)}")
            mismatches += 1

    for doc, sc in by_doc_cls.items():
        st = sum(sc.values())
        print(
            f"  {doc}: strict W={sc['W']}/{st} ({100.0 * sc['W'] / st:.1f}%) "
            f"[W={sc['W']}, W_typo={sc['W_typo']}, HOLE={sc['HOLE']}] ({tok_counts[doc]} tokens)"
        )
    return mismatches


def main():
    mismatches = 0
    key, non_att = load_key(os.path.join(HERE, "key.tsv"))
    print(f"key.tsv: {len(key)} entries, context-inferred={non_att}")
    mismatches += non_att

    mismatches += verify_pair(key, "transcription.txt", "reading_words.tsv")
    mismatches += verify_pair(key, "transcription_f151v.txt", "reading_f151v_words.tsv")
    mismatches += verify_pair(key, "transcription_f152r.txt", "reading_f152r_words.tsv")

    # Verify f24_word_alignment.tsv against key.tsv and reading_words.tsv
    align_path = os.path.join(HERE, "f24_word_alignment.tsv")
    if os.path.exists(align_path):
        st_counts = Counter()
        with open(align_path, encoding="utf-8") as f:
            for lineno, row in enumerate(csv.DictReader(f, delimiter="\t"), 2):
                got = decode_tokens(key, row["cipher_tokens"])
                if got != row["literal_decode"]:
                    print(f"ALIGN MISMATCH line {lineno}: expected={row['literal_decode']!r} got={got!r}")
                    mismatches += 1
                st_counts[row["aligned_status"]] += 1
        tot_a = sum(st_counts.values())
        read_a = tot_a - st_counts["hole_unwitnessed"]
        print(
            f"  f24 aligned (key + clear): {read_a}/{tot_a} ({100.0 * read_a / tot_a:.1f}%) "
            f"[key+clear={st_counts['key_and_clear']}, key_only={st_counts['key_only']}, "
            f"clear_witnessed={st_counts['clear_witnessed']}, hole={st_counts['hole_unwitnessed']}]"
        )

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
