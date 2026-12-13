"""Read a Cunha target. Word positions are one-based within the sign stream."""
import csv
import hashlib
import json
from pathlib import Path


def table(path):
    with path.open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def transcription(path):
    result = []
    for line in path.read_text(encoding='utf-8').splitlines():
        label, groups = line.split('\t')
        result.append((label, groups.split()))
    return result


def value(group, key, *, allow_doubt=False):
    if not allow_doubt and '?' in group:
        return None
    mapped = key.get(group.strip('?'))
    return None if mapped == '?' else mapped


def original(path):
    audit = path / 'audit-transcription.tsv'
    return audit if audit.exists() else path / 'transcription.tsv'


def load_key(folder, filename):
    return json.loads((folder / filename).read_text(encoding='utf-8'))


def alignment(folder):
    for letter in sorted((folder / 'letters').iterdir()):
        basis = load_key(letter, 'basis.json')
        key = load_key(folder, basis['alignment_key'])
        source = [g for _, row in transcription(original(letter)) for g in row]
        for row in table(letter / 'words.tsv'):
            start = int(row['start']) - 1
            groups = source[start:start + int(row['groups'])]
            yield letter.name + '/' + row['start'], groups, key, row


def mechanical(folder):
    for label, groups, key, _ in alignment(folder):
        # The old mixed-sign Hague alignment left doubtful signs unmapped.
        allow = folder.name != 'pacheco1702'
        yield label, [[(g, value(g, key, allow_doubt=allow)) for g in groups]]


def sha256_lf(path):
    """SHA-256 of a text file with every carriage return removed. The recorded hashes were taken on LF files, and
    Git on Windows (core.autocrlf) checks text files out with CRLF; no hashed file contains a carriage return."""
    return hashlib.sha256(path.read_bytes().replace(b'\r', b'')).hexdigest()


def hole_cause(groups, key):
    """Why a word slot is not a strict word: a doubtful sign, a sign without a value in the tested table, or a
    spelling outside the accepted list."""
    if any('?' in g for g in groups):
        return 'doubtful sign'
    if any(value(g, key) is None for g in groups):
        return 'sign without a value'
    return 'spelling'


def counted_key(folder, letter, basis):
    """The table the strict count uses: the local June key for 21 June 1698, otherwise the table before the test."""
    return load_key(folder, basis['alignment_key'] if letter.name == '16980621' else basis['alphabet_before'])


def read_share(folder):
    """Whole-letter read share (profile outcome.fraction_read), over every cipher group of every letter.

    Unit words: where words.tsv divides every sign of a letter into word slots, the share is strict words over all
    word slots. Unit tokens: where it covers only selected phrases (the Infante's letters), the share is the code
    groups inside strict words over all cipher groups; the groups outside the aligned phrases count as unread."""
    letters, causes, runs = [], {}, {}
    for letter in sorted((folder / 'letters').iterdir()):
        basis = load_key(letter, 'basis.json')
        key = counted_key(folder, letter, basis)
        stream = [g for _, gs in transcription(original(letter)) for g in gs]
        covered, strict, slots, strict_groups = set(), 0, 0, 0
        for row in table(letter / 'words.tsv'):
            start, n = int(row['start']) - 1, int(row['groups'])
            covered.update(range(start, start + n))
            slots += 1
            if row['strict'] == '1':
                strict += 1
                strict_groups += n
            else:
                cause = hole_cause(stream[start:start + n], key)
                causes[cause] = causes.get(cause, 0) + 1
        cipher = sum(g != '-19-' for g in stream)
        unaligned = [i for i in range(len(stream)) if i not in covered and stream[i] != '-19-']
        # unaligned runs, by what stands in the way: a doubtful sign (most at the gutter), a sign that has no value
        # even in the extended table, a sign valued only from the separate glossed sheet, or nothing
        reading = load_key(folder, basis['reading_key'])
        run = []
        for i in unaligned + [None]:
            if run and (i is None or i != run[-1] + 1):
                gs = [stream[j] for j in run]
                why = ('doubtful sign' if any('?' in g for g in gs) else
                       'code without a value' if any(value(g, reading) is None for g in gs) else
                       'value only from the glossed sheet' if any(value(g, key) is None for g in gs) else
                       'no obstacle found')
                runs[why] = runs.get(why, 0) + len(gs)
                run = []
            if i is not None:
                run.append(i)
        letters.append({'letter': letter.name, 'slots': slots, 'strict': strict, 'groups': cipher,
                        'strict_groups': strict_groups, 'unaligned': len(unaligned)})
    whole = all(r['unaligned'] == 0 for r in letters)
    unit = 'words' if whole else 'tokens'
    read = sum(r['strict'] if whole else r['strict_groups'] for r in letters)
    total = sum(r['slots'] if whole else r['groups'] for r in letters)
    return {'unit': unit, 'read': read, 'total': total, 'fraction': round(read / total, 3),
            'letters': letters, 'hole_causes': causes, 'unaligned_groups': runs}


def verify(folder):
    import re
    profile = load_key(folder, 'profile.json')
    docs = {d['id']: d for d in profile['documents']}
    for entry in load_key(folder / 'evidence', 'blind-comparison.json').values():
        if 'blind_sha256' in entry:
            source = folder / 'evidence' / entry['blind_file']
            assert sha256_lf(source) == entry['blind_sha256'], (source.name, 'hash')
    assert (folder / 'validation.tsv').read_text(encoding='utf-8') == validation_pairs(folder)
    for letter in sorted((folder / 'letters').iterdir()):
        basis = load_key(letter, 'basis.json')
        key = load_key(folder, basis['reading_key'])
        pre = load_key(folder, basis['alphabet_before'])
        counted_key = load_key(folder, basis['alignment_key']) if letter.name == '16980621' else pre
        source_rows = transcription(letter / 'transcription.tsv')
        actual = []
        for label, groups in source_rows:
            chars = []
            for index, group in enumerate(groups, 1):
                v = value(group, key)
                if letter.name == '16971007' and (label, index, group) == ('64.23', 10, '38'):
                    v = 'm'
                chars.append('[' + group + ']' if v is None else v)
            actual.append({'location': label, 'key_output': ''.join(chars)})
        assert actual == table(letter / 'decryption.tsv'), (letter.name, 'literal decryption')
        # The Prague dateline contains the day in clear, embedded in a cipher line.
        cipher_tokens = sum(g != '-19-' for _, groups in source_rows for g in groups)
        assert cipher_tokens == docs[letter.name]['length']['tokens']
        base = transcription(original(letter))
        if (letter / 'corrections.tsv').exists():
            revised = {line: list(gs) for line, gs in base}
            assert len(revised) == len(base)
            for edit in table(letter / 'corrections.tsv'):
                line = revised[edit['location']]
                position = int(edit['position']) - 1
                assert line[position] == edit['earlier']
                line[position:position + 1] = edit['reviewed'].split()
            assert list(revised.items()) == source_rows
        stream = [g for _, gs in base for g in gs]
        occupied = set()
        count = 0
        for row in table(letter / 'words.tsv'):
            start = int(row['start']) - 1
            end = start + int(row['groups'])
            assert 0 <= start < end <= len(stream) and not occupied.intersection(range(start, end))
            occupied.update(range(start, end))
            if row['strict'] != '1':
                continue
            signs = stream[start:end]
            if letter.name == '16971007' and row['qualification'] == '64.15 position 2 reviewed as 8':
                assert signs == ['18', '25']
                signs = dict(source_rows)['64.15'][1:3]
            # June retains the original editor's sign grades. The other
            # audits discard every slot containing an explicitly doubtful sign.
            assert all('?' not in s for s in signs), (letter.name, start)
            vals = [value(s, counted_key) for s in signs]
            assert None not in vals and ''.join(vals) == row['audit_output'], (letter.name, start)
            assert re.fullmatch('[a-zA-Z]+', row['audit_output']), row
            count += 1
        if not letter.name.startswith('592'):
            assert len(occupied) == len(stream)
        assert count == basis['strict'], (letter.name, count, basis['strict'])
        print(f'{letter.name}: {count} strict words; {len(occupied)}/{len(stream)} sign positions aligned')
    share = read_share(folder)
    outcome = profile['outcome']
    assert (outcome['fraction_read_unit'], outcome['fraction_read']) == (share['unit'], share['fraction']), share
    print(f"Whole letters: {share['read']}/{share['total']} {share['unit']} read = {share['fraction']}; "
          f"holes in word slots by cause {share['hole_causes']}"
          + (f"; unaligned groups by obstacle {share['unaligned_groups']}" if share['unaligned_groups'] else ''))


# A fixed, named sample for the upstream Portuguese character-model check.
# A boundary is an unread token, so no n-gram spans two unrelated passages.
SAMPLES = {
    'foyos1697': [('17060715', '')],
    'pacheco1702': [('17020421', '7R'), ('17020421', '8L')],
    'brochado1701a': [('17010330', ''), ('17010406', ''), ('17020426', ''), ('17020731', '')],
    'brochado1701b': [('17010420', ''), ('170106xx', '')],
    'infantemanuel1723': [('592B', '')],
}


def validation_pairs(folder):
    chunks = ['# model: pt-modern', '# source: transcription.tsv, with reading_key in basis.json']
    for witness, prefix in SAMPLES[folder.name]:
        letter = folder / 'letters' / witness
        basis = load_key(letter, 'basis.json')
        key = load_key(folder, basis['reading_key'])
        chunks.append('# boundary\t?')
        for line, groups in transcription(letter / 'transcription.tsv'):
            if not line.startswith(prefix):
                continue
            # The Hague and Lisbon line tables retain a /field suffix when
            # clear script interrupts a line. Brochado has one cipher run per row.
            if '/' in line or folder.name.startswith('brochado'):
                chunks.append('# boundary\t?')
            for sign in groups:
                v = value(sign, key)
                chunks.append(sign + '\t' + ('?' if v is None else v or '-'))
    return '\n'.join(chunks) + '\n'
