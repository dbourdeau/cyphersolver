"""count_reading.py READING_WORDS DECODE : checks that the word-divided reading, taken with the values of the book, is letter for letter
the mechanical decode (u/v, i/j not distinguished), then counts words. A group of the book for several words counts as one word."""
import re, sys, math, difflib
T = '\n'.join(l for l in open(sys.argv[1], encoding='utf8').read().split('\n') if not l.startswith(('#', '[')))
T = re.sub(r'\{[^}]*\}', ' ', T)
sq = lambda s: re.sub(r'[^a-zé]', '', s.lower()).replace('v', 'u').replace('j', 'i')
a = sq(re.sub(r'<([^|>]*)\|[^>]*>', r'\1', T))
D = '\n'.join(re.sub(r'^\d{4}[GD] \d+', '', l) for l in open(sys.argv[2], encoding='utf8') if l[0] != '#')
b = sq(re.sub(r'\{[^}]*\}', ' ', D))
if a != b:
    for o, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if o != 'equal': print('differs: reading', a[max(0, i - 12):j + 8], '| decode', b[max(0, k - 12):l + 8])
else: print('reading = decode, letter for letter:', len(a), 'letters')
w = [x for x in T.split() if re.search(r'[a-zA-Z]', x)]
bad = [x for x in w if x[0] == '<']
print('cipher words', len(w), 'read', len(w) - len(bad), 'not read', len(bad), 'share', math.floor(10000 * (len(w) - len(bad)) / len(w)) / 10000)
print(' '.join(bad))
