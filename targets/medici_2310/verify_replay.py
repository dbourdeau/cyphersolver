#!/usr/bin/env python3
"""Zero-dependency replay & verification script for targets/medici_2310 (Catalogue #2310)."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent

CORPUS_SHA256 = {
    "it16-26-n4.npz (Tydwerk 4-gram LM)": "900e10318b224c9d07b8248b4c8b4da5a1132b2a7fc6522bdc59109b8e884df7",
    "lang/corpora/it-renaissance.txt": "7367880a4c594e0a008eae6c8b427452880dc9a69699098d7adca7151ca52c1a",
    "lang/corpora/it-nunziature.txt": "0970370802a12819c0c05bfedcbce82b92f63fe824a887e3c47f4f7ebd69394f",
    "verification/lexicon_it_v1.txt": "00198a5ddba46aa59b9fa76f916455b633649db80378286f3618057b8d6158d9",
}


def sha256_file(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    # 1. Load key.tsv
    kd: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("sign\t"):
            continue
        parts = ln.split("\t")
        kd[parts[0]] = parts[1]

    # 2. Replay transcription.txt -> expected decryption.txt
    replayed: list[str] = []
    tot_tokens = mapped_tokens = unmapped_tokens = 0
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            continue
        if not ln.strip():
            replayed.append("")
            continue
        if ln.startswith("["):
            replayed.append(ln)
            continue
        lbl, rest = ln.split(":", 1)
        toks = rest.strip().split()
        out = []
        for t in toks:
            if t == ".":
                out.append(".")
            elif t == "?":
                out.append("?")
                tot_tokens += 1
                unmapped_tokens += 1
            elif t in kd:
                out.append(kd[t])
                tot_tokens += 1
                mapped_tokens += 1
            else:
                out.append(f"[{t}]")
                tot_tokens += 1
                unmapped_tokens += 1
        replayed.append(f"{lbl}: {''.join(out)}")

    replayed_text = "\n".join(replayed).rstrip() + "\n"
    actual_text = (HERE / "decryption.txt").read_text(encoding="utf-8").rstrip() + "\n"
    if replayed_text != actual_text:
        print("FAIL: decryption.txt does not match exact replay of key.tsv + transcription.txt", file=sys.stderr)
        return 1

    # 3. Verify lexicon SHA-256 matches recorded hash
    lex_sha = sha256_file(HERE / "verification" / "lexicon_it_v1.txt")
    assert lex_sha == CORPUS_SHA256["verification/lexicon_it_v1.txt"], f"Lexicon SHA mismatch: {lex_sha}"

    # 4. Count reading_words.tsv grades
    by_doc: dict[str, Counter] = {"doc213r": Counter(), "doc214r": Counter(), "ALL": Counter()}
    for ln in (HERE / "reading_words.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip():
            continue
        parts = ln.split("\t")
        by_doc[parts[0]][parts[5]] += 1
        by_doc["ALL"][parts[5]] += 1

    res = json.loads((HERE / "verification" / "RESULT_v1.json").read_text(encoding="utf-8"))
    print(f"OK replay: 0 mismatches ({mapped_tokens}/{tot_tokens} = {mapped_tokens/tot_tokens:.1%} tokens mapped, {len(kd)} key entries)")
    for d in ("doc213r", "doc214r", "ALL"):
        c = by_doc[d]
        tot = sum(c.values())
        print(f"  {d:7s}: total={tot:3d}  W={c['W']:3d} ({c['W']/tot:.1%})  W+W_typo={c['W']+c['W_typo']:3d} ({(c['W']+c['W_typo'])/tot:.1%})  H={c['H']:2d} ({c['H']/tot:.1%})")
    print(f"Holdout RESULT_v1: verdict={res['verdict']}, lex={res['score']}, best_ctrl={res['controls']['best']}, z={res['z']}, rfc3161={res['git']['rfc3161']['time']}")
    print(f"Lexicon SHA-256 verified: {lex_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
