"""Replay the ROSSIA telegrams from Chicherin to Litvinov (Moscow to Copenhagen, 1920).

Run from the repository root with NumPy installed:  python3 targets/rossia1920/replay.py

For the original control set the script
  1. rebuilds the fitted stream from the first transcription (first/page*.txt, or page*.txt when the telegram was not
     re-collated) and the edits used in the key search, and checks it against fitted_ciphertext.txt;
  2. checks that the scan-collated transcription (page*.txt) differs from the first one only where collation.tsv says,
     applies the edition edits and checks the edition stream (ciphertext.txt);
  3. decrypts both streams with the frozen key (keys.json), re-encrypts them, and compares decryption.txt;
  4. replays the saved controls on the fitted stream: 2,000 and 200 random keys, the matched plant and the optimised
     shuffle (saved in controls.json), and the internal sample transcription (blind_groups.txt) where there is one;
  5. audits the word alignment of the edition (alignment.tsv, or revised_alignment.tsv) and measures cipher words
     and holes with the rule in measure(); the counts must equal those in profile.json. Where the alignment has a
     latin column (the telegrams added in December 2026), every word counted as read must equal its cells;
  6. for a telegram kept in two copies (6603), rebuilds and decrypts the second copy (copy_b/) the same way and
     checks its cells in the alignment; a word counts as read when each letter stands in one of the copies.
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
from functools import lru_cache
from itertools import combinations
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
    insertions = []
    if path.exists():
        for row in rows(path):
            i = int(row['group']) - 1
            if row['source'] == '<missing>':
                assert 0 <= i <= len(groups) and set(row['used']) == {'?'}, (path, row)
                insertions.append((i, row['used']))
            else:
                assert groups[i] == row['source'], (path, row)
                groups[i] = '' if row['used'] == '<omit>' else row['used']
    for i, missing in sorted(insertions, reverse=True):
        groups.insert(i, missing)
    return ''.join(groups)


def check_manifest(folder):
    manifest = folder / 'SHA256SUMS.txt'
    if manifest.exists():
        for line in manifest.read_text(encoding='utf-8').splitlines():
            expected, file = line.split('  ', 1)
            normalized = (folder / file).read_bytes().replace(b'\r', b'')
            assert hashlib.sha256(normalized).hexdigest() == expected, (folder.name, file)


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


def audit_words(path, plaintext, full=False, second=None, third=None):
    """Check every unit's offsets against the plaintext; return the units in order with gaps marked. With a latin
    column, a unit counted as read must equal its cells (or, with multiple copies, take each letter from one copy)."""
    items, end = [], 0
    for row in rows(path):
        start, stop = int(row['start']), int(row['end'])
        assert start >= end and plaintext[start:stop] == row['raw'], (path, start)
        if second is not None:
            assert second[start:stop] == row['raw_b'], (path, start)
        if third is not None:
            assert third[start:stop] == row['raw_c'], (path, start)
        if 'latin' in row and row['strict'] == '1':
            if second is not None and third is not None:
                cells = list(zip(row['raw'], row['raw_b'], row['raw_c']))
            elif second is not None:
                cells = list(zip(row['raw'], row['raw_b']))
            else:
                cells = [(c,) for c in row['raw']]
            assert len(row['latin']) == len(cells) and all(x in c and x != '?' for x, c in zip(row['latin'], cells)), \
                (path, start, row['latin'])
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


def second_copy(folder, order):
    """The second copy of a telegram (copy_b/): rebuild its stream from the page files and edits, decrypt and check."""
    groups = [g for *_, g in page_groups(folder)]
    edition = apply_edits(groups, folder / 'edits.tsv')
    assert edition == stream(folder / 'ciphertext.txt')
    plain = dec_col(edition, order)
    assert enc(plain, order) == edition and plain == stream(folder / 'decryption.txt')
    return plain


@lru_cache(maxsize=1)
def score_model():
    wiki = load_frozen_wikipedia()
    heldout = translit_1921(wiki[int(len(wiki) * 0.6):], 2026, False)
    _, prob = build_kn_probs(heldout, 4)
    return heldout, np.log(np.maximum(prob[4], 1e-12)).ravel()


def run(here, docs, extra=None, sub='', others=()):
    """Replay the listed telegrams of a folder (in here/sub/<id>); others are documents of the folder replayed by
    its own code. Returns (words read, cipher words) over the counted texts."""
    keys = json.loads((here / 'keys.json').read_text(encoding='utf-8'))
    controls = json.loads((here / 'controls.json').read_text(encoding='utf-8'))
    profile = json.loads((here / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    assert set(keys) - set(others) == set(docs) == set(controls)
    assert {r['catalogue'] for r in rows(here / 'sources.tsv')} == {d['id'] for d in profile['documents']} == set(texts) == set(docs) | set(others)
    heldout, log_prob = score_model()
    total_words = total_read = 0
    print('telegram  slots  z2000  z200  edition z200  shuffle z200  blind (first)  blind (collated)  edition words read')
    for ident in docs:
        folder, saved, key = here / sub / ident, controls[ident], keys[ident]
        order = key['readout_order_zero_based']
        assert sorted(order) == list(range(key['width']))
        check_manifest(folder)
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
        if (folder / 'blind_groups.txt').exists():
            sample = (folder / 'blind_groups.txt').read_text(encoding='utf-8').split()
            skip = saved.get('blind_skip', [])
            b1 = blind(first, sample, saved['blind_start_group'], skip)
            assert b1 == (saved['blind_groups_exact'], saved['blind_letters_exact'], saved['blind_letters_compared'])
            b2 = blind(pages, sample, saved['blind_start_group'], skip)
            if 'collated_blind_groups_exact' in saved or pages != first:
                assert b2 == (saved['collated_blind_groups_exact'], saved['collated_blind_letters_exact'],
                              saved['blind_letters_compared']), (ident, b2)
        else:
            assert 'blind_start_group' not in saved, ident
            sample, b1, b2 = [], ('-',), ('-',)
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
        second = second_copy(folder / 'copy_b', order) if (folder / 'copy_b').is_dir() else None
        third = second_copy(folder / 'copy_c', order) if (folder / 'copy_c').is_dir() else None
        items = audit_words(al, plain, full=saved.get('edition_full', False), second=second, third=third)
        words, holes = measure(items)
        entry = texts[ident]
        assert (entry.get('cipher_words'), entry.get('holes')) == (words, holes), (ident, words, holes)
        if entry.get('state') != 'decoded, not read':
            total_words += words
            total_read += words - holes
        if extra:
            extra(ident, folder, plain)
        print(f'{ident:>8}  {len(edition):5}  {z2000:5.2f}  {saved["z200"]:5.2f}  {z_edition:12.2f}  {str(zshuffle):>12}  '
              f'{b1[0]}/{len(sample) or "-"} groups  {b2[0]}/{len(sample) or "-"} groups  {words - holes}/{words}')
    return total_read, total_words


def check_share(here, total_read, total_words):
    out = json.loads((here / 'profile.json').read_text(encoding='utf-8'))['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(total_read / total_words, 6)
    print(f'{total_read} of {total_words} cipher words read in the counted texts ({total_read / total_words:.1%}).')


def check_reception(ident, folder, plain):
    if ident == '6277':
        blind = rows(folder / 'blind_witness_groups.tsv')
        shared = [(r['typed'], r['manuscript']) for r in blind[:-1] if '-' not in (r['typed'], r['manuscript'])]
        comparable = [(a, b) for t, m in shared if len(t) == len(m) == 5 and '.' not in m
                      for a, b in zip(t, m) if a.isalpha() and b.isalpha()]
        assert (sum(a == b for a, b in comparable), len(comparable), len(shared)) == (454, 490, 104)
        collated = rows(folder / 'witness_groups.tsv')
        typed = ''.join(r['typed'] for r in collated)
        manuscript = ''.join(r['manuscript'] for r in collated)
        edition = ''.join(r['collated'] for r in collated)
        assert len(collated) == 178 and len(typed) == len(manuscript) == len(edition) == 886
        assert typed == stream(folder / 'ciphertext_typed.txt')
        assert manuscript == stream(folder / 'copy_b/ciphertext.txt')
        assert edition == stream(folder / 'ciphertext.txt')
        overlaps = [(a, b) for a, b in zip(typed, manuscript) if '?' not in (a, b)]
        assert (sum(a == b for a, b in overlaps), len(overlaps)) == (466, 511)
        order = json.loads((folder.parent / 'keys.json').read_text(encoding='utf-8'))[ident]['readout_order_zero_based']
        restored = ''.join(r['latin'] for r in rows(folder / 'alignment.tsv'))
        assert sum(c not in (a, b) for c, a, b in zip(restored, dec_col(typed, order),
                                                     dec_col(manuscript, order), strict=True)) == 67
        print('    6277: blind review 454/490, later collation 466/511, edition repairs 67 cells')
        return
    if ident == '6217':
        ct_a = stream(folder / 'ciphertext.txt')
        ct_b = stream(folder / 'copy_b' / 'ciphertext.txt')
        ct_c = stream(folder / 'copy_c' / 'ciphertext.txt')
        assert len(ct_c) == 605 and sum(ch != '?' for ch in ct_c) == 560
        ov_a = [(x, y) for x, y in zip(ct_a, ct_c) if '?' not in (x, y)]
        ov_b = [(x, y) for x, y in zip(ct_b, ct_c) if '?' not in (x, y)]
        assert (sum(x == y for x, y in ov_a), len(ov_a)) == (474, 554)
        assert (sum(x == y for x, y in ov_b), len(ov_b)) == (435, 493)
        pt_b = stream(folder / 'copy_b' / 'decryption.txt')
        pt_c = stream(folder / 'copy_c' / 'decryption.txt')
        for r in rows(folder / 'alignment.tsv'):
            a, b, lat = int(r['start']), int(r['end']), r['latin']
            if r['strict'] == 'separator':
                continue
            if (a, b) in ((320, 327), (366, 372), (428, 442)):
                assert r['strict'] == '0' and '[' in r['reading'], (a, b, r)
                continue
            if r['strict'] == '1':
                ab_ok = (plain[a:b] == lat) or (
                    all(x == y or '?' in (x, y) for x, y in zip(plain[a:b], pt_b[a:b]))
                    and all(c in (plain[i], pt_b[i]) for i, c in enumerate(lat, a))
                )
                maj_ok = all(
                    [s[i] for s in (plain, pt_b, pt_c) if s[i] != '?'].count(c)
                    > max(([s[i] for s in (plain, pt_b, pt_c) if s[i] != '?'].count(v)
                           for v in {s[i] for s in (plain, pt_b, pt_c) if s[i] != '?' and s[i] != c}), default=0)
                    for i, c in enumerate(lat, a)
                )
                assert ab_ok or maj_ok, (a, b, lat)
        print('    6217: Copy C 560/605 cells, agreement 474/554 with A and 435/493 with B; 3 resolved stretches kept bracketed')
        return
    if ident != '6243':
        return
    end = 0
    for row in rows(folder / 'parallel.tsv'):
        end = plain.index(row['literal_in_key_output'], end) + len(row['literal_in_key_output'])
    print('    6243: the three clauses of the 1920 press release lie in order in the edition')


def transcription_fields(path):
    return [field.replace('G', 'q') for line in path.read_text(encoding='utf-8').splitlines()
            if not line.startswith('#') for field in line.split()]


def check_pair_table(folder, edition, typed, manuscript):
    """Account for each raw field and each placed cell in all three full grids."""
    raw = {
        'T': transcription_fields(folder / 'typed_reception.txt'),
        'S': transcription_fields(folder / 'manuscript_reception.txt'),
    }
    used = {'T': [], 'S': []}
    table, left = (folder / 'pairs.tsv').read_text(encoding='utf-8').split('\n\n# fields left out\n')
    groups = list(csv.reader(table.splitlines()[1:], delimiter='\t'))
    placements = {(r['group'], r['copy']): r for r in rows(folder / 'placements.tsv')}
    end = 0
    for number, bounds, ti, t, si, m, text, rule, _ in groups:
        start, stop = map(int, bounds.split('-'))
        stop += 1
        assert start == end and int(number) == (start // 5) + 1, (folder, number)
        end = stop
        n = stop - start
        c = edition[start:stop]
        adjustment = placements.pop((number, 'collated'), None)
        if adjustment:
            assert text == adjustment['before']
            text = adjustment['after']
        assert c == text and 0 < n <= 5, (folder, number)
        for copy, index, field, aligned, label in (
            ('T', ti, t, typed[start:stop], 'typed'),
            ('S', si, m, manuscript[start:stop], 'st3' if folder.name == '6282' else 'st13'),
        ):
            indices = list(map(int, index.split(','))) if index else []
            used[copy].extend(indices)
            assert ' '.join(raw[copy][i - 1] for i in indices) == field, (folder, number, copy)
            if (number, label) in placements:
                assert placements.pop((number, label))['after'] == aligned, (folder, number, copy)
            expected_field = adjustment['after'] if adjustment and field == adjustment['field'] else field
            if len(field) == n:
                assert aligned == expected_field, (folder, number, copy)
            # Irregular fields can lose surplus letters or receive blank padding.
            # They cannot supply an alphabetic character absent from the raw field.
            letters = iter(field.replace(' ', ''))
            assert all(any(letter == x for letter in letters) for x in aligned if x != '?'), (
                folder, number, copy, field, aligned)
        if rule == 'R1':
            assert t == c
        elif rule == 'R2':
            assert m == c
        else:
            assert rule == 'R3'
            assert all(x in pair for x, pair in zip(c, zip(typed[start:stop], manuscript[start:stop])))
    assert end == len(edition) and not placements
    for row in csv.DictReader(left.splitlines(), delimiter='\t'):
        i, copy = int(row['index']), row['copy']
        assert row['reason'] and raw[copy][i - 1] == row['token']
        used[copy].append(i)
    for copy, fields in raw.items():
        assert sorted(used[copy]) == list(range(1, len(fields) + 1)), (folder, copy)


def run_two_receptions():
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    profile = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    _, log_prob = score_model()
    total_read, total_words = 0, 0
    for ident in TWO_RECEPTIONS:
        folder, key = HERE / ident, keys[ident]
        order = key['readout_order_zero_based']
        assert sorted(order) == list(range(key['width']))
        assert key['same_order_as'] in TELEGRAMS
        assert order == keys[key['same_order_as']]['readout_order_zero_based']
        check_manifest(folder)
        streams = [stream(folder / f'ciphertext{suffix}.txt') for suffix in ('', '_typed', '_manuscript')]
        assert len(set(map(len, streams))) == 1 and set(''.join(streams)) <= set('abcdefghijklmnopqrstuvwxyz?')
        check_pair_table(folder, *streams)
        plaintexts = []
        for n, (suffix, cipher) in enumerate(zip(('', '_typed', '_manuscript'), streams, strict=True)):
            plain = dec_col(cipher, order)
            assert plain == stream(folder / f'decryption{suffix}.txt') and enc(plain, order) == cipher
            plaintexts.append(plain)
            score = lp4(plain, log_prob)
            mean, sd, limit = random_baseline(cipher, order, int(ident) + n, 2000, log_prob)
            swaps = []
            for a, b in combinations(range(len(order)), 2):
                altered = order.copy()
                altered[a], altered[b] = altered[b], altered[a]
                swaps.append(lp4(dec_col(cipher, altered), log_prob))
            assert score > max(limit, max(swaps)), (ident, suffix)
            print(f'{ident}{suffix or "_collated"}: {len(cipher)} cells, z={(score - mean) / sd:.2f}, beats 2,000 random orders and {len(swaps)} single swaps')

        plain, typed, hand = plaintexts
        exact, assigned, end = 0, 0, 0
        gaps = []
        for row in rows(folder / 'alignment.tsv'):
            start, stop = int(row['start']), int(row['end'])
            assert start == end < stop
            end = stop
            assert (row['raw'], row['raw_t'], row['raw_b']) == (plain[start:stop], typed[start:stop], hand[start:stop])
            if row['strict'] == 'separator':
                assert row['latin'] == 'x' and stop == start + 1
                continue
            if not row['latin']:
                assert row['reading'] == '[…]' and row['strict'] == '0'
                gaps.append(stop - start)
                continue
            assigned += 1
            supported = all(letter in (a, b) for letter, a, b in
                            zip(row['latin'], typed[start:stop], hand[start:stop], strict=True))
            certain = supported and '[' not in row['reading'] and row['latin'] != 'tavronskih'
            assert str(int(certain)) == row['strict'], (ident, row)
            exact += int(certain)
        assert end == len(plain)
        words = assigned + len(gaps)
        assert (texts[ident]['cipher_words'], texts[ident]['holes'], texts[ident]['read_share']) == (
            words, words - exact, round(exact / words, 6))
        total_read += exact
        total_words += words
        print(f'{ident}: {exact}/{assigned} assigned words, {len(gaps)} unknown-extent gaps {gaps}; read bar {exact}/{words}')
    return total_read, total_words



MORE = {'9493': '6246', '9504': '6244', '9502': '6607', '9472': None, '9485': '6283', '9505': '6607', '9477': '6607', '6609': None,
        '10618': '6283', '9484': None, '9491': '9484', '9480': '6606', '9495': '6608', '12149': '6217', '6220': '6246', '6218': '6606'}
FOLLOWUP = {**MORE, '9488': '6607', '9496': '6607', '9473': '6244',
            '9498': '6276', '9497': '6607'}



def check_rescan(folder, fields):
    """Verify every field change, including fields which the grid masks for length."""
    first = folder / 'first' / 'transcription.txt'
    if not first.is_file():
        return
    original = read_fields(first)
    audit = rows(folder / 'collation.tsv')
    if folder.name == '9502':
        for r in audit:
            seq = original[r['section']]
            idx = int(r['source_field_1']) - 1
            assert seq[idx] == r['first'] and r['first'] != r['scan']
            seq[idx] = r['scan']
        assert original == fields
        return
    for name, groups in original.items():
        if name == 'body':
            continue
        for row in audit:
            index = row[name + '_field']
            if index != '-':
                i = int(index) - 1
                assert groups[i] == row[name + '_first']
                groups[i] = row[name + '_scan']
    assert original == fields


def aligned(groups, n, gaps=()):
    seq = iter(groups)
    body = []
    for f in range(1, (n + 4) // 5 + 1):
        length = min(5, n - len(body))
        g = '?' if f in gaps else next(seq)
        body.extend(g[:length] if len(g) in (5, length) else '?' * length)
    assert next(seq, None) is None and len(body) == n
    return ''.join(body)


def series618_cells(groups, omit=5):
    """Use physical five-slot fields. The suffix 967 leaves two missing cells."""
    assert len(groups) == 194 and [s.lower() for s in groups[3:5]] == ['iyeno', 'iyeno']
    return ''.join(re.sub('[^a-z]', '?', g) if len(g) == 5 else '?????'
                   for i, g in enumerate(groups, 1) if i != omit) + '??'


def check_series618(grid):
    """Separate the evacuation reading, the published decision and the closing."""
    folder = HERE / '10618'
    order = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))['6283']['readout_order_zero_based']
    audit = rows(folder / 'collation.tsv')
    al = rows(folder / 'alignment.tsv')

    def section(a, b):
        return [r for r in al if a <= int(r['start']) < b and r['strict'] != 'marker']

    exact = []
    for a, b, count, words in [(0, 536, 39, 81), (536, 760, 10, 28), (760, 957, 8, 22), (957, 967, 2, 2)]:
        part = section(a, b)
        sure = [r for r in part if r['strict'] == '1']
        assert (len(sure), len(part)) == (count, words)
        if not a:
            exact = sure
        print(f'10618 [{a},{b}): {len(sure)}/{len(part)} exact')
    # Two transcriptions of one sheet set. No pooling their letters.
    for col in ('first', 'second'):
        fields = [r[col] for r in audit]
        other = dec_col(series618_cells(fields), order)
        assert all(other[int(r['start']):int(r['end'])] == r['latin'] for r in exact)
    fields = [r['adopted'] for r in audit]
    variants = [dec_col(series618_cells(fields, omit), order) for omit in (4, 6, 7)]
    assert [r['latin'] for r in exact if any(v[int(r['start']):int(r['end'])] != r['latin']
                                            for v in variants)] == ['krasnyh']
    # Project the local mask from physical positions before removing the repeat.
    mask = ''.join(str(int(j % 37 >= 29)) for j in range(970) if not 20 <= j < 25) + '00'
    mask = dec_col(mask, order)
    assert all(mask[int(r['start']):int(r['end'])].count('1') == int(r['local_reserve']) for r in al)
    assert [(r['latin'], r['local_reserve']) for r in exact if int(r['local_reserve'])] == [('etoi', '1'), ('oblasti', '2')]
    observed = [i for i, flag in enumerate(mask) if flag == '1' and grid[i] != '?']
    assert (len(observed), sum(i < 536 for i in observed)) == (195, 9)
    # DSV VIII, no. 56b. Compare observed letters only, before editorial repair.
    matches = []
    compared = 0
    for row, printed in zip(section(760, 957), rows(folder / 'decree.tsv'), strict=True):
        assert (row['start'], row['end']) == (printed['start'], printed['end'])
        if printed['kind'] != 'exact_lex':
            continue
        for i, (wire, ref) in enumerate(zip(row['raw'], printed['comparison'], strict=True), int(row['start'])):
            if wire != '?':
                compared += 1
                if wire == ref:
                    matches.append(i)
    assert (len(matches), compared, len({i % len(order) for i in matches})) == (149, 159, 26)
    print('10618: 149/159 comparable letters match the printed decree across all 26 columns')
    # Retrospective checks on the edition, separately for Passage 1 and the full wire.
    _, log_prob = score_model()
    cipher = enc(grid, order)
    rng = random.Random(10618)
    trials = [rng.sample(order, len(order)) for _ in range(2000)]
    for i, j in combinations(range(len(order)), 2):
        swap = order.copy()
        swap[i], swap[j] = swap[j], swap[i]
        trials.append(swap)
    for end in (536, len(grid)):
        score = lp4(grid[:end], log_prob)
        assert all(lp4(dec_col(cipher, k)[:end], log_prob) < score for k in trials)
        print(f'10618 [0,{end}): beats 2,000 random orders and all 325 single swaps')


def check_335():
    """Compare the April order with its 276 neighbours on each full wire."""
    folder = HERE / '9484'
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    base = keys['6609']['readout_order_zero_based']
    variant = keys['9484']['readout_order_zero_based']
    assert base[-2:] == [3, 5] and variant == base[:-2] + [5, 3]
    orders = [base]
    for i, j in combinations(range(24), 2):
        order = base.copy()
        order[i], order[j] = order[j], order[i]
        orders.append(order)
    _, model = score_model()

    def compare(label, cipher, expected):
        scores = [lp4(dec_col(cipher, order), model) for order in orders]
        winner = orders[scores.index(max(scores))]
        assert winner == expected and scores.count(max(scores)) == 1, label
        print(f'{label}: 6609 {scores[0]:.4f}, 335 {scores[-1]:.4f}, best suffix {winner[-2:]}')

    other = read_fields(folder / 'comparison.txt')['body']
    assert len(other) == 194 and other[41:44] == ['?????', 'yiite', 'yised']
    for keep in range(41, 44):
        fields = other[:41] + [other[keep]] + other[44:]
        compare(f'1502 keep {keep+1}', ''.join(g if len(g) == 5 else '?????' for g in fields), variant)
    for i, copy in enumerate(followup_streams(HERE / '6609'), 1):
        compare(f'6609 copy {i}', copy, base)
    compare('6609', stream(HERE / '6609' / 'ciphertext.txt'), base)
    wire = stream(folder / 'ciphertext.txt')
    common = ''.join(r['common'] for r in rows(folder / 'collation.tsv'))
    compare('335', wire, variant)
    compare('335 agreements only', common, variant)
    grid = dec_col(wire, variant)
    assert lp4(grid, model) > random_baseline(wire, variant, 9484, 2000, model)[2]
    exact = [r for r in rows(folder / 'alignment.tsv') if r['strict'] == '1']
    for tape, order, missed in [(wire, base, [235, 314]), (common, variant, [84])]:
        plain = dec_col(tape, order)
        assert [int(r['start']) + 1 for r in exact
                if plain[int(r['start']):int(r['end'])] != r['latin']] == missed

    # Map each saved winning layout back to the positions it scored.
    reserve = {i for i in range(len(wire)) if i % 17 >= 11}
    seen = set()
    layouts = rows(folder / 'widths.tsv')
    assert [int(r['width']) for r in layouts] == list(range(14, 35))
    for row in layouts:
        width, n = int(row['width']), int(row['rows_scored'])
        order = [int(v) for v in row['send_order_zero_based'].split()]
        assert sorted(order) == list(range(width))
        cells = dec_col(''.join(map(chr, range(len(wire)))), order)
        used = set(map(ord, cells[:width*n]))
        if width == 24:
            assert order == variant and not used & reserve
        else:
            seen.update(used)
    assert len(reserve) == 144 and len(reserve & seen) == 140
    print('335: other widths exposed 140/144 reserve cells. Retrospective only.')


def check_12149():
    """Verify 12149 under the published 6217/6611 order against 2,000 random width-25 orders and all 300 single swaps."""
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    order = keys['12149']['readout_order_zero_based']
    assert keys['12149']['same_order_as'] == '6217' and order == keys['6217']['readout_order_zero_based']
    _, model = score_model()
    wire = stream(HERE / '12149' / 'ciphertext.txt')
    score = lp4(dec_col(wire, order), model)
    mu, sd, limit = random_baseline(wire, order, 12149, 2000, model)
    swaps = []
    for i, j in combinations(range(len(order)), 2):
        alt = order.copy()
        alt[i], alt[j] = alt[j], alt[i]
        swaps.append(lp4(dec_col(wire, alt), model))
    assert score > max(limit, max(swaps)), '12149'
    print(f'12149: z={(score - mu) / sd:.2f} vs 2,000 random width-25 orders, beats all {len(swaps)} single swaps (gap 680:5)')


def check_9495():
    """Verify 9495 under the published 6608 order against 2,000 random width-25 orders and all 300 single swaps."""
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    order = keys['9495']['readout_order_zero_based']
    assert keys['9495']['same_order_as'] == '6608' and order == keys['6608']['readout_order_zero_based']
    _, model = score_model()
    wire = stream(HERE / '9495' / 'ciphertext.txt')
    score = lp4(dec_col(wire, order), model)
    mu, sd, limit = random_baseline(wire, order, 9495, 2000, model)
    swaps = []
    for i, j in combinations(range(len(order)), 2):
        alt = order.copy()
        alt[i], alt[j] = alt[j], alt[i]
        swaps.append(lp4(dec_col(wire, alt), model))
    assert score > max(limit, max(swaps)), '9495'
    print(f'9495: z={(score - mu) / sd:.2f} vs 2,000 random width-25 orders, beats all {len(swaps)} single swaps (zero gaps)')


def check_6220():
    """Verify 6220 under the published 6246/6608 order against 2,000 random width-25 orders and all 300 single swaps."""
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    order = keys['6220']['readout_order_zero_based']
    assert keys['6220']['same_order_as'] == '6246' and order == keys['6246']['readout_order_zero_based']
    _, model = score_model()
    wire = stream(HERE / '6220' / 'ciphertext.txt')
    score = lp4(dec_col(wire, order), model)
    mu, sd, limit = random_baseline(wire, order, 6220, 2000, model)
    swaps = []
    for i, j in combinations(range(len(order)), 2):
        alt = order.copy()
        alt[i], alt[j] = alt[j], alt[i]
        swaps.append(lp4(dec_col(wire, alt), model))
    assert score > max(limit, max(swaps)), '6220'
    print(f'6220: z={(score - mu) / sd:.2f} vs 2,000 random width-25 orders, beats all {len(swaps)} single swaps (3 receptions)')


def check_6218():
    """Verify 6218 under the published 6606 order against 2,000 random width-24 orders and all 210 active-column single swaps."""
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    order = keys['6218']['readout_order_zero_based']
    assert keys['6218']['same_order_as'] == '6606' and order == keys['6606']['readout_order_zero_based']
    _, model = score_model()
    wire = stream(HERE / '6218' / 'ciphertext.txt')
    score = lp4(dec_col(wire, order), model)
    mu, sd, limit = random_baseline(wire, order, 6218, 2000, model)
    block_len = len(wire) // len(order)
    block_nonq = [sum(ch != '?' for ch in wire[k * block_len:(k + 1) * block_len]) for k in range(len(order))]
    active_swaps = []
    for i, j in combinations(range(len(order)), 2):
        if block_nonq[i] <= 2 or block_nonq[j] <= 2:
            continue
        alt = order.copy()
        alt[i], alt[j] = alt[j], alt[i]
        active_swaps.append(lp4(dec_col(wire, alt), model))
    assert len(active_swaps) == 210 and score > max(limit, max(active_swaps)), '6218'
    print(f'6218: z={(score - mu) / sd:.2f} vs 2,000 random width-24 orders, beats all {len(active_swaps)} active single swaps (5 gaps, 23-group outage)')


def more_streams(folder, fields):
    """First listed copy takes precedence where legible. Field numbers start at one."""
    check_rescan(folder, fields)
    ident = folder.name
    if ident == '9484':
        groups = fields['body']
        assert len(groups) == 82 and groups[:2] == ['?????'] * 2 and groups[-1] == 'obu'
        audit = rows(folder / 'collation.tsv')
        for i, (g, row) in enumerate(zip(groups, audit, strict=True), 1):
            assert int(row['field']) == i and row['adopted'] == g
            other = row['other_pass']
            common = ''.join(c if c == d else '?' for c, d in zip(g, other)) if len(g) == len(other) else '???'
            assert common == row['common']
        wire = ''.join(groups)
        assert len(wire) == 408 and wire.count('?') == 11
        return [wire]
    if ident == '10618':
        groups = fields['body']
        audit = rows(folder / 'collation.tsv')
        for i, (g, row) in enumerate(zip(groups, audit, strict=True), 1):
            assert int(row['field']) == i and row['adopted'] == g
        assert [(r['first'], r['adopted']) for r in audit if r['first'] != r['adopted']] == [
            ('gdrrv', 'qdrrv'), ('doges', 'doqes'), ('gkhtd', 'qkhtd')]
        wire = series618_cells(groups)
        assert wire == ''.join(r['used'] for r in audit if r['used'] != '<repeat>') + '??'
        return [wire]
    if ident == '9493':
        groups = fields['s10']
        audit = rows(folder / 'collation.tsv')
        assert len(groups) == len(audit) == 116
        for i, row in enumerate(audit, 1):
            assert int(row['source']) == i and row['adopted'] == groups[i - 1]
        # Source boxes 69–71 move across the plausible splits of the four missing groups.
        assert groups[68:71] == ['igzsr', '?llov', 'reoye']
        groups[68:71] = ['?????'] * 3
        return [aligned(groups, 600, {70, 71, 72, 73})]
    if ident == '9504':
        groups = fields['s6'] + fields['s6b']
        for row in rows(folder / 'collation.tsv'):
            i = int(row['index_1']) - 1
            assert groups[i] == row['first'] != row['closer']
            groups[i] = row['closer']
        assert groups[151:153] == ['hpaop', 'hpaop'] and groups[-1] == 'etuxx'
        del groups[152]
        # Mask the first letter of each overlong run where the two placements differ.
        assert groups[4:6] == ['umnp', 'megpeo'] and groups[67:69] == ['tilslp', 'ysloo']
        groups[67:69] = ['?????', 'ilslp', 'ysloo']
        groups[4:6] = ['?????', '?mnpm', 'egpeo']
        return [aligned(groups, 969, {44, 57, 58, 125, 126, 127, 128})]
    if ident == '6609':
        assert fields['s22'][84:86] == ['eicck', 'nnme']
        assert fields['s9'][:3] == ['mthei', 'vrjlc', 'kseva']
        skips = {1, 68, 82, 90, 99, 111, 127, 128, 135, 136, 137, 149, 159}
        return [aligned(fields['s22'], 792, skips), aligned(fields['s9'], 792)]
    if ident == '9472':
        assert fields['s9'][0] == 'eaiix' and fields['s9'][-1] == 'gku'
        return [aligned(fields['s9'], 378)]
    if ident == '9485':
        return [aligned(fields['s10'], 494), aligned(fields['s3'], 494, {*range(1, 7), 20, 21})]
    if ident == '9505':
        assert fields['ms'][-1] == 'ddn' and fields['s3'][-1] == 'ddndv'
        return [aligned(fields['ms'], 928, range(1, 16)),
                aligned(fields['s3'], 928, {82, 113, *range(170, 175)})]
    if ident == '9502':
        a, b, c, d, e = [fields[k] for k in ('s6', 't2', 't3', 't4', 't5')]
        assert b[-4:] == ['?????', '?riie', 'srjae', 'atbia'] and d[0] == 'ovcki'
        typed = a + b[:-4] + b[-2:] + c + d + e
        losses = {*range(38, 44), 85, 88, 89, 131, 132, 134, *range(140, 144)}
        x, y, z, w = [fields[k] for k in ('s10', 'm2', 'm3', 'm4')]
        assert x.pop(10) == 'yeseiy' and y.pop(24) == 'nnnea'
        assert y[-2:] == ['srjae', 'otbia'] and z[20:25] == ['thihr', 'ihlsa', 'pkiyp', 'ovc?i', 'o?lsi']
        missing = {*range(38, 57), *range(88, 109), 122, *range(140, 147), 153, 156}
        return [aligned(typed, 999, losses), aligned(x + y + z + w, 999, missing)]
    if ident == '9491':
        s10, kr = fields['s10'], fields['krakow']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        expected = list(init['s10'])
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['group_idx']) - 1
            # collation indices count the 192 body groups (after dropping -- and yiite at raw positions 42-43)
            raw_i = idx if idx < 41 else idx + 2
            assert expected[raw_i] == row['blind_first'] and row['blind_first'] != row['collated'], row
            expected[raw_i] = row['collated']
        assert s10 == expected and s10[41:44] == ['--', 'yiite', 'yised']
        a = []
        for i, g in enumerate(s10, 1):
            if i in (42, 43):
                continue
            if g == 'ivseli':
                a.append('?????')
            elif g in ('tsoo.', 'anoe', 'oors'):
                a.append(g.rstrip('.') + '?')
            else:
                assert len(g) == 5, (i, g)
                a.append(g)
        b = []
        for i, g in enumerate(kr, 1):
            b.append('?????' if g == 'mtii' else g)
            if i == 49:
                b.append('?????')
            if i == 76:
                b.extend(['?????'] * 96)
        assert len(a) == len(b) == 192
        return [''.join(a), ''.join(b)]
    if ident == '9480':
        s10, s22 = fields['s10'], fields['s22']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        exp_a, exp_b = list(init['s10']), list(init['s22'])
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['raw_idx']) - 1
            seq = exp_a if row['copy'] == 's10' else exp_b
            assert seq[idx] == row['blind_first'] and row['blind_first'] != row['collated'], row
            seq[idx] = row['collated']
        assert s10 == exp_a and s22 == exp_b and len(s10) == 226 and len(s22) == 76
        active = s10[:40] + s10[84:205] + s10[205:]
        assert len(active) == 182 and all(len(g) == 5 for g in active)
        a_fields = active[:127] + ['?????'] * 4 + active[127:165] + ['?????'] + active[165:181] + ['?????'] * 5 + active[181:]
        b_fields = []
        for i, g in enumerate(s22, 1):
            b_fields.append('?????' if i in (10, 28, 61, 62) else g)
            if i == 71:
                b_fields.extend(['?????', '?????'])
        b_fields.extend(['?????'] * (192 - len(b_fields)))
        assert len(a_fields) == len(b_fields) == 192
        return [''.join(a_fields), ''.join(b_fields)]
    if ident == '12149':
        s48, s50 = fields['s10_48n'], fields['s10_50n']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        exp_a, exp_b = list(init['s10_48n']), list(init['s10_50n'])
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['raw_idx']) - 1
            seq = exp_a if row['copy'] == 's10_48n' else exp_b
            assert seq[idx] == row['blind_first'] and row['blind_first'] != row['collated'], row
            seq[idx] = row['collated']
        assert s48 == exp_a and s50 == exp_b and len(s48) == 181 and len(s50) == 55
        assert s48[163:165] == ['pntg?', 'oqi??'] and s48[168:170] == ['?????', '?????'] and s48[172] == 'entgn'
        a_fields = (
            s48[:136] + ['?????'] + s48[136:153] + ['?????'] * 9
            + s48[153:163] + s48[165:168] + ['?????'] * 4 + s48[170:172] + s48[173:181]
        )
        b_fields = ['?????'] * 73 + s50[:3] + ['?????'] * 62 + s50[3:55]
        assert len(a_fields) == len(b_fields) == 190
        return [''.join(a_fields), ''.join(b_fields)]
    if ident == '9495':
        s11 = fields['s11']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        exp = list(init['s11'])
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['raw_idx']) - 1
            assert exp[idx] == row['blind_first'] and row['blind_first'] != row['collated'], row
            exp[idx] = row['collated']
        assert s11 == exp and len(s11) == 171
        assert s11[40] == 'ouoer' and s11[41] == s11[42] == 'ojoer' and s11[130] == s11[131] == 'tehlj' and s11[170] == 'veitri'
        body = []
        for i, g in enumerate(s11, 1):
            if i in (41, 43, 132):
                continue
            if i == 171:
                body.append('vei')
            else:
                assert len(g) == 5, (i, g)
                body.append(g)
        wire = ''.join(body)
        assert len(wire) == 838 and wire.count('?') == 1
        return [wire]
    if ident == '6220':
        lwow, s10, kr = fields['s_lwow'], fields['s10'], fields['s_krakow']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        exp_a, exp_b, exp_c = list(init['s_lwow']), list(init['s10']), list(init['s_krakow'])
        by_cp = {'s_lwow': exp_a, 's10': exp_b, 's_krakow': exp_c}
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['raw_idx']) - 1
            seq = by_cp[row['copy']]
            assert seq[idx] == row['blind_first'] and row['blind_first'] != row['collated'], row
            seq[idx] = row['collated']
        assert lwow == exp_a and s10 == exp_b and kr == exp_c
        assert (len(lwow), len(s10), len(kr)) == (175, 181, 163)
        assert lwow[96] == 'nveykbiq' and lwow[103:105] == ['cpm??', 'tg???'] and lwow[112] == '(iato)'
        def m5(g):
            if len(g) == 6 and g.endswith('?') and g[:-1].isalpha():
                g = g[:-1]
            return g if len(g) == 5 and all(ch in 'abcdefghijklmnopqrstuvwxyz?' for ch in g) else '?????'
        a_fields = (
            [m5(g) for g in lwow[:55]] + ['?????'] + [m5(g) for g in lwow[55:96]]
            + ['?????', '?????'] + [m5(g) for g in lwow[97:103]] + ['?????']
            + [m5(g) for g in lwow[105:112]] + [m5(g) for g in lwow[113:175]]
        )
        b_fields = [m5(g) for i, g in enumerate(s10, 1) if i not in (55, 98, 105, 114, 115, 120)]
        c_kept = [m5(g) for i, g in enumerate(kr, 1) if i not in (53, 54, 57, 59, 86)]
        c_miss = {17, 18, 19, 58, 100, 101, 102, 103, 104, 105, 160, 170, 171, 172, 173, 174, 175}
        c_it = iter(c_kept)
        c_fields = ['?????' if s in c_miss else next(c_it) for s in range(1, 176)]
        assert len(a_fields) == len(b_fields) == len(c_fields) == 175
        for fi, (af, bf, cf) in enumerate(zip(a_fields, b_fields, c_fields), 1):
            if cf != '?????':
                hits = sum(1 for k in range(5) if cf[k] != '?' and cf[k] in (af[k], bf[k]))
                assert hits >= 3 or (fi == 91 and cf == 'oznir'), (fi, af, bf, cf, hits)
        return [''.join(a_fields), ''.join(b_fields), ''.join(c_fields)]
    if ident == '6218':
        s9 = fields['s9']
        init = read_fields(folder / 'initial' / 'transcription.txt')
        exp = list(init['s9'])
        for row in rows(folder / 'collation.tsv'):
            idx = int(row['raw_idx']) - 1
            assert exp[idx] == row['blind_first'] and row['blind_first'] != row['collated'], row
            exp[idx] = row['collated']
        assert s9 == exp and len(s9) == 165 and s9[84:87] == ['etetq', '?????', 'etetq']
        act = s9[:85] + s9[87:]
        assert act[34] == '?????' and act[57] == 'ondne' and act[117] == '?????' and act[153:155] == ['?????', '?????']
        slots = []
        for i, g in enumerate(act):
            if i == 34:
                slots.extend(['?????'] * 2)
                continue
            if i == 57:
                slots.append('?????')
            if i in (153, 154):
                if i == 153:
                    slots.extend(['?????'] * 23)
                continue
            slots.append(g if len(g) == 5 and all(ch in 'abcdefghijklmnopqrstuvwxyz?' for ch in g) else '?????')
            if i == 84:
                slots.append('?????')
        wire = ''.join(slots) + '?'
        assert len(wire) == 936
        return [wire]
    assert ident == '9477'
    t = [g for i, g in enumerate(fields['s6'], 1) if i not in (20, 25, 36, 129, 130)]
    slot = t.pop(155)
    assert slot == '?????' and fields['s10'][47] == 'oeeri'
    t.insert(47, '?????')
    m = []
    for i, g in enumerate(fields['s10'], 1):
        if i in (56, 117, 151):
            continue
        if i in (63, 157):
            m.append('?')
        m.extend(['?'] * 14 if i == 158 else [g])
    s6_s, s10_s = aligned(t, 998), aligned(m + ['?'], 998)
    # Third copy (CAW 653/2 p. 36, St. Rdt. Lwow): verify each placed field comes in order from [s_lwow]
    # and satisfies >=3/5 letter match against s6/s10 or is bracketed double-missing f51=rileo.
    st_rows = rows(folder / 'stations.tsv')
    lwow_raw = list(fields['s_lwow'])
    it = iter(lwow_raw)
    c_fields = []
    for fi, r in enumerate(st_rows):
        cf = r['s_lwow']
        c_fields.append(cf)
        if set(cf) == {'?'}:
            continue
        L = len(cf)
        found = False
        for tok in it:
            norm = tok[-L:] if len(tok) > L and tok.startswith('?') else tok[:L]
            if len(norm) < L:
                norm += '?' * (L - len(norm))
            if norm == cf:
                found = True
                break
        assert found, (fi + 1, cf)
        hits = sum(1 for k in range(L) if cf[k] != '?' and cf[k] in (r['s6'][k], r['s10'][k]))
        assert hits >= 3 or (fi == 50 and cf == 'rileo' and r['s6'] == '?????' and r['s10'] == '?????'), (fi + 1, cf, hits)
    return [s6_s, s10_s, ''.join(c_fields)]


def check_stations(folder, joined, copies):
    labels = {'9502': ('s6', 's10'), '6609': ('s22', 's9'), '9485': ('s10', 's3'),
              '9505': ('ms', 's3'), '9477': ('s6', 's10'), '9491': ('s10', 'krakow'),
              '9480': ('s10', 's22'), '12149': ('s10_48n', 's10_50n'), '6220': ('s_lwow', 's10')}
    if folder.name not in labels:
        assert len(copies) == 1
        return
    left, right = labels[folder.name]
    fields = rows(folder / 'stations.tsv')
    assert len(fields) == (len(joined) + 4) // 5
    for i, row in enumerate(fields):
        span = slice(5*i, 5*i+5)
        assert int(row['field_1']) == i+1 and row['joint'] == joined[span]
        assert (row[left], row[right]) == (copies[0][span], copies[1][span])
        if folder.name == '9477':
            assert row['s_lwow'] == copies[2][span]
        elif folder.name == '6220':
            assert row['s_krakow'] == copies[2][span]
        pairs = [(a, b) for a, b in zip(row[left], row[right], strict=True) if '?' not in (a, b)]
        assert len(pairs) == int(row['common_letters'])
        assert sum(a != b for a, b in pairs) == int(row['disagreements'])

def read_fields(path):
    """Keep all original field boundaries, including short groups."""
    fields = {'body': []}
    dest = fields['body']
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):
            continue
        if line.startswith('['):
            dest = fields.setdefault(line.strip('[]'), [])
        else:
            dest.extend(line.split())

    return fields


def followup_streams(folder):
    fields = read_fields(folder / 'transcription.txt')
    if folder.name in MORE:
        return more_streams(folder, fields)

    def cells(groups):
        return ''.join(g if re.fullmatch('[a-z?]{5}', g) else '?????' for g in groups)

    ident = folder.name
    a = fields['body']
    if ident == '9488':
        assert a[-1][:2] == 'ro'
        a.remove('ilru?')
        a.remove('cuail')
        return [cells(a[:-1]) + 'ro']
    if ident == '9473':
        assert a[122] == a[127] == 'gieya'
        return [cells(a[:122] + a[127:])]
    t, m = fields['T'], fields['M']
    if ident == '9497':
        assert t[60] == 'zelpnsthkd' and t[50] == 'edou' and t[55] == 'olbhn'
        assert m[55:57] == ['rzonh', 'vleln'] and m[-6:-4] == ['vnoaq', 'vnqaq']
        t[60:61] = ['zelpn', 'sthkd']
        t[55:56] = ['?????'] * 2
        t[50] = '?????'
        m.remove('vnoaq')
        assert t[-1] == m[-1] == 'ln'
        return [''.join(g) for g in (t, m)]
    if ident == '9496':
        assert t[0] == 'hsti' and m[0] == 'shest'
        t, m = t[1:], m[1:]
        assert t[3:5] == ['vnipacet', 'kcnigt']
        t[3:5] = ['vnipa', '?????', '?????']
        t.insert(27, '?????')
        assert t[98] == '??soa' and t[130:133] == ['uivm', 'nemse', 'tsanps']
        t[130:133] = ['?????'] * 7
        assert t[152:155] == ['senu', 'npgn', 'dotionc']
        t[152:155] = ['senun', 'pgndo', 'tionc']
        del t[98]
        assert t[-1] == m[-1] == 'dv'
        return ['hsti?' + cells(t[:-1]) + 'dv', '?????' + cells(m[:-1]) + 'dv']
    assert ident == '9498' and m[49] == 'oindo' and t[57] == '????' and t[73:75] == ['ernta', 'qqoga'] and m[74] == 'ehrnt'
    t[7:9] = ['nhnni', 'qtaos']
    t[93:94] = ['fteep', 'ikmim']
    del t[57]
    t[12:13] = ['bebmi', 'svdnt']
    del m[49]
    assert t[73:75] == ['ernta', 'qqoga']
    t[73:75] = ['?????', '?????']  # Lwów dropped h in ehrnt and doubled q in aqoga
    assert t[-1] == m[len(t) - 1] == 'reiva'
    t.extend(['?????'] * (len(m) - len(t)))
    for witness in (t, m):
        witness.insert(155, '?????')
    return [cells(t), cells(m)]


@lru_cache(None)
def followup_cells(ident):
    folder = HERE / ident
    check_manifest(folder)
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    key = keys[ident]
    order = key['readout_order_zero_based']
    sibling = FOLLOWUP[ident]
    assert key.get('same_order_as') == sibling
    if sibling:
        assert order == keys[sibling]['readout_order_zero_based']
    else:
        assert all(
            order != other['readout_order_zero_based']
            for k, other in keys.items()
            if k != ident and other.get('same_order_as') != ident
        )
    assert sorted(order) == list(range(key['width']))
    copies = followup_streams(folder)
    joined = ''.join(next((c for c in col if c != '?'), '?') for col in zip(*copies, strict=True))
    if ident in MORE:
        check_stations(folder, joined, copies)
    assert joined == stream(folder / 'ciphertext.txt')
    raw = []
    for s in [joined, *copies]:
        plain = dec_col(s, order)
        assert enc(plain, order) == s
        raw.append(plain)
    assert raw[0] == stream(folder / 'decryption.txt')
    return raw


def run_followup():
    profile = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    total = exact = 0
    for ident in FOLLOWUP:
        grid, *copies = followup_cells(ident)
        if ident == '9484':
            check_335()
        if ident == '9495':
            check_9495()
        if ident == '12149':
            check_12149()
        if ident == '6220':
            check_6220()
        if ident == '6218':
            check_6218()
        if ident == '10618':
            check_series618(grid)
        if ident == '9493':
            assert grid[283:290] == '??budet'
            assert grid[452:493] == 'formaobme?atovarovnato?arynaoiotricaetsia'
            audit = rows(HERE / ident / 'alignment.tsv')
            assert [sum(r['status'] == s for r in audit) for s in ('exact', 'corrected', 'unread')] == [37, 49, 12]
            assert sum(len(r['raw']) for r in audit if r['status'] == 'unread') == 74
            assert [r['reading'] for r in audit if r['start'] == '283'] == ['[?не]']
        if ident == '9504':
            assert grid[852:868] == 'dipia?noltysiach'
            audit = rows(HERE / ident / 'alignment.tsv')
            assert [sum(r['status'] == s for r in audit) for s in ('exact', 'corrected', 'unread')] == [26, 93, 24]
            assert sum(len(r['raw']) for r in audit if r['status'] == 'unread') == 131
            assert [r['reading'] for r in audit if r['start'] in ('852', '854')] == ['[…]', '[…]']
        if ident in ('9472', '9473'):
            assert 'kooych' in grid
        end = words = read = 0
        displayed = []
        items = []
        prior_9498_union = {183, 241, 271, 295, 319, 362, 405, 413, 539, 559, 670, 706, 803, 821}
        for r in rows(HERE / ident / 'alignment.tsv'):
            a, b = int(r['start']), int(r['end'])
            assert a == end < b and r['raw'] == grid[a:b]
            end = b
            assert r['copy_a'] == copies[0][a:b]
            assert r['copy_b'] == (copies[1][a:b] if len(copies) > 1 else '')
            if len(copies) > 2:
                assert r['copy_c'] == copies[2][a:b]
            latin = r['latin']
            if latin and set(latin) == {'x'}:
                assert len(latin) == b - a and r['strict'] == 'marker'
                continue
            displayed.append(r['reading'])
            assert not latin or len(latin) == b - a or ident in ('9491', '9480', '12149', '6220')
            if ident in ('9491', '9480'):
                no_dis = all(x == y or x == '?' or y == '?' for x, y in zip(copies[0][a:b], copies[1][a:b]))
                supported = bool(latin) and len(latin) == b - a and no_dis and (copies[0][a:b] == latin or copies[1][a:b] == latin)
            elif ident in ('9495', '6218'):
                supported = bool(latin) and len(latin) == b - a and copies[0][a:b] == latin
            elif ident == '6220':
                supported = bool(latin) and len(latin) == b - a and all(
                    [s[i] for s in copies if s[i] != '?'].count(c)
                    > max(([s[i] for s in copies if s[i] != '?'].count(v)
                           for v in {s[i] for s in copies if s[i] != '?' and s[i] != c}), default=0)
                    for i, c in enumerate(latin, a)
                )
            elif ident == '12149':
                no_dis = all(x == y or x == '?' or y == '?' for x, y in zip(copies[0][a:b], copies[1][a:b]))
                supported = bool(latin) and len(latin) == b - a and no_dis and grid[a:b] == latin
            elif ident == '9477':
                # Strict rule for added 3rd copy: preserve earlier 2-copy (s6, s10) exact words and count
                # new words from s_lwow only when every letter has strict 2-of-3 majority / zero disagreement.
                ab_ok = bool(latin) and all(c in {copies[0][i], copies[1][i]} for i, c in enumerate(latin, a))
                maj_ok = bool(latin) and all(
                    [s[i] for s in copies if s[i] != '?'].count(c)
                    > max(([s[i] for s in copies if s[i] != '?'].count(v)
                           for v in {s[i] for s in copies if s[i] != '?' and s[i] != c}), default=0)
                    for i, c in enumerate(latin, a)
                )
                supported = ab_ok or maj_ok
            elif ident == '9498':
                # Preserve earlier PR #2153 union-exact words; newly promoted words after the slip/scan collation
                # require zero A-vs-B disagreement (keeping conflicted [отсутствием], [Стоп.], [на], [Ленину] bracketed).
                no_dis = all(x == y or x == '?' or y == '?' for x, y in zip(copies[0][a:b], copies[1][a:b]))
                union_ok = bool(latin) and len(latin) == b - a and all(c in {s[i] for s in copies} for i, c in enumerate(latin, a))
                supported = union_ok and (no_dis or a in prior_9498_union)
            else:
                supported = bool(latin) and all(c in {s[i] for s in copies} for i, c in enumerate(latin, a))
            sure = supported and not (ident == '9473' and latin == 'sem')
            if ident in MORE:
                assert r['status'] in ('exact', 'corrected', 'unread')
                if r['status'] != 'unread':
                    assert supported == (r['status'] == 'exact'), (ident, a, b, latin, supported, r['status'])
                sure = supported and r['status'] == 'exact'
            assert str(int(sure)) == r['strict'] and sure == ('[' not in r['reading'])
            kind = 'read' if sure else ('unread' if r.get('status') == 'unread' else 'hole')
            items.append((kind, b - a))
            read += int(sure)
            words += 1  # one per bare mark of unknown extent
        assert end == len(grid)
        if ident in ('9480', '9495', '12149', '6220', '6218'):
            words, holes = measure(items)
            assert read == words - holes
        t = texts[ident]
        prose = (HERE / t['reading']).read_text(encoding='utf-8').splitlines()
        assert ' '.join(' '.join(l for l in prose if not l.startswith(('#', '>'))).split()) == ' '.join(displayed).replace('-] [', '-][')
        assert (t['cipher_words'], t['holes'], t['read_share']) == (words, words - read, round(read / words, 6))
        print(f'{ident}: {end} cells, {len(copies)} reception(s), {read}/{words} cipher words')
        if t['state'] == 'decoded, not read':
            continue
        total += words
        exact += read
    return exact, total


# Key replay adapter for docs/_replay.py. It covers the telegrams whose alignment.tsv has a latin column (including the
# follow-up intercepts and the uncounted fragment): each cell of the edition is a unit and the decryption is the key's output; the reading is
# the latin column, with every letter that differs from its cell in brackets. For a telegram kept in two copies the
# cell takes the first copy's letter (the second copy's where the first has none), and the second copy's letter is
# declared as the other value of that cell (POLYPHONY), since a word counts as read when each letter stands in one copy.
DIVIDED = False
SOURCES = {'key': 'keys.json', 'transcription': '<telegram>/ciphertext.txt (copy_b where present, transcription.txt for the follow-up)',
           'reading': '<telegram>/alignment.tsv, latin column'}


def _latin_folders():
    out = []
    for ident in TELEGRAMS + TWO_RECEPTIONS + list(FOLLOWUP):
        al = HERE / ident / 'alignment.tsv'
        if al.exists() and 'latin' in al.read_text(encoding='utf-8').split('\n', 1)[0].split('\t'):
            out.append(ident)
    return out


def _cells(ident):
    if ident in FOLLOWUP:
        _, *copies = followup_cells(ident)
        return tuple(copies)
    if ident in TWO_RECEPTIONS:
        return tuple(stream(HERE / ident / f'decryption_{which}.txt') for which in ('typed', 'manuscript'))
    plain = stream(HERE / ident / 'decryption.txt')
    copies = [plain]
    for sub in ('copy_b', 'copy_c'):
        if (HERE / ident / sub).is_dir():
            copies.append(stream(HERE / ident / sub / 'decryption.txt'))
    return tuple(copies)


def _poly():
    poly = {}
    for ident in _latin_folders():
        copies = _cells(ident)
        if len(copies) > 1:
            for i, col in enumerate(zip(*copies)):
                primary = next((c for c in col if c != '?'), None)
                if primary is None:
                    continue
                alts = list(dict.fromkeys(c for c in col if c != '?' and c != primary))
                if alts:
                    poly[f'{ident}:{i}'] = alts
    return poly


POLYPHONY = {}  # filled after TELEGRAMS is defined


def mechanical():
    out = []
    for ident in _latin_folders():
        copies = _cells(ident)
        words = []
        for row in rows(HERE / ident / 'alignment.tsv'):
            a, b = int(row['start']), int(row['end'])
            if a == b:
                continue
            word = []
            for i in range(a, b):
                v = next((c[i] for c in copies if c[i] != '?'), None)
                word.append((f'{ident}:{i}', v))
            words.append(word)
        out.append((ident, words))
    return out


def _bracket(latin, spans):
    """latin with every letter that does not stand in any copy's cell in brackets."""
    import difflib
    primary = ''.join(next((c for c in col if c != '?'), '?') for col in zip(*spans))
    if len(latin) == len(primary):
        bad = [x not in col for x, col in zip(latin, zip(*spans))]
    else:
        bad = [True] * len(latin)
        for i, j, n in difflib.SequenceMatcher(None, primary, latin, autojunk=False).get_matching_blocks():
            for k in range(n):
                bad[j + k] = False
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, primary, latin, autojunk=False).get_opcodes():
            if tag == 'delete':                         # a cell the reading leaves out: mark its neighbours
                for j in (j1 - 1, j1):
                    if 0 <= j < len(latin):
                        bad[j] = True
    out, inb = [], False
    for x, b in zip(latin, bad):
        if b and not inb:
            out.append('['); inb = True
        if not b and inb:
            out.append(']'); inb = False
        out.append(x)
    if inb:
        out.append(']')
    return ''.join(out)


def reading():
    out = {}
    for ident in _latin_folders():
        copies = _cells(ident)
        words = []
        for row in rows(HERE / ident / 'alignment.tsv'):
            a, b = int(row['start']), int(row['end'])
            spans = [c[a:b] for c in copies]
            if a == b:
                continue                       # a word supplied with no cell: nothing for the key to give
            if row['strict'] in ('separator', 'marker'):
                words.append('x' * (b - a) if all('x' in col for col in zip(*spans)) else '[' + 'x' * (b - a) + ']')
            elif not row['latin']:
                words.append('#' * (b - a))     # an unread stretch: one hole per cell
            elif ident in MORE and row['status'] == 'unread':
                words.append('[' + row['latin'] + ']')
            elif ident in TWO_RECEPTIONS and row['latin'] == 'tavronskih':
                words.append('[tavronskih]')
            elif ident in ('9491', '9480', '9495', '9498', '6217', '12149', '6220', '6218') and row['strict'] == '0':
                words.append('[' + row['latin'] + ']')
            else:
                words.append(_bracket(row['latin'], spans))
        out[ident] = ' '.join(words)
    return out


TELEGRAMS = ['6245', '6217', '6284', '6604', '6243', '6244', '6276', '6283', '6219', '6608', '6603', '6246', '6607', '6606', '6277', '6281', '6278']
TWO_RECEPTIONS = ['6282', '6611']
SAME_ORDER = [('6245', '6604'), ('6276', '6603'), ('6276', '6281'), ('6283', '6219'), ('6246', '6608'), ('6277', '6607'), ('6277', '6278'), ('6282', '6244'), ('6611', '6217')]
POLYPHONY.update(_poly())


def main():
    read, words = run(HERE, TELEGRAMS, check_reception, others=TWO_RECEPTIONS + list(FOLLOWUP))
    new_read, new_words = run_two_receptions()
    branch_read, branch_words = run_followup()
    check_share(HERE, read + new_read + branch_read, words + new_words + branch_words)
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    for a, b in SAME_ORDER:
        assert keys[a]['readout_order_zero_based'] == keys[b]['readout_order_zero_based'], (a, b)
    print('Shared orders: ' + ', '.join(f'{a} = {b}' for a, b in SAME_ORDER + [(k, v) for k, v in FOLLOWUP.items() if v]) + '.')


if __name__ == '__main__':
    main()
