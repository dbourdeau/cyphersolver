#!/usr/bin/env python3
"""Replay camerarius1625 from its files (standard library only).

1. Decodes every run in transcription_R*.txt with key.tsv and checks the result against decryption_R*.txt.
2. Recounts, from runs.tsv, the runs whose decode spells the reading exactly (strict) and those with a reading.
3. Reruns the frozen consistency test (verification/decode_runs.py on verification/runs_glossed.tsv).

  python3 replay.py
"""
import csv, difflib, glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = {int(r['number']): r['letter'] for r in csv.DictReader(open(os.path.join(HERE, 'key.tsv')), delimiter='\t')}

# docs/_replay.py interface: one label per copy, one cipher word per number run.
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_R*.txt (runs.tsv)', 'reading': 'runs.tsv, reading column'}


def _runs():
    return list(csv.DictReader(open(os.path.join(HERE, 'runs.tsv')), delimiter='\t'))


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
    if len(a) == len(b):
        for x, c, s in zip(a, letters, supplied):
            out += '\x00' if x == '?' else (c if (x == f(c) and not s) else '[' + c + ']')
        return re.sub('\x00+', '[...]', out.replace('][', ''))
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            for j in range(j1, j2):
                out += '[' + letters[j] + ']' if supplied[j] else letters[j]
        elif '?' in a[i1:i2]:
            out += '\x00'
        elif j2 > j1:
            out += '[' + ''.join(letters[j1:j2]) + ']'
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
  for tf in sorted(glob.glob(os.path.join(HERE, 'transcription_R*.txt'))):
      rec = os.path.basename(tf)[len('transcription_'):-4]
      trans = [l.split(' | ') for l in open(tf) if not l.startswith('#')]
      dec = [l.rstrip('\n').split(' | ') for l in open(os.path.join(HERE, 'decryption_%s.txt' % rec)) if not l.startswith('#')]
      for t, d in zip(trans, dec):
          if decode(t[2]) != d[3]:
              bad += 1
              print('MISMATCH', rec, t[0], t[1], decode(t[2]), d[3])
      if len(trans) != len(dec):
          bad += 1
          print('LENGTH', rec)
  print('decryptions reproduced:', 'yes' if bad == 0 else 'NO (%d)' % bad)

  rows = list(csv.DictReader(open(os.path.join(HERE, 'runs.tsv')), delimiter='\t'))
  strict = given = 0
  for r in rows:
      if decode(r['numbers']) != r['decode']:
          print('runs.tsv decode differs', r['record'], r['run'])
      ok = r['status'] != 'not read' and '[' not in r['reading'] and fold(r['decode']) == fold(r['reading'].replace('[que]', ''))
      if (r['strict'] == 'yes') != ok:
          print('strict flag differs', r['record'], r['run'])
      strict += ok
      given += r['status'] != 'not read'
  n = len(rows)
  print('runs %d; strict (decode spells the reading) %d = %.3f; with a reading %d = %.3f' % (n, strict, strict / n, given, given / n))

  print(subprocess.run([sys.executable, os.path.join(HERE, 'verification', 'decode_runs.py'), 'test',
                        os.path.join(HERE, 'verification', 'runs_glossed.tsv')], capture_output=True, text=True).stdout.strip().splitlines()[-1])


if __name__ == '__main__':
    main()
