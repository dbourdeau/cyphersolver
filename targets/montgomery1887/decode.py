#!/usr/bin/env python3
"""Apply key.tsv (the alphabet reversed) to transcription.txt and count. python3 decode.py [--check]"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def lines():
    for raw in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'L\d\d: ', raw):
            yield raw.split(': ', 1)


def turn(text):
    key = {r['cipher']: r['plain'] for r in table('key.tsv')}
    key.update({a.upper(): b.upper() for a, b in key.items()})
    return ''.join(x if x[:1] == '{' else ''.join(key.get(c, c) for c in x) for x in re.split(r'(\{[^}]*\})', text))


def words():
    """-> [(line, cipher word)]; a word over a line end is one word, given with its first line."""
    out, carry = [], None
    for label, text in lines():
        for w in re.findall(r"[A-Za-z]+=?", re.sub(r'\{[^}]*\}', '', text)):
            if carry:
                out.append((carry[0], carry[1] + w.rstrip('=')))
                carry = None
            elif w.endswith('='):
                carry = (label, w[:-1])
            else:
                out.append((label, w))
    return out


def render():
    head = '# What key.tsv gives for transcription.txt, unedited (the three slips stay as they are); {...} is in clear on the sheet.\n'
    return head + ''.join(f'{a}: {turn(b)}\n' for a, b in lines())


# words with a letter that the image alone leaves open (NOTES, Transcription doubts)
DOUBT = {'ldm', 'szyrg', 'uligfmv', 'zhhfivw', 'ufouroovw', 'Ulivevi'}

if __name__ == '__main__':
    dest = HERE / 'decryption.txt'
    if '--check' not in sys.argv:
        dest.write_text(render(), encoding='utf-8')
    assert dest.read_text(encoding='utf-8') == render()
    w, slips = words(), {(r['line'], r['written']) for r in table('slips.tsv')}
    good = [x for x in w if x not in slips]
    sure = [x for x in good if x[1] not in DOUBT]
    letters = sum(len(x) for _, x in w)
    print(f'cipher words: {len(w)}; exact from the key: {len(good)} ({len(good) / len(w):.1%}); writer\'s slips: {len(w) - len(good)}')
    print(f'without the words that have a doubtful letter: {len(sure)} ({len(sure) / len(w):.1%})')
    print(f'letters: {letters}; exact: {letters - len(slips)}')
    assert (len(w), len(good), len(sure), letters) == (31, 28, 22, 129)
    print('OK')
