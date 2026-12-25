#!/usr/bin/env python3
"""Deterministic decoder and verification script for capilupi1546 System X (03r, 09r).

Applies key_X.json to ../system_x_2312/transcription_X.txt with no manual edits:
  1. Drops nulls (2, 3, crossed *x, struck-out *z, and dot '.').
  2. Collapses every 3-token code X Y 4- and X Y 5- (across null insertions).
  3. Decodes remaining digit runs via deterministic Viterbi DP over an Italian
     character 4-gram model built from ../../../lang/lexicons/it.json.gz to
     resolve prefix collisions (7=a vs 77=g/78=b; 0=s vs 05=t/06=r).
  4. Evaluates measure_1555.py-compatible lexical coverage M and 200 permuted
     controls on 09r and 03r.

Usage:
  python3 decode_X.py                 # print decryption + coverage diagnostics
  python3 decode_X.py --write         # write decryption_X.txt
  python3 decode_X.py --verify        # verify decryption_X.txt matches exactly
"""
import argparse
import gzip
import json
import math
import pathlib
import random
import re
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
ROOT = TARGET.parent.parent

KEY_PATH = HERE / "key_X.json"
TRANS_PATH = TARGET / "system_x_2312" / "transcription_X.txt"
LEX_1555_PATH = TARGET / "dudout" / "lexicon_1555.txt"
LEX_IT_PATH = ROOT / "lang" / "lexicons" / "it.json.gz"
DEC_OUT_PATH = HERE / "decryption_X.txt"


def build_char_4gram_lm():
    """Build deterministic continuous-text character 4-gram log-prob table from lang/lexicons/it.json.gz."""
    lex = json.load(gzip.open(LEX_IT_PATH, "rt", encoding="utf-8"))
    words = []
    for w, cnt in sorted(lex.items()):
        w2 = re.sub(r"[^a-z]", "", w.lower().replace("v", "u").replace("j", "i"))
        if not w2 or cnt < 3:
            continue
        # Cap per-word weight to sqrt-scaled reps for a balanced continuous Italian stream
        reps = max(1, min(40, int(math.sqrt(cnt))))
        words.extend([w2] * reps)
    rng = random.Random(42)
    rng.shuffle(words)
    stream = "".join(words)
    c4 = Counter()
    c3 = Counter()
    for i in range(len(stream) - 3):
        g4 = stream[i : i + 4]
        c4[g4] += 1
        c3[g4[:3]] += 1
    return c4, c3


def lm_logp(c4, c3, ctx3, ch):
    num = c4.get(ctx3 + ch, 0)
    den = c3.get(ctx3, 0)
    if den > 0:
        return math.log((num + 0.05) / (den + 1.05))
    return -3.2


def viterbi_decode_run(digs, k_single, c4, c3):
    """Deterministically decode a contiguous list of plain digits (no 4-/5-) with Viterbi DP."""
    n = len(digs)
    if n == 0:
        return ""
    # dp[i]: dict[ctx3] -> (score, decoded_str)
    dp = [{} for _ in range(n + 1)]
    dp[0]["###"] = (0.0, "")
    for i in range(n):
        if not dp[i]:
            continue
        # Keep top 10 states for speed & determinism
        states = sorted(dp[i].items(), key=lambda kv: (-kv[1][0], kv[0]))[:10]
        d1 = digs[i]
        # 1-digit step
        if d1 in k_single:
            ch = k_single[d1]
            for ctx, (sc, txt) in states:
                nsc = sc + lm_logp(c4, c3, ctx, ch)
                nctx = ctx[1:] + ch
                prev = dp[i + 1].get(nctx)
                if prev is None or nsc > prev[0]:
                    dp[i + 1][nctx] = (nsc, txt + ch)
        elif d1 == "6" and i == n - 1:
            # Isolated terminal 6 (null/stop), strongly disfavored vs valid 2-digit 06/64/65
            for ctx, (sc, txt) in states:
                nsc = sc - 20.0
                prev = dp[i + 1].get(ctx)
                if prev is None or nsc > prev[0]:
                    dp[i + 1][ctx] = (nsc, txt + "<6>")
        # 2-digit step
        if i + 1 < n:
            d2 = d1 + digs[i + 1]
            if d2 in k_single:
                ch = k_single[d2]
                for ctx, (sc, txt) in states:
                    nsc = sc + lm_logp(c4, c3, ctx, ch)
                    nctx = ctx[1:] + ch
                    prev = dp[i + 2].get(nctx)
                    if prev is None or nsc > prev[0]:
                        dp[i + 2][nctx] = (nsc, txt + ch)
        # Fallback if neither 1- nor 2-digit advances from i
        if not dp[i + 1] and (i + 2 > n or not dp[i + 2]):
            for ctx, (sc, txt) in states:
                dp[i + 1]["###"] = (sc - 25.0, txt + f"<{d1}>")
    if not dp[n]:
        return "".join(f"<{d}>" for d in digs)
    best_ctx = max(dp[n].items(), key=lambda kv: (kv[1][0], kv[0]))[0]
    return dp[n][best_ctx][1]


def parse_folio(prefix, key_data, c4, c3, include_single_occ_xy4=True):
    """Parse and mechanically decode one folio (03r or 09r) line by line."""
    k_single = key_data["single_letters"]
    xy4 = dict(key_data["xy4_confirmed"])
    if include_single_occ_xy4:
        xy4.update(key_data["xy4_single_occurrence_proposed"])
    xy4_open = key_data["xy4_open"]
    xy5_open = key_data["xy5_open"]

    lines = [l.strip() for l in open(TRANS_PATH, encoding="utf-8") if l.startswith(prefix)]
    stream = []  # (line_id, kind, val)
    for l in lines:
        pg, rest = l.split(" ", 1)
        for rt in re.findall(r"\{[^}]*\}|\S+", rest):
            bw = re.sub(r"\^\S+|\?", "", rt)
            if bw.startswith("{"):
                stream.append((pg, "CLEAR", bw))
            elif bw == "|":
                stream.append((pg, "SEP", "|"))
            elif bw == ".":
                continue
            elif bw.endswith("z") or bw.endswith("x") or (bw and bw[0] in "23"):
                continue
            elif bw == "#" or bw.startswith("["):
                stream.append((pg, "BLOT", bw))
            else:
                stream.append((pg, "DIG", bw))

    # Extract X Y 4- and X Y 5- across the DIG stream (ignoring SEP inside? verified 0 times)
    dig_idxs = [i for i, (_, k, _) in enumerate(stream) if k == "DIG"]
    consumed = set()
    code_at = {}
    for pos, idx in enumerate(dig_idxs):
        val = stream[idx][2]
        if val in ("4-", "5-"):
            i1, i2 = dig_idxs[pos - 2], dig_idxs[pos - 1]
            xy = stream[i1][2] + stream[i2][2]
            consumed.update((i1, i2, idx))
            if val == "4-":
                out = xy4.get(xy, xy4_open.get(xy, f"[{xy}4-]"))
            else:
                out = xy5_open.get(xy, f"[{xy}5-]")
            code_at[i1] = out

    # Build token sequence (preserving line IDs and breaks, merging plain digits across line wraps)
    # To decode digits split across line breaks (like 6 | 4 = l at 03r.01-02), we decode each contiguous
    # run of DIGs (broken only by CLEAR, BLOT, or XY4-/XY5-) and map decoded chars back to their start line!
    items = []  # (line_id, kind, val)
    for i, (pg, k, v) in enumerate(stream):
        if i in code_at:
            items.append((pg, "CODE", code_at[i]))
        elif i in consumed:
            continue
        elif k == "SEP":
            items.append((pg, "SEP", "|"))
        else:
            items.append((pg, k, v))

    # Decode contiguous runs of DIG (ignoring SEP for Viterbi continuity, re-inserting SEP at output)
    # Actually, SEP never splits a 2-digit code; keeping SEP as a visual marker while decoding runs cleanly:
    out_by_line = {l.split(" ", 1)[0]: [] for l in lines}
    full_plain_parts = []
    i = 0
    while i < len(items):
        pg, k, v = items[i]
        if k != "DIG":
            if k == "CLEAR":
                out_by_line[pg].append(v)
                full_plain_parts.append("|")
            elif k == "BLOT":
                out_by_line[pg].append(v)
                full_plain_parts.append("|")
            elif k == "SEP":
                out_by_line[pg].append("|")
            elif k == "CODE":
                out_by_line[pg].append(v)
                if v.startswith("["):
                    full_plain_parts.append("|")
                else:
                    full_plain_parts.append(v)
            i += 1
            continue
        # Collect contiguous DIG + SEP + ink-blot '#' run (keeping '#' transparent to Viterbi
        # context so a blot between digits does not break prefix-collision resolution, while
        # still breaking on undecided brackets like [3/8]).
        run_items = []
        while i < len(items) and (items[i][1] in ("DIG", "SEP") or (items[i][1] == "BLOT" and items[i][2] == "#")):
            run_items.append(items[i])
            i += 1
        sub = []

        def flush_sub(sub_list):
            if not sub_list:
                return
            digs = [x[2] for x in sub_list if x[1] == "DIG"]
            if not digs:
                return
            dec = viterbi_decode_run(digs, k_single, c4, c3)
            out_by_line[sub_list[0][0]].append(dec)
            full_plain_parts.append(dec.replace("<6>", "|"))

        for it in run_items:
            if it[1] == "SEP":
                flush_sub(sub)
                sub = []
                out_by_line[it[0]].append("|")
            else:
                sub.append(it)
        flush_sub(sub)

    return out_by_line, "".join(full_plain_parts)


def cover_measure(s, lex):
    tot = cov = 0
    for part in s.split("|"):
        part = re.sub(r"[^a-z]", "", part)
        n = len(part)
        if n == 0:
            continue
        best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i - 1]
            for L in range(3, min(16, i) + 1):
                if part[i - L : i] in lex:
                    best[i] = max(best[i], best[i - L] + L)
        cov += best[n]
        tot += n
    return cov / max(1, tot), cov, tot


def run_controls(prefix, key_data, c4, c3, lex, n_controls=200):
    """Run 200 permuted-value controls on the 18 single letters + confirmed XY4- codes."""
    k_single = dict(key_data["single_letters"])
    xy4 = dict(key_data["xy4_confirmed"])
    xy4.update(key_data["xy4_single_occurrence_proposed"])
    s_codes = sorted(k_single.keys())
    s_vals = [k_single[c] for c in s_codes]
    x_codes = sorted(xy4.keys())
    x_vals = [xy4[c] for c in x_codes]
    scores = []
    for seed in range(n_controls):
        rng = random.Random(seed)
        sv = s_vals[:]
        rng.shuffle(sv)
        xv = x_vals[:]
        rng.shuffle(xv)
        kd = dict(key_data)
        kd["single_letters"] = dict(zip(s_codes, sv))
        kd["xy4_confirmed"] = dict(zip(x_codes, xv))
        kd["xy4_single_occurrence_proposed"] = {}
        _, plain = parse_folio(prefix, kd, c4, c3, include_single_occ_xy4=False)
        m, _, _ = cover_measure(plain, lex)
        scores.append(m)
    return max(scores), sum(scores) / len(scores)


def format_decryption(out03, out09):
    header = [
        "# capilupi1546: System X mechanical decryption (unedited output of key_X.json)",
        "# Source transcription: ../system_x_2312/transcription_X.txt (joint blind reading, 23 Dec 2026)",
        "# Key: key_X.json (18 base letters + 20 XY 4- syllables/words; nulls 2, 3, *x, *z dropped; Viterbi DP on prefix collisions)",
        "# Unedited: raw key output only; no emendations (e.g. 09r.10 'lecia' for 'le dia', 03r.13 'che e [704-]' from '1?', 89='io' for 'et').",
        "",
        "## 03r (f. 107, pencil 80b)",
    ]
    body = []
    for pg in sorted(out03):
        body.append(f"{pg}  " + " ".join(out03[pg]))
    body.append("")
    body.append("## 09r (f. 112, pencil 80h)")
    for pg in sorted(out09):
        body.append(f"{pg}  " + " ".join(out09[pg]))
    return "\n".join(header + body) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_X.txt")
    ap.add_argument("--verify", action="store_true", help="Verify decryption_X.txt matches output")
    ap.add_argument("--no-controls", action="store_true", help="Skip 200 permuted controls")
    args = ap.parse_args()

    key_data = json.load(open(KEY_PATH, encoding="utf-8"))
    c4, c3 = build_char_4gram_lm()
    lex = {l.split()[0] for l in open(LEX_1555_PATH, encoding="utf-8") if not l.startswith("#") and l.strip()}
    lex = {w for w in lex if len(w) >= 3}

    out03, plain03 = parse_folio("03r", key_data, c4, c3, include_single_occ_xy4=True)
    out09, plain09 = parse_folio("09r", key_data, c4, c3, include_single_occ_xy4=True)
    text = format_decryption(out03, out09)

    if args.write:
        DEC_OUT_PATH.write_text(text, encoding="utf-8")
        print(f"Wrote {DEC_OUT_PATH}")
    elif args.verify:
        existing = DEC_OUT_PATH.read_text(encoding="utf-8")
        if existing == text:
            print("VERIFY OK: decryption_X.txt matches deterministic decoder byte-for-byte.")
        else:
            print("VERIFY FAIL: decryption_X.txt differs from decoder output.", file=sys.stderr)
            sys.exit(1)
    else:
        print(text)

    # Coverage diagnostics
    m09, cov09, tot09 = cover_measure(plain09, lex)
    m03, cov03, tot03 = cover_measure(plain03, lex)
    # Also 18 base letters only (all XY4- as breaks)
    kd_base = dict(key_data)
    kd_base["xy4_confirmed"] = {}
    kd_base["xy4_single_occurrence_proposed"] = {}
    _, p09_base = parse_folio("09r", kd_base, c4, c3, include_single_occ_xy4=False)
    m09_base, cov09_b, tot09_b = cover_measure(p09_base, lex)

    print(f"09r (18 base letters only, all XY4- as breaks): M = {m09_base:.4f} ({cov09_b}/{tot09_b})")
    print(f"09r (full key_X.json, open codes as breaks):    M = {m09:.4f} ({cov09}/{tot09})")
    print(f"03r (full key_X.json, open codes as breaks):    M = {m03:.4f} ({cov03}/{tot03})")
    if not args.no_controls:
        cmax, cmean = run_controls("09r", key_data, c4, c3, lex, n_controls=200)
        print(f"09r 200 permuted controls: max = {cmax:.4f}, mean = {cmean:.4f}")


if __name__ == "__main__":
    main()
