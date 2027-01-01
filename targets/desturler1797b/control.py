#!/usr/bin/env python3
"""Non-circular negative statistical controls for De Sturler's 1797 System B (desturler1797b).

Uses ONLY genuinely external repository language resources (zero target-derived word lists):
  - lang/lm.py 'fr-1600-letters' (order-4 character LM)
  - lang/lexicons/fr.json.gz (period French lexicon)
  - lang/corpora.py 'fr-henri4' (external early-modern French diplomatic word-bigram distribution)

Controls run (fixed seed 17970618, N = 2000 random trials):
  1. Layer 3 (1797 2-column homophonic spelling table, inv. 252 scan 0348):
     Permutes the 24 alphabet letters across the 24 homophone pairs (5/15 .. 39/79) across all
     37 resolved spelled tokens in the four dispatches, scoring both the spelled runs alone and
     the spelled words embedded in their French lines under 'fr-1600-letters'.
  2. Layer 4 (French grammar/function shorthand symbols, inv. 252 scan 0348):
     Permutes the attested shorthand symbols across their French function-word values inside all
     adjacent word pairs touching a [G:...] token, scored by external French word-bigram
     log-likelihood from 'fr-henri4'.
  3. Layer 1 (Marin & Holtrop 1786 Vol. I book cipher):
     Permutes the attested Marin headword values across all adjacent word pairs touching a [B:...]
     token, scored by external French word-bigram log-likelihood from 'fr-henri4', plus exact
     external lang/lexicons/fr.json.gz lexicon coverage.

Run from anywhere inside the repository:
    python3 targets/desturler1797b/control.py
"""
import collections
import gzip
import importlib.util
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root() -> pathlib.Path:
    for p in (HERE, *HERE.parents):
        if (p / "lang" / "lm.py").exists() and (p / "lang" / "lexicons" / "fr.json.gz").exists():
            return p
    raise RuntimeError("Could not locate repository root containing lang/lm.py and lang/lexicons/fr.json.gz")


ROOT = find_repo_root()
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import corpora, lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("desturler1797b_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

TRIALS = 2000
SEED = 17970618

# Build canonical 24 homophone pairs from key.json (preserving exact scan 0348 pair structure)
_by_letter = {}
for code, ch in dec.KEY["spelling"].items():
    _by_letter.setdefault(ch, []).append(code)
LETTERS = sorted(_by_letter.keys())
PAIRS = [_by_letter[ch] for ch in LETTERS]


def summarize(obs, null):
    mu = sum(null) / len(null)
    sd = math.sqrt(sum((x - mu) ** 2 for x in null) / len(null))
    z = (obs - mu) / sd if sd > 0 else 0.0
    ge = sum(x >= obs for x in null)
    p = (ge + 1) / (len(null) + 1)
    return mu, sd, z, ge, p


def build_fr_word_bigrams():
    raw = corpora.text(["fr-henri4"])
    words = lm.norm(raw, "modern", spaces=True).split()
    w1 = collections.Counter(words)
    w2 = collections.Counter(zip(words, words[1:]))
    return w1, w2, len(words), len(w1)


def render_lines_spelling(lines, spelling_map):
    out = []
    for _, body in lines:
        def repl(m):
            k, c = m.group(1), m.group(2)
            if k == "S":
                parts = [p for p in c.split(".") if p]
                if any(p not in spelling_map for p in parts):
                    return ""
                return "".join(spelling_map[p] for p in parts)
            val, ok = dec.decode_token(k, c)
            return val if (ok and val is not None) else ""
        out.append(dec.TOKEN_RE.sub(repl, body))
    return "\n".join(out)


def extract_layer_pairs(lines, target_kind):
    """Collect every adjacent word pair (a, b) where at least one side comes from target_kind."""
    pairs = []
    for _, body in lines:
        if f"[{target_kind}:" not in body:
            continue
        seq = []
        pos = 0
        for m in dec.TOKEN_RE.finditer(body):
            if m.start() > pos:
                for w in lm.norm(body[pos:m.start()], "modern", spaces=True).split():
                    seq.append((False, w))
            k, c = m.group(1), m.group(2)
            if k == target_kind:
                seq.append((True, c))
            else:
                v, ok = dec.decode_token(k, c)
                if ok and v:
                    for w in lm.norm(v, "modern", spaces=True).split():
                        seq.append((False, w))
                else:
                    seq.append((False, ""))
            pos = m.end()
        if pos < len(body):
            for w in lm.norm(body[pos:], "modern", spaces=True).split():
                seq.append((False, w))
        for i in range(len(seq) - 1):
            a_t, a = seq[i]
            b_t, b = seq[i + 1]
            if (a_t or b_t) and a and b:
                pairs.append((a_t, a, b_t, b))
    return pairs


def score_word_bigrams(pairs, layer_map, w1, w2, n_words, n_vocab):
    total_lp = 0.0
    attested = 0
    denom_uni = n_words + 0.5 * n_vocab
    for a_t, a, b_t, b in pairs:
        wa = layer_map.get(a, "") if a_t else a
        wb = layer_map.get(b, "") if b_t else b
        if not wa or not wb:
            continue
        c2 = w2.get((wa, wb), 0)
        if c2 > 0:
            attested += 1
        ca = w1.get(wa, 0)
        cb = w1.get(wb, 0)
        p_uni = (cb + 0.5) / denom_uni
        p_bi = (c2 + 5.0 * p_uni) / (ca + 5.0)
        total_lp += math.log(p_bi)
    return total_lp, attested


def main():
    model = lm.load("fr-1600-letters")
    with gzip.open(ROOT / "lang" / "lexicons" / "fr.json.gz", "rt", encoding="utf-8") as fh:
        fr_lex = json.load(fh)
    w1, w2, n_words, n_vocab = build_fr_word_bigrams()

    all_lines = []
    for tf in dec.DEFAULT_FILES:
        all_lines.extend(dec.parse_lines(tf))

    true_sp = dec.KEY["spelling"]
    true_gr_norm = {k: lm.norm(v, "modern", spaces=False) for k, v in dec.KEY["grammar"].items()}
    true_bk_norm = {k: lm.norm(v, "modern", spaces=False) for k, v in dec.KEY["marin1786"].items()}

    spelled_runs = [
        m.group(2)
        for _, body in all_lines
        for m in dec.TOKEN_RE.finditer(body)
        if m.group(1) == "S" and all(p in true_sp for p in m.group(2).split(".") if p)
    ]
    spelled_lines = [(l, b) for l, b in all_lines if "[S:" in b]

    gr_pairs = extract_layer_pairs(all_lines, "G")
    bk_pairs = extract_layer_pairs(all_lines, "B")

    attested_gr = sorted({c for (at, a, bt, b) in gr_pairs for (t, c) in ((at, a), (bt, b)) if t})
    attested_bk = sorted({c for (at, a, bt, b) in bk_pairs for (t, c) in ((at, a), (bt, b)) if t})

    obs_sp_runs = model.per_char(" ".join("".join(true_sp[p] for p in r.split(".")) for r in spelled_runs))
    obs_sp_ctx = model.per_char(render_lines_spelling(spelled_lines, true_sp))
    obs_gr_lp, obs_gr_hit = score_word_bigrams(gr_pairs, true_gr_norm, w1, w2, n_words, n_vocab)
    obs_bk_lp, obs_bk_hit = score_word_bigrams(bk_pairs, true_bk_norm, w1, w2, n_words, n_vocab)

    bk_tokens = [
        dec.KEY["marin1786"][m.group(2)]
        for _, b in all_lines
        for m in dec.TOKEN_RE.finditer(b)
        if m.group(1) == "B" and m.group(2) in dec.KEY["marin1786"]
    ]
    bk_lex_hits = sum(
        1 for w in bk_tokens if all(tok in fr_lex for tok in lm.norm(w, "early").split())
    )
    sp_words = ["".join(true_sp[p] for p in r.split(".")) for r in spelled_runs]
    sp_lex_hits = sum(1 for w in sp_words if lm.norm(w, "early") in fr_lex)

    rng = random.Random(SEED)
    null_sp_runs, null_sp_ctx, null_gr_lp, null_bk_lp = [], [], [], []
    gr_vals = [true_gr_norm[k] for k in attested_gr]
    bk_vals = [true_bk_norm[k] for k in attested_bk]

    for _ in range(TRIALS):
        perm_letters = LETTERS[:]
        rng.shuffle(perm_letters)
        sp_perm = {}
        for pair, ch in zip(PAIRS, perm_letters):
            for c in pair:
                sp_perm[c] = ch
        null_sp_runs.append(model.per_char(" ".join("".join(sp_perm[p] for p in r.split(".")) for r in spelled_runs)))
        null_sp_ctx.append(model.per_char(render_lines_spelling(spelled_lines, sp_perm)))

        p_gr = gr_vals[:]
        rng.shuffle(p_gr)
        lp_g, _ = score_word_bigrams(gr_pairs, dict(zip(attested_gr, p_gr)), w1, w2, n_words, n_vocab)
        null_gr_lp.append(lp_g)

        p_bk = bk_vals[:]
        rng.shuffle(p_bk)
        lp_b, _ = score_word_bigrams(bk_pairs, dict(zip(attested_bk, p_bk)), w1, w2, n_words, n_vocab)
        null_bk_lp.append(lp_b)

    m1, s1, z1, g1, p1 = summarize(obs_sp_runs, null_sp_runs)
    m2, s2, z2, g2, p2 = summarize(obs_sp_ctx, null_sp_ctx)
    m3, s3, z3, g3, p3 = summarize(obs_gr_lp, null_gr_lp)
    m4, s4, z4, g4, p4 = summarize(obs_bk_lp, null_bk_lp)

    print("External resources: lang/lm.py (fr-1600-letters), lang/lexicons/fr.json.gz, lang/corpora.py (fr-henri4)")
    print(f"Trials: {TRIALS} (seed={SEED})")
    print(
        f"1. Layer 3 spelling runs alone ({len(spelled_runs)} runs, 24 homophone pairs): "
        f"true={obs_sp_runs:.4f} vs null mean={m1:.4f} sd={s1:.4f} "
        f"z={z1:+.2f} ({g1}/{TRIALS} >= true, p={p1:.4f})"
    )
    print(
        f"2. Layer 3 spelling in sentence context ({len(spelled_lines)} lines): "
        f"true={obs_sp_ctx:.4f} vs null mean={m2:.4f} sd={s2:.4f} "
        f"z={z2:+.2f} ({g2}/{TRIALS} >= true, p={p2:.4f})"
    )
    print(
        f"3. Layer 4 grammar shorthand word-bigrams ({len(attested_gr)} signs, {len(gr_pairs)} pairs, {obs_gr_hit} attested): "
        f"true={obs_gr_lp:.2f} vs null mean={m3:.2f} sd={s3:.2f} "
        f"z={z3:+.2f} ({g3}/{TRIALS} >= true, p={p3:.4f})"
    )
    print(
        f"4. Layer 1 Marin 1786 book-cipher word-bigrams ({len(attested_bk)} codes, {len(bk_pairs)} pairs, {obs_bk_hit} attested): "
        f"true={obs_bk_lp:.2f} vs null mean={m4:.2f} sd={s4:.2f} "
        f"z={z4:+.2f} ({g4}/{TRIALS} >= true, p={p4:.4f})"
    )
    print(
        f"External fr.json.gz lexicon coverage: Marin book-cipher words {bk_lex_hits}/{len(bk_tokens)} "
        f"({100.0*bk_lex_hits/len(bk_tokens):.1f}%); spelled words {sp_lex_hits}/{len(sp_words)} "
        f"(remainder are German/French proper names and scribal slips)"
    )

    if z1 < 3.0 or z2 < 3.0 or z3 < 3.0 or z4 < 3.0:
        sys.exit(1)


if __name__ == "__main__":
    main()
