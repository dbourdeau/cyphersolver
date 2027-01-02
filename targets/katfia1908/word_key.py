"""Is the alphabet made from a word? Construction known from the Sudan telegram of 26 February 1914 (../sudan1914): write a word
without repeated letters, then the unused letters in order, I and J as one; fold the row in half, so that the first letter
pairs with the last. Every word of a word list is tried, and each alphabet is scored on the cipher letters alone.
python3 word_key.py [word list]      default /usr/share/dict/words      python3 word_key.py --check   FLAMINGO against key.tsv"""
import os, re, sys
from solve import letters, score, HERE
ABC = 'abcdefghiklmnopqrstuvwxyz'


def alphabet(word):
    row = ''.join(dict.fromkeys(word.replace('j', 'i') + ABC))
    key = dict(zip(row, reversed(row)))
    key['j'] = key['i']
    return key


if __name__ == '__main__':
    k = alphabet('flamingo')
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        K = dict(l.split('\t')[:2] for l in list(f)[1:])
    bad = [c for c in K if K[c] != k[c]]
    print('FLAMINGO gives key.tsv' if not bad else f'FLAMINGO differs at {bad}')
    if '--check' in sys.argv:
        sys.exit(bool(bad))
    path = sys.argv[1] if len(sys.argv) > 1 else '/usr/share/dict/words'
    with open(path, encoding='utf-8', errors='ignore') as f:
        words = sorted({w.strip().lower() for w in f if re.fullmatch('[A-Za-z]{3,15}', w.strip())})
    rows = {}
    for w in words:
        a = alphabet(w)
        rows.setdefault(tuple(sorted(a.items())), []).append(w)
    ct = letters()
    S = sorted(((score(ct, dict(a)), ws) for a, ws in rows.items()), key=lambda x: -x[0])
    print(f'{len(words)} words, {len(S)} different alphabets')
    for s, ws in S[:5]:
        print(f'{s:.3f}', ', '.join(ws[:4]))
