"""Replay of the key for catalogue 445 (DECODE R7531), Jakub Frackiewicz's key from issue #2710.

Reads transcription.tsv (column `annotated`) and key.tsv, pairs the digits across line ends, skips the clear words
in braces (copied into the output), keeps a digit in parentheses as `?` without pairing it, and keeps the digit in
square brackets (a conjectured or restored digit) as a digit. Writes decryption.txt (one output line per line of
writing, nulls dropped) and prints the counts. Reads only; run `python -I decode.py` from this folder.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key():
    key = {}
    for row in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        pair, value = row.split('\t')[:2]
        key[pair] = value
    return key


def lines():
    rows = (HERE / 'transcription.tsv').read_text(encoding='utf-8').splitlines()[1:]
    return [tuple(r.split('\t')[:3]) for r in rows]


TOKEN = re.compile(r'\{[^}]*\}|\(\d\)|\[\d\]|\d')


def decode(key):
    pend = ''
    res, stats = [], dict(pairs=0, letters=0, nulls=0, unkeyed=0, stray=0)
    for line, _initial, ann in lines():
        out = []
        for tok in TOKEN.findall(ann):
            if tok.startswith('{'):
                out.append(tok)
            elif tok.startswith('('):
                out.append('?')
                stats['stray'] += 1
            else:
                pend += tok.strip('[]')
                if len(pend) == 2:
                    stats['pairs'] += 1
                    v = key.get(pend)
                    if v is None:
                        out.append('#'); stats['unkeyed'] += 1
                    elif v == 'null':
                        stats['nulls'] += 1
                    else:
                        out.append(v); stats['letters'] += 1
                    pend = ''
        res.append((line, ''.join(out)))
    return res, stats, pend


def main():
    res, stats, pend = decode(load_key())
    text = ''.join(f'{l}\t{o}\n' for l, o in res)
    (HERE / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
    print(f"pairs {stats['pairs']}, letters {stats['letters']}, nulls {stats['nulls']}, "
          f"unkeyed {stats['unkeyed']}, stray digits {stats['stray']}, digit left over: {pend or 'none'}")
    if '--check' in sys.argv:
        ref = {}
        f = HERE / 'transcription_contributed.tsv'
        for r in f.read_text(encoding='utf-8').splitlines()[1:]:
            c = r.split('\t')
            ref[c[0]] = c[5] if len(c) > 5 else ''
        same = sum(1 for l, o in res if o == ref.get(l, '').replace('{do przesłania?}', '{do prestania}'))
        print(f'lines matching the contributed output column: {same}/{len(res)}')


if __name__ == '__main__':
    main()
