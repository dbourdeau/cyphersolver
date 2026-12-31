"""Deterministic self-check for research/uyun_al_haqaiq_rihani/ (v3).

No network access. Reconfigures stdout to UTF-8. Fixed seed 13166.

Checks:
  1. Verifies pure LF UTF-8 without BOM across core text files in this directory.
  2. Verifies every glyph ID referenced in rosetta_attestations.tsv exists in key.tsv.
  3. IN-SAMPLE Rosetta anchor consistency check (5,000 random shuffles of assigned
     glyph equivalence sets). NOTE: Because the anchor substrings are the exact
     aligned stretches from which the glyph values were proposed, this check
     confirms internal table consistency only — it is NOT an out-of-sample test
     of the key. A held-out passage fixed before reading would be required for
     independent validation.
  4. Tiered coverage report on the three counted safe BnF Arabe 2685 (#13166)
     passages (f82_r1, f82_margin, f17_L2_L3; 33 tokens total):
       - confirmed only
       - confirmed + probable (single values, excluding disputed)
       - confirmed + probable + disputed (strict, separating RING_SLASH / CAP_I_2DOT)
       - confirmed + probable + disputed (coarse, grouping RING_SLASH / CAP_I_2DOT)
     (f82_r2 L2/L3 are documented qualitatively in rosetta_attestations.tsv and are
     NOT included in the 33-token counts below.)
"""
import csv
import random
import re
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


def check_attestation_ids(statuses):
    missing = []
    with (HERE / 'rosetta_attestations.tsv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            seq = row['cipher_rtl'].strip()
            if seq in ('', 'none'):
                continue
            for tok in re.split(r'[\s|]+', seq):
                if tok in ('', '...', '[ون]', '[ن]'):
                    continue
                if tok not in statuses:
                    missing.append((row['id'], tok))
    assert not missing, f'Glyph IDs in rosetta_attestations.tsv missing from key.tsv: {missing}'
    print('[OK] All glyph IDs in rosetta_attestations.tsv are defined in key.tsv.')


# In-sample Rosetta anchor stretches used to derive the proposed table:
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

# Counted safe BnF Arabe 2685 (#13166) cipher token lists (33 tokens total; f82_r2 excluded from counts)
BNF_SAFE = {
    'f82_r1': ['CAP_I', 'RING_SLASH', 'V_DOT', 'ZIGZAG', 'RING', 'FIG8', 'V_DOT', 'HOOK_J', 'NINE'],
    'f82_margin': ['TWO', 'CAP_I_2DOT', 'COLON', 'TWO', 'CAP_I', 'FIG8', 'V_DOT'],
    'f17_L2_L3': [
        'CAP_B', 'CAP_I', 'CAP_A',
        'PLUS', 'RING', 'TRI_L', 'HOOK_J', 'HOOK_J', 'EQ', 'NINE',
        'TRI_L', 'NINE', 'DBL_CROSS', 'TRI_L', 'SIN', 'RING', 'TRI_L',
    ],
}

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
                if mapping.get(g) == e:
                    hits += 1
    return hits, total


def main():
    check_encoding()
    key, alts, statuses = load_key()
    check_attestation_ids(statuses)

    obs_hits, total = score_anchors(key, alts)
    print(f'\n=== 1. Key Status Summary (key.tsv, total={len(statuses)}) ===')
    counts = {}
    for st in statuses.values():
        counts[st] = counts.get(st, 0) + 1
    for k in ('confirmed', 'probable', 'disputed', 'open'):
        print(f'  {k:10s}: {counts.get(k, 0)}')

    letters = set()
    for s in alts.values():
        for ch in s:
            letters.add('ي' if ch == 'ى' else ch)
    alpha28 = set('ابتثجحخدذرزسشصضطظعغفقكلمنهوي')
    covered = sorted(letters & alpha28)
    missing = sorted(alpha28 - letters)
    print(f'  Arabic letters covered: {len(covered)}/28 -> {" ".join(covered)}')
    print(f'  Arabic letters missing: {len(missing)}/28 -> {" ".join(missing)}')

    # In-sample permutation consistency check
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
    print(f'\n=== 2. IN-SAMPLE Anchor Consistency Check ({n_runs} permutations, seed=13166) ===')
    print('  NOTE: In-sample only (not a held-out test of the key).')
    print(f'  Observed exact letter matches: {obs_hits}/{total} ({obs_hits/total:.3f})')
    print(f'  Null distribution: mean={sum(scores)/n_runs:.2f}, max={max(scores)}, p={p_val:.6f}')
    assert obs_hits == total, f'Expected exact in-sample anchor agreement, got {obs_hits}/{total}'

    print('\n=== 3. Tiered Coverage on Safe BnF Arabe 2685 (#13166) Passages (33 tokens) ===')
    tot_b = sum(len(v) for v in BNF_SAFE.values())
    for label, allowed, data in [
        ('confirmed only', {'confirmed'}, BNF_SAFE),
        ('confirmed + probable (excl. disputed)', {'confirmed', 'probable'}, BNF_SAFE),
        ('all assigned (strict, sep. θ & •I•)', {'confirmed', 'probable', 'disputed'}, BNF_SAFE),
        ('all assigned (coarse, base forms)', {'confirmed', 'probable', 'disputed'}, BNF_SAFE_COARSE),
    ]:
        cov = sum(1 for toks in data.values() for t in toks if statuses.get(t) in allowed)
        print(f'  {label:40s}: {cov:2d}/{tot_b} ({cov/tot_b:.1%})')

    print('\n  Per-passage strict breakdown (including disputed):')
    for name, toks in BNF_SAFE.items():
        c_conf = sum(1 for t in toks if statuses.get(t) == 'confirmed')
        c_cp = sum(1 for t in toks if statuses.get(t) in ('confirmed', 'probable'))
        c_all = sum(1 for t in toks if statuses.get(t) in ('confirmed', 'probable', 'disputed'))
        dec = ' '.join(
            ('/'.join(sorted(alts[t])) if t in alts and len(alts[t]) > 1 else key.get(t, f'[{t}]'))
            for t in toks
        )
        print(f'    {name:11s}: conf={c_conf}, conf+prob={c_cp}, all={c_all}/{len(toks)} -> {dec}')

    tri_l_f17 = BNF_SAFE['f17_L2_L3'].count('TRI_L')
    print(f'\n  TRI_L occurrences in f17_L2_L3: {tri_l_f17}/{len(BNF_SAFE["f17_L2_L3"])} (4/14 in L3 cipher tokens)')
    print('\nPASS')


if __name__ == '__main__':
    main()
