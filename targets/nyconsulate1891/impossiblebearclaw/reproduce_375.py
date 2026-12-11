#!/usr/bin/env python3
"""Standalone deterministic reproduction script for Key No. 375 (impossiblebearclaw).

Rebuilds key375_v2_415.tsv and key375_v4_598.tsv byte-for-byte from transcriptions/,
verifies Circular No. 4945 (f.0732 vs f.0754: 31/32 = 96.9%, single mismatch at code 58
II/404), and runs a 9,999-permutation shuffled-key null test on f.0732.
"""
import hashlib
import json
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TR = HERE / 'transcriptions'

QUARANTINE = {
    ('5015', 28),
    ('5015', 51),
    ('5012', 66),
    ('3902', 239),
    ('3902', 265),
    ('3902', 270),
    ('3902', 359),
    ('4945', 57),
}

PAIRS_V2 = [
    ('5078', 'pair_0755_ct.txt', 'pair_0758_pt.txt'),
    ('5015', 'pair_0769_ct.txt', 'pair_0772_pt.txt'),
    ('5012', 'pair_0835_ct.txt', 'pair_0837_pt.txt'),
]
PAIRS_V4 = PAIRS_V2 + [
    ('3902', 'bare_0751_complete_ct.txt', 'pair_0753_pt.txt'),
    ('4945', 'bare_0732_ct.txt', 'pair_0754_pt.txt'),
]


def load_triples(path: pathlib.Path):
    digs = []
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if ':' in line:
            line = line.split(':', 1)[1]
        digs.extend(re.findall(r'\d', line))
    s = ''.join(digs)
    rem = s[len(s) - (len(s) % 3):]
    triples = [s[i:i + 3] for i in range(0, len(s) - (len(s) % 3), 3)]
    return triples, rem


def load_pt_bigrams(path: pathlib.Path):
    rows = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.match(r'(B\d+)_R([12]):\s*(.*)', line)
        if m:
            rows.setdefault(m.group(1), {})[int(m.group(2))] = m.group(3).split()
    bgs = []
    for b in sorted(rows):
        r1, r2 = rows[b][1], rows[b][2]
        assert len(r1) == len(r2), f"{path.name} {b}: {len(r1)} vs {len(r2)}"
        for a, c in zip(r1, r2):
            bgs.append(a + c)
    return bgs


def build_table(pairs):
    table = {}
    for label, ct_fn, pt_fn in pairs:
        trs, _ = load_triples(TR / ct_fn)
        bgs = load_pt_bigrams(TR / pt_fn)
        assert len(trs) == len(bgs), f"{label}: {len(trs)} vs {len(bgs)}"
        for k, (code, bg) in enumerate(zip(trs, bgs)):
            if (label, k) in QUARANTINE:
                continue
            rk = 1 if k % 2 == 0 else 2
            key = (rk, code)
            if key not in table:
                table[key] = {'bg': bg, 'sources': [label], 'count': 1}
            else:
                assert table[key]['bg'] == bg, f"Conflict at {key}: {table[key]['bg']} vs {bg}"
                if label not in table[key]['sources']:
                    table[key]['sources'].append(label)
                table[key]['count'] += 1
    return table


def format_tsv(table):
    lines = ['rank\tcode\tbigram\tsources\tcount']
    for (rk, code), info in sorted(table.items()):
        lines.append(f"{rk}\t{code}\t{info['bg']}\t{','.join(info['sources'])}\t{info['count']}")
    return '\n'.join(lines) + '\n'


def main():
    t_v2 = build_table(PAIRS_V2)
    t_v4 = build_table(PAIRS_V4)
    assert len(t_v2) == 415, f"Expected 415 codes in v2, got {len(t_v2)}"
    assert len(t_v4) == 598, f"Expected 598 codes in v4, got {len(t_v4)}"

    v2_bytes = format_tsv(t_v2).encode('utf-8')
    v4_bytes = format_tsv(t_v4).encode('utf-8')
    disk_v2 = (HERE / 'key375_v2_415.tsv').read_bytes()
    disk_v4 = (HERE / 'key375_v4_598.tsv').read_bytes()
    assert v2_bytes == disk_v2, "Byte mismatch on key375_v2_415.tsv"
    assert v4_bytes == disk_v4, "Byte mismatch on key375_v4_598.tsv"
    print(f"[PASS] Byte-for-byte rebuild: key375_v2_415.tsv ({len(t_v2)} codes), key375_v4_598.tsv ({len(t_v4)} codes)")

    # Verify f.0732 vs f.0754 against v2
    trs732, rem732 = load_triples(TR / 'bare_0732_ct.txt')
    bgs754 = load_pt_bigrams(TR / 'pair_0754_pt.txt')
    assert len(trs732) == 60 and rem732 == '55' and len(bgs754) == 60

    anchored = []
    hits = 0
    mismatches = []
    for k, (code, bg) in enumerate(zip(trs732, bgs754)):
        rk = 1 if k % 2 == 0 else 2
        if (rk, code) in t_v2:
            anchored.append((k, rk, code, bg))
            if t_v2[(rk, code)]['bg'] == bg:
                hits += 1
            else:
                mismatches.append((k + 1, rk, code, t_v2[(rk, code)]['bg'], bg))
    assert (hits, len(anchored)) == (31, 32), f"Expected 31/32, got {hits}/{len(anchored)}"
    assert mismatches == [(58, 2, '404', 'ва', 'вы')], f"Unexpected mismatches: {mismatches}"
    print(f"[PASS] f.0732 vs f.0754 against key375_v2: {hits}/{len(anchored)} ({100*hits/len(anchored):.1f}%), mismatch={mismatches[0]}")

    # 9,999-permutation shuffled-key null test (within each rank)
    rng = random.Random(42)
    r1_codes = [c for (rk, c) in sorted(t_v2) if rk == 1]
    r1_bgs = [t_v2[(1, c)]['bg'] for c in r1_codes]
    r2_codes = [c for (rk, c) in sorted(t_v2) if rk == 2]
    r2_bgs = [t_v2[(2, c)]['bg'] for c in r2_codes]

    n_perm = 9999
    ge_count = 0
    null_scores = []
    for _ in range(n_perm):
        rng.shuffle(r1_bgs)
        rng.shuffle(r2_bgs)
        m1 = dict(zip(r1_codes, r1_bgs))
        m2 = dict(zip(r2_codes, r2_bgs))
        sc = 0
        for _, rk, code, bg in anchored:
            if (m1 if rk == 1 else m2)[code] == bg:
                sc += 1
        null_scores.append(sc)
        if sc >= hits:
            ge_count += 1
    p_val = (ge_count + 1) / (n_perm + 1)
    print(
        f"[PASS] 9,999-perm shuffled-key null on f.0732: observed={hits}/32, "
        f"null_mean={sum(null_scores)/n_perm:.3f}, null_max={max(null_scores)}, "
        f"ge={ge_count}/{n_perm}, p={p_val:.4f}"
    )

    # Optional relative cross-check against ../dudout/table375_K2.json when present
    k2_path = HERE.parent / 'dudout' / 'table375_K2.json'
    if k2_path.is_file():
        k2_raw = json.loads(k2_path.read_text(encoding='utf-8'))
        k2 = {(int(k.split('|')[1]), k.split('|')[0]): list(v) for k, v in k2_raw.items()}
        k2_hits = k2_tot = 0
        for k, (code, bg) in enumerate(zip(trs732, bgs754)):
            rk = 1 if k % 2 == 0 else 2
            if (rk, code) in k2:
                k2_tot += 1
                if bg in k2[(rk, code)]:
                    k2_hits += 1
        assert (k2_hits, k2_tot) == (44, 45), f"Expected 44/45 vs K2 on f.0732, got {k2_hits}/{k2_tot}"
        overlap = set(t_v4) & set(k2)
        agree = sum(1 for key in overlap if t_v4[key]['bg'] in k2[key])
        assert (agree, len(overlap)) == (577, 581), f"Expected 577/581 vs K2, got {agree}/{len(overlap)}"
        print(f"[PASS] Relative cross-check vs ../dudout/table375_K2.json: f.0732={k2_hits}/{k2_tot} (97.8%), table overlap={agree}/{len(overlap)} (99.31%)")
    else:
        print("[INFO] ../dudout/table375_K2.json not present in this checkout; skipped optional K2 cross-check")

    # Verify SHA256SUMS.txt if present
    sums_path = HERE / 'SHA256SUMS.txt'
    if sums_path.is_file():
        for line in sums_path.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            expected, rel = line.split('  ', 1)
            actual = hashlib.sha256((HERE / rel).read_bytes()).hexdigest()
            assert actual == expected, f"SHA-256 mismatch for {rel}: {actual} != {expected}"
        print("[PASS] SHA256SUMS.txt verified")


if __name__ == '__main__':
    main()
