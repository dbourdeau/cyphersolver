"""How many spelled cipher words stand, in order, in clear copy [A]? True key against 1,000 shuffled keys. Run in this folder.
Not a blind test: the clear copies were found after the decode, but by the same team."""
import random, re, unicodedata
from difflib import SequenceMatcher
from decode import key, load
norm = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('ij', 'y').replace('v', 'u').replace('j', 'i')
text = open('clear_copies.txt', encoding='utf-8').read().split('[A]')[1].split('[B]')[0].split('\n')[2]
clear = [norm(w) for w in re.sub(r"tresbonne", 'tres bonne', text).replace("qu'", 'qu').replace("d'", 'd ').split()]
words = [w for w in load() if all(g in key for g in w)]


def score(k):
    out = [norm(''.join(k[g] for g in w)) for w in words]
    return sum(m.size for m in SequenceMatcher(None, out, clear, autojunk=False).get_matching_blocks()), out


hits, out = score(key)
random.seed(1677)
codes, letters, best = list(key), list(key.values()), []
for _ in range(1000):
    random.shuffle(letters)
    best.append(score(dict(zip(codes, letters)))[0])
print(f'{hits} of {len(words)} spelled words the same and in order; shuffled keys: best {max(best)}, mean {sum(best)/1000:.1f}')
for tag, i1, i2, j1, j2 in SequenceMatcher(None, out, clear, autojunk=False).get_opcodes():
    if tag != 'equal' and i2 > i1:
        print('cipher:', ' '.join(out[i1:i2]), '| clear:', ' '.join(clear[j1:j2]))
