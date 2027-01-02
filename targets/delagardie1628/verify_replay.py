#!/usr/bin/env python3
"""Deterministic replay and bare-span matched-control verification for targets/delagardie1628."""
from __future__ import annotations

import gzip
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    kv: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            kv[parts[0].strip()] = parts[1].strip()
    return kv


def load_sv_lexicon() -> set[str]:
    p = ROOT / "lang" / "lexicons" / "sv.json.gz"
    raw = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    words = raw.keys() if isinstance(raw, dict) else raw
    return {w.lower() for w in words if isinstance(w, str) and len(w) >= 4}


def word_hit_share(text: str, lex: set[str]) -> float:
    s = re.sub(r"[^a-zåäö]", "", text.lower())
    n = len(s)
    if n < 10:
        return 0.0
    covered = bytearray(n)
    for l in range(4, min(14, n + 1)):
        for i in range(0, n - l + 1):
            if s[i : i + l] in lex:
                for p in range(i, i + l):
                    covered[p] = 1
    return sum(covered) / n


def main() -> int:
    kv = load_key(HERE / "key.tsv")
    lines = [
        ln
        for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    all_toks: list[str] = []
    bare_toks: list[str] = []
    mapped = 0
    bare_mapped = 0
    out_lines = ["# Deterministic mechanical decryption of transcription.txt using key.tsv", ""]

    for ln in lines:
        lid, body = ln.split("\t", 1)
        out = []
        for tok in re.findall(r"<[GB]:[^>]+>|\{[^}]+\}|:|;", body):
            m_gb = re.match(r"^<([GB]):([^>]+)>$", tok)
            if m_gb:
                kind, raw = m_gb.group(1), m_gb.group(2)
                m_num = re.match(r"^(\d+)(.*)$", raw)
                if m_num:
                    num, suf = m_num.group(1), m_num.group(2)
                    all_toks.append(num)
                    if kind == "B":
                        bare_toks.append(num)
                    val = kv.get(num)
                    if val is not None:
                        mapped += 1
                        if kind == "B":
                            bare_mapped += 1
                        if suf in ("¨", "\u0308"):
                            val = {"a": "ä", "o": "ö"}.get(val, val + "¨")
                        elif suf in ("̊", "\u030a", "°"):
                            val = {"a": "å"}.get(val, val + "°")
                        elif suf:
                            val = val + suf
                        out.append(val)
                    else:
                        out.append(f"[{raw}]")
            elif tok in (":", ";"):
                out.append(" ")
            elif tok.startswith("{"):
                out.append(" " + tok[1:-1] + " ")
        out_lines.append(f"{lid}\t{''.join(out)}")

    (HERE / "decryption.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(
        f"Key codes: {len(kv)} | Total: {mapped}/{len(all_toks)} ({mapped/len(all_toks):.2%}) | "
        f"Bare (unglossed): {bare_mapped}/{len(bare_toks)} ({bare_mapped/len(bare_toks):.2%})"
    )
    assert len(kv) == 139
    assert mapped == 1487 and len(all_toks) == 1489
    assert bare_mapped == 510 and len(bare_toks) == 511

    # Matched-control lexical validation strictly on the 510 BARE (unglossed) tokens against lang/lexicons/sv.json.gz
    # Extract all bare colon-delimited letter-spelled words (>= 3 tokens) from transcription.txt
    lex = load_sv_lexicon()
    # Add pure 3-letter words from sv.json.gz too
    raw_sv = json.loads(gzip.open(ROOT / "lang" / "lexicons" / "sv.json.gz", "rt", encoding="utf-8").read())
    lex_all = {w.lower() for w in raw_sv.keys() if isinstance(w, str) and len(w) >= 3}

    def norm_sv17(w: str) -> str:
        return w.lower().replace("w", "v")

    # Collect contiguous bare-token words (separated by :, ;, or cleartext)
    bare_words: list[list[str]] = []
    cur: list[str] = []
    for ln in lines:
        _, body = ln.split("\t", 1)
        for tok in re.findall(r"<[GB]:[^>]+>|\{[^}]+\}|:|;", body):
            m_gb = re.match(r"^<B:(\d+)", tok)
            if m_gb and m_gb.group(1) in kv and len(kv[m_gb.group(1)]) == 1:
                cur.append(m_gb.group(1))
            else:
                if len(cur) >= 3:
                    bare_words.append(cur)
                cur = []
    if len(cur) >= 3:
        bare_words.append(cur)

    def score_words(mp: dict[str, str]) -> float:
        hits = 0
        for toks in bare_words:
            w = norm_sv17("".join(mp[t] for t in toks))
            if w in lex_all or any(w.replace(a, b) in lex_all for a, b in (("a", "ä"), ("a", "å"), ("o", "ö"), ("dt", "t"), ("ff", "f"))):
                hits += 1
        return hits / len(bare_words)

    uniq_bare = sorted({t for w in bare_words for t in w})
    vals = [kv[t] for t in uniq_bare]
    real_cov = score_words({t: kv[t] for t in uniq_bare})
    rng = random.Random(1628)
    ctrls = []
    for _ in range(200):
        sh = list(vals)
        rng.shuffle(sh)
        ctrls.append(score_words(dict(zip(uniq_bare, sh))))
    mean_c = statistics.mean(ctrls)
    sd_c = max(1e-6, statistics.stdev(ctrls))
    z = (real_cov - mean_c) / sd_c
    ge = sum(1 for x in ctrls if x >= real_cov)
    print(
        f"BARE SV WORD MATCHED CONTROL ({len(bare_words)} bare words, {sum(len(w) for w in bare_words)} letter tokens): "
        f"real={real_cov:.4f} vs 200 shuffled controls mean={mean_c:.4f} sd={sd_c:.4f} "
        f"max={max(ctrls):.4f} ({ge}/200 >= real, z=+{z:.2f})"
    )
    assert real_cov >= 0.25 and ge == 0 and z >= 15.0

    # Verify word_ledger.tsv counts
    wrows = [
        ln.split("\t")
        for ln in (HERE / "word_ledger.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if ln.strip()
    ]
    whole = sum(1 for r in wrows if r[3] == "yes")
    holes = len(wrows) - whole
    print(f"word_ledger.tsv: {whole}/{len(wrows)} whole ({whole/len(wrows):.4f}), {holes} non-whole/holes")
    assert len(wrows) == 323 and whole == 297 and holes == 26
    print("verify_replay.py: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
