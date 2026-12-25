"""python3 targets/kopp1920no554/replay.py : from ciphertext.txt and key.json rebuild the 999 cells, undo the column
order, check decryption.txt and evidence/reading.tsv cell by cell, encipher again, and count the words. Standard library
only. Also the interface of docs/_replay.py (DIVIDED, POLYPHONY, SOURCES, mechanical(), reading()), as in kopp1920no627."""
import csv, hashlib, json
from functools import lru_cache
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/reading.tsv'}


def table(name):
    with open(HERE / name, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


@lru_cache(maxsize=1)
def verified():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    raw = (HERE / 'ciphertext.txt').read_text(encoding='utf-8')
    assert hashlib.sha256(raw.encode()).hexdigest() == key['ciphertext_sha256']
    groups = raw.split()
    assert len(groups) == 195 and all(len(g) == 5 or g == groups[-1] for g in groups)
    wire = ''.join(groups).upper()
    for gap in key['lost']:
        n = gap['after_received_letters']
        wire = wire[:n] + '?' * gap['letters'] + wire[n:]
    ranks, cells = key['wire_block_for_each_plain_column_zero_based'], key['cells']
    assert len(wire) == cells and sorted(ranks) == list(range(key['width']))
    order = sorted(range(cells), key=lambda i: (ranks[i % len(ranks)], i))      # wire position -> plain position
    plain = [''] * cells
    for k, i in enumerate(order):
        plain[i] = wire[k]
    plain = ''.join(plain)
    assert plain == (HERE / 'decryption.txt').read_text(encoding='utf-8').strip(), 'projection differs'
    assert ''.join(plain[i] for i in order) == wire
    wire_pos = {i: k + 1 for k, i in enumerate(order)}
    rows, pos, changed = table('evidence/reading.tsv'), 0, {}
    for r in rows:
        lit = r['literal']
        assert int(r['start']) == pos + 1 and plain[pos:pos + len(lit)] == lit and int(r['end']) == pos + len(lit)
        if r['status'] in 'LS':
            assert r['reading'] == lit
        if r['status'] in 'RM':
            changed.update({pos + k: b for k, (a, b) in enumerate(zip(lit, r['reading'])) if a != b})
        pos += len(lit)
    assert pos == cells
    listed = {int(r['position']): r['restored'].upper() for r in table('evidence/restorations.tsv')}
    assert changed == listed, 'a change is missing from restorations.tsv, or the reverse'
    return plain, tuple(rows), wire_pos, len(listed)


def mechanical():
    plain, rows, wire_pos, _ = verified()
    for r in rows:
        if r['status'] in ('L', 'R', 'U'):
            s = int(r['start']) - 1
            yield r['start'], [[(str(wire_pos[s + k]), c) for k, c in enumerate(r['literal'])]]


def reading():
    out = {}
    for r in verified()[1]:
        if r['status'] in ('L', 'R', 'U'):
            out[r['start']] = {'L': r['reading'], 'R': '[' + r['reading'] + ']', 'U': '[…]'}[r['status']]
    return out


if __name__ == '__main__':
    _, rows, _, changes = verified()
    n = {k: sum(r['status'] == k for r in rows) for k in 'LRUSM'}
    lex = n['L'] + n['R'] + n['U']
    print(f"999 cells rebuilt and enciphered again; {changes} changed letters, all listed.")
    print(f"Words: {n['L']} as received, {n['R']} restored, {n['U']} unread; {n['L']} of {lex} ({n['L'] / lex:.3f}). "
          f"Stops {n['S']}, separators {n['M']}.")
    print(f"With each transmitted stop as a word: {n['L'] + n['S']} of {lex + n['S']} ({(n['L'] + n['S']) / (lex + n['S']):.3f}).")
