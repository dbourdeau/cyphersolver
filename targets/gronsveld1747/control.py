#!/usr/bin/env python3
"""Statistical permutation controls for gronsveld1747 (NL-HaNA 1.10.29 inv. 3940).

Runs two reproducible, seeded (500-trial) controls using only files in this folder:
  1. Split-key cross-dispatch prediction: applies key_train.tsv (derived from
     28 Oct Sheet 1, 23 Dec, and 26 Dec, and revised after the 19-page ink
     re-audit) to the four held-out texts (28 Oct Sheet 2, 12 Dec, 19 Dec,
     28 Dec) and scores character-level similarity against their independent
     contemporary clear copies, compared against:
       (a) 500 random permutations of the letter/digraph key values;
       (b) 500 random permutations of the caret nomenclator word values.
  2. One-part alphabetical monotonicity test: measures pairwise alphabetical
     concordance of all caret word entries (^2..^733) in key.tsv (normalised to
     18th-century Dutch orthography: c for k in Coning/Coninglijke, s for z in
     saak/sal/seer/sijn/soo/soude/etc., verb stems for ge- participles), compared
     against 500 random permutations of the same code numbers.
"""
import csv
import difflib
import math
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
SEED = 20261229
N_TRIALS = 500


def norm_dutch(s):
    s = s.lower()
    s = re.sub(r"[^a-z]", "", s)
    return s.replace("ij", "i").replace("y", "i").replace("v", "u").replace("j", "i")


def load_train_key():
    plain, caret = {}, {}
    with open(HERE / "key_train.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            k, v = row["code"], row["value"]
            if k.startswith("^"):
                caret[k] = v
            else:
                plain[k] = v
    return plain, caret


def extract_tokens(path, only_after=None):
    toks = []
    active = only_after is None
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if only_after and only_after in s:
            active = True
            continue
        if not active or not s or s.startswith("#"):
            continue
        body = re.sub(r"^[0-9]+[RL]\.[0-9]+:\s*", "", s)
        body = re.sub(r"\{[^}]+\}", " ", body)
        toks.extend(re.findall(r"[_^]?\d+", body))
    return toks


def extract_clear_norm(path, split_marker=None):
    lines = [l for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.strip().startswith("#")]
    text = " ".join(lines)
    if split_marker and split_marker in text:
        text = text.split(split_marker, 1)[1]
    return norm_dutch(text)


def decode_tokens_norm(toks, plain_map, caret_map):
    out = []
    for t in toks:
        if t.startswith("^"):
            v = caret_map.get(t)
            if v:
                out.append(norm_dutch(v))
        elif t in plain_map:
            out.append(norm_dutch(plain_map[t]))
    return "".join(out)


def ngram_cosine(a, b, n=3):
    """Fast, exact character n-gram cosine similarity (exact-order local match)."""
    if len(a) < n or len(b) < n:
        return 0.0
    ca, cb = {}, {}
    for i in range(len(a) - n + 1):
        g = a[i:i+n]
        ca[g] = ca.get(g, 0) + 1
    for i in range(len(b) - n + 1):
        g = b[i:i+n]
        cb[g] = cb.get(g, 0) + 1
    dot = sum(v * cb[k] for k, v in ca.items() if k in cb)
    na = math.sqrt(sum(v * v for v in ca.values()))
    nb = math.sqrt(sum(v * v for v in cb.values()))
    return dot / (na * nb) if na and nb else 0.0


def sort_key_18c(word):
    """18th-century Dutch alphabetical filing key (as used in Fagel/States General keybooks)."""
    w = word.lower().strip()
    # Leading articles stripped for titled entries in alphabetical list
    for pref in ("den ", "de ", "sijne ", "het "):
        if w.startswith(pref):
            w = w[len(pref):]
    # 18th-c. Dutch C for K in Coning / Coninglijke
    if w.startswith("koning"):
        w = "c" + w[1:]
    # 18th-c. Dutch S for Z (saak, sal, seer, sijn, soo, soude, etc.) except zeker/ze at end
    if w.startswith("z") and w not in ("ze", "zeker"):
        w = "s" + w[1:]
    # Past participles / compounds filed under stem in 18th-c. lists
    overrides = {
        "afzenden": "senden",
        "gezonden": "senden",
        "genomen": "nemen",
        "gehoort": "hoort",
        "u wel edele gestrenge": "uwel",
        "keurvorsten van het rijk": "stenden2",
        "troupes": "troupes",
    }
    return overrides.get(w, w)


def concordance(pairs):
    n = len(pairs)
    tot = n * (n - 1) // 2
    ok = 0
    for i in range(n):
        for j in range(i + 1, n):
            if pairs[i][1] <= pairs[j][1]:
                ok += 1
    return ok / tot, ok, tot


def main():
    rng = random.Random(SEED)
    plain_train, caret_train = load_train_key()

    held_out = [
        ("1747oct28_sheet2", extract_tokens(HERE / "1747oct28_transcription.txt", only_after="Sheet 2"),
         extract_clear_norm(HERE / "1747oct28_clear_copy.txt", split_marker="methodes")),
        ("1747dec12", extract_tokens(HERE / "1747dec12_transcription.txt"),
         extract_clear_norm(HERE / "1747dec12_clear_copy.txt")),
        ("1747dec19", extract_tokens(HERE / "1747dec19_transcription.txt"),
         extract_clear_norm(HERE / "1747dec19_clear_copy.txt")),
        ("1747dec28", extract_tokens(HERE / "1747dec28_transcription.txt"),
         extract_clear_norm(HERE / "1747dec28_clear_copy.txt")),
    ]

    lines = []
    lines.append("gronsveld1747 statistical permutation controls")
    lines.append(f"Seed: {SEED} | Trials per test: {N_TRIALS}")
    lines.append("=" * 72)

    # Test 1: Held-out split-key prediction (post-audit revised key_train.tsv vs 500 shuffled letter/caret/joint keys)
    lines.append("\n1. HELD-OUT CROSS-DISPATCH PREDICTION (post-audit revised key_train.tsv -> 4 held-out texts)")
    lines.append("   Note: key_train.tsv and the held-out transcriptions were revised during the post-review")
    lines.append("   19-page ink re-audit after all clear copies had been read (not a pre-inspection blind run;")
    lines.append("   see NOTES.md for the earlier pre-audit frozen figures from commit 47fa881).")
    lines.append("   Training split: 1747oct28 Sheet 1, 1747dec23, 1747dec26")
    lines.append("   Held-out split: 1747oct28 Sheet 2, 1747dec12, 1747dec19, 1747dec28")
    lines.append("   Metric: 4-gram character cosine similarity + exact SequenceMatcher ratio against independent clear copy\n")

    p_keys = sorted(plain_train.keys())
    p_vals = [plain_train[k] for k in p_keys]
    c_keys = sorted(caret_train.keys())
    c_vals = [caret_train[k] for k in c_keys]

    real_cos_all, real_seq_all = [], []
    for name, toks, clr in held_out:
        dec = decode_tokens_norm(toks, plain_train, caret_train)
        real_cos = ngram_cosine(dec, clr, n=4)
        real_seq = difflib.SequenceMatcher(None, dec, clr, autojunk=False).ratio()
        real_cos_all.append(real_cos)
        real_seq_all.append(real_seq)

        # Shuffled letter key null (keeping real caret key fixed!)
        null_p = []
        for _ in range(N_TRIALS):
            shuf = p_vals[:]
            rng.shuffle(shuf)
            pmap = dict(zip(p_keys, shuf))
            null_p.append(ngram_cosine(decode_tokens_norm(toks, pmap, caret_train), clr, n=4))
        mp, sdp, maxp = statistics.mean(null_p), statistics.stdev(null_p), max(null_p)
        zp = (real_cos - mp) / sdp if sdp > 0 else float("inf")
        pp = (sum(1 for x in null_p if x >= real_cos) + 1) / (N_TRIALS + 1)

        # Shuffled caret key null (keeping real letter key fixed!)
        null_c = []
        for _ in range(N_TRIALS):
            shuf = c_vals[:]
            rng.shuffle(shuf)
            cmap = dict(zip(c_keys, shuf))
            null_c.append(ngram_cosine(decode_tokens_norm(toks, plain_train, cmap), clr, n=4))
        mc, sdc, maxc = statistics.mean(null_c), statistics.stdev(null_c), max(null_c)
        zc = (real_cos - mc) / sdc if sdc > 0 else float("inf")
        pc = (sum(1 for x in null_c if x >= real_cos) + 1) / (N_TRIALS + 1)

        # Jointly shuffled null (both letter and caret keys shuffled)
        null_b = []
        for _ in range(N_TRIALS):
            sp = p_vals[:]; rng.shuffle(sp)
            sc = c_vals[:]; rng.shuffle(sc)
            null_b.append(ngram_cosine(decode_tokens_norm(toks, dict(zip(p_keys, sp)), dict(zip(c_keys, sc))), clr, n=4))
        mb, sdb, maxb = statistics.mean(null_b), statistics.stdev(null_b), max(null_b)
        zb = (real_cos - mb) / sdb if sdb > 0 else float("inf")
        pb = (sum(1 for x in null_b if x >= real_cos) + 1) / (N_TRIALS + 1)

        lines.append(f"  [{name}] ({len(toks)} held-out tokens)")
        lines.append(f"    Revised key_train.tsv:  4-gram cos = {real_cos:.4f} | SeqMatcher = {real_seq:.4f}")
        lines.append(f"    Shuffled letter key:    mean = {mp:.4f}, sd = {sdp:.4f}, max = {maxp:.4f}, z = {zp:+.2f}, p < {pp:.4f}")
        lines.append(f"    Shuffled caret key:     mean = {mc:.4f}, sd = {sdc:.4f}, max = {maxc:.4f}, z = {zc:+.2f}, p < {pc:.4f}")
        lines.append(f"    Jointly shuffled key:   mean = {mb:.4f}, sd = {sdb:.4f}, max = {maxb:.4f}, z = {zb:+.2f}, p < {pb:.4f}")

    # Test 2: Alphabetical monotonicity of ^2..^733 in key.tsv
    lines.append("\n2. ONE-PART ALPHABETICAL MONOTONICITY TEST (key.tsv caret word list ^2..^733)")
    caret_words = []
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["series"] == "word":
                caret_words.append((int(row["code"][1:]), sort_key_18c(row["value"]), row["value"]))
    caret_words.sort(key=lambda x: x[0])
    real_conc, ok_pairs, tot_pairs = concordance([(n, sk) for n, sk, _ in caret_words])

    nums = [n for n, _, _ in caret_words]
    sks = [sk for _, sk, _ in caret_words]
    null_conc = []
    for _ in range(N_TRIALS):
        shuf = sks[:]
        rng.shuffle(shuf)
        c_val, _, _ = concordance(list(zip(nums, shuf)))
        null_conc.append(c_val)
    mc, sdc, maxc = statistics.mean(null_conc), statistics.stdev(null_conc), max(null_conc)
    zc = (real_conc - mc) / sdc if sdc > 0 else float("inf")
    pc = (sum(1 for x in null_conc if x >= real_conc) + 1) / (N_TRIALS + 1)

    lines.append(f"  Entries tested: {len(caret_words)} caret word codes (^2..^733)")
    lines.append(f"  Real pairwise concordance: {real_conc:.4f} ({ok_pairs}/{tot_pairs} ordered pairs)")
    lines.append(f"  Shuffled null ({N_TRIALS} trials): mean = {mc:.4f}, sd = {sdc:.4f}, max = {maxc:.4f}, z = {zc:+.2f}, p < {pc:.4f}")

    out_text = "\n".join(lines) + "\n"
    (HERE / "control_results.txt").write_text(out_text, encoding="utf-8")
    print(out_text)


if __name__ == "__main__":
    main()
