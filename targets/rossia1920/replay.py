"""Replay the five ROSSIA telegrams from Chicherin to Litvinov (Moscow to Copenhagen, 1920).

Run from the repository root with NumPy installed:  python3 targets/rossia1920/replay.py

For each telegram the script
  1. rebuilds the fitted stream from the first transcription (first/page*.txt, or page*.txt when the telegram was not
     re-collated) and the edits used in the key search, and checks it against fitted_ciphertext.txt;
  2. checks that the scan-collated transcription (page*.txt) differs from the first one only where collation.tsv says,
     applies the edition edits and checks the edition stream (ciphertext.txt);
  3. decrypts both streams with the frozen key (keys.json), re-encrypts them, and compares decryption.txt;
  4. replays the saved controls on the fitted stream: 2,000 and 200 random keys, the matched plant and the optimised
     shuffle (saved in controls.json), and the independent sample transcription (blind_groups.txt);
  5. audits the word alignment of the edition (alignment.tsv, or revised_alignment.tsv) and measures cipher words
     and holes with the rule in measure(); the counts must equal those in profile.json.
The language model and the frozen Russian corpus come from the stomoniakov1921 target. No solver run or network.
Other folders (kopp1920, violet1920) import this file and call run() with their own list of telegrams.
"""
import csv
import hashlib
import json
import random
import re
import statistics
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'stomoniakov1921'))
from verify_stomoniakov import build_kn_probs, dec_col, load_frozen_wikipedia, translit_1921

HOLE = re.compile(r'…|\.\.\.|неясн|непрочит|не прочит')


def rows(path):
    with path.open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def stream(path):
    return ''.join(path.read_text(encoding='utf-8').split())


def page_groups(folder):
    return [(p.name, li, gi, g) for p in sorted(folder.glob('page*.txt'))
            for li, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1)
            for gi, g in enumerate(line.split(), 1)]


def apply_edits(groups, path):
    groups = list(groups)
    if path.exists():
        for row in rows(path):
            i = int(row['group']) - 1
            assert groups[i] == row['source'], (path, row)
            groups[i] = '' if row['used'] == '<omit>' else row['used']
    return ''.join(groups)


def streams(folder):
    """(first groups, edition groups, fitted stream, edition stream) of one telegram."""
    first = page_groups(folder / 'first') if (folder / 'first').is_dir() else page_groups(folder)
    pages = page_groups(folder)
    expected = [g for *_, g in first]
    where = {(p, li, gi): i for i, (p, li, gi, _) in enumerate(first)}
    if (folder / 'collation.tsv').exists():
        for row in rows(folder / 'collation.tsv'):
            i = where[(row['page'], int(row['line']), int(row['group_in_line']))]
            assert expected[i] == row['first_transcription'] and row['scan'] != row['first_transcription'], row
            expected[i] = row['scan']
    assert [g for *_, g in pages] == expected, f'{folder.name}: page files differ from the collation table'
    edits_first = folder / 'edits_first.tsv'
    fitted = apply_edits([g for *_, g in first], edits_first if edits_first.exists() else folder / 'edits.tsv')
    edition = apply_edits([g for *_, g in pages], folder / 'edits.tsv')
    fitted_file = folder / 'fitted_ciphertext.txt'
    assert fitted == stream(fitted_file if fitted_file.exists() else folder / 'ciphertext.txt')
    assert edition == stream(folder / 'ciphertext.txt')
    return [g for *_, g in first], [g for *_, g in pages], fitted, edition


def blind(groups, sample, start, skip=()):
    region = [g for g in groups[start - 1:] if g not in skip][:len(sample)]
    pairs = list(zip(region, sample, strict=True))
    return (sum(a == b for a, b in pairs), sum(x == y for a, b in pairs for x, y in zip(a, b)),
            sum(max(len(a), len(b)) for a, b in pairs))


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


def plant_and_shuffle(ident, ct, order, saved, heldout):
    """The matched plant and the shuffled input saved with the key search; returns the decoded shuffle."""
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


def audit_words(path, plaintext, full=False):
    """Check every unit's offsets against the plaintext; return the units in order with gaps marked."""
    items, end = [], 0
    for row in rows(path):
        start, stop = int(row['start']), int(row['end'])
        assert start >= end and plaintext[start:stop] == row['raw'], (path, start)
        if full:
            assert start == end, (path, start)
        if start > end:
            items.append(('gap', start - end))
        end = stop
        if row['strict'] == 'separator':
            continue
        assert row['strict'] in ('1', '0'), row
        reading = row.get('reading') or row.get('revised_reading') or row.get('initial_reading') or ''
        kind = 'read' if row['strict'] == '1' else ('unread' if HOLE.search(reading) else 'hole')
        items.append((kind, stop - start))
    if full:
        assert end == len(plaintext), path
    if end < len(plaintext):
        items.append(('gap', len(plaintext) - end))
    return items


def measure(items):
    """Cipher words and holes of a run-on text. Every aligned unit is one word: read when strict, a hole when any
    letter is supplied, corrected or masked. An unread stretch, and any letters outside the alignment, count as
    max(1, round(letters / L)) hole words, where L is the mean length of the telegram's read words."""
    lengths = [n for kind, n in items if kind == 'read']
    mean = statistics.mean(lengths)
    words = read = 0
    for kind, n in items:
        if kind in ('gap', 'unread'):
            words += max(1, round(n / mean))
        else:
            words += 1
            read += kind == 'read'
    return words, words - read


def run(here, docs, extra=None, sub='', others=()):
    """Replay the listed telegrams of a folder (in here/sub/<id>); others are documents of the folder replayed by
    its own code. Returns (words read, cipher words) over the counted texts."""
    keys = json.loads((here / 'keys.json').read_text(encoding='utf-8'))
    controls = json.loads((here / 'controls.json').read_text(encoding='utf-8'))
    profile = json.loads((here / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    assert set(keys) == set(docs) == set(controls)
    assert {r['catalogue'] for r in rows(here / 'sources.tsv')} == {d['id'] for d in profile['documents']} == set(texts) == set(docs) | set(others)
    wiki = load_frozen_wikipedia()
    heldout = translit_1921(wiki[int(len(wiki) * 0.6):], 2026, False)
    _, prob = build_kn_probs(heldout, 4)
    log_prob = np.log(np.maximum(prob[4], 1e-12)).ravel()
    total_words = total_read = 0
    print('telegram  slots  z2000  z200  edition z200  shuffle z200  blind (first)  blind (collated)  edition words read')
    for ident in docs:
        folder, saved, key = here / sub / ident, controls[ident], keys[ident]
        order = key['readout_order_zero_based']
        assert sorted(order) == list(range(key['width']))
        first, pages, fitted, edition = streams(folder)
        assert len(fitted) == len(edition) and set(fitted + edition) <= set('abcdefghijklmnopqrstuvwxyz?')
        initial_order = key.get('initial_order_zero_based', order)
        fitted_plain = dec_col(fitted, initial_order)
        plain = dec_col(edition, order)
        assert enc(plain, order) == edition and enc(fitted_plain, initial_order) == fitted
        assert plain == stream(folder / 'decryption.txt')
        if (folder / 'fitted_decryption.txt').exists():
            assert dec_col(fitted, order) == stream(folder / 'fitted_decryption.txt')
        if initial_order != order:
            assert fitted_plain == stream(folder / 'initial_decryption.txt')
        sample = (folder / 'blind_groups.txt').read_text(encoding='utf-8').split()
        skip = saved.get('blind_skip', [])
        b1 = blind(first, sample, saved['blind_start_group'], skip)
        assert b1 == (saved['blind_groups_exact'], saved['blind_letters_exact'], saved['blind_letters_compared'])
        b2 = blind(pages, sample, saved['blind_start_group'], skip)
        if 'collated_blind_groups_exact' in saved or pages != first:
            assert b2 == (saved['collated_blind_groups_exact'], saved['collated_blind_letters_exact'],
                          saved['blind_letters_compared']), (ident, b2)
        # the first word count, made on the fitted text with the initial key
        if (folder / 'first_alignment.tsv').exists() or 'strict' in saved:
            first_al = folder / ('first_alignment.tsv' if (folder / 'first_alignment.tsv').exists() else 'alignment.tsv')
            items = audit_words(first_al, fitted_plain, full=saved.get('first_full', False))
            assert (sum(k == 'read' for k, _ in items), sum(k in ('read', 'hole', 'unread') for k, _ in items)) == \
                (saved['strict'], saved['aligned_units']), ident
        # statistics on the fitted stream with the key as fitted
        mu, sd, maximum = random_baseline(fitted, initial_order, int(ident), 2000, log_prob)
        initial_lp = lp4(fitted_plain, log_prob)
        z2000 = round((initial_lp - mu) / sd, 2)
        assert z2000 == saved['z2000'] and initial_lp > maximum, (ident, z2000)
        mu, sd, maximum = random_baseline(fitted, initial_order, int(ident) + 99991, 200, log_prob)
        assert round((initial_lp - mu) / sd, 2) == saved['z200'], ident
        z_edition = round((lp4(plain, log_prob) - mu) / sd, 2)
        assert z_edition == saved.get('edition_z200', saved.get('revised_z200', saved['z200'])), (ident, z_edition)
        assert lp4(plain, log_prob) > maximum
        zshuffle = ''
        if 'planted_solver_order' in saved:
            shuffled = plant_and_shuffle(int(ident), fitted, initial_order, saved, heldout)
            zshuffle = round((lp4(shuffled, log_prob) - mu) / sd, 2)
            assert zshuffle == saved['shuffled_z200'] and lp4(plain, log_prob) > lp4(shuffled, log_prob)
        # the edition: word alignment and the read bar
        al = folder / ('revised_alignment.tsv' if (folder / 'revised_alignment.tsv').exists() else 'alignment.tsv')
        items = audit_words(al, plain, full=saved.get('edition_full', False))
        words, holes = measure(items)
        entry = texts[ident]
        assert (entry.get('cipher_words'), entry.get('holes')) == (words, holes), (ident, words, holes)
        if entry.get('state') != 'decoded, not read':
            total_words += words
            total_read += words - holes
        if extra:
            extra(ident, folder, plain)
        print(f'{ident:>8}  {len(edition):5}  {z2000:5.2f}  {saved["z200"]:5.2f}  {z_edition:12.2f}  {str(zshuffle):>12}  '
              f'{b1[0]}/{len(sample)} groups  {b2[0]}/{len(sample)} groups  {words - holes}/{words}')
    return total_read, total_words


def check_share(here, total_read, total_words):
    out = json.loads((here / 'profile.json').read_text(encoding='utf-8'))['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(total_read / total_words, 6)
    print(f'{total_read} of {total_words} cipher words read in the counted texts ({total_read / total_words:.1%}).')


def check_6243(ident, folder, plain):
    if ident != '6243':
        return
    end = 0
    for row in rows(folder / 'parallel.tsv'):
        end = plain.index(row['literal_in_key_output'], end) + len(row['literal_in_key_output'])
    print('    6243: the three clauses of the 1920 press release lie in order in the edition')


def main():
    read, words = run(HERE, ['6245', '6217', '6284', '6604', '6243'], check_6243)
    check_share(HERE, read, words)
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    assert keys['6245']['readout_order_zero_based'] == keys['6604']['readout_order_zero_based']


if __name__ == '__main__':
    main()
