#!/usr/bin/env python3
"""Deterministic 1-to-1 replay & matched-control verifier for lilliecrona1657."""
import pathlib, random, re, statistics

HERE = pathlib.Path(__file__).resolve().parent

def load_key(p):
    k = {}
    for ln in p.read_text(encoding='utf-8').splitlines():
        if ln.startswith('#') or ln.startswith('code\t') or not ln.strip():
            continue
        c, v = ln.split('\t')[:2]
        k[int(c)] = '' if v.strip() == 'NULL' else v.strip()
    return k

def dec_tok(tok, key):
    t = tok.strip()
    if t == 'm':
        return 'm'
    d = re.sub(r'[^0-9]', '', t)
    if not d:
        return '_'
    v = key.get(int(d))
    if v is None:
        return f'[{d}]'
    return v

SWEDISH_ANCHORS = [
    'begärte', 'conference', 'polandt', 'praetenderade', 'försuara', 'feltherren',
    'uptagit', 'welling', 'annorlunda', 'sinnade', 'affection', 'sönderrifwit',
    'unnerdånighet', 'afwenta', 'tilbakars', 'begifwa', 'fursten', 'communicerade',
    'obilliheet', 'cozakerna', 'förorsakat', 'förbitterhet', 'tartaren', 'muskowiten',
    'afhandla', 'wettenskap', 'wägnar', 'fulmectig', 'förklarat', 'öfvergivit',
    'cantzlären', 'förbehålla', 'försvara', 'propositioner', 'coniecturerat',
    'fältherren', 'storfurstens', 'express', 'storfursten', 'turken', 'medlare',
    'tillåta', 'campiductorem', 'gesanterne', 'sännigebåden', 'tracterat', 'fången',
    'facilitera', 'företaga', 'förbitterheet', 'swerige', 'fengelse', 'ialousie',
    'kosakerna', 'grentzer', 'difficulteter', 'underkufwa', 'confirmation',
    'drögsmål', 'vpehållen', 'oprättade', 'alliencen', 'öfwerfallen', 'miedziboz',
    'moldawerne', 'förlåtit', 'polaxerna', 'straffa',
]

def main():
    key = load_key(HERE / 'key.tsv')
    trans = (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
    reads = [l for l in (HERE / 'reading.txt').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    assert len(trans) == len(reads) == 227

    all_toks = []
    stream_parts = []
    tot_w = holes_w = 0
    for ridx, (tl, rl) in enumerate(zip(trans, reads)):
        toks = tl.strip().split()
        pg, row, rtxt = rl.split('|', 2)
        dec = ''.join(dec_tok(t, key) for t in toks)
        joined = ''.join(w.lstrip('*=') for w in rtxt.split())
        assert dec == joined, f"Mismatch on run {ridx} ({pg}|{row}): {dec} vs {joined}"
        all_toks.extend(toks)
        stream_parts.append(dec)
        for w in rtxt.split():
            if w.startswith('='): continue
            tot_w += 1
            if w.startswith('*') or '[' in w or '_' in w:
                holes_w += 1

    full_stream = ''.join(stream_parts)
    real_score = sum(1 for w in SWEDISH_ANCHORS if w in full_stream) / len(SWEDISH_ANCHORS)

    # 200 random-key permutations over all non-null letter codes in key.tsv
    letter_codes = sorted(c for c, v in key.items() if v != '')
    letter_vals = [key[c] for c in letter_codes]
    rng = random.Random(16570701)
    null_scores = []
    for _ in range(200):
        shuf = letter_vals[:]
        rng.shuffle(shuf)
        rk = dict(key)
        for c, v in zip(letter_codes, shuf):
            rk[c] = v
        rs = ''.join(dec_tok(t, rk) for t in all_toks)
        null_scores.append(sum(1 for w in SWEDISH_ANCHORS if w in rs) / len(SWEDISH_ANCHORS))

    mean_n = statistics.mean(null_scores)
    sd_n = statistics.stdev(null_scores) or 1e-6
    ge_n = sum(1 for x in null_scores if x >= real_score)
    z = (real_score - mean_n) / sd_n

    print(f"227/227 runs replayed with 0 mismatches ({len(all_toks)} cipher groups)")
    print(f"Zero-emendation reading.txt: {tot_w - holes_w}/{tot_w} ({100*(tot_w-holes_w)/tot_w:.2f}%), {holes_w} *words")
    print(f"Swedish anchor match: real={real_score:.4f} ({int(round(real_score*len(SWEDISH_ANCHORS)))}/{len(SWEDISH_ANCHORS)}), null_mean={mean_n:.4f}, null_max={max(null_scores):.4f}, ge={ge_n}/200, z={z:+.2f}")
    assert real_score >= 0.95 and ge_n == 0

if __name__ == '__main__':
    main()
