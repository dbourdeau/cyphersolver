"""Pieńkowski papers, fol. 11 (issue #4983): apply key.tsv to transcription.txt, write decryption.txt.
Run: python targets/pienkowski1864/decode.py [--test]   (--test: whole words in the German lexicon, this key against 2,000 shuffled keys)"""
import gzip, json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read().splitlines()
K = {p[0]: p[1][0] for p in (l.split('\t') for l in rd('key.tsv')[1:]) if len(p[0]) == 1}
L = [l.split() for l in rd('transcription.txt') if l.strip() and l[0] != '#']


def word(w, k):
    # X is c before h or k, else z
    if re.fullmatch(r'<[^?>]+>', w): return w
    s = re.sub(r'X(?=[YC-])', 'c', w)
    return re.sub(r'[A-Z]', lambda m: k.get(m[0], '?'), s)


out = [' '.join(word(w, K) for w in l) for l in L]
with open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# key.tsv applied to transcription.txt, unedited; X is printed c before h, k or a word break, else z\n' + '\n'.join(out) + '\n')
print('\n'.join(out))
words = re.sub(r'- ', '', ' '.join(w for l in L for w in l)).split()
sp = [w for w in words if not re.fullmatch(r'<[^?>]+>', w)]
letters = [c for w in sp for c in re.sub('<.>', '', w) if c.isalpha()]
print(len(letters), 'letter signs,', len(set(letters)), 'different;', len([w for w in sp if w != 'V']), 'spelled words,', sp.count('V'), 'times f,', len(words) - len(sp), 'other signs')
if '--test' in sys.argv:
    p = os.path.join(HERE, '..', '..', 'lang', 'lexicons', 'de.json.gz')
    if not os.path.exists(p): p = os.path.join('lang', 'lexicons', 'de.json.gz')
    t = str.maketrans({'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 's'})
    lex = {w.lower().translate(t) for w in json.load(gzip.open(p)) if len(w) >= 3}
    test = [re.sub(r'[^A-Z]', '', w) for w in sp if w != 'V' and '<?>' not in w]; test = [w for w in test if len(w) >= 3]
    hit = lambda k: sum(any(''.join(k[c] if c != 'X' else x for c in w) in lex for x in {k['X'], 'c' if k['X'] == 'z' else k['X']}) for w in test)
    rnd = random.Random(1); v = list(K.values()); r = []
    for _ in range(2000):
        rnd.shuffle(v); r.append(hit(dict(zip(K, v))))
    print('words of 3 letters or more in the German lexicon:', hit(K), 'of', len(test), '; best of 2,000 shuffled keys', max(r), ', mean %.1f' % (sum(r) / len(r)))
