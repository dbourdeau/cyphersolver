"""Regenerate the interlinear of the letter from transcription.txt and key.tsv (leopold1680).

Usage: python targets/leopold1680/decode.py
Written for this repository (15 lines of logic); reproduces the 20 interlinear rows of issue #2501 by prinz-ai.
Treatments that are not a plain table lookup are listed in OVERRIDES: the unbarred 36 (line 2, group 4), the four
silent 224, and the three groups the submitter proposes to cancel (181? line 6.4, 104? line 15.3, 14 line 19.10).
"""
import re, pathlib
here = pathlib.Path(__file__).parent
key = {}
for l in (here / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip():
        continue
    n, v, kind = l.split('	')[:3]
    if kind.startswith(('letter', 'syllable')):
        key[int(n)] = v.upper() + ('?' if '(open)' in kind else '')
WORDS = {44, 48, 72, 119, 139, 150, 154, 202}
OVERRIDES = {(2, 4): '[36]', (6, 4): 'x', (15, 3): 'x', (19, 10): 'x'}
for l in (here / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip():
        continue
    ln, rest = l.split(':', 1)
    out = []
    for i, t in enumerate(rest.split(), 1):
        v = int(re.sub(r'\D', '', t))
        if (int(ln), i) in OVERRIDES:
            out.append(OVERRIDES[(int(ln), i)])
        elif v == 224:
            out.append('(null)')
        elif v in WORDS:
            out.append('[%d]' % v)
        elif key.get(v, '').endswith('?'):
            out.append('[%d?]' % v)
        else:
            out.append(key.get(v, '<%d>' % v))
    print('%02d' % int(ln), ' '.join(out))
