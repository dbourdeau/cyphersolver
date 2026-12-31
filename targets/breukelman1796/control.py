#!/usr/bin/env python3
"""Non-circular matched statistical control for Breukelman's 1796 four-layer cipher (NL-HaNA 2.01.08 inv. 343).

Uses only the repository's external Dutch language resources (zero hand-typed bigrams,
zero target-specific words or cover names):
  - lang/lm.py `nl-modern` (order-4 character LM, spaces=True, trained on `nl-gutenberg`)
  - lang/lexicons/nl.json.gz (17,918 external Dutch words with early-modern u/v, i/j folding)
  - lang/corpora.py `nl-gutenberg` (external Dutch word-bigram distribution: 248,061 words)

Tests across all six letters (1,508 cipher tokens):
  1. Layer 1 spelling alphabet (377 tokens, 44 signs): 5,000 random permutations of the
     same letter multiset scored by both `nl-modern` (order-4, spaces=True) and exact
     Dutch word-hit rate against `lang/lexicons/nl.json.gz`.
  2. Layer 2 Marin / Zeydelaar 1787 Vol. II book cipher: deterministic integrity check
     across all 341 distinct book codes plus external Dutch lexicon coverage.
  3. Layer 4 grammar/function symbols (543 occurrences, 29 signs): 5,000 random
     permutations of the 29 sign values scored by external Dutch word-bigram log-likelihood
     and attested Dutch word-bigram hit count from `nl-gutenberg` across all adjacent word
     pairs touching a Layer 4 token.
"""
import collections
import gzip
import importlib.util
import json
import math
import pathlib
import random
import re
import statistics
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root() -> pathlib.Path:
    for p in (HERE, *HERE.parents):
        if (p / "lang" / "lm.py").exists() and (p / "lang" / "lexicons" / "nl.json.gz").exists():
            return p
    raise RuntimeError("Could not locate repository root containing lang/lm.py and lang/lexicons/nl.json.gz")


ROOT = find_repo_root()
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import corpora, lm  # noqa: E402

KEY = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
_spec = importlib.util.spec_from_file_location("breukelman1796_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

N_TRIALS = 5000
SEED = 17961129


def norm_early(s: str) -> str:
    """Fold accents and early-modern j->i, v->u to match lang/lexicons/nl.json.gz."""
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("j", "i").replace("v", "u")
    return re.sub(r"[^a-z]+", "", s)


def load_nl_lexicon() -> dict[str, int]:
    lex_path = ROOT / "lang" / "lexicons" / "nl.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        return json.load(fh)


def build_nl_word_bigrams():
    """Build an external Dutch word-bigram model purely from lang/corpora `nl-gutenberg`."""
    raw = corpora.text(["nl-gutenberg"])
    words = lm.norm(raw, "modern", spaces=True).split()
    w1 = collections.Counter(words)
    w2 = collections.Counter(zip(words, words[1:]))
    return w1, w2, len(words), len(w1)


def parse_spelling_tokens(tokens: list[str]):
    parsed = []
    for code in tokens:
        parts = []
        for p in code.split("."):
            if not p:
                continue
            dbl = p.endswith("^")
            parts.append((p[:-1] if dbl else p, dbl))
        parsed.append(parts)
    return parsed


def score_spelling(parsed_tokens, mapping: dict[str, str], char_lm, lex: dict[str, int]):
    words_modern = []
    lex_hits = 0
    for parts in parsed_tokens:
        raw_w = "".join((mapping[b] * 2 if dbl else mapping[b]) for b, dbl in parts if b in mapping)
        if not raw_w:
            continue
        mw = lm.norm(raw_w, "modern", spaces=False)
        if mw:
            words_modern.append(mw)
        if norm_early(raw_w) in lex:
            lex_hits += 1
    stream = " " + " ".join(words_modern) + " "
    return char_lm.per_char(stream), lex_hits


def extract_grammar_pairs(lines):
    """Collect every adjacent word pair (a, b) where at least one side is a Layer 4 [G:...] token."""
    pairs = []
    for _, body in lines:
        if "[G:" not in body:
            continue
        parts = []
        pos = 0
        for m in dec.TOKEN_RE.finditer(body):
            if m.start() > pos:
                for w in lm.norm(body[pos : m.start()], "modern", spaces=True).split():
                    parts.append((False, w))
            k, c = m.group(1), m.group(2)
            if k == "G":
                parts.append((True, c))
            else:
                v, ok = dec.decode_token(k, c)
                if ok and v:
                    for w in lm.norm(v, "modern", spaces=True).split():
                        parts.append((False, w))
                else:
                    parts.append((False, ""))
            pos = m.end()
        if pos < len(body):
            for w in lm.norm(body[pos:], "modern", spaces=True).split():
                parts.append((False, w))
        for i in range(len(parts) - 1):
            a_g, a = parts[i]
            b_g, b = parts[i + 1]
            if (a_g or b_g) and a and b:
                pairs.append((a_g, a, b_g, b))
    return pairs


def score_grammar(pairs, gmap: dict[str, str], w1, w2, n_words: int, n_vocab: int):
    total_lp = 0.0
    attested = 0
    denom_uni = n_words + 0.5 * n_vocab
    for a_g, a, b_g, b in pairs:
        wa = gmap[a].lower() if a_g else a
        wb = gmap[b].lower() if b_g else b
        ca = w1.get(wa, 0)
        cab = w2.get((wa, wb), 0)
        pb = (w1.get(wb, 0) + 0.5) / denom_uni
        if ca == 0:
            total_lp += math.log(pb)
        else:
            total_lp += math.log(0.75 * (cab / ca) + 0.25 * pb)
        if cab > 0:
            attested += 1
    return total_lp / max(1, len(pairs)), attested


def main():
    rng = random.Random(SEED)
    char_lm = lm.load("nl-modern", order=4, spaces=True)
    lex = load_nl_lexicon()
    w1, w2, n_words, n_vocab = build_nl_word_bigrams()

    all_lines = []
    spell_tokens = []
    marin_used = set()
    grammar_occ = 0
    for fn in dec.DEFAULT_FILES:
        for lbl, body in dec.parse_lines(fn):
            all_lines.append((lbl, body))
            for m in dec.TOKEN_RE.finditer(body):
                k, c = m.group(1), m.group(2)
                if k == "S":
                    spell_tokens.append(c)
                elif k == "B":
                    marin_used.add(c)
                elif k == "G":
                    grammar_occ += 1

    # Control 1: Layer 1 spelling alphabet permutation test (5,000 trials)
    parsed_spell = parse_spelling_tokens(spell_tokens)
    s_keys = list(KEY["spelling"].keys())
    s_vals = [KEY["spelling"][k] for k in s_keys]
    real_lm, real_lex = score_spelling(parsed_spell, KEY["spelling"], char_lm, lex)
    null_lm = []
    null_lex = []
    for _ in range(N_TRIALS):
        sh = s_vals[:]
        rng.shuffle(sh)
        sc_lm, sc_lex = score_spelling(parsed_spell, dict(zip(s_keys, sh)), char_lm, lex)
        null_lm.append(sc_lm)
        null_lex.append(sc_lex)
    mean_lm = statistics.mean(null_lm)
    sd_lm = statistics.stdev(null_lm)
    z_lm = (real_lm - mean_lm) / sd_lm
    beats_lm = sum(1 for x in null_lm if x >= real_lm)

    mean_lex = statistics.mean(null_lex)
    sd_lex = statistics.stdev(null_lex)
    z_lex = (real_lex - mean_lex) / sd_lex
    beats_lex = sum(1 for x in null_lex if x >= real_lex)

    # Control 2: Layer 2 Marin / Zeydelaar 1787 Vol. II book cipher integrity & external coverage
    marin_key = KEY["marin1787"]
    marin_resolved = sum(1 for c in marin_used if c in marin_key)
    marin_ext_hits = sum(
        1
        for v in marin_key.values()
        if norm_early(v) in lex
        or any(norm_early(p) in lex for p in re.split(r"[-\s]+", v))
        or any(w in w1 for w in lm.norm(v, "modern", spaces=True).split())
    )

    # Control 3: Layer 4 grammar/function signs permutation test (5,000 trials)
    g_pairs = extract_grammar_pairs(all_lines)
    g_keys = list(KEY["grammar"].keys())
    g_vals = [KEY["grammar"][k] for k in g_keys]
    real_gll, real_ghits = score_grammar(g_pairs, KEY["grammar"], w1, w2, n_words, n_vocab)
    null_gll = []
    null_ghits = []
    for _ in range(N_TRIALS):
        sh = g_vals[:]
        rng.shuffle(sh)
        sc_ll, sc_h = score_grammar(g_pairs, dict(zip(g_keys, sh)), w1, w2, n_words, n_vocab)
        null_gll.append(sc_ll)
        null_ghits.append(sc_h)
    mean_gll = statistics.mean(null_gll)
    sd_gll = statistics.stdev(null_gll)
    z_gll = (real_gll - mean_gll) / sd_gll
    beats_gll = sum(1 for x in null_gll if x >= real_gll)

    mean_gh = statistics.mean(null_ghits)
    sd_gh = statistics.stdev(null_ghits)
    z_gh = (real_ghits - mean_gh) / sd_gh
    beats_gh = sum(1 for x in null_ghits if x >= real_ghits)

    p_bound = 1.0 / (N_TRIALS + 1)
    print("=== Breukelman 1796 External Non-Circular Control (6 letters, 1,508 cipher tokens) ===")
    print(f"External resources: lang/lm.py nl-modern (o4, spaces=True), lang/lexicons/nl.json.gz ({len(lex):,} words), nl-gutenberg ({n_words:,} words, {len(w2):,} bigrams)")
    print(f"Layer 1 Spelling ({len(spell_tokens)} tokens, {len(s_keys)} signs, {N_TRIALS:,} permutations):")
    print(f"  nl-modern o4 char LM = {real_lm:+.4f} | null = {mean_lm:+.4f} (sd = {sd_lm:.4f}) | z = {z_lm:+.2f} | null >= real: {beats_lm}/{N_TRIALS}")
    print(f"  nl.json.gz exact hits = {real_lex}/{len(spell_tokens)} ({100.0 * real_lex / len(spell_tokens):.1f}%) | null = {mean_lex:.2f} (sd = {sd_lex:.2f}) | z = {z_lex:+.2f} | null >= real: {beats_lex}/{N_TRIALS}")
    print(f"Layer 2 Marin 1787 Book Cipher ({len(marin_key)} distinct key entries, {len(marin_used)} used in corpus):")
    print(f"  integrity: {marin_resolved}/{len(marin_used)} used book codes resolve to exact Marin/Zeydelaar 1787 Vol. II headwords; {marin_ext_hits}/{len(marin_key)} ({100.0 * marin_ext_hits / len(marin_key):.1f}%) attested in nl.json.gz / nl-gutenberg.")
    print(f"Layer 4 Grammar/Function Signs ({grammar_occ} tokens, {len(g_keys)} signs, {len(g_pairs)} adjacent pairs, {N_TRIALS:,} permutations):")
    print(f"  nl-gutenberg word-bigram LL = {real_gll:+.4f} | null = {mean_gll:+.4f} (sd = {sd_gll:.4f}) | z = {z_gll:+.2f} | null >= real: {beats_gll}/{N_TRIALS}")
    print(f"  nl-gutenberg attested bigrams = {real_ghits}/{len(g_pairs)} ({100.0 * real_ghits / len(g_pairs):.1f}%) | null = {mean_gh:.2f} (sd = {sd_gh:.2f}) | z = {z_gh:+.2f} | null >= real: {beats_gh}/{N_TRIALS}")

    assert marin_resolved == len(marin_used) == len(marin_key), "Marin book-cipher integrity mismatch"
    assert z_lm > 8.0 and beats_lm == 0, f"Layer 1 char LM control failed: z={z_lm}"
    assert z_lex > 15.0 and beats_lex == 0, f"Layer 1 lexicon control failed: z={z_lex}"
    assert z_gll > 4.0 and beats_gll == 0, f"Layer 4 bigram LL control failed: z={z_gll}"
    assert z_gh > 5.0 and beats_gh == 0, f"Layer 4 attested bigram control failed: z={z_gh}"
    print(
        f"control.py: PASS (p < {p_bound:.4f} on all 4 external metrics: "
        f"L1 char-LM z={z_lm:+.2f}, L1 lexicon z={z_lex:+.2f}, "
        f"L4 bigram-LL z={z_gll:+.2f}, L4 attested-bigrams z={z_gh:+.2f}; 0/{N_TRIALS} beats)"
    )


if __name__ == "__main__":
    main()
