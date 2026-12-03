#!/usr/bin/env python3
"""
Self-contained verification suite for Croiset item 34313 (St Petersburg 1801-1803)
and its cold application to DECODE R2034 (targets/toulon1803, 30 July 1803):
  1. Cross-dispatch HIGH repeat consistency across the 7 St Petersburg dispatches (3,340 tokens),
     both raw and after excluding the 7 discordant multi-dispatch codes.
  2. Negative Control A: Berlin R1944/R1946 key-mismatch test (using native '=' overbar notation).
  3. Positive Control B (primary validation test): Zero-leakage transfer of the conflict-free 7-dispatch
     HIGH lexical key (457 entries, 0 R2034 input, 0 Sep1802 input) to held-out sibling dispatch
     NL-HaNA_2.01.08_318 scans 0063-0064 (W. Buys, 7 Sept 1802, pos 7..364) — measuring BOTH lexical
     hit rate and monotonic word-order LCS against 1,000 value-shuffled keys.
  4. Target Consistency Check C: Cold evaluation of the 7-dispatch HIGH key on DECODE R2034[2..68]
     against a strictly Dutch 13-file 1782-1801 diplomatic corpus (segment-boundary-respecting bigrams;
     0 English/French headers or framing, 0 R1944, 0 St Petersburg 1801-1803, 0 R2034) vs 1,000
     value-shuffled keys — reporting BOTH [C1] all 11 adjacent HIGH code-group pairs and [C2] the 9
     standalone HIGH word pairs when R2034[56..59] is segmented as a single compound ([?gebruiken]).
Exits non-zero if Negative Control A or Positive Control B fails.
"""
from __future__ import annotations

import json
import math
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def norm_nl(w: str) -> str:
    w = re.sub(r"\[.*?\]", "", w).strip()
    w = re.sub(r"^[^A-Za-zÀ-ÿ'<]+|[^A-Za-zÀ-ÿ'>-]+$", "", w)
    return (
        w.lower()
        .replace("y", "ij")
        .replace("ó", "o")
        .replace("ú", "u")
        .replace("é", "e")
        .replace("ë", "e")
    )


def stem_eq(a: str, b: str) -> bool:
    na, nb = norm_nl(a), norm_nl(b)
    if not na or not nb:
        return False
    if na == nb:
        return True
    for x, y in ((na, nb), (nb, na)):
        if len(x) >= 3 and y in (x + "e", x + "en", x + "n", x + "s", x + "t", x + "d"):
            return True
        if {x, y} <= {"een", "eene"} or {x, y} <= {"de", "den", "der"}:
            return True
        if {x, y} <= {"zijn", "zijne"} or {x, y} <= {"het", "t"} or {x, y} <= {"mijn", "mijne"}:
            return True
        if {x, y} <= {"schrijven", "geschreven"} or {x, y} <= {"groot", "groote", "grooten"}:
            return True
        if {x, y} <= {"worden", "geworden"} or {x, y} <= {"te", "ten"}:
            return True
        if {x, y} <= {"begin", "beginnen"} or {x, y} <= {"al", "alle"}:
            return True
        if {x, y} <= {"naar", "na"} or {x, y} <= {"verkregen", "verkrijgen"}:
            return True
    return False


def base_canon(c: str) -> str:
    return c[:-1] if (c.endswith("-") and len(c) > 1) else c


def cipher_to_canon(g: str) -> str:
    """Convert R2034 ciphertext.txt notation ('-' overbar, '_' inflection) to canonical ('=' overbar, '-' inflection)."""
    inf = g.endswith("_")
    b = g[:-1] if inf else g
    if b.endswith("-"):
        b = b[:-1] + "="
    return b + ("-" if inf else "")


def extract_nl_segments(fp: pathlib.Path, mode: str) -> list[list[str]]:
    """Extract contiguous pure-Dutch non-gap word segments from a reference file without crossing gaps or files."""
    raw = fp.read_text(encoding="utf-8", errors="ignore")
    if mode == "braces":
        # yvoy1797: filter # comment headers first, then extract ONLY {braced} contemporary Dutch decipherment spans
        non_comment = "\n".join(ln for ln in raw.splitlines() if not ln.lstrip().startswith("#"))
        spans = re.findall(r"\{([^}]*)\}", non_comment)
        segs: list[list[str]] = []
        for sp in spans:
            sp_clean = re.sub(r"\S*(?:\[[^\]]*\]|\(\?\)|\.\.|…)\S*", " <GAP> ", sp)
            for pt in sp_clean.split("<GAP>"):
                ws = [norm_nl(t) for t in re.findall(r"[A-Za-zÀ-ÿ]+", pt)]
                ws = [w for w in ws if w]
                if ws:
                    segs.append(ws)
        return segs

    lines = raw.splitlines()
    kept: list[str] = []
    if mode in ("md_section", "batavia_md", "r1892_p2", "r1040_md"):
        # In R1040_part2_reading.md, exclude the 1-based lines containing the quoted French report passages
        # documented in R1040_part2_reading.md line 248 (plus French phrase on line 205).
        r1040_french_lines = set(range(108, 111)) | set(range(193, 198)) | {205} | set(range(228, 236))
        start_i = 0
        for i, ln in enumerate(lines):
            if re.match(r"^##\s+(Text|Reading|Original spelling)", ln.strip(), re.I):
                start_i = i + 1
                break
        for idx0, ln in enumerate(lines[start_i:], start=start_i + 1):
            s = ln.strip()
            if s.startswith("## "):
                break
            if mode == "r1892_p2" and s.startswith("Le prince me marque"):
                break
            if mode == "r1040_md" and idx0 in r1040_french_lines:
                kept.append("<GAP>")
                continue
            if s.startswith(("#", "|", "<!--", "---", "```")):
                continue
            kept.append(ln)
    elif mode == "rechteren":
        for ln in lines:
            s = ln.strip()
            if s.startswith("English summary:"):
                break
            if s.startswith(
                (
                    "DECODE ",
                    "C. A. graaf",
                    "Contemporary decipherment",
                    "Transcribed here",
                    "[margin]",
                    "Ont cyfferde",
                    "(: geteekend",
                )
            ):
                continue
            kept.append(ln)
    elif mode == "r2121":
        for ln in lines:
            s = ln.strip()
            if s.startswith(("#", "[margin:]", "[catchword:")):
                continue
            # Treat inline character deletions attached to words (e.g. con<f>erentie) as __GAP__, then drop standalone <struck> words
            ln = re.sub(
                r"[A-Za-zÀ-ÿ]+<[^>]*>[A-Za-zÀ-ÿ]*|<[^>]*>[A-Za-zÀ-ÿ]+",
                " __GAP__ ",
                ln,
            )
            kept.append(re.sub(r"<[^>]*>", " ", ln))
    elif mode == "r1946":
        for ln in lines:
            s = ln.strip()
            if s.startswith(("#", "Lect[?]", "N.o ", "Berlyn ", "('S RYKS")):
                continue
            kept.append(re.sub(r"\[=[^\]]*\]", " ", ln))
    else:
        raise ValueError(f"Unknown mode: {mode}")

    blob = "\n".join(kept)
    blob = re.sub(r"([A-Za-zÀ-ÿ])-\s*\n\s*-?([A-Za-zÀ-ÿ])", r"\1\2", blob)
    if mode == "batavia_md":
        blob = re.sub(r"\{[^}]*\}", " __GAP__ ", blob)
    # Replace any token containing brackets/ellipses/uncertain markers with __GAP__ so bigrams never cross holes or half-words
    blob = re.sub(r"\S*(?:‹[^›]*›|\[[^\]]*\]|\(\?\)|\.\.|…)\S*", " __GAP__ ", blob)
    segs = []
    for chunk in re.split(r"\n\s*\n|__GAP__|<GAP>", blob):
        ws = [norm_nl(t) for t in re.findall(r"[A-Za-zÀ-ÿ]+", chunk)]
        ws = [w for w in ws if w]
        if ws:
            segs.append(ws)
    return segs


def main() -> dict:
    # Load 7-dispatch alignments (3,340 rows; confirm 0 R2034 and 0 Sep1802 rows)
    rows = []
    with (HERE / "stpetersburg_alignments.tsv").open(encoding="utf-8") as f:
        f.readline()
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 6:
                rows.append(
                    {
                        "doc_id": p[0],
                        "pos": int(p[2]),
                        "code": p[3],
                        "pt": p[4],
                        "conf": p[5],
                        "note": p[6] if len(p) > 6 else "",
                    }
                )

    doc_ids = sorted({r["doc_id"] for r in rows})
    assert len(rows) == 3340 and len(doc_ids) == 7
    assert all("R2034" not in d and "Sep1802" not in d for d in doc_ids)

    high_all_by_base: dict[str, list[tuple[str, str, bool]]] = defaultdict(list)
    for r in rows:
        if r["conf"] == "HIGH" and r["pt"] != "<pad>":
            c = r["code"]
            inf = c.endswith("-") and len(c) > 1
            high_all_by_base[base_canon(c)].append((r["pt"], r["doc_id"], inf))

    # 1. Cross-dispatch HIGH repeat consistency & conflict filtering (lexical vs control conflicts included)
    multi_doc_ok = 0
    multi_doc_tot = 0
    discordant_codes: list[str] = []
    high7_map: dict[str, str] = {}
    for b, occs in sorted(high_all_by_base.items()):
        any_ctrl = any(o[0].startswith("<") for o in occs)
        all_ctrl = all(o[0].startswith("<") for o in occs)
        if all_ctrl:
            if len({o[0] for o in occs}) > 1:
                discordant_codes.append(b)
            continue
        docs_seen = {o[1] for o in occs}
        if any_ctrl:
            if len(docs_seen) >= 2:
                multi_doc_tot += 1
            discordant_codes.append(b)
            continue
        w0 = occs[0][0]
        all_agree = all(stem_eq(w0, o[0]) for o in occs[1:])
        if len(docs_seen) >= 2:
            multi_doc_tot += 1
            if all_agree:
                multi_doc_ok += 1
        if not all_agree:
            discordant_codes.append(b)
            continue
        cnt = Counter(norm_nl(o[0]) for o in occs)
        best_n, _ = cnt.most_common(1)[0]
        uninf = [o[0] for o in occs if norm_nl(o[0]) == best_n and not o[2]]
        val = Counter(uninf if uninf else [o[0] for o in occs if norm_nl(o[0]) == best_n]).most_common(1)[0][0]
        high7_map[b] = val

    # Verify serialized HIGH tier in key_item34313_stpetersburg.tsv matches high7_map identically
    tsv_high = {}
    for line in (HERE / "key_item34313_stpetersburg.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        cols = line.split("\t")
        if cols[3] == "HIGH":
            tsv_high[cols[1]] = cols[2]
    assert tsv_high == high7_map, f"Key TSV mismatch: {set(tsv_high) ^ set(high7_map)}"

    # 2. Negative Control A: Berlin R1944 / R1946 comparison (native '=' overbar & '-' trailing inflection)
    berlin_pairs: dict[str, str] = {}
    for fn in ("R1944_alignment.tsv", "R1946_alignment.tsv"):
        p = HERE / fn
        for line in p.read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) >= 3:
                gc = cols[1].strip()
                w = cols[2].strip()
                if w and not w.startswith(("<", "[")) and "?" not in w:
                    berlin_pairs.setdefault(base_canon(gc), w)
    shared_berlin = sorted(set(berlin_pairs) & set(high7_map))
    berlin_agree = [k for k in shared_berlin if stem_eq(berlin_pairs[k], high7_map[k])]
    berlin_disagree = [k for k in shared_berlin if k not in berlin_agree]
    verdict_a = (
        "PASS"
        if (len(shared_berlin) >= 10 and (len(berlin_disagree) / len(shared_berlin)) >= 0.80)
        else "FAIL"
    )

    # 3. Positive Control B: Held-out 318_0063_0064 (W. Buys, 7 Sept 1802, pos 7..364)
    hold = json.loads((HERE / "holdout_318_0063_0064.json").read_text(encoding="utf-8"))
    sep_codes = [base_canon(hold["cipher_groups"][i - 1]) for i in range(7, 365)]
    sep_words = hold["ministry_words"]

    distinct_vals = sorted(set(high7_map.values()))
    val_matches: dict[str, list[int]] = {
        v: [j for j, rw in enumerate(sep_words, 1) if stem_eq(v, rw)] for v in distinct_vals
    }
    val_in_ref: dict[str, bool] = {v: bool(val_matches[v]) for v in distinct_vals}

    def fast_lcs(seq_vals: list[str]) -> int:
        m = len(sep_words)
        dp = [0] * (m + 1)
        for dw in seq_vals:
            hits = val_matches[dw]
            if not hits:
                continue
            new_dp = dp[:]
            best_prev = 0
            prev_idx = 0
            for j in hits:
                while prev_idx < j:
                    if dp[prev_idx] > best_prev:
                        best_prev = dp[prev_idx]
                    prev_idx += 1
                if best_prev + 1 > new_dp[j]:
                    new_dp[j] = best_prev + 1
            dp = new_dp
        return max(dp) if dp else 0

    obs_codes_b = [c for c in sep_codes if c in high7_map]
    obs_seq_b = [high7_map[c] for c in obs_codes_b]
    n_dec_b = len(obs_seq_b)
    n_types_b = len(set(obs_codes_b))
    denom_b = max(1, n_dec_b)
    obs_lex_b = sum(1 for v in obs_seq_b if val_in_ref[v])
    obs_lex_rate_b = obs_lex_b / denom_b
    obs_lcs_b = fast_lcs(obs_seq_b)

    rng_b = random.Random(20260730)
    kl_b = sorted(high7_map)
    vl_b = [high7_map[k] for k in kl_b]
    shuf_lex_rates = []
    shuf_lcs = []
    for _ in range(1000):
        pv = vl_b[:]
        rng_b.shuffle(pv)
        sm = dict(zip(kl_b, pv))
        s_seq = [sm[c] for c in obs_codes_b]
        shuf_lex_rates.append(sum(1 for v in s_seq if val_in_ref[v]) / denom_b)
        shuf_lcs.append(fast_lcs(s_seq))

    mu_lex = sum(shuf_lex_rates) / len(shuf_lex_rates)
    sd_lex = (sum((x - mu_lex) ** 2 for x in shuf_lex_rates) / len(shuf_lex_rates)) ** 0.5
    z_lex = (obs_lex_rate_b - mu_lex) / max(1e-9, sd_lex) if n_dec_b > 0 else 0.0
    nge_lex = sum(1 for x in shuf_lex_rates if x >= obs_lex_rate_b)
    p_lex = (nge_lex + 1) / (len(shuf_lex_rates) + 1) if n_dec_b > 0 else 1.0

    mu_lcs = sum(shuf_lcs) / len(shuf_lcs)
    sd_lcs = (sum((x - mu_lcs) ** 2 for x in shuf_lcs) / len(shuf_lcs)) ** 0.5
    z_lcs = (obs_lcs_b - mu_lcs) / max(1e-9, sd_lcs) if n_dec_b > 0 else 0.0
    nge_lcs = sum(1 for x in shuf_lcs if x >= obs_lcs_b)
    p_lcs = (nge_lcs + 1) / (len(shuf_lcs) + 1) if n_dec_b > 0 else 1.0
    verdict_b = (
        "PASS"
        if (n_dec_b >= 20 and p_lcs <= 0.01 and z_lcs >= 5.0 and obs_lcs_b > max(shuf_lcs))
        else "FAIL"
    )

    # 4. Target Consistency Check C: Strictly Dutch 13-file 1782-1801 diplomatic corpus (segment-respecting bigrams)
    nl_diplomatic_sources = [
        ("targets/batavia1800/reading.md", "batavia_md"),
        ("targets/dedem1788/tx/R2121_clear.txt", "r2121"),
        ("targets/dedem1788/tx/R2122_reading.md", "md_section"),
        ("targets/dedem1788/tx/R2131_reading.md", "md_section"),
        ("targets/deswart1782/R1036_reading.md", "md_section"),
        ("targets/deswart1782/R1040_part2_reading.md", "r1040_md"),
        ("targets/rechteren1785/R1039_decipherment.txt", "rechteren"),
        ("targets/r1892/texts/p2_reading.md", "r1892_p2"),
        ("targets/r2242/texts/p1_reading.md", "md_section"),
        ("targets/r2242/texts/p3_p4_reading.md", "md_section"),
        ("targets/yvoy1797/reading_no22.txt", "braces"),
        ("targets/yvoy1797/reading_1799.txt", "braces"),
        ("targets/toulon1803/R1946_solution.txt", "r1946"),
    ]
    per_file_segs: dict[str, list[list[str]]] = {}
    for rel, mode in nl_diplomatic_sources:
        fp = ROOT / rel
        assert fp.exists(), f"Missing Dutch reference file {rel}"
        per_file_segs[rel] = extract_nl_segments(fp, mode)

    corpus_segs = [seg for rel, _ in nl_diplomatic_sources for seg in per_file_segs[rel]]
    corpus_words_len = sum(len(seg) for seg in corpus_segs)
    corpus_bigrams_len = sum(max(0, len(seg) - 1) for seg in corpus_segs)

    def build_lm(segs_list: list[list[str]]):
        u = Counter(w for seg in segs_list for w in seg)
        b = Counter(pair for seg in segs_list for pair in zip(seg[:-1], seg[1:]))
        nt = sum(u.values())
        vs = len(u) + 5000

        def score_pairs(pairs: list[tuple[str, str]]) -> float:
            s = 0.0
            for w1, w2 in pairs:
                u1, u2 = norm_nl(w1), norm_nl(w2)
                pu = (u[u2] + 0.5) / (nt + 0.5 * vs)
                p = (0.65 * (b[(u1, u2)] / u[u1]) + 0.35 * pu) if u[u1] > 0 else pu
                s += math.log(max(p, 1e-12))
            return s

        return score_pairs

    r2034_all = []
    for line in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            r2034_all.extend(cipher_to_canon(g) for g in s.split())
    r2034_body = [base_canon(g) for g in r2034_all[1:68]]
    r2034_high_toks = [c for c in r2034_body if c in high7_map]

    def classify_bigram_p(n_pairs: int, pval: float) -> str:
        if n_pairs == 0 or pval > 0.05:
            return "FAIL"
        if n_pairs < 5:
            return "INCONCLUSIVE"
        if pval <= 0.01:
            return "PASS"
        return "MARGINAL"

    def eval_bigram_perm(
        kmap: dict[str, str],
        segs_list: list[list[str]],
        seed: int,
        excluded_body_indices: set[int] | None = None,
    ) -> dict:
        excl = excluded_body_indices or set()
        scorer = build_lm(segs_list)
        pair_idxs = [
            i
            for i in range(len(r2034_body) - 1)
            if i not in excl and (i + 1) not in excl and r2034_body[i] in kmap and r2034_body[i + 1] in kmap
        ]
        pairs = [(kmap[r2034_body[i]], kmap[r2034_body[i + 1]]) for i in pair_idxs]
        obs = scorer(pairs)
        kl = sorted(kmap)
        vl = [kmap[k] for k in kl]
        rng = random.Random(seed)
        shufs = []
        for _ in range(1000):
            pv = vl[:]
            rng.shuffle(pv)
            sm = dict(zip(kl, pv))
            sp = [(sm[r2034_body[i]], sm[r2034_body[i + 1]]) for i in pair_idxs]
            shufs.append(scorer(sp))
        mu = sum(shufs) / len(shufs)
        sd = (sum((x - mu) ** 2 for x in shufs) / len(shufs)) ** 0.5
        nge = sum(1 for x in shufs if x >= obs)
        pval = (nge + 1) / (len(shufs) + 1) if pairs else 1.0
        zval = (obs - mu) / max(1e-9, sd) if pairs else 0.0
        return {
            "entries": len(kmap),
            "r2034_tokens": len(r2034_high_toks),
            "r2034_types": len(set(r2034_high_toks)),
            "bigrams": len(pairs),
            "score": round(obs, 3),
            "mean": round(mu, 3),
            "sd": round(sd, 3),
            "max": round(max(shufs), 3) if shufs else 0.0,
            "z": round(zval, 2),
            "p": round(pval, 4),
            "n_ge": nge,
            "verdict": classify_bigram_p(len(pairs), pval),
        }

    # [C1] Unsegmented: all 11 adjacent HIGH-decoded code-group pairs
    c_tok11 = eval_bigram_perm(high7_map, corpus_segs, 18030730)
    # [C2] Compound-segmented: 9 standalone HIGH word pairs (excluding R2034@58-59 = body indices 56-57 'ik en' inside [?gebruiken], plus R2034@51 = body index 49 'staat' inside [?Staats])
    c_word9 = eval_bigram_perm(high7_map, corpus_segs, 18030730, excluded_body_indices={49, 56, 57})

    # Leave-one-file-out worst p-value check across all 13 Dutch reference files for [C1] and [C2]
    loo_worst_p_11 = 0.0
    loo_worst_file_11 = ""
    loo_worst_p_9 = 0.0
    loo_worst_file_9 = ""
    for drop_rel, _ in nl_diplomatic_sources:
        sub_segs = [seg for rel, _ in nl_diplomatic_sources if rel != drop_rel for seg in per_file_segs[rel]]
        r11 = eval_bigram_perm(high7_map, sub_segs, 18030730)
        if r11["p"] > loo_worst_p_11:
            loo_worst_p_11 = r11["p"]
            loo_worst_file_11 = drop_rel
        r9 = eval_bigram_perm(high7_map, sub_segs, 18030730, excluded_body_indices={49, 56, 57})
        if r9["p"] > loo_worst_p_9:
            loo_worst_p_9 = r9["p"]
            loo_worst_file_9 = drop_rel

    # Check multi-group sequence occurrences in training table
    jan_rows = [r for r in rows if r["doc_id"] == "318_Buys_Jan1802"]
    n30_rows = [r for r in rows if r["doc_id"] == "317_N30_Aug1801"]
    gebruik_hits = [
        jan_rows[i]["pos"]
        for i in range(len(jan_rows) - 2)
        if [jan_rows[i]["code"], jan_rows[i + 1]["code"], jan_rows[i + 2]["code"]] == ["519~", "924+", "304~"]
        and "gebruik" in jan_rows[i]["note"].lower()
    ]
    staats_hits = [
        n30_rows[i]["pos"]
        for i in range(len(n30_rows) - 1)
        if [n30_rows[i]["code"], n30_rows[i + 1]["code"]] == ["907^", "222="]
        and high7_map.get("907^") == "staat"
    ]
    assert gebruik_hits == [44] and staats_hits == [600]

    overall_pass = bool(high7_map) and verdict_a == "PASS" and verdict_b == "PASS"

    lines = [
        "=== CROISET ITEM 34313 (ST PETERSBURG 1801-1803) VERIFICATION REPORT ===",
        f"Training corpus (7 St Petersburg dispatches, 0 R2034, 0 Sep1802): {len(rows)} cipher groups",
        f"Multi-dispatch HIGH lexical stem agreement (raw): {multi_doc_ok}/{multi_doc_tot} ({100*multi_doc_ok/max(1,multi_doc_tot):.1f}%)",
        f"Discordant HIGH codes excluded ({len(discordant_codes)}): {', '.join(discordant_codes)}",
        f"Retained conflict-free 7-dispatch HIGH lexical codebook: {len(high7_map)} base+mark entries (100.0% internal stem agreement)",
        "",
        "--- Negative Control A: Berlin 1801 (R1944/R1946) Key Mismatch ---",
        f"Shared marked codes between Berlin R1944/R1946 and St Petersburg HIGH key: {len(shared_berlin)}",
        f"Agreeing values: {len(berlin_agree)}/{len(shared_berlin)} ({100*len(berlin_agree)/max(1,len(shared_berlin)):.1f}%; only {berlin_agree}) | Disagreeing: {len(berlin_disagree)}/{len(shared_berlin)} ({100*len(berlin_disagree)/max(1,len(shared_berlin)):.1f}%) -> {verdict_a} (DIFFERENT KEY)",
        "",
        "--- Positive Control B (Primary): Zero-Leakage Transfer to Held-Out 318_0063-0064 (W. Buys, 7 Sept 1802) ---",
        f"Decoded HIGH tokens in active body (pos 7..364): {n_dec_b} tokens ({n_types_b} distinct types)",
        f"[B1] Unordered lexical presence in contemporary Ministry decipherment: {obs_lex_b}/{n_dec_b} ({100*obs_lex_rate_b:.1f}%) vs 1,000 shuffled keys {100*mu_lex:.2f}% ± {100*sd_lex:.2f}% (max {100*max(shuf_lex_rates):.1f}%), z = +{z_lex:.2f}, p = {p_lex:.4f}",
        f"[B2] Monotonic left-to-right word-order LCS: {obs_lcs_b}/{n_dec_b} ({100*obs_lcs_b/denom_b:.1f}%) vs 1,000 shuffled keys {mu_lcs:.2f} ± {sd_lcs:.2f} (max {max(shuf_lcs)}), z = +{z_lcs:.2f}, p = {p_lcs:.4f} ({nge_lcs}/1000 >= obs) -> {verdict_b}",
        "",
        "--- Target Consistency Check C: Cold Evaluation of 7-Dispatch HIGH Key on DECODE R2034[2..68] ---",
        f"Strictly Dutch 13-file 1782-1801 diplomatic corpus (segment-respecting, no cross-gap or cross-file bigrams): {len(corpus_segs)} segments, {corpus_words_len} words, {corpus_bigrams_len} bigrams",
        f"R2034 HIGH code-group coverage: {c_tok11['r2034_tokens']}/67 tokens ({c_tok11['r2034_types']} distinct types; 24/63 standalone whole-word slots under compound segmentation)",
        f"[C1] All {c_tok11['bigrams']} adjacent HIGH code-group pairs: LL = {c_tok11['score']:.3f} vs {c_tok11['mean']:.3f} ± {c_tok11['sd']:.3f} (max {c_tok11['max']:.3f}), z = +{c_tok11['z']:.2f}, p = {c_tok11['p']:.4f} ({c_tok11['n_ge']}/1000 >= obs; LOO worst p = {loo_worst_p_11:.4f} dropping {loo_worst_file_11}) -> {c_tok11['verdict']}",
        f"[C2] {c_word9['bigrams']} standalone HIGH word pairs (excluding R2034@58-59 'ik en' inside compound [?gebruiken]): LL = {c_word9['score']:.3f} vs {c_word9['mean']:.3f} ± {c_word9['sd']:.3f} (max {c_word9['max']:.3f}), z = +{c_word9['z']:.2f}, p = {c_word9['p']:.4f} ({c_word9['n_ge']}/1000 >= obs; LOO worst p = {loo_worst_p_9:.4f} dropping {loo_worst_file_9}) -> {c_word9['verdict']}",
        f"Unlocked-span sequence parallels noted for [?...] proposals: 519~ 924+ 304~ at 318_Buys_Jan1802@{gebruik_hits[0]} (span note containing 'gebruik'); 907^ 222= at 317_N30_Aug1801@{staats_hits[0]}-{staats_hits[0]+1} (907^='staat' immediately followed by 222=)",
        f"OVERALL VERDICT (Controls A & B required): {'PASS' if overall_pass else 'FAIL'}",
    ]
    out_str = "\n".join(lines)
    print(out_str)
    return {
        "report": out_str + "\n",
        "overall_pass": overall_pass,
        "verdict_a": verdict_a,
        "verdict_b": verdict_b,
        "n_dec_b": n_dec_b,
        "n_types_b": n_types_b,
        "obs_lcs_b": obs_lcs_b,
        "mu_lcs": round(mu_lcs, 2),
        "sd_lcs": round(sd_lcs, 2),
        "max_lcs": max(shuf_lcs),
        "z_lcs": round(z_lcs, 2),
        "p_lcs": round(p_lcs, 4),
        "obs_lex_b": obs_lex_b,
        "obs_lex_pct": round(100 * obs_lex_rate_b, 1),
        "mu_lex_pct": round(100 * mu_lex, 2),
        "sd_lex_pct": round(100 * sd_lex, 2),
        "z_lex": round(z_lex, 2),
        "c_tok11": c_tok11,
        "c_word9": c_word9,
        "loo_worst_p_11": loo_worst_p_11,
        "loo_worst_p_9": loo_worst_p_9,
        "berlin_shared": len(shared_berlin),
        "berlin_disagree": len(berlin_disagree),
        "multi_doc_ok": multi_doc_ok,
        "multi_doc_tot": multi_doc_tot,
        "n_discordant": len(discordant_codes),
        "high7_len": len(high7_map),
        "corpus_segs_len": len(corpus_segs),
        "corpus_words_len": corpus_words_len,
        "corpus_bigrams_len": corpus_bigrams_len,
    }


if __name__ == "__main__":
    result = main()
    if not result["overall_pass"]:
        sys.exit(1)
