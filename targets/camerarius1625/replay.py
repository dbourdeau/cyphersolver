#!/usr/bin/env python3
"""Replay camerarius1625 from its files (standard library only).

1. Applies key.tsv to every number in transcription_R*.txt and checks the result against decryption_R*.txt and runs.tsv.
2. Recounts runs.tsv: how many runs the key spells on the copy's own numbers, how many when numbers lost on the
   photograph are taken from the print of 1881, how many words come from the print (its numbers spell the word and the
   copy's do not, or neither spells it), how many are open. Compared with COUNTS.json.
3. Reruns the scoring of our readings of 14 Dec 2026 against the print (verification/print_2026-12-22/score_print.py).
4. Reruns the consistency test of 14 Dec 2026 (verification/decode_runs.py on verification/runs_glossed.tsv).

  python3 replay.py
"""
import csv, difflib, glob, json, os, re, subprocess, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = {int(r['number']): r['letter'] for r in csv.DictReader(open(os.path.join(HERE, 'key.tsv')), delimiter='\t')}

# docs/_replay.py interface: one label per copy, one cipher word per number run.
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_R*.txt, numbers used (runs.tsv, numbers column)', 'reading': 'runs.tsv, reading column'}


def _runs():
    return list(csv.DictReader(open(os.path.join(HERE, 'runs.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))


def mechanical():
    out = {}
    for r in _runs():
        w = []
        for t in r['numbers'].split(','):
            t = t.strip()
            w.append((t, KEY.get(int(t)) if t.isdigit() else None))
        out[r['record'] + '_' + r['run']] = [w]
    return list(out.items())


def _mark(dec, reading):
    """The reading as replay text: letters the key output carries stay plain, letters it does not carry go in [ ],
    and a number the transcription could not read (? in the decode) becomes the hole [...]."""
    if reading == '-':
        return '[...]'
    if reading.endswith('[...]'):
        return reading
    letters, supplied, depth = [], [], 0
    for c in reading:
        if c == '[':
            depth += 1
        elif c == ']':
            depth -= 1
        elif c.isalpha():
            letters.append(c); supplied.append(depth > 0)
    f = lambda x: x.lower().replace('j', 'i').replace('v', 'u')
    a, b = ''.join(f(c) for c in dec), ''.join(f(c) for c in letters)
    out = ''
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    if len(a) == len(b) and ops[-1][0] == 'delete' and '?' not in a:
        return '[' + ''.join(letters) + ']'      # a letter more in one place and one fewer in another: the whole word is marked
    if len(a) == len(b):
        for x, c, s in zip(a, letters, supplied):
            out += '\x00' if x == '?' else (c if (x == f(c) and not s) else '[' + c + ']')
        return re.sub('\x00+', '[...]', out.replace('][', ''))
    for op, i1, i2, j1, j2 in ops:
        if op == 'equal':
            for j in range(j1, j2):
                out += '[' + letters[j] + ']' if supplied[j] else letters[j]
        elif '?' in a[i1:i2]:
            out += '\x00'
        elif j2 > j1:
            out += '[' + ''.join(letters[j1:j2]) + ']'
        elif out and out[-1].isalpha():
            out = out[:-1] + '[' + out[-1] + ']'      # the key gives a letter more than the word has: marked on its neighbour
    return re.sub('\x00+', '[...]', out.replace('][', ''))


def reading():
    return {r['record'] + '_' + r['run']: _mark(r['decode'], r['reading'].replace(' ', '')) for r in _runs()}


def decode(nums):
    return ''.join(KEY.get(int(t), '?') if t.strip().isdigit() else '?' for t in nums.split(','))


def fold(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('w', 'u').replace('y', 'i')
    return ''.join(c for c in s if c.isalpha())


def main():
    bad = 0
    rows = _runs()
    by = {(r['record'], r['run']): r for r in rows}
    seen = 0
    for tf in sorted(glob.glob(os.path.join(HERE, 'transcription_R*.txt'))):
        rec = os.path.basename(tf)[len('transcription_'):-4]
        trans = [l.rstrip('\n').split(' | ') for l in open(tf) if not l.startswith('#')]
        dec = [l.rstrip('\n').split(' | ') for l in open(os.path.join(HERE, 'decryption_%s.txt' % rec)) if not l.startswith('#')]
        bad += len(trans) != len(dec)
        for t, d in zip(trans, dec):
            r = by[(rec, t[1])]
            seen += 1
            if not (decode(t[4]) == d[3] == r['decode'] and t[4] == d[2] == r['numbers'] and t[2].replace('~', '') == r['numbers_copy']):
                bad += 1
                print('MISMATCH', rec, t[1], decode(t[4]), d[3])
    print('decryptions reproduced:', 'yes' if bad == 0 and seen == len(rows) else 'NO (%d)' % bad)
    c = Counter()
    for r in rows:
        w = fold(r['reading'])
        if r['reading'] == '-' or r['reading'].endswith('[...]'):
            g = 'open'
        elif fold(decode(r['numbers_copy'])) == w and '?' not in decode(r['numbers_copy']):
            g = 'key, copy'
        elif fold(decode(r['numbers'])) == w:
            g = 'key, print numbers'
        elif fold(decode(r['numbers_print'])) == w:
            g = 'print, copy differs'
        else:
            g = 'print'
        if g != r['given_by']:
            print('given_by differs', r['record'], r['run'], g, r['given_by'])
        c[g] += 1
    n = len(rows)
    ph = sum(r['numbers_copy'] != '-' for r in rows)
    print('runs %d (%d on the photographs)' % (n, ph))
    print('key alone, on the copy\'s own numbers: %d = %.3f of the %d' % (c['key, copy'], c['key, copy'] / ph, ph))
    k = c['key, copy'] + c['key, print numbers']
    print('key, with numbers lost on the photograph taken from the print: %d = %.3f' % (k, k / n))
    print('known (not all read), with words given by the print (%d where only its numbers spell the word, %d where neither copy nor print does): %d = %.3f; open %d' % (c['print, copy differs'], c['print'], n - c['open'], (n - c['open']) / n, c['open']))
    t = json.load(open(os.path.join(HERE, 'COUNTS.json')))['total']
    print('COUNTS.json agrees:', 'yes' if (t['runs'], t['key_on_copy_numbers'], t['key_with_print_numbers'], t['word_from_print'], t['word_from_print_copy_differs'], t['open']) == (n, c['key, copy'], c['key, print numbers'], c['print'], c['print, copy differs'], c['open']) else 'NO')
    for f, a in (('print_2026-12-22/score_print.py', []), ('decode_runs.py', ['test', os.path.join(HERE, 'verification', 'runs_glossed.tsv')])):
        p = subprocess.run([sys.executable, os.path.join(HERE, 'verification', f)] + a, capture_output=True, text=True).stdout.strip().splitlines()
        print('\n'.join(p[-4:] if 'score' in f else p[-1:]))


if __name__ == '__main__':
    main()
