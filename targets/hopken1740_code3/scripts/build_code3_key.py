#!/usr/bin/env python3
"""
Paragraph-aware Monotonic EM + Viterbi aligner and key builder for Hopken & Carlson Code 3 (1000-2999).
Concatenates unbroken consecutive cipher lines (eliminating line-wrap gloss drift!),
runs banded Forward-Backward EM, and writes the key (--out-key) and alignment report (--out-align).
"""
import argparse
import collections
import math
import os
import re


def expand_abbr(s: str) -> str:
    s = s.lower()
    s = re.sub(r"\beders\s+k(?:ongl)?\.?\s*m(?:aj)?\.?:?t:?s?\b", "eders kongl majt", s)
    s = re.sub(r"\be\.?\s*k\.?\s*m\.?:?t:?s?\b", "eders kongl majt", s)
    s = re.sub(r"\bk(?:ongl)?\.?\s*m(?:aj)?\.?:?t:?s?\b", "kongl majt", s)
    s = re.sub(r"\bott(?:om)?\.?:?\s*p(?:ort)?\.?:?s?\b", "ottom porten", s)
    s = re.sub(r"\bst\.?\s*vizir", "storvizir", s)
    s = re.sub(r"\bamb(?:r|r:s|rs|ass)?\.?\b", "ambassadeur", s)
    s = re.sub(r"\bnaml\.?\b", "namligen", s)
    s = re.sub(r"\bneml\.?\b", "nemligen", s)
    s = re.sub(r"\bnembl\.?\b", "nembligen", s)
    s = re.sub(r"\bbem:?te\b", "bemelte", s)
    s = re.sub(r"\bgr\.?\b", "gref", s)
    s = re.sub(r"\bhr\.?\b", "herr", s)
    s = re.sub(r"\bmr\.?\b", "monsieur", s)
    s = re.sub(r"\bel\.?\b", "eller", s)
    return s


TRANS = str.maketrans({
    "å": "a", "ä": "a", "à": "a", "â": "a",
    "ö": "o", "ô": "o",
    "é": "e", "è": "e", "ê": "e", "ë": "e",
    "î": "i", "ï": "i", "j": "i",
    "ü": "u", "û": "u", "ù": "u",
    "w": "v", "ç": "c",
})


def norm_words(s: str):
    s = expand_abbr(s).translate(TRANS)
    return re.findall(r"[a-z]+", s)


def parse_loc(loc: str):
    m = re.match(r"^(\d+[LR])_(\d+)([ab])?$", loc)
    if not m:
        return None
    return (m.group(1), int(m.group(2)), m.group(3) or "")


def parse_tsv_blocks(paths, max_block_groups=65):
    raw_rows = []
    for p in paths:
        if not os.path.exists(p):
            raise FileNotFoundError(f"Training TSV not found: {p}")
        with open(p, encoding="utf-8") as f:
            for i, line in enumerate(f):
                line = line.rstrip("\n\r")
                if not line or line.startswith("#"):
                    continue
                parts = line.split("\t")
                if i == 0 and parts[0].lower() in ("loc", "id", "line"):
                    continue
                if len(parts) < 3:
                    continue
                loc, gloss, grp_str = parts[0].strip(), parts[1].strip(), parts[2].strip()
                groups = re.findall(r"\b[12]\d{3}\b", grp_str)
                words = norm_words(gloss)
                if not groups or not words:
                    continue
                raw_rows.append((loc, gloss, words, groups))

    # Merge consecutive unbroken lines into blocks (up to max_block_groups)
    # Break whenever: page/line is non-consecutive, previous ended with 'a', current ends with 'b',
    # or gloss ends with sentence punctuation (. ; ? ! :) and block is already >= 25 groups.
    blocks = []
    cur_locs, cur_gloss, cur_words, cur_groups = [], [], [], []
    prev_parsed = None

    def flush():
        nonlocal cur_locs, cur_gloss, cur_words, cur_groups
        if not cur_groups:
            return
        joined = "".join(cur_words)
        ratio = len(joined) / len(cur_groups)
        if 0.65 <= ratio <= 12.0:
            wb = {0}
            pos = 0
            for w in cur_words:
                pos += len(w)
                wb.add(pos)
            label = cur_locs[0] if len(cur_locs) == 1 else f"{cur_locs[0]}..{cur_locs[-1]}"
            blocks.append((label, " / ".join(cur_gloss), joined, cur_groups, wb))
        cur_locs, cur_gloss, cur_words, cur_groups = [], [], [], []

    for loc, gloss, words, groups in raw_rows:
        parsed = parse_loc(loc)
        can_merge = False
        if cur_groups and prev_parsed and parsed:
            p_page, p_ln, p_sub = prev_parsed
            c_page, c_ln, c_sub = parsed
            same_page_next = (p_page == c_page and c_ln == p_ln + 1 and p_sub != "a" and c_sub != "b")
            # Also allow sentence-boundary break when block is reasonably long
            prev_ends_sent = bool(re.search(r"[.;:!?]\s*$", cur_gloss[-1]))
            if same_page_next and len(cur_groups) + len(groups) <= max_block_groups and not (prev_ends_sent and len(cur_groups) >= 20):
                can_merge = True
        if not can_merge:
            flush()
        cur_locs.append(loc)
        cur_gloss.append(gloss)
        cur_words.extend(words)
        cur_groups.extend(groups)
        prev_parsed = parsed
    flush()
    return blocks


def logsumexp(a, b):
    if a == -math.inf:
        return b
    if b == -math.inf:
        return a
    if a > b:
        return a + math.log1p(math.exp(b - a))
    return b + math.log1p(math.exp(a - b))


def len_prior(L, is_whole_word):
    if L == 1:
        return -1.5
    if L == 2:
        return -0.9
    if L == 3:
        return -1.1
    if L == 4:
        return -1.9 + (1.3 if is_whole_word else 0.0)
    return -3.2 - 0.35 * (L - 4) + (2.6 if is_whole_word else -1.6)


def train_em(blocks, n_iter=18, max_len=14, band_pad=18):
    log_p = None
    for it in range(n_iter):
        counts = collections.defaultdict(lambda: collections.defaultdict(float))
        total_ll = 0.0
        for label, gloss, text, groups, wb in blocks:
            G = len(groups)
            T = len(text)
            NEG = -math.inf
            avg = T / G
            # Compute tight feasible band around linear diagonal
            t_lo = [max(0, min(T, int(g * avg - band_pad), T - (G - g))) for g in range(G + 1)]
            t_hi = [min(T, max(0, int(g * avg + band_pad), g)) for g in range(G + 1)]
            t_lo[0] = t_hi[0] = 0
            t_lo[G] = t_hi[G] = T
            for g in range(1, G):
                t_lo[g] = max(t_lo[g], g, T - (G - g) * max_len)
                t_hi[g] = min(t_hi[g], T - (G - g), g * max_len)

            alpha = [{} for _ in range(G + 1)]
            alpha[0][0] = 0.0
            for g in range(G):
                grp = groups[g]
                lo_n, hi_n = t_lo[g + 1], t_hi[g + 1]
                ag = alpha[g]
                agn = alpha[g + 1]
                gp = log_p.get(grp) if log_p is not None else None
                for t, a in ag.items():
                    l_start = max(1, lo_n - t)
                    l_end = min(max_len, hi_n - t, T - t)
                    t_in_wb = t in wb
                    for L in range(l_start, l_end + 1):
                        sub = text[t:t + L]
                        is_ww = t_in_wb and ((t + L) in wb)
                        if gp is None:
                            lp = len_prior(L, is_ww)
                        else:
                            lp = gp.get(sub, -12.5) + 0.30 * len_prior(L, is_ww)
                        nt = t + L
                        prev = agn.get(nt, NEG)
                        agn[nt] = logsumexp(prev, a + lp)

            Z = alpha[G].get(T, NEG)
            if Z == NEG:
                continue
            total_ll += Z
            beta = [{} for _ in range(G + 1)]
            beta[G][T] = 0.0
            for g in range(G - 1, -1, -1):
                grp = groups[g]
                ag = alpha[g]
                bgn = beta[g + 1]
                bg = beta[g]
                gp = log_p.get(grp) if log_p is not None else None
                c_grp = counts[grp]
                for t, a in ag.items():
                    bval = NEG
                    l_end = min(max_len, T - t)
                    t_in_wb = t in wb
                    for L in range(1, l_end + 1):
                        bt = bgn.get(t + L, NEG)
                        if bt == NEG:
                            continue
                        sub = text[t:t + L]
                        is_ww = t_in_wb and ((t + L) in wb)
                        if gp is None:
                            lp = len_prior(L, is_ww)
                        else:
                            lp = gp.get(sub, -12.5) + 0.30 * len_prior(L, is_ww)
                        post = math.exp(a + lp + bt - Z)
                        c_grp[sub] += post
                        bval = logsumexp(bval, lp + bt)
                    if bval != NEG:
                        bg[t] = bval

        new_log_p = {}
        for grp, sub_dict in counts.items():
            tot = sum(sub_dict.values()) + 0.03 * len(sub_dict)
            new_log_p[grp] = {sub: math.log((c + 0.03) / tot) for sub, c in sub_dict.items()}
        log_p = new_log_p
        print(f"EM iter {it + 1:2d}: total_ll={total_ll:.1f}, groups={len(log_p)}", flush=True)

    # Final Viterbi alignment
    viterbi_counts = collections.defaultdict(collections.Counter)
    alignments = []
    for label, gloss, text, groups, wb in blocks:
        G = len(groups)
        T = len(text)
        NEG = -math.inf
        avg = T / G
        t_lo = [max(0, min(T, int(g * avg - band_pad), T - (G - g))) for g in range(G + 1)]
        t_hi = [min(T, max(0, int(g * avg + band_pad), g)) for g in range(G + 1)]
        t_lo[0] = t_hi[0] = 0
        t_lo[G] = t_hi[G] = T
        for g in range(1, G):
            t_lo[g] = max(t_lo[g], g, T - (G - g) * max_len)
            t_hi[g] = min(t_hi[g], T - (G - g), g * max_len)

        dp = [{} for _ in range(G + 1)]
        back = [{} for _ in range(G + 1)]
        dp[0][0] = 0.0
        for g in range(G):
            grp = groups[g]
            gp = log_p.get(grp, {})
            lo_n, hi_n = t_lo[g + 1], t_hi[g + 1]
            dpg = dp[g]
            dpgn = dp[g + 1]
            bgn = back[g + 1]
            for t, a in dpg.items():
                l_start = max(1, lo_n - t)
                l_end = min(max_len, hi_n - t, T - t)
                t_in_wb = t in wb
                for L in range(l_start, l_end + 1):
                    sub = text[t:t + L]
                    is_ww = t_in_wb and ((t + L) in wb)
                    lp = gp.get(sub, -12.5) + 0.30 * len_prior(L, is_ww)
                    nt = t + L
                    cand = a + lp
                    if cand > dpgn.get(nt, NEG):
                        dpgn[nt] = cand
                        bgn[nt] = t
        if T not in dp[G]:
            alignments.append((label, gloss, groups, None))
            continue
        spans = []
        t = T
        for g in range(G, 0, -1):
            prev = back[g][t]
            spans.append((groups[g - 1], text[prev:t]))
            t = prev
        spans.reverse()
        for grp, sub in spans:
            viterbi_counts[grp][sub] += 1
        alignments.append((label, gloss, groups, spans))
    return viterbi_counts, alignments


def write_outputs(viterbi_counts, alignments, out_key, out_align):
    with open(out_key, "w", encoding="utf-8") as f:
        f.write("# group\tvalue\tseen\tagree\tstatus\tother\n")
        for grp in sorted(viterbi_counts.keys()):
            ctr = viterbi_counts[grp]
            seen = sum(ctr.values())
            best_val, agree = ctr.most_common(1)[0]
            if seen == 1:
                status = "single"
            elif agree / seen >= 0.70 and agree >= 2:
                status = "confirmed"
            else:
                status = "mixed"
            others = " ".join(f"{k}:{v}" for k, v in ctr.most_common()[1:5])
            f.write(f"{grp}\t{best_val}\t{seen}\t{agree}\t{status}\t{others}\n")
    with open(out_align, "w", encoding="utf-8") as f:
        for label, gloss, groups, spans in alignments:
            if spans is None:
                f.write(f"{label}\t[UNALIGNED]\t{gloss}\n")
            else:
                seg = " ".join(f"{g}={s}" for g, s in spans)
                f.write(f"{label}\n  GLOSS: {gloss}\n  ALIGN: {seg}\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", nargs="+", required=True)
    ap.add_argument("--out-key", required=True)
    ap.add_argument("--out-align", required=True)
    ap.add_argument("--iters", type=int, default=18)
    args = ap.parse_args()
    blocks = parse_tsv_blocks(args.train)
    print(f"Loaded {len(blocks)} merged blocks, {sum(len(b[3]) for b in blocks)} cipher groups.")
    vcounts, aligns = train_em(blocks, n_iter=args.iters)
    write_outputs(vcounts, aligns, args.out_key, args.out_align)
    conf = sum(1 for c in vcounts.values() if sum(c.values()) >= 2 and c.most_common(1)[0][1] / sum(c.values()) >= 0.7)
    sing = sum(1 for c in vcounts.values() if sum(c.values()) == 1)
    mix = len(vcounts) - conf - sing
    print(f"Key built: {len(vcounts)} distinct groups ({conf} confirmed, {mix} mixed, {sing} single).")
