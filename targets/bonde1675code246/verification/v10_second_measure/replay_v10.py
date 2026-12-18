#!/usr/bin/env python3
"""replay_v10.py - replay, from files in this repository, the second measurement of 14 Dec 2026 on 113R L19-L33
(KEY_v10 of the main Bonde table, by mmcbratney, read through a fixed code shift). Writes nothing.

    python targets/bonde1675code246/verification/v10_second_measure/replay_v10.py

It checks, in order:
  1. KEY_v10 (targets/bonde1676/despatches/keys/KEY_v10.tsv) has the SHA-256 recorded in SHA256SUMS-prereg.txt;
  2. the shift rule, applied to it, gives exactly the values of key_v10_shift.tsv (the file that was measured);
  3. the agreement of the shifted key with the training key (training_key.tsv: 113R L01-L18 and 114L only) and with
     Viktor Kvant's System 2 table (contributor_kvant/nyckel_sys2.tsv);
  4. the score on the burnt passage with the functions of tools/holdout/measure.py (char metric, 1000 shuffled
     controls, seed 1676000), against SECOND_MEASURE_keyv10.json.
This is not a held-out test: the passage was burnt by verification/RESULT_v1.json on 7 Dec 2026 (see README.md).
The 161-169 part of the rule is fitted to our training key; KEY_v10's own values at 161-169 are printed in step 3b.
"""
import hashlib
import json
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent.parent                       # targets/bonde1675code246
ROOT = TARGET.parent.parent
sys.path.insert(0, str(ROOT / 'tools' / 'holdout'))
import measure  # noqa: E402

KEY_V10 = ROOT / 'targets' / 'bonde1676' / 'despatches' / 'keys' / 'KEY_v10.tsv'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(p):
    """code -> value, first two TAB columns, comment and header lines skipped."""
    d = {}
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        f = line.split('\t')
        if f[0].strip().isdigit():
            d[int(f[0])] = f[1].strip()
    return d


def v10_code(n):
    """The shift rule, fixed on the training key: 113R code n -> KEY_v10 code."""
    if 9 <= n <= 32:
        return n + 10
    if 33 <= n <= 160:
        return n + 9
    if 161 <= n <= 169:
        return 168 + (n - 161) % 3          # the vowel block: 168 å, 169 ä, 170 ö in KEY_v10
    return None


def main():
    ok = True
    recorded = dict(l.split()[::-1] for l in (HERE / 'SHA256SUMS-prereg.txt').read_text().splitlines()
                    if len(l.split()) == 2)
    got = sha(KEY_V10)
    print(f'1. KEY_v10 sha256 {got[:16]}... ' + ('matches' if got == recorded['KEY_v10.tsv'] else 'DIFFERS'))
    ok &= got == recorded['KEY_v10.tsv']

    v10 = table(KEY_V10)
    rebuilt = {}
    for n in range(1, 400):
        m = v10_code(n)
        if m is not None and m in v10 and not v10[m].startswith('['):
            rebuilt[n] = v10[m].replace('w', 'v')
    measured = table(HERE / 'key_v10_shift.tsv')
    same = rebuilt == measured
    print(f'2. shift rule on KEY_v10: {len(rebuilt)} codes, ' + ('identical to key_v10_shift.tsv' if same else 'DIFFERS'))
    ok &= same

    train = table(HERE / 'training_key.tsv')
    common = [n for n in train if n in measured]
    agree = [n for n in common if train[n] == measured[n]]
    rng = random.Random(1)
    vals = [measured[n] for n in common]
    chance = []
    for _ in range(10000):
        rng.shuffle(vals)
        chance.append(sum(1 for n, x in zip(common, vals) if train[n] == x))
    print(f'3a. training key: {len(agree)}/{len(common)} codes agree; shuffled values: mean '
          f'{statistics.mean(chance):.1f}, max {max(chance)} of 10000 (the shift was fitted on this key: not a test)')
    out = [n for n in common if not 161 <= n <= 169]
    print(f'    outside the fitted 161-169 block: {sum(train[n] == measured[n] for n in out)}/{len(out)}')
    sys2 = table(TARGET / 'contributor_kvant' / 'nyckel_sys2.tsv')
    c2 = [n for n in sys2 if n in measured]
    a2 = [n for n in c2 if sys2[n] == measured[n]]
    print(f'3b. System 2 table: {len(a2)}/{len(c2)} shared codes agree; differ: '
          + ', '.join(f'{n} {sys2[n]}/{measured[n]}' for n in c2 if sys2[n] != measured[n]))
    o2 = [n for n in c2 if not 161 <= n <= 169]
    print(f'    outside the fitted 161-169 block: {sum(sys2[n] == measured[n] for n in o2)}/{len(o2)}; '
          f'KEY_v10 unshifted at 161-169: ' + ', '.join(f'{n} {v10[n]}' for n in range(161, 170) if n in v10))

    key = measure.load_key(str(HERE / 'key_v10_shift.tsv'))
    groups = (TARGET / 'verification' / 'holdout_v1.txt').read_text(encoding='utf-8').split()
    ref = measure.norm((TARGET / 'verification' / 'reference_v1.txt').read_text(encoding='utf-8'))
    real = measure.score_char(groups, key, ref)
    codes = [g for g in groups if g not in ('|', '?')]
    used = sorted({g for g in codes if g in key})
    values = [key[c] for c in used]
    rng = random.Random(1676000)
    controls = []
    for _ in range(1000):
        v = values[:]
        rng.shuffle(v)
        k2 = dict(key)
        k2.update(zip(used, v))
        controls.append(measure.score_char(groups, k2, ref))
    controls.sort()
    res = json.loads((HERE / 'SECOND_MEASURE_keyv10.json').read_text(encoding='utf-8'))
    match = (round(real, 4) == res['score'] and round(controls[-1], 4) == res['controls']['best'])
    print(f'4. char score {real:.4f}; best of 1000 controls {controls[-1]:.4f}, mean {statistics.mean(controls):.4f}; '
          + ('matches SECOND_MEASURE_keyv10.json' if match else 'DIFFERS from SECOND_MEASURE_keyv10.json'))
    ok &= match
    # post hoc, not part of the run: the same key without the fitted 161-169 block
    k3 = {c: v for c, v in key.items() if not 161 <= int(c) <= 169}
    print(f'5. post hoc (not in the plan): without the fitted 161-169 rule, char score {measure.score_char(groups, k3, ref):.4f}')
    print('replay: ' + ('ok' if ok else 'MISMATCH'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
