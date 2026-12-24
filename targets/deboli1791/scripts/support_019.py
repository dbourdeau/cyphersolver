"""Align the reading texts/019_pl.txt with the raw decode of despatch 019 and count its words. Run from targets/deboli1791."""
import difflib, re, sys
sys.path.insert(0, 'scripts')
from decode_019 import corrected, key_a, key_k4, key_new, value
plain = lambda s: re.sub('[^a-z]', '', s.lower().translate(str.maketrans('ąćęłńóśźż', 'acelnoszz')))
keys = (key_new(), key_a(), key_k4())
dec = plain(''.join(value(g, keys) or '' for _, gs in corrected() for g in gs))
words = [w for l in open('texts/019_pl.txt', encoding='utf8') if l[0] != '#' for w in l.split()]
words = [w for w in words if re.search(r'\w|\[', w)]
text, own = '', []
for i, w in enumerate(words):
    s = plain(re.sub(r'\[.*?\]', '', w)); text += s; own += [i] * len(s)
hit = [0] * len(words); n = [own.count(i) for i in range(len(words))]
for m in difflib.SequenceMatcher(None, text, dec, autojunk=False).get_matching_blocks():
    for k in range(m.a, m.a + m.size): hit[own[k]] += 1
kind = lambda w: 'unread' if '[' in w else 'probable' if '?' in w else 'sure'
c = {k: sum(kind(w) == k for w in words) for k in ('sure', 'probable', 'unread')}
print(f'{len(words)} words: {c}; sure {c["sure"]/len(words):.1%}')
print(f'letters of sure words found in order in the decode: {sum(h for h, w in zip(hit, words) if kind(w)=="sure")} of {sum(x for x, w in zip(n, words) if kind(w)=="sure")}')
print('sure words with under half their letters in the decode:', [(w, f'{h}/{x}') for w, h, x in zip(words, hit, n) if kind(w) == 'sure' and x and h / x < .5])
