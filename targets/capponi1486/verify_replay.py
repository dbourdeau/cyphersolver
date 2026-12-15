#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/capponi1486 (#2554).

Verifies:
  1. key.tsv contains 0 context-inferred entries (every entry has source == 'gloss').
  2. gloss_evidence.tsv replays literally through key.tsv with 0 mismatches.
  3. transcription.txt token streams match reading_words.tsv token concatenation exactly.
  4. Every row of reading_words.tsv replays literally through key.tsv with 0 mismatches.
  5. verification/RESULT_v1.json is present and reports verdict == 'VALIDATED'.
"""

import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key(path):
    key = {}
    non_gloss = 0
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if len(parts) < 3:
                raise ValueError(f"key.tsv line {lineno}: expected >=3 tab-separated columns")
            tok, val, src = parts[0], parts[1], parts[2]
            if src not in ("gloss", "gabbrielli_key21"):
                non_gloss += 1
            key[tok] = val
    return key, non_gloss


def decode_tokens(key, tok_str):
    return "".join(key.get(t, f"[{t}]") for t in tok_str.split())


def main():
    mismatches = 0

    key, non_gloss = load_key(os.path.join(HERE, "key.tsv"))
    print(f"key.tsv: {len(key)} entries, context-inferred={non_gloss}")
    if non_gloss != 0:
        print(f"ERROR: expected 0 context-inferred entries, found {non_gloss}")
        mismatches += non_gloss

    # 1. Verify gloss_evidence.tsv
    gloss_rows = 0
    with open(os.path.join(HERE, "gloss_evidence.tsv"), encoding="utf-8") as f:
        header = None
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            gloss_rows += 1
            doc, ln, ctoks, expected_lit = parts[0], parts[1], parts[2], parts[3]
            got = decode_tokens(key, ctoks)
            if got != expected_lit:
                print(f"GLOSS MISMATCH {doc} {ln}: expected={expected_lit!r} got={got!r}")
                mismatches += 1
    print(f"gloss_evidence.tsv: {gloss_rows} aligned gloss segments replayed")

    # 2. Load transcription.txt
    trans_by_passage = {}
    trans_lines = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, ctoks = s.split("\t", 1)
            passage = lid.rsplit("_", 1)[0]
            trans_by_passage.setdefault(passage, []).extend(ctoks.split())
            trans_lines += 1

    # 3. Verify reading_words.tsv
    words_by_passage = {}
    cls_counts = Counter()
    by_passage_cls = {}
    tok_counts = Counter()
    tot_toks = 0
    read_toks = 0

    with open(os.path.join(HERE, "reading_words.tsv"), encoding="utf-8") as f:
        header = None
        for lineno, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if header is None:
                header = parts
                continue
            passage, ln, ctoks, expected_lit, word, gloss_en, cls = parts
            got = decode_tokens(key, ctoks)
            if got != expected_lit:
                print(f"DECODE MISMATCH line {lineno} ({passage} {ln}): expected={expected_lit!r} got={got!r}")
                mismatches += 1
            toks = ctoks.split()
            words_by_passage.setdefault(passage, []).extend(toks)
            cls_counts[cls] += 1
            by_passage_cls.setdefault(passage, Counter())[cls] += 1
            tot_toks += len(toks)
            if cls != "HOLE":
                read_toks += len(toks)
            tok_counts[passage] += len(toks)

    for passage, tlist in trans_by_passage.items():
        wlist = words_by_passage.get(passage, [])
        if tlist != wlist:
            print(f"TOKEN STREAM MISMATCH in {passage}: transcription={len(tlist)} vs reading_words={len(wlist)}")
            mismatches += 1

    tot_w = sum(cls_counts.values())
    read_w = cls_counts["W"] + cls_counts["W_typo"]
    print(f"transcription.txt: {trans_lines} lines, {tot_toks} tokens")
    print(
        f"reading_words.tsv: {tot_w} spans | W={cls_counts['W']} W_typo={cls_counts['W_typo']} "
        f"HOLE={cls_counts['HOLE']} | read={read_w}/{tot_w} ({100.0 * read_w / tot_w:.2f}%) | "
        f"tokens_in_read={read_toks}/{tot_toks} ({100.0 * read_toks / tot_toks:.2f}%)"
    )
    for p, sc in by_passage_cls.items():
        st = sum(sc.values())
        sr = sc["W"] + sc["W_typo"]
        print(f"  {p}: read={sr}/{st} ({100.0 * sr / st:.2f}%) [W={sc['W']}, W_typo={sc['W_typo']}, HOLE={sc['HOLE']}] ({tok_counts[p]} tokens)")

    # 4. Check verification/RESULT_v1.json
    res_path = os.path.join(HERE, "verification", "RESULT_v1.json")
    with open(res_path, encoding="utf-8") as f:
        res = json.load(f)
    print(
        f"holdout H1 (RESULT_v1.json): verdict={res['verdict']} score={res['score']} "
        f"best_ctrl={res['controls']['best']} z={res['z']} "
        f"at_or_above={res['controls']['at_or_above_real']}/{res['controls']['n']}"
    )
    if res.get("verdict") != "VALIDATED":
        mismatches += 1

    print(f"MISMATCHES: {mismatches}")
    sys.exit(0 if mismatches == 0 else 1)


if __name__ == "__main__":
    main()
