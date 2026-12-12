"""Replay the twelve ROSSIA telegrams from Chicherin to Litvinov (Moscow to Copenhagen, 1920).

Run from the repository root with NumPy installed:  python3 targets/rossia1920/replay.py

For each telegram the script
  1. rebuilds the fitted stream from the first transcription (first/page*.txt, or page*.txt when the telegram was not
     re-collated) and the edits used in the key search, and checks it against fitted_ciphertext.txt;
  2. checks that the scan-collated transcription (page*.txt) differs from the first one only where collation.tsv says,
     applies the edition edits and checks the edition stream (ciphertext.txt);
  3. decrypts both streams with the frozen key (keys.json), re-encrypts them, and compares decryption.txt;
  4. replays the saved controls on the fitted stream: 2,000 and 200 random keys, the matched plant and the optimised
     shuffle (saved in controls.json), and the independent sample transcription (blind_groups.txt) where there is one;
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


def audit_words(path, plaintext, full=False, second=None):
    """Check every unit's offsets against the plaintext; return the units in order with gaps marked. With a latin
    column, a unit counted as read must equal its cells (or, with a second copy, take each letter from one copy)."""
    items, end = [], 0
    for row in rows(path):
        start, stop = int(row['start']), int(row['end'])
        assert start >= end and plaintext[start:stop] == row['raw'], (path, start)
        if second is not None:
            assert second[start:stop] == row['raw_b'], (path, start)
        if 'latin' in row and row['strict'] == '1':
            cells = list(zip(row['raw'], row['raw_b'])) if second is not None else [(c,) for c in row['raw']]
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
        items = audit_words(al, plain, full=saved.get('edition_full', False), second=second)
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


# Key replay adapter for docs/_replay.py. It covers the telegrams whose alignment.tsv has a latin column (the seven
# added in December 2026): each cell of the edition is a unit and the decryption is the key's output; the reading is
# the latin column, with every letter that differs from its cell in brackets. For a telegram kept in two copies the
# cell takes the first copy's letter (the second copy's where the first has none), and the second copy's letter is
# declared as the other value of that cell (POLYPHONY), since a word counts as read when each letter stands in one copy.
DIVIDED = False
SOURCES = {'key': 'keys.json', 'transcription': '<telegram>/ciphertext.txt (and copy_b/ciphertext.txt)',
           'reading': '<telegram>/alignment.tsv, latin column'}


def _latin_folders():
    out = []
    for ident in TELEGRAMS + TWO_RECEPTIONS:
        al = HERE / ident / 'alignment.tsv'
        if al.exists() and 'latin' in al.read_text(encoding='utf-8').split('\n', 1)[0].split('\t'):
            out.append(ident)
    return out


def _cells(ident):
    if ident in TWO_RECEPTIONS:
        return tuple(stream(HERE / ident / f'decryption_{which}.txt') for which in ('typed', 'manuscript'))
    plain = stream(HERE / ident / 'decryption.txt')
    second = stream(HERE / ident / 'copy_b' / 'decryption.txt') if (HERE / ident / 'copy_b').is_dir() else None
    return plain, second


def _poly():
    poly = {}
    for ident in _latin_folders():
        plain, second = _cells(ident)
        if second:
            for i, (a, b) in enumerate(zip(plain, second)):
                if a != '?' and b != '?' and a != b:
                    poly[f'{ident}:{i}'] = [b]
    return poly


POLYPHONY = {}  # filled after TELEGRAMS is defined


def mechanical():
    out = []
    for ident in _latin_folders():
        plain, second = _cells(ident)
        words = []
        for row in rows(HERE / ident / 'alignment.tsv'):
            a, b = int(row['start']), int(row['end'])
            if a == b:
                continue
            word = []
            for i in range(a, b):
                v = plain[i] if plain[i] != '?' else (second[i] if second and second[i] != '?' else None)
                word.append((f'{ident}:{i}', v))
            words.append(word)
        out.append((ident, words))
    return out


def _bracket(latin, cells, alt):
    """latin with every letter that does not stand in its cell (or the other copy's cell) in brackets."""
    import difflib
    if len(latin) == len(cells):
        bad = [x != c and x != o for x, c, o in zip(latin, cells, alt)]
    else:
        bad = [True] * len(latin)
        for i, j, n in difflib.SequenceMatcher(None, cells, latin, autojunk=False).get_matching_blocks():
            for k in range(n):
                bad[j + k] = False
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, cells, latin, autojunk=False).get_opcodes():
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
        plain, second = _cells(ident)
        words = []
        for row in rows(HERE / ident / 'alignment.tsv'):
            a, b = int(row['start']), int(row['end'])
            cells = plain[a:b]
            alt = second[a:b] if second else cells
            if a == b:
                continue                       # a word supplied with no cell: nothing for the key to give
            if row['strict'] == 'separator':
                words.append('x' if 'x' in (cells + alt) else '[x]')
            elif not row['latin']:
                words.append('#' * (b - a))     # an unread stretch: one hole per cell
            elif ident in TWO_RECEPTIONS and row['latin'] == 'tavronskih':
                words.append('[tavronskih]')
            else:
                words.append(_bracket(row['latin'], cells, alt))
        out[ident] = ' '.join(words)
    return out


TELEGRAMS = ['6245', '6217', '6284', '6604', '6243', '6244', '6276', '6283', '6219', '6608', '6603', '6246', '6607', '6606', '6277']
TWO_RECEPTIONS = ['6282', '6611']
SAME_ORDER = [('6245', '6604'), ('6276', '6603'), ('6283', '6219'), ('6246', '6608'), ('6277', '6607'), ('6282', '6244'), ('6611', '6217')]
POLYPHONY.update(_poly())


def main():
    read, words = run(HERE, TELEGRAMS, check_reception, others=TWO_RECEPTIONS)
    new_read, new_words = run_two_receptions()
    check_share(HERE, read + new_read, words + new_words)
    keys = json.loads((HERE / 'keys.json').read_text(encoding='utf-8'))
    for a, b in SAME_ORDER:
        assert keys[a]['readout_order_zero_based'] == keys[b]['readout_order_zero_based'], (a, b)
    print('Shared orders: ' + ', '.join(f'{a} = {b}' for a, b in SAME_ORDER) + '.')


if __name__ == '__main__':
    main()
