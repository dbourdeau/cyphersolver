#!/usr/bin/env python3
"""2,000-trial random key-shuffle control for targets/rinzi1898 (Catalogue 10781).

Evaluates 4+-letter cipher words in two ways:
  1. Strict raw match against Cyphersolver's unmodified early-modern lexicons (it.json.gz, en.json.gz, la.json.gz).
  2. Morphological match adding standard Italian enclitic pronoun stripping (-mi, -ti, -lo, -la, -ci, -vi, -si on 5+ char imperatives like salvate+mi, guidate+mi, benedite+mi, liberate+mi, amate+la), applied identically to both the true key and all 2,000 random permutations.
"""
import gzip, json, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ENCLITICS = ('mi', 'ti', 'lo', 'la', 'ci', 'vi', 'si')


def load_lexicons():
    words = set()
    for lg in ('it', 'en', 'la'):
        p = ROOT / 'lang' / 'lexicons' / f'{lg}.json.gz'
        if p.exists():
            d = json.load(gzip.open(p, 'rt', encoding='utf-8'))
            words.update(w for w in d if len(w) >= 3)
    return words


def in_lex(w, lex, allow_enclitic=False):
    if w in lex:
        return True
    if allow_enclitic and len(w) >= 6 and w[-2:] in ENCLITICS and w[:-2] in lex:
        return True
    return False


def load_tokens():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        tok, val, _ = s.split('\t', 2)
        key[tok] = val
    cwords = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        _, body = s.split('\t', 1)
        for cw in body.split():
            toks = cw.split('-')
            if all(t in key and key[t].isalpha() for t in toks):
                cwords.append(toks)
    return key, cwords


def score_mapping(mapping, cwords, lex, allow_enclitic=False):
    hit_words = 0
    total_4plus = 0
    hit_chars = 0
    total_chars = 0
    for toks in cwords:
        w = ''.join(mapping[t] for t in toks).lower().replace('v', 'u').replace('j', 'i')
        if len(w) >= 4:
            total_4plus += 1
            total_chars += len(w)
            if in_lex(w, lex, allow_enclitic):
                hit_words += 1
                hit_chars += len(w)
    return hit_words, total_4plus, hit_chars / max(1, total_chars)


def main():
    lex = load_lexicons()
    key, cwords = load_tokens()
    raw_hw, total_w, raw_cov = score_mapping(key, cwords, lex, allow_enclitic=False)
    mor_hw, _, mor_cov = score_mapping(key, cwords, lex, allow_enclitic=True)

    letters = list('abcdefghijklmnopqrstuvwxyz')
    rng = random.Random(20261218)
    raw_shuf, mor_shuf = [], []
    for _ in range(2000):
        perm = letters[:]
        rng.shuffle(perm)
        lmap = dict(zip(letters, perm))
        smap = {tok: ''.join(lmap[ch] for ch in val.lower()) for tok, val in key.items() if val.isalpha()}
        raw_shuf.append(score_mapping(smap, cwords, lex, allow_enclitic=False)[2])
        mor_shuf.append(score_mapping(smap, cwords, lex, allow_enclitic=True)[2])

    z_raw = (raw_cov - statistics.mean(raw_shuf)) / (statistics.stdev(raw_shuf) or 1e-9)
    z_mor = (mor_cov - statistics.mean(mor_shuf)) / (statistics.stdev(mor_shuf) or 1e-9)
    beaten_raw = sum(1 for c in raw_shuf if c >= raw_cov)
    beaten_mor = sum(1 for c in mor_shuf if c >= mor_cov)

    print(f"4+-letter cipher words tested : {total_w}")
    print(f"[Strict early-modern lexicon] True key: {raw_hw}/{total_w} ({raw_cov*100:.1f}% chars) vs 2,000 shuffles {statistics.mean(raw_shuf)*100:.2f}% +/- {statistics.stdev(raw_shuf)*100:.2f}% (max {max(raw_shuf)*100:.2f}%), z = {z_raw:.2f}, beaten = {beaten_raw}/2000")
    print(f"[With Italian enclitic stems] True key: {mor_hw}/{total_w} ({mor_cov*100:.1f}% chars) vs 2,000 shuffles {statistics.mean(mor_shuf)*100:.2f}% +/- {statistics.stdev(mor_shuf)*100:.2f}% (max {max(mor_shuf)*100:.2f}%), z = {z_mor:.2f}, beaten = {beaten_mor}/2000")
    assert beaten_raw == 0 and beaten_mor == 0 and raw_cov > 0.80 and mor_cov > 0.95

if __name__ == '__main__':
    main()
