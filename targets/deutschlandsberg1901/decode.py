#!/usr/bin/env python3
"""Decode the Deutsch-Landsberg postcard and check the count.

  python targets/deutschlandsberg1901/decode.py

1. frozen/FROZEN.sha256 still matches the five blind readers' files and the frozen text.
2. transcription_1901-07-29.txt is the frozen text, sign for sign (the `sign` column of frozen/transcription.tsv).
3. key.tsv applied to it gives decryption_1901-07-29.txt, written here, nothing edited.
4. work/words.tsv, the reading word by word, has exactly that key output, and its statuses give the count.
"""
import csv, hashlib, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
NAME = '1901-07-29'


def rows(path):
    return list(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'))


def main():
    for line in (HERE / 'frozen' / 'FROZEN.sha256').read_text().splitlines():
        want, name = line.split()
        got = hashlib.sha256((HERE / 'frozen' / name).read_bytes()).hexdigest()
        assert got == want, f'frozen/{name} has changed'

    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or line.startswith('code\t') or not line.strip():
            continue
        code, kind, value = line.split('\t')[:3]
        key[code] = value

    lines, lens = [], []
    for raw in (HERE / f'transcription_{NAME}.txt').read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if s.startswith('# L'):
            lens = [int(x.split('(')[1].rstrip(')')) for x in s.split(':', 1)[1].split()]
        elif s and not s.startswith('#'):
            toks = s.split()
            assert sum(lens) == len(toks), 'word lengths do not add up to the signs of the line'
            ws, i = [], 0
            for n in lens:
                ws.append(toks[i:i + n]); i += n
            lines.append(ws)

    signs = [t for ws in lines for w in ws for t in w]
    frozen = [r['sign'] for r in rows(HERE / 'frozen' / 'transcription.tsv')]
    assert signs == frozen, 'the transcription is not the frozen text'

    out = ['# Decryption: key.tsv applied to transcription_1901-07-29.txt sign by sign by decode.py, nothing edited.',
           '# Words are divided where the card has a gap. * is a sign that is not in the key (X, and TBR.2).', '']
    dec = []
    for n, ws in enumerate(lines, 1):
        d = [''.join(key.get(t, '*') for t in w) for w in ws]
        dec += d
        out.append(f'L{n}: ' + ' / '.join(d))
    text = '\n'.join(out) + '\n'
    path = HERE / f'decryption_{NAME}.txt'
    if '--check' in sys.argv:
        assert path.read_text(encoding='utf-8') == text, 'decryption file differs from the key output'
    else:
        path.write_text(text, encoding='utf-8')

    words = rows(HERE / 'work' / 'words.tsv')
    assert [w['key_output'] for w in words] == dec, 'work/words.tsv does not hold the key output'
    n = len(words)
    sure = sum(w['status'] == 'read' for w in words)
    probable = sum(w['status'] == 'alt' for w in words)
    used = {t for t in signs if t in key}
    print(f'{len(signs)} signs, {len(set(signs))} distinct, {len(used)} of them in the key; {n} cipher words')
    print(f'sure (the key gives the word from the frozen text, nothing chosen or supplied): {sure} of {n} ({sure / n:.3f})')
    print(f"probable (one sign taken in the readers' second reading, no person's check): {probable}")
    print(f'holes: {n - sure} ({probable} probable, {n - sure - probable} not read from the signs as drawn); read_share {sure / n:.3f}')


if __name__ == '__main__':
    main()
