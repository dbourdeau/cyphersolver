"""Replay the seven CAW telegrams, their word counts, and the saved control fits.

Run with Python 3 and NumPy. The language model and frozen Russian corpus are
from the adjacent stomoniakov1921 target. No solver run or network is needed.
"""
import csv
import hashlib
import json
import random
import statistics
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'stomoniakov1921'))
from verify_stomoniakov import build_kn_probs, dec_col, load_frozen_wikipedia, translit_1921


def rows(path):
    with path.open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def stream(path):
    return ''.join(path.read_text(encoding='utf-8').split())


def audit_words(path, plaintext, full=False):
    count = exact = letters = end = 0
    for row in rows(path):
        start, stop = int(row['start']), int(row['end'])
        assert start >= end and plaintext[start:stop] == row['raw'], (path, start)
        if full:
            assert start == end
        end = stop
        if row['strict'] == 'separator':
            continue
        assert row['strict'] in ('1', '0')
        count += 1
        if row['strict'] == '1':
            exact += 1
            letters += stop - start
    if full:
        assert end == len(plaintext)
    return exact, count, letters


def check_witness(folder, ct, control):
    groups = [g for page in sorted(folder.glob('page*.txt')) for g in page.read_text().split()]
    sample = (folder / 'blind_groups.txt').read_text().split()
    start = control['blind_start_group'] - 1
    pairs = list(zip(groups[start:start + len(sample)], sample, strict=True))
    exact = sum(a == b for a, b in pairs)
    chars = sum(x == y for a, b in pairs for x, y in zip(a, b))
    total = sum(max(len(a), len(b)) for a, b in pairs)
    assert (exact, chars, total) == (control['blind_groups_exact'], control['blind_letters_exact'],
                                      control['blind_letters_compared'])
    edits = folder / 'edits.tsv'
    if edits.exists():
        for row in rows(edits):
            idx = int(row['group']) - 1
            assert groups[idx] == row['source']
            groups[idx] = '' if row['used'] == '<omit>' else row['used']
    assert ''.join(groups) == ct
    return f'{exact}/{len(sample)}'


def lp4(plaintext, log_prob):
    x = np.frombuffer(plaintext.encode('ascii'), dtype=np.uint8).astype(int) - 97
    a, b, c, d = x[:-3], x[1:-2], x[2:-1], x[3:]
    mask = (a >= 0) & (b >= 0) & (c >= 0) & (d >= 0)
    indices = ((a[mask] * 26 + b[mask]) * 26 + c[mask]) * 26 + d[mask]
    return float(log_prob[indices].mean())


def random_baseline(ct, order, seed, n, log_prob):
    rng = random.Random(seed)
    scores = []
    for _ in range(n):
        perm = order.copy()
        rng.shuffle(perm)
        scores.append(lp4(dec_col(ct, perm), log_prob))
    return statistics.mean(scores), statistics.pstdev(scores), max(scores)


def enc(plain, order):
    return ''.join(plain[i::len(order)] for i in order)


def controls_for(ident, ct, order, saved, heldout):
    rng = random.Random(ident)
    planted_key = list(range(len(order)))
    rng.shuffle(planted_key)
    assert planted_key == saved['planted_solver_order']
    plain = heldout[6100:6100 + len(ct)]
    plant = ''.join('?' if c == '?' else p for c, p in zip(ct, enc(plain, planted_key), strict=True))
    decoded = dec_col(plant, saved['planted_solver_order'])
    assert all(a == '?' or a == b for a, b in zip(decoded, plain, strict=True))
    known = [c for c in ct if c != '?']
    rng.shuffle(known)
    letters = iter(known)
    shuffled = ''.join('?' if c == '?' else next(letters) for c in ct)
    for label, sample in [('plant', plant), ('shuffle', shuffled)]:
        assert hashlib.sha256((sample + '\n').encode()).hexdigest() == saved[label + '_input_sha256']
    return dec_col(shuffled, saved['shuffled_solver_order'])


def main():
    keys = json.loads((HERE / 'keys.json').read_text())
    controls = json.loads((HERE / 'controls.json').read_text())
    assert set(controls) == set(keys) == {row['catalogue'] for row in rows(HERE / 'sources.tsv')}
    wiki = load_frozen_wikipedia()
    heldout = translit_1921(wiki[int(len(wiki) * 0.6):], 2026, False)
    _, prob = build_kn_probs(heldout, 4)
    log_prob = np.log(np.maximum(prob[4], 1e-12)).ravel()
    total = exact_letters = 0
    print('catalogue  slots  initial strict  edition strict  initial z2000  edition z200  shuffle z200  blind groups')
    for ident, key in keys.items():
        folder = HERE / ident
        saved = controls[ident]
        ct = stream(folder / 'ciphertext.txt')
        assert set(ct) <= set('abcdefghijklmnopqrstuvwxyz?')
        order = key['readout_order_zero_based']
        assert sorted(order) == list(range(key['width']))
        plain = dec_col(ct, order)
        assert plain == stream(folder / 'decryption.txt') and enc(plain, order) == ct
        blind = check_witness(folder, ct, saved)
        initial_order = key.get('initial_order_zero_based', order)
        initial = dec_col(ct, initial_order)
        full = (ident == '6208')
        exact, n, letters = audit_words(folder / 'alignment.tsv', initial, full)
        assert (exact, n) == (saved['strict'], saved['aligned_units'])
        first = f'{exact}/{n}'
        if initial_order != order:
            assert initial == stream(folder / 'initial_decryption.txt')
        revised = folder / 'revised_alignment.tsv'
        if revised.exists():
            exact, n, letters = audit_words(revised, plain, full=(ident == '6644'))
        exact_letters += letters
        total += len(ct)
        shuffled = controls_for(int(ident), ct, initial_order, saved, heldout)
        mu, sd, maximum = random_baseline(ct, initial_order, int(ident), 2000, log_prob)
        initial_lp = lp4(initial, log_prob)
        z2000 = round((initial_lp - mu) / sd, 2)
        assert z2000 == saved['z2000'] and initial_lp > maximum
        mu, sd, maximum = random_baseline(ct, initial_order, int(ident) + 99991, 200, log_prob)
        assert round((initial_lp - mu) / sd, 2) == saved['z200']
        edition_lp = lp4(plain, log_prob)
        z200 = round((edition_lp - mu) / sd, 2)
        shuffle_lp = lp4(shuffled, log_prob)
        zshuffle = round((shuffle_lp - mu) / sd, 2)
        assert z200 == saved.get('revised_z200', saved['z200']) and zshuffle == saved['shuffled_z200']
        assert edition_lp > max(maximum, shuffle_lp)
        print(f'{ident:>9}  {len(ct):5}  {first:>14}  {f"{exact}/{n}":>14}  {z2000:13.2f}  '
              f'{z200:12.2f}  {zshuffle:12.2f}  {blind:>12}')
    profile = json.loads((HERE / 'profile.json').read_text())
    assert {d['id'] for d in profile['documents']} == set(keys)
    assert {t['doc'] for t in profile['outcome']['texts']} == set(keys)
    assert profile['outcome']['fraction_read'] == round(exact_letters / total, 6)
    assert keys['6245']['readout_order_zero_based'] == keys['6604']['readout_order_zero_based']
    print(f'{exact_letters}/{total} cipher positions lie in strictly aligned words in the edition.')
    print(f'{len(keys)} exact round trips and planted controls passed.')


if __name__ == '__main__':
    main()
