#!/usr/bin/env python3
"""
Self-contained verification suite for dedem1799 (DECODE R1895, No. XVIII, 10 July 1799)
and the 7-dispatch Dutch Croiset-style corpus in NL-HaNA 2.01.08 inv. 346 (1798-1800).

Verifies with executable assertions from committed repository files alone:
  1. Exact code-group counts, Prima vs. Duplicaat collation on R1895 (385 groups,
     385/385 series-mark agreement, 4 scribal digit variants), exact 385/385 identity
     between R1895_alignment.tsv and both raw witness transcriptions, and exact
     line-by-line reproduction of R1895_decryption.md from R1895_transcription.txt +
     key_constantinople_1799.tsv.
  2. 7-dispatch corpus counts (1,260 numeric groups + 7 pause dashes = 1,267 stream
     tokens: 1,163 active body + 83 NULL + 14 CTRL), 636 master rows (584 HIGH,
     45 PROB, 7 CTRL = 629 lexical/syllabic + 7 controls), zero HIGH conflicts, and
     exact numeric deltas + values on 12 column-stride homophone pairs (+75/+76/+150).
  3. Cross-dispatch table transfer of key_siblings_6_only.tsv (492 entries compiled
     from the 6 sibling dispatches D1, D3-D7 without R1895 rows) onto raw
     R1895_transcription.txt, checking both direct label agreement against final
     R1895 labels and monotonic exact-morpheme character alignment against a
     1,000-shuffle null distribution (enforced by executable z and p thresholds).
  4. Cross-dispatch annotation consistency across all 7 harmonized dispatches
     (separating the 185 multi-dispatch codes = 183 HIGH + 2 PROB [705=, 950~] from
     the 444 single-dispatch codes = 401 HIGH + 43 PROB), plus full 636/636 master-key
     value, confidence, count, and Prima-restoration verification against the corpus.
"""
import csv
import math
import pathlib
import random
import re
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent


def read_group_tokens(path):
    toks = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks


def read_tsv(path):
    with path.open(encoding="utf-8") as fh:
        clean_lines = [ln for ln in fh if not ln.startswith("#")]
    return list(csv.DictReader(clean_lines, delimiter="\t", quoting=csv.QUOTE_NONE))


def norm_nl(s):
    return (
        re.sub(r"[^a-zA-ZÀ-ÿ]", "", s)
        .lower()
        .replace("y", "ij")
        .replace("é", "e")
        .replace("ë", "e")
    )


def monotonic_exact_chars(decoded_pieces, target_str):
    """Maximum total length of non-overlapping exact matches (len >= 2) in monotonic cipher & plaintext order."""
    m_len = len(target_str)
    dp = [0] * (m_len + 1)
    for piece in decoded_pieces:
        plen = len(piece)
        if plen < 2:
            continue
        positions = []
        start = 0
        while True:
            pos = target_str.find(piece, start)
            if pos == -1:
                break
            positions.append(pos)
            start = pos + 1
        if not positions:
            continue
        new_dp = dp[:]
        for pos in positions:
            cand = dp[pos] + plen
            if cand > new_dp[pos + plen]:
                new_dp[pos + plen] = cand
        best = 0
        for j in range(m_len + 1):
            if new_dp[j] > best:
                best = new_dp[j]
            else:
                new_dp[j] = best
        dp = new_dp
    return dp[m_len]


def main():
    report = []

    def log(msg=""):
        print(msg)
        report.append(msg)

    log("=== 1. DECODE R1895 (No. XVIII) Dual-Exemplar Collation & Mechanical Decode Check ===")
    dup_toks = read_group_tokens(HERE / "R1895_transcription.txt")
    pri_toks = read_group_tokens(HERE / "R1895_prima_transcription.txt")
    r18_align = read_tsv(HERE / "R1895_alignment.tsv")
    key_rows = read_tsv(HERE / "key_constantinople_1799.tsv")
    master_map = {r["code"]: r["value"] for r in key_rows}

    assert len(dup_toks) == 385 and len(pri_toks) == 385
    assert len(set(dup_toks)) == 281 and len(set(pri_toks)) == 282
    assert len(r18_align) == 387

    r18_non_dash = [r for r in r18_align if r["kind"] != "DASH"]
    r18_dashes = [(int(r["pos"]), r["duplicaat_code"]) for r in r18_align if r["kind"] == "DASH"]
    assert len(r18_non_dash) == 385
    assert [r["duplicaat_code"] for r in r18_non_dash] == dup_toks
    assert [r["prima_code"] for r in r18_non_dash] == pri_toks
    assert [int(r["group_idx"]) for r in r18_non_dash] == list(range(1, 386))
    assert r18_dashes == [(196, "--"), (346, "--")]

    diffs = [(i + 1, d, p) for i, (d, p) in enumerate(zip(dup_toks, pri_toks)) if d != p]
    mark_diffs = [
        (i + 1, d, p)
        for i, (d, p) in enumerate(zip(dup_toks, pri_toks))
        if (d[-1] if d[-1] in '=~x"' else "") != (p[-1] if p[-1] in '=~x"' else "")
    ]
    assert len(mark_diffs) == 0
    assert diffs == [(61, '337"', '537"'), (246, "605x", "608x"), (269, "401x", "40x"), (309, '44"', '14"')]

    # Verify R1895_decryption.md is the exact unedited line-by-line mechanical lookup of R1895_transcription.txt
    cipher_lines = [
        ln.strip().split()
        for ln in (HERE / "R1895_transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    dec_lines = [
        ln.strip()
        for ln in (HERE / "R1895_decryption.md").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    assert len(cipher_lines) == 34 and len(dec_lines) == 34
    expected_dec_lines = []
    grp_counter = 0
    in_body = False
    for line_toks in cipher_lines:
        out = []
        for tok in line_toks:
            grp_counter += 1
            if tok == "432=" and grp_counter == 8:
                in_body = True
                out.append("<begin>")
            elif tok == "257x" and grp_counter == 379:
                out.append("<end>")
                in_body = False
            elif not in_body:
                out.append("[null]")
            elif grp_counter in (195, 344):
                # R1895_decryption.md places the two manuscript pause dashes after groups 195 and 344
                out.append(master_map.get(tok, f"[{tok}]"))
                out.append("—")
            else:
                out.append(master_map.get(tok, f"[{tok}]"))
        expected_dec_lines.append(" ".join(out))
    assert dec_lines == expected_dec_lines, "R1895_decryption.md diverges from literal key lookup"

    log(f"Duplicaat (DECODE R1895): {len(dup_toks)} code groups across 34 lines (166 + 190 + 29), {len(set(dup_toks))} distinct types")
    log(f"Prima (Exh. 17 Aug 1799): {len(pri_toks)} code groups across 33 lines, {len(set(pri_toks))} distinct types")
    log("R1895_alignment.tsv match vs raw Duplicaat & Prima transcriptions: 385/385 groups + 2 dashes (@stream 196, 346)")
    log("R1895_decryption.md match vs literal key lookup on R1895_transcription.txt: 34/34 cipher lines exact")
    log(f"Series-mark agreement across all 385 groups: 385/385 (100.0%)")
    log(f"Scribal digit differences (1-based group_idx): {len(diffs)} -> {diffs}")

    log("\n=== 2. 7-Dispatch Alignment & Master Codebook Audit ===")
    align_rows = read_tsv(HERE / "inv346_dutch_alignments.tsv")
    assert len(align_rows) == 1267
    kind_counts = Counter(r["kind"] for r in align_rows)
    num_groups = len(align_rows) - kind_counts["DASH"]
    active_groups = num_groups - kind_counts["NULL"] - kind_counts["CTRL"]
    assert num_groups == 1260 and kind_counts["DASH"] == 7
    assert kind_counts["NULL"] == 83 and kind_counts["CTRL"] == 14 and active_groups == 1163
    assert len(key_rows) == 636

    # Confirm R1895 slice in inv346_dutch_alignments.tsv matches R1895_alignment.tsv
    r18_corpus = [r for r in align_rows if r["doc_id"] == "R1895"]
    assert len(r18_corpus) == 387
    assert [(r["code"], r["value"], r["kind"], r["confidence"]) for r in r18_corpus] == [
        (r["canon_code"], r["value"], r["kind"], r["confidence"]) for r in r18_align
    ]

    by_code = defaultdict(list)
    for r in align_rows:
        if r["kind"] in ("NULL", "DASH"):
            continue
        by_code[r["code"]].append(r)

    high_conflicts = []
    prob_multi = []
    for code, rl in sorted(by_code.items()):
        vals = {norm_nl(r["value"]) for r in rl}
        if len(vals) > 1:
            prob_multi.append(code)
            if any(r["confidence"] == "HIGH" for r in rl):
                high_conflicts.append(code)
    assert len(high_conflicts) == 0
    assert prob_multi == ["723~", "950~"]

    conf_counts = Counter(r["confidence"] for r in key_rows)
    assert conf_counts["HIGH"] == 584 and conf_counts["PROB"] == 45 and conf_counts["CTRL"] == 7

    # Verify every single row & column of key_constantinople_1799.tsv (636/636) against inv346_dutch_alignments.tsv
    # without stripping '/' or ignoring mark, num, kind, count, or attestations.
    assert set(master_map.keys()) == set(by_code.keys()), "Master key code set != aligned corpus code set"
    mark_order = {"unmarked": 0, "=": 1, "~": 2, "x": 3, '"': 4}
    expected_sort_keys = []
    for kr in key_rows:
        code = kr["code"]
        occ = by_code[code]
        exp_mark = code[-1] if code[-1] in '=~x"' else "unmarked"
        exp_num = int(code[:-1] if exp_mark != "unmarked" else code)
        expected_sort_keys.append((mark_order[exp_mark], exp_num))
        assert kr["mark"] == exp_mark and kr["num"] == str(exp_num), f"Mark/num mismatch on {code}: {kr}"
        assert kr["count"] == str(len(occ)), f"Count mismatch on {code}: {kr['count']} vs {len(occ)}"
        exp_atts = "; ".join(f"{r['doc_id']}@{r['pos']}:{r['word_context']}" for r in occ[:12])
        if len(occ) > 12:
            exp_atts += f"; ... (+{len(occ) - 12} more)"
        assert kr["attestations"] == exp_atts, f"Attestation mismatch on {code}: {kr['attestations']} vs {exp_atts}"

        occ_norm_vals = {norm_nl(r["value"]) for r in occ}
        occ_confs = {r["confidence"] for r in occ}
        exp_kind = Counter(r["kind"] for r in occ).most_common(1)[0][0]
        if len(occ_norm_vals) > 1:
            exp_kind = "SYLL"
            exp_conf = "PROB"
            assert "/" in kr["value"], f"Multi-value PROB code {code} missing '/' delimiter: {kr['value']}"
            key_parts = kr["value"].split("/")
            assert all(key_parts) and {norm_nl(p) for p in key_parts} == occ_norm_vals, (
                f"Multi-value PROB mismatch on {code}: {kr['value']} vs {occ_norm_vals}"
            )
            assert occ_confs == {"PROB"}, f"Multi-value PROB occurrence confidence mismatch on {code}: {occ_confs}"
        else:
            exp_val = Counter(r["value"] for r in occ).most_common(1)[0][0]
            assert "/" not in kr["value"], f"Unexpected '/' in single-value entry {code}: {kr['value']}"
            assert kr["value"] == exp_val, f"Exact value mismatch on {code}: {kr['value']} vs {exp_val}"
            if exp_kind == "CTRL":
                exp_conf = "CTRL"
                assert kr["value"] in ("<begin>", "<end>") and occ_confs == {"CTRL"}
            elif "HIGH" in occ_confs:
                exp_conf = "HIGH"
            else:
                exp_conf = "PROB"
        assert kr["kind"] == exp_kind, f"Kind mismatch on {code}: {kr['kind']} vs {exp_kind}"
        assert kr["confidence"] == exp_conf, f"Confidence mismatch on {code}: {kr['confidence']} vs {exp_conf}"

    assert expected_sort_keys == sorted(expected_sort_keys), "Master key rows are not in canonical (mark, num) order"

    # Verify Prima witness restorations by exact literal value (not slash-stripping norm_nl) and R1895 body breakdown
    assert master_map['537"'] == "worden" and master_map["608x"] == "u"
    key_conf = {r["code"]: r["confidence"] for r in key_rows}
    r18_body = [r for r in r18_align if r["kind"] not in ("NULL", "CTRL", "DASH")]
    raw_conf = Counter(key_conf.get(r["duplicaat_code"], "UNKEYED") for r in r18_body)
    can_conf = Counter(key_conf.get(r["canon_code"], "UNKEYED") for r in r18_body)
    assert raw_conf["HIGH"] == 361 and raw_conf["PROB"] == 7 and raw_conf["UNKEYED"] == 2
    assert can_conf["HIGH"] == 362 and can_conf["PROB"] == 8 and can_conf["UNKEYED"] == 0

    # Verify +75 / +76 / +150 column homophone strides (both numeric offset d and value equality)
    stride_pairs = [
        ("39~", "114~", 75),
        ("63~", "138~", 75),
        ("66~", "141~", 75),
        ("801~", "877~", 76),
        ("207~", "357~", 150),
        ("27x", "103x", 76),
        ("86x", "162x", 76),
        ("197x", "273x", 76),
        ("740x", "816x", 76),
        ("897x", "973x", 76),
        ('615"', '690"', 75),
        ('631"', '706"', 75),
    ]
    for c1, c2, d in stride_pairs:
        assert c1[-1] in '=~x"' and c1[-1] == c2[-1], f"Series mismatch {c1} vs {c2}"
        assert int(c2[:-1]) - int(c1[:-1]) == d, f"Numeric stride mismatch {c1} -> {c2} (expected +{d})"
        assert norm_nl(master_map[c1]) == norm_nl(master_map[c2]), f"Value mismatch {c1} vs {c2}"

    log(
        f"7-dispatch stream tokens: {len(align_rows)} ({num_groups} numeric groups + {kind_counts['DASH']} dashes = "
        f"{active_groups} active body + {kind_counts['NULL']} NULL + {kind_counts['CTRL']} CTRL)"
    )
    log(
        f"Master codebook rows (key_constantinople_1799.tsv): {len(key_rows)}/636 verified against corpus "
        f"({conf_counts['HIGH'] + conf_counts['PROB']} lexical/syllabic = {conf_counts['HIGH']} HIGH + {conf_counts['PROB']} PROB, "
        f"plus {conf_counts['CTRL']} CTRL; R1895 body raw Duplicaat = 361 HIGH + 7 PROB + 2 unkeyed, canonical = 362 HIGH + 8 PROB)"
    )
    log(f"HIGH-confidence conflicts across 1,267 stream tokens: {len(high_conflicts)} (0); multi-context PROB codes: {prob_multi}")
    log(f"Verified {len(stride_pairs)} homophone pairs across ~, x, and \" series for exact numeric stride (+75/+76/+150) and value.")

    log("\n=== 3. 6-Sibling Key (D1, D3-D7) -> Raw DECODE R1895 Transfer & 1,000-Shuffle Test ===")
    sib_rows = read_tsv(HERE / "key_siblings_6_only.tsv")
    sib_lex = {r["code"]: norm_nl(r["value"]) for r in sib_rows if r["kind"] != "CTRL"}
    sib_ctrl = {r["code"]: r["value"] for r in sib_rows if r["kind"] == "CTRL"}
    assert len(sib_rows) == 492 and len(sib_lex) == 485 and len(sib_ctrl) == 7
    assert sib_ctrl.get("432=") == "<begin>" and sib_ctrl.get("257x") == "<end>"

    i_start = dup_toks.index("432=") + 1
    i_end = dup_toks.index("257x")
    r1895_body_dup = dup_toks[i_start:i_end]
    r1895_body_align = [r for r in r18_align if r["kind"] not in ("NULL", "CTRL", "DASH")]
    assert len(r1895_body_dup) == 370 and len(r1895_body_align) == 370

    cov_raw = [r for r in r1895_body_align if r["duplicaat_code"] in sib_lex]
    exact_raw = sum(1 for r in cov_raw if sib_lex[r["duplicaat_code"]] == norm_nl(r["value"]))
    cov_canon = [r for r in r1895_body_align if r["canon_code"] in sib_lex]
    exact_canon = sum(1 for r in cov_canon if sib_lex[r["canon_code"]] == norm_nl(r["value"]))
    assert len(cov_raw) == 202 and len(cov_canon) == 203

    contemp_lines = [
        ln.strip()
        for idx, ln in enumerate((HERE / "R1895_contemporary.txt").read_text(encoding="utf-8").splitlines(), 1)
        if idx >= 8 and ln.strip() and not ln.strip().startswith("#")
    ]
    contemp_body = " ".join(contemp_lines).split("Ten gevolge")[0].strip()
    target_norm = norm_nl(contemp_body)

    lex_codes = sorted(sib_lex.keys())
    lex_vals = [sib_lex[c] for c in lex_codes]
    true_pieces = [sib_lex[t] for t in r1895_body_dup if t in sib_lex]
    total_2plus = sum(len(p) for p in true_pieces if len(p) >= 2)
    true_score = monotonic_exact_chars(true_pieces, target_norm)

    rng = random.Random(20261204)
    null_scores = []
    for _ in range(1000):
        shuf = lex_vals[:]
        rng.shuffle(shuf)
        shuf_map = dict(zip(lex_codes, shuf))
        sp = [shuf_map[t] for t in r1895_body_dup if t in shuf_map]
        null_scores.append(monotonic_exact_chars(sp, target_norm))

    mu = sum(null_scores) / len(null_scores)
    sd = math.sqrt(sum((x - mu) ** 2 for x in null_scores) / len(null_scores))
    z = (true_score - mu) / sd
    emp_p = (sum(1 for x in null_scores if x >= true_score) + 1) / (len(null_scores) + 1)

    # Executable pass thresholds (a value-shuffled key fails these assertions and cannot print PASS)
    assert len(true_pieces) >= 190 and exact_raw == 182 and exact_canon == 183, (
        f"Direct label check failed: exact_raw={exact_raw}/202, exact_canon={exact_canon}/203"
    )
    assert true_score >= 450 and z >= 20.0 and emp_p <= 0.002, (
        f"Permutation test failed: score={true_score}, z={z:.2f}, p={emp_p:.6f}"
    )

    log("Note: all 7 inv. 346 cipher/decipherment pairs were located before alignment; this tests cross-dispatch table transfer, not a blind pre-registered prediction.")
    log(f"6-sibling codebook (compiled from D1, D3-D7): {len(sib_rows)} entries ({len(sib_lex)} lexical/syllabic + {len(sib_ctrl)} controls)")
    log(f"Automatic framing via sibling controls 432=..257x: {len(r1895_body_dup)} active body code groups")
    log(
        f"Direct label match vs final R1895 alignment: {exact_raw}/{len(cov_raw)} ({100*exact_raw/len(cov_raw):.1f}%) on raw Duplicaat "
        f"[coverage {len(cov_raw)}/{len(r1895_body_dup)} = {100*len(cov_raw)/len(r1895_body_dup):.1f}%]; "
        f"{exact_canon}/{len(cov_canon)} ({100*exact_canon/len(cov_canon):.1f}%) on canonical R1895 "
        f"[coverage {len(cov_canon)}/{len(r1895_body_dup)} = {100*len(cov_canon)/len(r1895_body_dup):.1f}%]"
    )
    log(
        f"Monotonic exact-morpheme chars (pieces len >= 2): {true_score}/{total_2plus} ({100*true_score/total_2plus:.1f}% of covered len>=2 chars; "
        f"{100*true_score/len(target_norm):.1f}% of {len(target_norm)} normalized letters in R1895_contemporary.txt)"
    )
    log(f"Null distribution (1,000 value-shuffled keys): mean = {mu:.2f}, SD = {sd:.2f}, max = {max(null_scores)}")
    log(f"Permutation result: z = +{z:.2f}, empirical p = {emp_p:.6f} (PASS: z >= 20.0, p <= 0.002)")

    log("\n=== 4. 7-Dispatch Harmonized Annotation Consistency Audit ===")
    by_doc = defaultdict(list)
    code_docs = defaultdict(set)
    for r in align_rows:
        if r["kind"] not in ("NULL", "CTRL", "DASH"):
            by_doc[r["doc_id"]].append(r)
            code_docs[r["code"]].add(r["doc_id"])

    multi_codes = {c for c, ds in code_docs.items() if len(ds) >= 2}
    single_codes = {c for c, ds in code_docs.items() if len(ds) == 1}
    multi_prob_codes = sorted(c for c in multi_codes if key_conf[c] == "PROB")
    multi_high = sum(1 for c in multi_codes if key_conf[c] == "HIGH")
    multi_prob = len(multi_prob_codes)
    single_high = sum(1 for c in single_codes if key_conf[c] == "HIGH")
    single_prob = sum(1 for c in single_codes if key_conf[c] == "PROB")
    assert multi_high == 183 and multi_prob == 2 and multi_prob_codes == ["705=", "950~"]
    assert single_high == 401 and single_prob == 43

    log(
        f"Lexical/syllabic codebook support: {len(multi_codes)} multi-dispatch codes ({multi_high} HIGH + {multi_prob} PROB: {', '.join(multi_prob_codes)}) "
        f"and {len(single_codes)} single-dispatch codes ({single_high} HIGH + {single_prob} PROB)"
    )

    total_cov_occ = 0
    total_high_occ = 0
    total_high_agree = 0
    for doc_id in ["D1_1798", "R1895", "D3_N21", "D4_N25", "D5_N29", "D6_N30", "D7_N32"]:
        other_vals = defaultdict(set)
        for other_id, rows in by_doc.items():
            if other_id == doc_id:
                continue
            for r in rows:
                other_vals[r["code"]].add(norm_nl(r["value"]))
        test_rows = by_doc[doc_id]
        covered = [r for r in test_rows if r["code"] in other_vals]
        exact_all = sum(1 for r in covered if other_vals[r["code"]] == {norm_nl(r["value"])})
        cov_high = [r for r in covered if key_conf[r["code"]] == "HIGH"]
        exact_high = sum(1 for r in cov_high if other_vals[r["code"]] == {norm_nl(r["value"])})
        assert exact_high == len(cov_high)
        total_cov_occ += len(covered)
        total_high_occ += len(cov_high)
        total_high_agree += exact_high
        log(
            f"  {doc_id:8s} ({len(test_rows):3d} body groups): multi-dispatch covered = {len(covered):3d}/{len(test_rows):3d} "
            f"({100*len(covered)/len(test_rows):5.1f}%), all-code exact = {exact_all:3d}/{len(covered):3d}, "
            f"HIGH exact = {exact_high:3d}/{len(cov_high):3d} (100.0%)"
        )
    assert total_cov_occ == 681 and total_high_occ == 677
    log(
        f"Total covered multi-dispatch occurrences: {total_cov_occ} across {len(multi_codes)} multi-dispatch codes "
        f"(HIGH consistency: {total_high_agree}/{total_high_occ} = 100.0%; {len(single_codes)} single-dispatch codes have no cross-dispatch test)."
    )

    (HERE / "validation_dedem1799.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    log("\nWrote validation_dedem1799.txt — ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
