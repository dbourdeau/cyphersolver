#!/usr/bin/env python3
"""Recount of the letters of 10 May, 11 June and 23 June 1679 after the rule of PR #4889.

A word that the key does not give whole ({+...} in the reading) counts as read when
clear_words_2026-12-30.tsv has it. The script checks that the numbers of each such word
stand in the transcription where the list says, that key v5 gives what the list says,
and that the list has every marked word of the reading, in the same order.
Run: python3 -I recount_2026-12-30.py
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def key():
    rows = [l.rstrip('\n').split('\t') for l in open(HERE / 'key_sperling1679_v5.tsv', encoding='utf-8')]
    return {r[0]: r[1] for r in rows if len(r) > 1 and r[0].isdigit()}


def lines(text):
    out = {}
    for l in open(HERE / 'texts' / f'transcription_{text}.txt', encoding='utf-8'):
        m = re.match(r'(\d{5}[LR] L\d\d): (.*)', l)
        if m:
            out[m[1]] = re.sub(r'\[PLAIN:[^]]*\]', ' ', m[2]).replace(' ', '.')
    return out


def main():
    k, clear = key(), table('clear_words_2026-12-30.tsv')
    for text in ('16790510', '16790611', '16790623'):
        body = [l for l in open(HERE / 'texts' / f'reading_{text}.md', encoding='utf-8') if not l.startswith('#')]
        words = ' '.join(re.findall(r'\*([^*]+)\*', ' '.join(body))).split()
        marked = [w for w in words if '{+' in w]
        plain = [re.sub(r'\{\+([^}]*)\}', r'\1', w) for w in marked]
        rows = [r for r in clear if r['text'] == text]
        src = lines(text)
        for r in rows:
            assert f".{r['numbers']}." in f".{src[r['line']]}.", (text, r['word'], 'numbers')
            got = ''.join(k.get(n, f'<{n}>') for n in r['numbers'].split('.'))
            want = f"<{r['numbers']}>" if r['key_gives'] == '-' else r['key_gives']
            assert got.lower() == want.lower(), (text, r['word'], got)
        listed = [r['word'] for r in rows]
        # A listed word without a mark has a number that key v5 does not have (drager, något, visar).
        assert plain == [w for w in listed if w in plain], (text, plain, listed)
        for r in rows:
            assert r['word'] in plain or '<' in r['key_gives'], (text, r['word'], 'no mark, no open number')
        n = len(words)
        over = sum('of this letter' in r['basis'] for r in rows)
        print(f'{text}: {n} cipher words; key v5 alone {n - len(rows)}; written over this letter {over}; '
              f'value glossed on other letters {len(rows) - over}; read {n}; words: {", ".join(listed)}')


if __name__ == '__main__':
    main()
