#!/usr/bin/env python3
"""Zero-gloss held-out evaluation of key.tsv updates on duplicate pages (087-092 vs 069-075).

Evaluates key changes (updated key.tsv vs baseline_key.tsv) WITHOUT referencing
any chancery gloss on either side of the duplicate pair, across three strict folds:
  - Fold 1: Hold out 087-092 (train key changes ONLY on codes attested in 069-075 + 077,096-110).
  - Fold 2: Hold out 069-075 (train key changes ONLY on codes attested in 087-092 + 077,096-110).
  - Fold 3: Hold out BOTH 069-075 AND 087-092 (train key changes ONLY on codes attested in
            independent non-duplicate pages 077, 096-110).

Metrics (100% gloss-free):
  1. Cross-duplicate character agreement: 1 - edit_distance(copy1, copy2) / max_len
     across all 12 aligned parallel passages between 069-075 and 087-092 (both raw
     and period-spelling-normalized). True key fixes make independently enciphered
     duplicates converge; spurious/overfit key fixes make them diverge.
  2. Exact shared-word overlap (Jaccard / shared word count) across the 12 aligned passages.
  3. Held-out unvalued-token ([n]) reduction and held-out hole reduction on the held-out set.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SET1 = {"069", "071", "074", "075"}
SET2 = {"087", "088", "089", "090", "091", "092"}
INDEP = {"077", "096", "098", "099", "101", "102", "104", "105", "108", "110"}

# 12 aligned parallel duplicate passages (Set 1 run indices <-> Set 2 run indices)
# Where Set 1 or Set 2 carries extra prefix/suffix text outside the shared overlap,
# we align the exact shared token spans (by token index slice) so the comparison
# measures true plaintext convergence on the exact shared passage.
ALIGNED_PASSAGES = [
    ("069|11 <-> 087|10 (conference)", [(0, 0, None)], [(18, 25, None)]),
    ("071|1 <-> 089|1 (feltherren)", [(2, 26, None)], [(55, 0, None), (56, 0, None)]),
    ("071|5 <-> 089|2-3 (wälling/onda ord)", [(3, 0, None)], [(57, 0, None), (58, 0, None)]),
    ("071|13 <-> 089|10-11 (annorlunda)", [(4, 0, None)], [(62, 0, None), (63, 0, None), (64, 0, None)]),
    ("071|15 <-> 089|12 (försäkrat hade)", [(5, 13, None)], [(65, 0, None)]),
    ("071|19 <-> 089|16 (sönderrifwit)", [(6, 0, None)], [(66, 0, None), (67, 0, None)]),
    ("074|6-8 <-> 091|H19-22 (unnerdånighet/order)", [(7, 13, None), (8, 0, None)], [(122, 0, None), (123, 0, None), (124, 0, None), (125, 0, None), (126, 0, None)]),
    ("074|18 <-> 092|3-5 (rakoci/communicerade)", [(9, 0, None)], [(127, 0, None), (128, 0, None), (129, 0, None)]),
    ("074|22-075|1 <-> 092|6-7 (wåldh/cozakerna)", [(10, 0, None), (11, 5, None)], [(130, 0, None), (131, 0, None)]),
    ("075|3 <-> 092|8-11 (förbitterhet/campid)", [(12, 6, None)], [(132, 0, None), (133, 0, None), (134, 0, None)]),
    ("075|11 <-> 092|15 (chamen i fält)", [(13, 0, None)], [(135, 0, 45)]),
    ("075|12 <-> 092|17-18 (allaredo/niester)", [(14, 0, None)], [(136, 0, None), (137, 0, None), (138, 0, None)]),
]


def resolve_baseline_path(name):
    for rel in [os.path.join(HERE, f"baseline_{name}"), os.path.join(ROOT, "orig", name)]:
        if os.path.exists(rel):
            return rel
    raise FileNotFoundError(f"Could not locate baseline {name}")


def load_key(path):
    key = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code"):
            continue
        c, v = line.split("\t")
        key[int(c)] = v
    return key


def tok_code(tok):
    d = re.sub(r"[^0-9]", "", tok)
    return int(d) if d else None


def dec_tok(tok, key):
    t = tok.strip()
    if t == "m":
        return "m"
    d = re.sub(r"[^0-9]", "", t)
    if not d:
        return "_"
    v = key.get(int(d))
    if v is None:
        return f"[{d}]"
    if v == "NULL":
        return ""
    return v


def levenshtein(a, b):
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def norm_period(s):
    """Apply only standard 17th-century Swedish spelling equivalences documented in reading.txt."""
    s = s.lower()
    s = s.replace("j", "i").replace("y", "i")
    s = s.replace("w", "v").replace("u", "v")
    s = s.replace("ä", "e").replace("c", "k")
    return s


def build_fold_key(orig_key, new_key, trans, meta, train_pages):
    """Enable a key change ONLY if its code appears in train_pages (zero held-out leakage)."""
    seen_in_train = set()
    for (p, _), toks in zip(meta, trans):
        if p in train_pages:
            for t in toks:
                c = tok_code(t)
                if c is not None:
                    seen_in_train.add(c)
    fold_key = dict(orig_key)
    enabled = []
    excluded = []
    for c, v in sorted(new_key.items()):
        if orig_key.get(c) != v:
            if c in seen_in_train:
                fold_key[c] = v
                enabled.append(c)
            else:
                excluded.append(c)
    return fold_key, enabled, excluded


def decode_span(trans, specs, key):
    out = []
    for ridx, start, end in specs:
        toks = trans[ridx][start:end]
        out.append("".join(dec_tok(t, key) for t in toks))
    return "".join(out)


def count_unvalued(trans, meta, pages, key):
    n = 0
    for (p, _), toks in zip(meta, trans):
        if p in pages:
            for t in toks:
                c = tok_code(t)
                if c is not None and c not in key:
                    n += 1
    return n


def count_heldout_holes(orig_rd, new_rd, orig_trans, new_trans, fold_key, new_key, pages):
    """Count exact baseline holes vs held-out holes using fold_key (conservative: a run uses new_rd
    only if fold_key produces the exact same decoded string on that run as new_key)."""
    base_words = base_holes = 0
    fold_words = fold_holes = 0
    resolved_runs = 0
    for i, ((p, r, ow), (_, _, nw)) in enumerate(zip(orig_rd, new_rd)):
        if p not in pages:
            continue
        for w in ow.split():
            if w.startswith("="):
                continue
            base_words += 1
            if w.startswith("*"):
                base_holes += 1
        s_fold = "".join(dec_tok(t, fold_key) for t in new_trans[i])
        s_full = "".join(dec_tok(t, new_key) for t in new_trans[i])
        if s_fold == s_full:
            resolved_runs += 1
            for w in nw.split():
                if w.startswith("="):
                    continue
                fold_words += 1
                if w.startswith("*"):
                    fold_holes += 1
        else:
            # Conservative fallback: if any code in this run was excluded from fold_key, keep orig hole count
            for w in ow.split():
                if w.startswith("="):
                    continue
                fold_words += 1
                if w.startswith("*"):
                    fold_holes += 1
    return base_words, base_holes, fold_words, fold_holes, resolved_runs


def eval_passages(trans, key):
    raw_sims = []
    norm_sims = []
    tot_ed_raw = tot_len_raw = 0
    tot_ed_norm = tot_len_norm = 0
    per_passage = []
    for name, s1_spec, s2_spec in ALIGNED_PASSAGES:
        a = decode_span(trans, s1_spec, key)
        b = decode_span(trans, s2_spec, key)
        ed_r = levenshtein(a, b)
        ml_r = max(len(a), len(b), 1)
        sim_r = 1.0 - ed_r / ml_r
        an, bn = norm_period(a), norm_period(b)
        ed_n = levenshtein(an, bn)
        ml_n = max(len(an), len(bn), 1)
        sim_n = 1.0 - ed_n / ml_n
        raw_sims.append(sim_r)
        norm_sims.append(sim_n)
        tot_ed_raw += ed_r
        tot_len_raw += ml_r
        tot_ed_norm += ed_n
        tot_len_norm += ml_n
        per_passage.append((name, sim_r, sim_n, ed_r, ml_r))
    micro_raw = 1.0 - tot_ed_raw / tot_len_raw
    micro_norm = 1.0 - tot_ed_norm / tot_len_norm
    return micro_raw, micro_norm, per_passage


def main():
    orig_key = load_key(resolve_baseline_path("key.tsv"))
    new_key = load_key(os.path.join(ROOT, "key.tsv"))
    orig_trans = [
        l.strip().split()
        for l in open(resolve_baseline_path("transcription.txt"), encoding="utf-8")
        if l.strip()
    ]
    new_trans = [
        l.strip().split()
        for l in open(os.path.join(ROOT, "transcription.txt"), encoding="utf-8")
        if l.strip()
    ]
    orig_rd = [
        l.rstrip("\n").split("|")
        for l in open(resolve_baseline_path("reading.txt"), encoding="utf-8")
        if l.strip() and not l.startswith("#")
    ]
    new_rd = [
        l.rstrip("\n").split("|")
        for l in open(os.path.join(ROOT, "reading.txt"), encoding="utf-8")
        if l.strip() and not l.startswith("#")
    ]
    meta = [(p, r) for p, r, _ in orig_rd]

    print("=== ZERO-GLOSS HELD-OUT KEY EVALUATION ON DUPLICATE PAGES (069-075 <-> 087-092) ===")
    print()

    for label, trans in [
        ("A. Pure key effect on UNMODIFIED baseline transcription.txt", orig_trans),
        ("B. File-A image-only transcription.txt + held-out key", new_trans),
    ]:
        print(f"--- {label} ---")
        base_raw, base_norm, _ = eval_passages(trans, orig_key)
        print(
            f"  Baseline key.tsv: cross-duplicate agreement raw={100*base_raw:.2f}%, "
            f"period-norm={100*base_norm:.2f}%"
        )

        folds = [
            ("Fold 1 (Hold out 087-092; train 069-075 + 077,096-110)", SET1 | INDEP, SET2),
            ("Fold 2 (Hold out 069-075; train 087-092 + 077,096-110)", SET2 | INDEP, SET1),
            ("Fold 3 (Hold out BOTH 069-075 & 087-092; train 077,096-110 ONLY)", INDEP, SET1 | SET2),
        ]
        for fname, train_p, test_p in folds:
            fkey, enabled, excluded = build_fold_key(orig_key, new_key, trans, meta, train_p)
            f_raw, f_norm, _ = eval_passages(trans, fkey)
            unv_base = count_unvalued(trans, meta, test_p, orig_key)
            unv_fold = count_unvalued(trans, meta, test_p, fkey)
            print(f"  {fname}:")
            print(
                f"    key changes enabled={len(enabled)}/29 (excluded={excluded})"
            )
            print(
                f"    cross-duplicate agreement: raw={100*f_raw:.2f}% ({100*(f_raw-base_raw):+.2f} pp), "
                f"period-norm={100*f_norm:.2f}% ({100*(f_norm-base_norm):+.2f} pp)"
            )
            print(
                f"    held-out unvalued [n] tokens: {unv_base} -> {unv_fold}"
            )
            if trans is new_trans:
                bw, bh, fw, fh, _ = count_heldout_holes(
                    orig_rd, new_rd, orig_trans, new_trans, fkey, new_key, test_p
                )
                print(
                    f"    held-out holes (strict): {bh}/{bw} ({100*(bw-bh)/bw:.1f}% read) -> "
                    f"{fh}/{fw} ({100*(fw-fh)/fw:.1f}% read; {bh-fh:+d} holes cut)"
                )
        print()

    # Per-passage breakdown for Fold 3 (strictest: BOTH duplicate sets held out!) on File-A transcription
    fkey3, _, _ = build_fold_key(orig_key, new_key, new_trans, meta, INDEP)
    _, _, pp_base = eval_passages(new_trans, orig_key)
    _, _, pp_f3 = eval_passages(new_trans, fkey3)
    print("--- Per-passage convergence under Fold 3 (trained ONLY on non-duplicate 077, 096-110) ---")
    improved = unchanged = regressed = 0
    for (name, br, bn, _, _), (_, fr, fn, _, _) in zip(pp_base, pp_f3):
        delta = fn - bn
        if delta > 1e-9:
            improved += 1
        elif delta < -1e-9:
            regressed += 1
        else:
            unchanged += 1
        print(
            f"  {name:44s} | raw {100*br:5.1f}% -> {100*fr:5.1f}% | norm {100*bn:5.1f}% -> {100*fn:5.1f}% ({100*delta:+5.1f} pp)"
        )
    print(f"  Summary: {improved}/12 improved, {unchanged}/12 unchanged, {regressed}/12 regressed.")


if __name__ == "__main__":
    main()
