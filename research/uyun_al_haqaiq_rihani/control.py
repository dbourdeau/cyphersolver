"""Deterministic statistical control for research/uyun_al_haqaiq_rihani/.

No network access. Reconfigures stdout to UTF-8. Fixed seed 13166.

Checks:
  1. Verifies pure LF UTF-8 without BOM across all files in this directory.
  2. Permutation test (5,000 random shuffles of the recovered glyph->letter mapping)
     on the core Wellcome MS Arabic 506 / Toronto MS Arabic 00142 Rosetta anchor strings
     (ضفدع, المصعد, عسل وخل, حوق of مسحوق, ضفدع كبير اخض, برخام).
  3. Honest decoding coverage report on the three inspected safe BnF Arabe 2685 (#13166)
     passages (view 82 R1, view 82 right margin, view 17 L2-L3), demonstrating why this
     is staged under research/ rather than targets/arabe2685/.
"""
import csv
import random
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
random.seed(13166)

HERE = Path(__file__).resolve().parent


def load_key():
    key = {}
    statuses = {}
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            gid = row['glyph_id'].strip()
            letter = row['arabic_letter'].strip()
            st = row['status'].strip()
            if letter and letter != '—' and st != 'open':
                key[gid] = letter.split('/')[0]  # primary rasm value (ح for ح/خ)
            statuses[gid] = st
    return key, statuses


def check_encoding():
    bad = []
    for p in sorted(HERE.iterdir()):
        if p.is_file():
            data = p.read_bytes()
            if data.startswith(b'\xef\xbb\xbf'):
                bad.append(f'{p.name}: has UTF-8 BOM')
            if b'\r\n' in data:
                bad.append(f'{p.name}: has CRLF line endings')
            data.decode('utf-8')
    assert not bad, f'Encoding issues: {bad}'
    print(f'[OK] Encoding check passed (pure LF UTF-8 no-BOM) for {len(list(HERE.iterdir()))} files.')


# Benign Rosetta anchor tuples: (label, glyph_id_list, expected_arabic_letters)
# Using ح/خ equivalence where H_BAR represents the shared rasm.
ANCHORS = [
    ('W21L_L1 ضفدع', ['BOX', 'F_LOOP', 'LT', 'FIG8'], 'ضفدع'),
    ('W21L_L1 اخض', ['PLUS', 'H_BAR', 'BOX'], 'اخض'),
    ('W21R_L2 برخام', ['DAL_CURVE', 'TWO', 'H_BAR', 'PLUS', 'RING'], 'برخام'),
    ('ROS_FROG ضفدع', ['BOX', 'F_LOOP', 'LT', 'FIG8'], 'ضفدع'),
    ('ROS_KHALL المصعد', ['PLUS', 'HOOK_J', 'RING', 'TRI_L', 'FIG8', 'LT'], 'المصعد'),
    ('ROS_ASAL عسلوخل', ['FIG8', 'SIN', 'HOOK_J', 'SIX_B', 'H_BAR', 'HOOK_J'], 'عسلوخل'),
    ('ROS_SALT_L4 حوق', ['H_BAR', 'SIX_B', 'CAP_B'], 'حوق'),
    ('ROS_MORTAR حبل', ['H_BAR', 'DAL_CURVE', 'HOOK_J'], 'حبل'),
]

# Safe BnF Arabe 2685 (#13166) cipher token lists (no blacklisted scans)
BNF_SAFE = {
    'f82_r1': ['CAP_I', 'RING', 'V_DOT', 'ZIGZAG', 'RING', 'FIG8', 'V', 'HOOK_J', 'NINE'],
    'f82_margin': ['TWO', 'CAP_I', 'COLON', 'TWO', 'CAP_I', 'FIG8', 'V'],
    'f17_L2_L3': [
        'CAP_B', 'CAP_I', 'CAP_A',
        'PLUS', 'RING', 'TRI_L', 'HOOK_J', 'HOOK_J', 'EQ', 'NINE',
        'TRI_L', 'NINE', 'DBL_CROSS', 'TRI_L', 'SIN', 'RING', 'TRI_L',
    ],
}


def score_anchors(mapping):
    hits = 0
    total = 0
    for _, glyphs, exp in ANCHORS:
        for g, e in zip(glyphs, exp):
            total += 1
            v = mapping.get(g)
            if v is None:
                continue
            if v == e or (g == 'H_BAR' and v in ('ح', 'خ') and e in ('ح', 'خ')):
                hits += 1
    return hits, total


def main():
    check_encoding()
    key, statuses = load_key()

    obs_hits, total = score_anchors(key)
    print(f'\n=== 1. Key Status Summary (key.tsv) ===')
    counts = {}
    for st in statuses.values():
        counts[st] = counts.get(st, 0) + 1
    for k in ('confirmed', 'probable', 'disputed', 'open'):
        print(f'  {k:10s}: {counts.get(k, 0)}')

    # Permutation control: shuffle assigned Arabic letters across the same glyph keys
    g_keys = list(key.keys())
    g_vals = list(key.values())
    n_runs = 5000
    ge = 0
    scores = []
    for _ in range(n_runs):
        perm = g_vals[:]
        random.shuffle(perm)
        pmap = dict(zip(g_keys, perm))
        s, _ = score_anchors(pmap)
        scores.append(s)
        if s >= obs_hits:
            ge += 1
    p_val = ge / n_runs
    print(f'\n=== 2. Rosetta Anchor Permutation Control ({n_runs} permutations, seed=13166) ===')
    print(f'  Observed exact letter matches: {obs_hits}/{total} ({obs_hits/total:.3f})')
    print(f'  Null distribution: mean={sum(scores)/n_runs:.2f}, max={max(scores)}, p={p_val:.6f}')
    assert obs_hits == total, f'Expected exact anchor agreement, got {obs_hits}/{total}'
    assert p_val == 0.0, f'Expected p=0.0 across {n_runs} permutations, got {p_val}'

    # Honest BnF Arabe 2685 (#13166) coverage report
    print(f'\n=== 3. Honest Coverage on Safe BnF Arabe 2685 (#13166) Passages ===')
    tot_b = 0
    cov_b = 0
    for name, toks in BNF_SAFE.items():
        c = sum(1 for t in toks if statuses.get(t) in ('confirmed', 'probable', 'disputed'))
        tot_b += len(toks)
        cov_b += c
        dec = ' '.join(key.get(t, f'[{t}]') for t in toks)
        print(f'  {name:11s}: {c:2d}/{len(toks):2d} ({c/len(toks):.1%}) mapped -> {dec}')
    print(f'  TOTAL      : {cov_b:2d}/{tot_b:2d} ({cov_b/tot_b:.1%}) mapped (insufficient for coherent Arabic break -> research/)')
    print('\nPASS')


if __name__ == '__main__':
    main()
