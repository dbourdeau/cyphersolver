"""Count read words in a cyphersolver reading (reading_es.md format).

Hole rule (from the reading's header): a word containing '[' (unread or unvalued sign, [?word]) or '(' (supplied
letters) is a hole. Also: the body starts at '## Page 1'; '## ' lines and the clear opening in *italics* are not
cipher words; 'S. M.' and 'S. A.' count as one word (our convention; --sm-two-words counts them as two, which
gives the maintainer's base of 588). Prints totals and, with --list, the holes.
Usage: python3 count_reading.py READING [--list] [--sm-two-words]
"""
import re, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument('reading'); ap.add_argument('--list', action='store_true')
ap.add_argument('--sm-two-words', action='store_true', help='count S. M. and S. A. as two words each (the maintainer\'s 588)')
a = ap.parse_args()
t = open(a.reading, encoding='utf8').read()
body = t[re.search(r'^## Page 1.*$', t, re.M).end():]
body = re.sub(r'^##.*$', '', body, flags=re.M)
body = re.sub(r'\*[^*]*\*', ' ', body)                     # clear text in italics is not cipher
if not a.sm_two_words: body = re.sub(r'S\. ([AM])\.', r'S.\1.', body)   # one word unless --sm-two-words
body = re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '.join(['[...]'] * int(m.group(1))), body)   # [... n] = n unread words
toks = [w.strip('.,;:!?¿¡"«»') for w in body.split()]
toks = [w for w in toks if w and re.search(r'\w|\[', w)]
holes = [w for w in toks if '[' in w or '(' in w]
n, h = len(toks), len(holes)
print(f"{a.reading}: {n - h} of {n} words read = {100*(n-h)/n:.1f}% ({h} holes)")
if a.list: print(' | '.join(holes))
