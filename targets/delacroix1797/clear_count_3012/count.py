#!/usr/bin/env python3
"""The 23 holes of despatch No. 5 beside the ministry's draft (rule of issue #4889).

Runs ../strict_share.py unchanged, takes its holes, and finds each one in the draft
(../beling2026/transcriptions/clear_draft_test_text.txt), with the words before and after it.
A hole stays when STAY names it: the draft does not show the whole word, or the groups carry another word.

usage: python3 -I count.py          prints the table and the counts
       python3 -I count.py --check  fails if holes.tsv differs
"""
import contextlib, io, pathlib, re, runpy, sys
HERE = pathlib.Path(__file__).resolve().parent
check = '--check' in sys.argv
sys.argv = sys.argv[:1]     # strict_share.py takes an argument of its own
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(HERE.parent / 'strict_share.py'))
shown, state = g['shown'], g['state']
STAY = {
    'facilité': 'the draft is overwritten here and the groups carry "utilité"',
    'consulaires': 'the last letter is lost in the binding of the draft (f. 41v line 23)',
}
words = [(m.group(), {state[i] for i in range(m.start(), m.end()) if state[i]}) for m in re.finditer(r"[\w'’]+", shown)]
out, filled = ['# word\tbefore\tafter\tresult'], 0
for n, (w, st) in enumerate(words):
    if 'hole' not in st:
        continue
    ctx = lambda k: ' '.join(('*' if 'hole' in words[i][1] else '') + words[i][0] for i in k if 0 <= i < len(words))
    why = STAY.get(w)
    filled += not why
    out.append('\t'.join((w, ctx(range(n - 3, n)), ctx(range(n + 1, n + 4)), 'hole: ' + why if why else 'in the draft')))
text = '\n'.join(out) + '\n'
total = len(words); holes = len(out) - 1
print(text + f'cipher words {total}; by the key alone {total - holes} ({(total - holes) / total:.3f}); '
      f'with the draft {total - holes + filled} ({(total - holes + filled) / total:.3f}), {holes - filled} holes')
p = HERE / 'holes.tsv'
if check:
    sys.exit(p.read_text(encoding='utf-8') != text)
p.write_text(text, encoding='utf-8')
