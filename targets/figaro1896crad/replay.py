"""Adapter for docs/_replay.py: the 37 shifts of key.tsv applied to the cipher groups of notices/6051/transcription.txt.

Plain = cipher + shift (A = 0, modulo 26), the cycle running over the body letters only; the heading, the printed
numbers and the full stop are outside the cipher. The groups run on without word division, so words are counted over the
reading. `python3 targets/figaro1896crad/replay.py` also checks notices/6051/decryption.tsv and prints the marker rule.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/6051/transcription.txt', 'reading': 'notices/6051/reading.txt'}
LABEL = '6051'
SPAN = re.compile('⟦([^⟦⟧]+)⟧')


def shifts():
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        return [int(r['shift']) for r in csv.DictReader(f, delimiter='\t')]


def spans():
    text = (HERE / SOURCES['transcription']).read_text(encoding='utf-8')
    return [(n, w) for n, line in enumerate(text.splitlines(), 1) for w in SPAN.findall(line)]


def mechanical():
    k = shifts()
    word, i = [], 0
    for _, span in spans():
        for c in span.lower():
            word.append((f'{c}{i % len(k) + 1}', chr(97 + (ord(c) - 97 + k[i % len(k)]) % 26)))
            i += 1
    return [(LABEL, [word])]


def reading():
    return {LABEL: (HERE / SOURCES['reading']).read_text(encoding='utf-8')}


def markers():
    """(printed index, group length) per marked group, from the transcription: each marker is the number before a group."""
    text = (HERE / SOURCES['transcription']).read_text(encoding='utf-8')
    tokens = re.findall(r'⟦[^⟦⟧]+⟧|\b\d+\b', text)
    out, cur = [], None
    for t in tokens:
        if t.startswith('⟦'):
            if cur is not None:
                out.append((cur, len(t) - 2)); cur = None
            elif out:
                out[-1] = (out[-1][0], out[-1][1] + len(t) - 2)
        else:
            cur = int(t)
    return out


def verify():
    k = shifts()
    assert len(k) == 37
    rows = ['line\tfirst_position\tcipher\tkey_output']
    i, plain = 0, ''
    for n, span in spans():
        o = ''.join(chr(97 + (ord(c) - 97 + k[(i + j) % 37]) % 26) for j, c in enumerate(span.lower()))
        rows.append(f'{n}\t{i % 37 + 1}\t{span}\t{o}')
        plain += o; i += len(span)
    if (HERE / 'notices/6051/decryption.tsv').read_text(encoding='utf-8').splitlines() != rows:
        raise ValueError('decryption.tsv')
    print(f'{i} body letters, period {len(k)}; output {plain}')
    m = markers()
    pred = [(a + n - 1) % 37 + 1 for (a, n) in m]
    nxt = [b for b, _ in m[1:]]
    print('markers (printed index, group length):', m)
    ok = [(p + 0 == b) for p, b in zip([(a + n - 1) % 37 + 1 for a, n in m[:-1]], nxt)]
    print('next printed index from index + length, modulo 37:', [(a + n - 1) % 37 + 1 for a, n in m[:-1]])
    print('printed:', nxt, 'agree', sum(ok), 'of', len(ok))


if __name__ == '__main__':
    verify()
