"""Run without arguments to verify the committed literal and forward alignments."""
import argparse
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHABET = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
FOLD = str.maketrans('ÁÉÍÓÚÜ', 'AEIOUU')


def rows(name):
    with (HERE / name).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def letters(text):
    return ''.join(ch for ch in text.upper().translate(FOLD) if ch in ALPHABET)


def shift(text, key, direction=1):
    return ''.join(ALPHABET[(ALPHABET.index(ch) + direction * key[i % len(key)])
                            % len(ALPHABET)] for i, ch in enumerate(text))


def align(source, candidate):
    """Minimum single-letter edits, preferring a diagonal step when tied."""
    d = [list(range(len(candidate) + 1))]
    for i, a in enumerate(source, 1):
        row = [i]
        for j, b in enumerate(candidate, 1):
            row.append(min(d[-1][j-1] + (a != b), d[-1][j]+1, row[-1]+1))
        d.append(row)
    i, j = len(source), len(candidate)
    pairs = []
    while i or j:
        if i and j and d[i][j] == d[i-1][j-1] + (source[i-1] != candidate[j-1]):
            i, j = i-1, j-1
            pairs.append((source[i], candidate[j]))
        elif i and d[i][j] == d[i-1][j]+1:
            i -= 1
            pairs.append((source[i], '-'))
        else:
            j -= 1
            pairs.append(('-', candidate[j]))
    return d[-1][-1], pairs[::-1]


def replay(write=False):
    keys = {r['block']: tuple(map(int, r['encrypt_shifts'].split())) for r in rows('key.tsv')}
    assert shift("SALIO", (2, 3, 3, 1)) == "UDÑJQ"
    assert shift("FELIXDIAZ", (-2, -3, -3, -1)) == "DBIHVAFZX"
    records = {}
    for r in rows('groups.tsv'):
        block, groups = r['id'], r['groups']
        key = keys[block]
        source = groups.replace(' ', '')
        literal = shift(source, key, -1)
        assert shift(literal, key) == source
        segmented = []
        pos = 0
        for g in groups.split():
            segmented.append(literal[pos:pos+len(g)])
            pos += len(g)
        spanish = (HERE / f'{block}.es.txt').read_text(encoding='utf-8')
        plain = letters(spanish)
        dist, pairs = align(source, shift(plain, key))
        cursor = iter(plain)
        witness = ''.join(a for a, _ in pairs)
        forward = ''.join(b for _, b in pairs)
        marked = ''.join(' ' if a == b else '^' for a, b in pairs)
        supplied = ''.join('-' if b == '-' else next(cursor) for _, b in pairs)
        matches = sum(a == b for a, b in pairs)
        aligned = (f'edition   {groups}\nliteral   {" ".join(segmented)}\n\n'
                   f'edition   {witness}\nforward   {forward}\nchanges   {marked.rstrip()}\n'
                   f'proposed  {supplied}\n')
        out = HERE / f'{block}.alignment.txt'
        if write:
            out.write_text(aligned, encoding='utf-8')
        elif out.read_text(encoding='utf-8') != aligned:
            raise ValueError(f'{out.name} differs from replay')
        words = re.findall(r"\[\?[^\]]+\]|[^\W\d_]+", spanish)
        offset = 0
        secure_letters = 0
        for word in words:
            width = len(letters(word))
            changed = False
            while width:
                a, b = pairs[offset]
                changed |= a != b
                width -= int(b != '-')
                offset += 1
            if changed and not word.startswith('[?'):
                raise ValueError(f'{block} has an unmarked emendation in {word}')
            if not word.startswith('[?'):
                secure_letters += len(letters(word))
        assert offset == len(pairs)
        holes = spanish.count('[?')
        positions = len(source)
        digest = hashlib.sha256(groups.encode()).hexdigest()
        print(f'{block}: {matches}/{positions} printed letters match, {dist} edits; '
              f'{len(words)-holes}/{len(words)} unbracketed words, {secure_letters} letters in those words; {digest}')
        records[block] = (positions, matches, len(words), holes)
    return records


# --- Adapter for docs/_replay.py (added at the maintainers' review, round 33, 10 Dec 2026) ---------------------
# The key runs on through each block with no word division. A printed letter that is missing from the edition, or
# an extra one, moves the key out of phase; the phase used for each printed letter is the one the forward alignment
# above assigns to it (the same alignment the *.alignment.txt files show). An extra printed letter is decrypted at
# the phase of the next plaintext letter; the reading leaves it out, inside a bracketed word.
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'groups.tsv', 'reading': '<block>.es.txt'}


def mechanical():
    keys = {r['block']: tuple(map(int, r['encrypt_shifts'].split())) for r in rows('key.tsv')}
    out = []
    for r in rows('groups.tsv'):
        block, key = r['id'], keys[r['block'] if 'block' in r else r['id']]
        source = r['groups'].replace(' ', '')
        plain = letters((HERE / f'{block}.es.txt').read_text(encoding='utf-8'))
        _, pairs = align(source, shift(plain, key))
        word, pos = [], 0
        for a, b in pairs:
            if a != '-':
                k = key[pos % len(key)]
                word.append((a, ALPHABET[(ALPHABET.index(a) - k) % len(ALPHABET)].lower()))
            if b != '-':
                pos += 1
        out.append((block, [word]))
    return out


def reading():
    return {r['id']: (HERE / f"{r['id']}.es.txt").read_text(encoding='utf-8') for r in rows('groups.tsv')}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the alignment files')
    replay(parser.parse_args().write)
