#!/usr/bin/env python3
"""Standalone deterministic verification script for Key No. 381 (nyconsulate1895).

Rebuilds key381_pure_190.tsv and key381_v2_253.tsv byte-for-byte from transcriptions/,
verifies:
  1. Worked examples (f.0790-0792): 109/109 (100%)
  2. Circular No. 6532 (f.0823-0824) vs seed (f.0791-0792 + f.0849 B01-B02): 14/14 (100%)
     + 9,999-permutation shuffled-key null test (p = 0.0001)
  3. Held-out Circular No. 5657 (f.0818-0819 vs f.0825 B01,B02,B04-B06) vs key381_pure_190:
     32/32 (100%) + 9,999-permutation shuffled-key null test (p = 0.0001)
  4. Blank B03_R2 check on f.0818-0819: 6/6 ink-verified B03_R1 anchor hits, mechanical
     unedited B03 decode, and explicit separation of probable model-inferred B03_R2.
"""
import hashlib
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
TR = HERE / 'transcriptions'

QUARANTINE_381 = {
    ('0849_B01_B02', 41),
    ('6532_0823_0824', 60),
    ('206_0847_0848', 59),  # -ого/-аго genitive variant on f.0848 ('втораго' vs cipher 'второго', II/043='то')
}


def load_triples(path: pathlib.Path):
    digs = []
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith(('BG_SEQ', 'B0', 'PT_CLEAR')):
            continue
        if ':' in line:
            line = line.split(':', 1)[1]
        digs.extend(re.findall(r'\d', line))
    s = ''.join(digs)
    rem = s[len(s) - (len(s) % 3):]
    return [s[i:i + 3] for i in range(0, len(s) - (len(s) % 3), 3)], rem


def load_pt_blocks(path: pathlib.Path):
    rows = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.match(r'(B\d+)_R([12]):\s*(.*)', line)
        if m:
            rows.setdefault(m.group(1), {})[int(m.group(2))] = m.group(3).split()
    out = {}
    for b, d in sorted(rows.items()):
        r1, r2 = d[1], d[2]
        assert len(r1) == len(r2)
        out[b] = [a + c for a, c in zip(r1, r2)]
    return out


def flatten_blocks(blocks, block_starts=None):
    res = []
    if block_starts is None:
        k = 0
        for b in sorted(blocks):
            for bg in blocks[b]:
                res.append((k, bg))
                k += 1
    else:
        for b, start_k in block_starts:
            for i, bg in enumerate(blocks[b]):
                res.append((start_k + i, bg))
    return res


def build_table(specs):
    table = {}
    for label, ct_fn, pt_fn, block_starts in specs:
        trs, _ = load_triples(TR / ct_fn)
        blocks = load_pt_blocks(TR / pt_fn)
        for k, bg in flatten_blocks(blocks, block_starts):
            if (label, k) in QUARANTINE_381:
                continue
            code = trs[k]
            rk = 1 if k % 2 == 0 else 2
            key = (rk, code)
            if key not in table:
                table[key] = {'bg': bg, 'sources': [label], 'count': 1}
            else:
                assert table[key]['bg'] == bg, f"Conflict {key}: {table[key]['bg']} vs {bg}"
                if label not in table[key]['sources']:
                    table[key]['sources'].append(label)
                table[key]['count'] += 1
    return table


def format_tsv(table):
    lines = ['rank\tcode\tbigram\tsources\tcount']
    for (rk, code), info in sorted(table.items()):
        lines.append(f"{rk}\t{code}\t{info['bg']}\t{','.join(info['sources'])}\t{info['count']}")
    return '\n'.join(lines) + '\n'


def shuffled_null_test(table, eval_items, n_perm=9999, seed=42):
    rng = random.Random(seed)
    r1_codes = [c for (rk, c) in sorted(table) if rk == 1]
    r1_bgs = [table[(1, c)]['bg'] for c in r1_codes]
    r2_codes = [c for (rk, c) in sorted(table) if rk == 2]
    r2_bgs = [table[(2, c)]['bg'] for c in r2_codes]

    anchored = [(rk, code, bg) for (rk, code, bg) in eval_items if (rk, code) in table]
    obs = sum(1 for (rk, code, bg) in anchored if table[(rk, code)]['bg'] == bg)
    ge = 0
    scores = []
    for _ in range(n_perm):
        rng.shuffle(r1_bgs)
        rng.shuffle(r2_bgs)
        m1 = dict(zip(r1_codes, r1_bgs))
        m2 = dict(zip(r2_codes, r2_bgs))
        sc = sum(1 for (rk, code, bg) in anchored if (m1 if rk == 1 else m2)[code] == bg)
        scores.append(sc)
        if sc >= obs:
            ge += 1
    p_val = (ge + 1) / (n_perm + 1)
    return obs, len(anchored), sum(scores) / n_perm, max(scores), ge, p_val


def main():
    spec_ex = ('example_0791_0792', 'c_example_0792.txt', 'p_example_0791_w24.txt', None)
    spec_849 = ('0849_B01_B02', 'c392_0849.txt', 'p392_0849_w24.txt', None)
    spec_6532 = ('6532_0823_0824', 'c6532_0823.txt', 'p6532_0824_w24.txt', None)
    spec_5657 = ('5657_0818_0825', 'c5657_0818_0819.txt', 'p5657_0825_w24.txt',
                 [('B01', 0), ('B02', 24), ('B04', 72), ('B05', 96), ('B06', 120)])

    # 1. Worked examples 109/109
    t_ex = build_table([spec_ex])
    trs_ex, _ = load_triples(TR / 'c_example_0792.txt')
    bgs_ex = flatten_blocks(load_pt_blocks(TR / 'p_example_0791_w24.txt'))
    ex_hits = sum(1 for k, bg in bgs_ex if t_ex[(1 if k % 2 == 0 else 2, trs_ex[k])]['bg'] == bg)
    assert (ex_hits, len(bgs_ex)) == (109, 109), f"Expected 109/109, got {ex_hits}/{len(bgs_ex)}"
    print(f"[PASS] Worked examples (f.0790-0792): {ex_hits}/{len(bgs_ex)} (100.0%), {len(t_ex)} unique codes")

    # 2. Seed (example_0791_0792 alone = 14/14; example + 0849 B01-B02 = 19/19) vs 6532 (f.0823-0824)
    trs_6532, _ = load_triples(TR / 'c6532_0823.txt')
    eval_6532 = [(1 if k % 2 == 0 else 2, trs_6532[k], bg)
                 for k, bg in flatten_blocks(load_pt_blocks(TR / 'p6532_0824_w24.txt'))
                 if ('6532_0823_0824', k) not in QUARANTINE_381]
    obs14, tot14, mean14, max14, ge14, p14 = shuffled_null_test(t_ex, eval_6532, n_perm=9999, seed=42)
    assert (obs14, tot14) == (14, 14), f"Expected 14/14 on 6532 vs example seed, got {obs14}/{tot14}"
    print(f"[PASS] f.0823-0824 vs example seed (98 codes): {obs14}/{tot14} (100.0%), 9,999-perm null mean={mean14:.3f}, max={max14}, ge={ge14}/9999, p={p14:.4f}")
    t_seed = build_table([spec_ex, spec_849])
    obs19, tot19, mean19, max19, ge19, p19 = shuffled_null_test(t_seed, eval_6532, n_perm=9999, seed=42)
    assert (obs19, tot19) == (19, 19), f"Expected 19/19 on 6532 vs example+0849, got {obs19}/{tot19}"
    print(f"[PASS] f.0823-0824 vs example+0849 ({len(t_seed)} codes): {obs19}/{tot19} (100.0%), 9,999-perm null mean={mean19:.3f}, max={max19}, ge={ge19}/9999, p={p19:.4f}")

    # 3. Pure 190 vs held-out 5657 (f.0818-0819 vs f.0825): 32/32 + 9,999-perm null
    t_190 = build_table([spec_ex, spec_849, spec_6532])
    t_253 = build_table([spec_ex, spec_849, spec_6532, spec_5657])
    assert len(t_190) == 190 and len(t_253) == 253
    assert format_tsv(t_190).encode('utf-8') == (HERE / 'key381_pure_190.tsv').read_bytes()
    assert format_tsv(t_253).encode('utf-8') == (HERE / 'key381_v2_253.tsv').read_bytes()
    print(f"[PASS] Byte-for-byte rebuild: key381_pure_190.tsv ({len(t_190)} codes), key381_v2_253.tsv ({len(t_253)} codes)")

    trs_5657, _ = load_triples(TR / 'c5657_0818_0819.txt')
    eval_5657 = [(1 if k % 2 == 0 else 2, trs_5657[k], bg)
                 for k, bg in flatten_blocks(load_pt_blocks(TR / 'p5657_0825_w24.txt'), spec_5657[3])]
    obs32, tot32, mean32, max32, ge32, p32 = shuffled_null_test(t_190, eval_5657, n_perm=9999, seed=42)
    assert (obs32, tot32) == (32, 32), f"Expected 32/32 on held-out 5657, got {obs32}/{tot32}"
    print(f"[PASS] Held-out f.0818-0819 vs key381_pure_190: {obs32}/{tot32} (100.0%), 9,999-perm null mean={mean32:.3f}, max={max32}, ge={ge32}/9999, p={p32:.4f}")

    # 4. B03 / B03_R2 check on f.0818-0819
    b03_r1 = None
    for line in (TR / 'f0825_b03_r1.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('B03_R1_ONLY:'):
            b03_r1 = line.split(':', 1)[1].strip().split()
    assert b03_r1 is not None and len(b03_r1) == 24
    r1_mech, r2_mech = [], []
    r1_hits = r1_tot = 0
    for col in range(24):
        k = 48 + col
        rk = 1 if k % 2 == 0 else 2
        code = trs_5657[k]
        if (rk, code) in t_253:
            bg = t_253[(rk, code)]['bg']
            r1_mech.append(bg[0])
            r2_mech.append(bg[1])
            if b03_r1[col] != '?':
                r1_tot += 1
                assert bg[0] == b03_r1[col], f"B03_R1 mismatch at col {col}"
                r1_hits += 1
        else:
            r1_mech.append('.')
            r2_mech.append('.')
    assert (r1_hits, r1_tot) == (6, 6), f"Expected 6/6 on B03_R1, got {r1_hits}/{r1_tot}"
    print(f"[PASS] B03_R1 ink-verified check vs key381_v2_253: {r1_hits}/{r1_tot} (100.0%)")
    print(f"       B03_R1 ink      : {''.join(b03_r1)}")
    print(f"       B03_R1 mech key : {''.join(r1_mech)}")
    print(f"       B03_R2 mech key : {''.join(r2_mech)}  (6/24 anchored; 0/4 complete sure words)")
    print("       B03_R2 probable : акого.-теперь-он-вступит  (model-inferred, probable, NOT sure)")

    # 5. Out-of-sample check of key381_v2_253 on f.0847 vs f.0848 + byte-for-byte key381_v3_294.tsv
    spec_206 = ('206_0847_0848', 'f0847_ct.txt', 'f0848_w24.txt', None)
    trs_206, rem_206 = load_triples(TR / 'f0847_ct.txt')
    assert len(trs_206) == 69 and rem_206 == '', f"Expected 69 triples (rem 0) on f.0847, got {len(trs_206)} (rem {rem_206!r})"
    eval_206 = [(1 if k % 2 == 0 else 2, trs_206[k], bg)
                for k, bg in flatten_blocks(load_pt_blocks(TR / 'f0848_w24.txt'))]
    obs24, tot25, mean25, max25, ge25, p25 = shuffled_null_test(t_253, eval_206, n_perm=9999, seed=42)
    assert (obs24, tot25) == (24, 25), f"Expected 24/25 on f.0847 vs f.0848, got {obs24}/{tot25}"
    print(f"[PASS] Blind f.0847 vs f.0848 against key381_v2_253: {obs24}/{tot25} (96.0%, 1 -ого/-аго variant II/043), 9,999-perm null mean={mean25:.4f}, max={max25}, ge={ge25}/9999, p={p25:.4f}")

    t_294 = build_table([spec_ex, spec_849, spec_6532, spec_5657, spec_206])
    r1_cnt = sum(1 for (rk, _) in t_294 if rk == 1)
    r2_cnt = sum(1 for (rk, _) in t_294 if rk == 2)
    assert (len(t_294), r1_cnt, r2_cnt) == (294, 147, 147), f"Expected 294 (147+147), got {len(t_294)} ({r1_cnt}+{r2_cnt})"
    assert format_tsv(t_294).encode('utf-8') == (HERE / 'key381_v3_294.tsv').read_bytes(), "Byte mismatch on key381_v3_294.tsv"
    print(f"[PASS] Byte-for-byte rebuild: key381_v3_294.tsv ({len(t_294)} codes: {r1_cnt} Rank 1 + {r2_cnt} Rank 2, 0 conflicts)")

    # 6. Verify SHA256SUMS.txt if present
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
