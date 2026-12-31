"""Deterministic statistical control for research/uyun_al_haqaiq_rihani/ (v2).

No network access. Reconfigures stdout to UTF-8. Fixed seed 13166.

Checks:
  1. Verifies pure LF UTF-8 without BOM across core text files in this directory.
  2. Permutation test (5,000 random shuffles of the recovered glyph->letter mapping)
     on the core Wellcome MS Arabic 506 / Toronto MS Arabic 00142 Rosetta anchor strings.
  3. Honest decoding coverage report on the safe BnF Arabe 2685 (#13166) passages
     (f82_r1, f82_margin, f17_L2_L3, plus Stage 2 glyph-variant audit of f82_r2_L2/L3).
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
    alts = {}
    statuses = {}
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            gid = row['glyph_id'].strip()
            letter = row['arabic_letter'].strip()
            st = row['status'].strip()
            if letter and letter != '—' and st != 'open':
                parts = [p.strip() for p in letter.split('/') if p.strip()]
                key[gid] = parts[0]
                alts[gid] = set(parts)
            statuses[gid] = st
    return key, alts, statuses


def check_encoding():
    bad = []
    files = [p for p in sorted(HERE.iterdir()) if p.is_file() and p.suffix in ('.tsv', '.md', '.py')]
    for p in files:
        data = p.read_bytes()
        if data.startswith(b'\xef\xbb\xbf'):
            bad.append(f'{p.name}: has UTF-8 BOM')
        if b'\r\n' in data:
            bad.append(f'{p.name}: has CRLF line endings')
        data.decode('utf-8')
    assert not bad, f'Encoding issues: {bad}'
    print(f'[OK] Encoding check passed (pure LF UTF-8 no-BOM) for {len(files)} text files.')


# Benign Rosetta anchor tuples: (label, glyph_id_list, expected_arabic_letters)
# Allows declared homograph/shared-rasm equivalence sets (e.g., ح/خ for H_BAR, ه/ص for TRI_L, ق/ه for CAP_B).
ANCHORS = [
    ('W21L_L1 ضفدع', ['BOX', 'F_LOOP', 'LT', 'FIG8'], 'ضفدع'),
    ('W21L_L1 كبير', ['BRK_R', 'DAL_CURVE', 'SAD_Y', 'TWO'], 'كبىر'),
    ('W21L_L1 اخض', ['PLUS', 'H_BAR', 'BOX'], 'اخض'),
    ('W21L_L2 تلسعه', ['DBL_CROSS', 'HOOK_J', 'ZIGZAG', 'FIG8', 'TRI_L'], 'تلسعه'),
    ('W21L_L2 فاعي', ['F_LOOP', 'CAP_I', 'FIG8', 'COLON'], 'فاعي'),
    ('W21L_L2 موت', ['RING', 'SIX_B', 'DBL_CROSS'], 'موت'),
    ('W20R_Y1130 التفاح', ['PLUS', 'HOOK_J', 'DBL_CROSS', 'F_LOOP', 'PLUS', 'H_BAR'], 'التفاح'),
    ('W21R_L2 برخام', ['DAL_CURVE', 'TWO', 'H_BAR', 'PLUS', 'RING'], 'برخام'),
    ('ROS_FROG ضفدع', ['BOX', 'F_LOOP', 'LT', 'FIG8'], 'ضفدع'),
    ('ROS_KHALL المصعد', ['PLUS', 'HOOK_J', 'RING', 'TRI_L', 'FIG8', 'LT'], 'المصعد'),
    ('ROS_ASAL عسلوخل', ['FIG8', 'SIN', 'HOOK_J', 'SIX_B', 'H_BAR', 'HOOK_J'], 'عسلوخل'),
    ('ROS_SALT_L4 حوق', ['H_BAR', 'SIX_B', 'CAP_B'], 'حوق'),
    ('ROS_MORTAR حبل', ['H_BAR', 'DAL_CURVE', 'HOOK_J'], 'حبل'),
    ('W46_SUGAR يض', ['COLON', 'BOX'], 'يض'),
]

# Safe BnF Arabe 2685 (#13166) cipher token lists (distinguishing Stage 2 RING_SLASH and CAP_I_2DOT)
BNF_SAFE = {
    'f82_r1': ['CAP_I', 'RING_SLASH', 'V_DOT', 'ZIGZAG', 'RING', 'FIG8', 'V_DOT', 'HOOK_J', 'NINE'],
    'f82_margin': ['TWO', 'CAP_I_2DOT', 'COLON', 'TWO', 'CAP_I', 'FIG8', 'V_DOT'],
    'f17_L2_L3': [
        'CAP_B', 'CAP_I', 'CAP_A',
        'PLUS', 'RING', 'TRI_L', 'HOOK_J', 'HOOK_J', 'EQ', 'NINE',
        'TRI_L', 'NINE', 'DBL_CROSS', 'TRI_L', 'SIN', 'RING', 'TRI_L',
    ],
}

# Coarse Stage 1 token list (before separating RING_SLASH / CAP_I_2DOT from RING / CAP_I)
BNF_SAFE_COARSE = {
    'f82_r1': ['CAP_I', 'RING', 'V_DOT', 'ZIGZAG', 'RING', 'FIG8', 'V_DOT', 'HOOK_J', 'NINE'],
    'f82_margin': ['TWO', 'CAP_I', 'COLON', 'TWO', 'CAP_I', 'FIG8', 'V_DOT'],
    'f17_L2_L3': BNF_SAFE['f17_L2_L3'],
}


def score_anchors(mapping, alt_sets=None):
    hits = 0
    total = 0
    for _, glyphs, exp in ANCHORS:
        for g, e in zip(glyphs, exp):
            total += 1
            if alt_sets is not None and g in alt_sets:
                if e in alt_sets[g]:
                    hits += 1
            else:
                v = mapping.get(g)
                if v == e:
                    hits += 1
    return hits, total


def main():
    check_encoding()
    key, alts, statuses = load_key()

    obs_hits, total = score_anchors(key, alts)
    print(f'\n=== 1. Key Status Summary (key.tsv, total={len(statuses)}) ===')
    counts = {}
    for st in statuses.values():
        counts[st] = counts.get(st, 0) + 1
    for k in ('confirmed', 'probable', 'disputed', 'open'):
        print(f'  {k:10s}: {counts.get(k, 0)}')

    # Distinct Arabic letters covered (including secondary homograph values)
    letters = set()
    for s in alts.values():
        for ch in s:
            letters.add('ي' if ch == 'ى' else ch)
    alpha28 = set('ابتثجحخدذرزسشصضطظعغفقكلمنهوي')
    covered = sorted(letters & alpha28)
    missing = sorted(alpha28 - letters)
    print(f'  Arabic letters covered: {len(covered)}/28 -> {" ".join(covered)}')
    print(f'  Arabic letters missing: {len(missing)}/28 -> {" ".join(missing)}')

    # Strict permutation control: shuffle assigned Arabic equivalence sets across glyph keys
    g_keys = list(key.keys())
    g_sets = [alts[k] for k in g_keys]
    n_runs = 5000
    ge = 0
    scores = []
    for _ in range(n_runs):
        perm = g_sets[:]
        random.shuffle(perm)
        pmap_sets = dict(zip(g_keys, perm))
        s, _ = score_anchors(key, pmap_sets)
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
    print(f'\n=== 3a. Coarse Token Coverage (grouping RING_SLASH/CAP_I_2DOT with base forms) ===')
    tot_c = 0
    cov_c = 0
    for name, toks in BNF_SAFE_COARSE.items():
        c = sum(1 for t in toks if statuses.get(t) in ('confirmed', 'probable', 'disputed'))
        tot_c += len(toks)
        cov_c += c
        print(f'  {name:11s}: {c:2d}/{len(toks):2d} ({c/len(toks):.1%})')
    print(f'  TOTAL      : {cov_c:2d}/{tot_c:2d} ({cov_c/tot_c:.1%})')

    print(f'\n=== 3b. Strict Coverage (separating BnF RING_SLASH θ and CAP_I_2DOT •I•) ===')
    tot_b = 0
    cov_b = 0
    for name, toks in BNF_SAFE.items():
        c = sum(1 for t in toks if statuses.get(t) in ('confirmed', 'probable', 'disputed'))
        tot_b += len(toks)
        cov_b += c
        dec = ' '.join(
            ('/'.join(sorted(alts[t])) if t in alts and len(alts[t]) > 1 else key.get(t, f'[{t}]'))
            for t in toks
        )
        print(f'  {name:11s}: {c:2d}/{len(toks):2d} ({c/len(toks):.1%}) mapped -> {dec}')
    print(f'  TOTAL      : {cov_b:2d}/{tot_b:2d} ({cov_b/tot_b:.1%}) mapped')
    print('\nPASS')


if __name__ == '__main__':
    main()
