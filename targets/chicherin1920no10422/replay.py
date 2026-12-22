"""Replay: rebuild the indicator-length wire from the received stream and the fitted edits, invert the column
order, check the frozen projection, and recount the reading ledger. Pure Python. Also provides the interface of
docs/_replay.py (DIVIDED, POLYPHONY, SOURCES, mechanical(), reading())."""
import csv, hashlib, json
from functools import lru_cache
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'ciphertext.txt', 'reading': 'evidence/reading.tsv'}


def build_wire(rec, L, layout):
    """layout: list of {at, delta}. delta > 0 inserts that many unknown cells ('?') before received cell `at`
    (0-based); delta < 0 drops that many received cells starting there."""
    out, r, evs = [], 0, sorted((e['at'], e['delta']) for e in layout)
    e = 0
    while len(out) < L:
        while e < len(evs) and evs[e][0] <= r:
            p, d = evs[e]
            if d > 0:
                out.extend('?' * d)
            else:
                r += -d
            e += 1
        if len(out) >= L:
            break
        out.append(rec[r] if r < len(rec) else '?'); r += 1
    return ''.join(out[:L])


def decrypt(wire, ranks):
    W = len(ranks)
    idx = sorted(range(len(wire)), key=lambda i: (ranks[i % W], i))
    plain = ['?'] * len(wire)
    for k, i in enumerate(idx):
        plain[i] = wire[k]
    return ''.join(plain), idx


@lru_cache(maxsize=1)
def verified():
    key = json.loads((HERE / 'key.json').read_text())
    ranks = key['wire_block_for_each_plain_column_zero_based']
    W, L = key['width'], key['cells']
    assert sorted(ranks) == list(range(W)) and len(ranks) == W
    rec = (HERE / 'ciphertext.txt').read_text().strip()
    assert hashlib.sha256(rec.encode()).hexdigest() == key['ciphertext_sha256']
    groups = [r['literal'] for r in csv.DictReader(open(HERE / 'evidence' / 'groups.tsv'), delimiter='\t')]
    assert ''.join(groups) == rec
    wire = build_wire(rec, L, key['layout'])
    plain, idx = decrypt(wire, ranks)
    assert plain == (HERE / 'decryption.txt').read_text().strip(), 'projection differs'
    assert ''.join(plain[i] for i in idx) == wire          # re-encipher
    wire_pos = {i: k + 1 for k, i in enumerate(idx)}       # plain index -> 1-based wire cell
    rows = list(csv.DictReader(open(HERE / 'evidence' / 'reading.tsv'), delimiter='\t'))
    pos = 0
    for r in rows:
        lit = r['literal']
        assert int(r['start']) == pos + 1 and plain[pos:pos + len(lit)] == lit
        if r['status'] == 'L':
            assert r['reading'] == lit
        pos += len(lit)
    assert pos == L
    return plain, tuple(rows), wire_pos, L


def mechanical():
    plain, rows, wire_pos, _ = verified()
    for r in rows:
        if r['status'] in ('L', 'R', 'U'):
            s = int(r['start']) - 1
            yield r['start'], [[(str(wire_pos[s + k]), c) for k, c in enumerate(r['literal'])]]


def reading():
    _, rows, _, _ = verified()
    out = {}
    for r in rows:
        if r['status'] == 'L':
            out[r['start']] = r['literal']
        elif r['status'] == 'R':
            out[r['start']] = '[' + r['reading'] + ']'
        elif r['status'] == 'U':
            out[r['start']] = '[…]'
    return out


if __name__ == '__main__':
    plain, rows, _, L = verified()
    n = {k: sum(1 for r in rows if r['status'] == k) for k in 'LRMS'}
    n['U'] = sum(max(1, round(len(r['literal']) / 6.0)) for r in rows if r['status'] == 'U')
    lex = n['L'] + n['R'] + n['U']
    print(f"{L} cells re-enciphered; projection matches. Lexical words {lex}: literal {n['L']}, restored {n['R']}, "
          f"unresolved {n['U']}; strict share {n['L'] / lex:.3f}; stops {n['S']}, separators {n['M']}.")
    print(f"Counting each transmitted stop as a word (SALAMBO convention): {n['L'] + n['S']} literal of {lex + n['S']} "
          f"({(n['L'] + n['S']) / (lex + n['S']):.3f}).")
