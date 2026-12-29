"""Postcard "Sehnsucht" from Gretl to Hans, about 1905: apply key.tsv to transcription.txt, write decryption.txt. Run: python targets/gretlpostcard1905/decode.py [--test]"""
import gzip, itertools, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
K = dict(l.split('\t')[:2] for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().splitlines()[1:])
L = [l.strip().split(' / ') for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8') if l.strip() and l[0] != '#']
num = lambda w: [n.rstrip('"') for n in w.split('.')]
out = [' '.join(''.join(K[n] for n in num(w)) for w in l) for l in L]
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n').write('# key.tsv applied to transcription.txt, unedited\n' + '\n'.join(out) + '\n')
print('\n'.join(out)); print(sum(len(num(w)) for l in L for w in l), 'numbers,', sum(len(l) for l in L), 'words')
if '--test' in sys.argv:
    p = os.path.join(HERE, '..', '..', 'lang', 'lexicons', 'de.json.gz')
    if not os.path.exists(p): p = os.path.join('lang', 'lexicons', 'de.json.gz')
    lex = {w.lower() for w in json.load(gzip.open(p)) if len(w) >= 3}
    # n-gram score of the two lines (lang/lm.py, de-modern, order 4) for every order of the vowels and every start of the consonants
    sys.path.insert(0, os.getcwd()); from lang import lm
    M = lm.load('de-modern', 4, False); C = 'bcdfghklmnpqrstvwxyz'
    seq = [[int(n) for w in l for n in num(w)] for l in L]; r = []
    for v in itertools.permutations('aeiou'):
        for s in range(20):
            k = dict(enumerate(v, 1)); k.update({6 + i: C[(i + s) % 20] for i in range(20)})
            r.append((round(sum(M.score(''.join(k[n] for n in x)) for x in seq), 2), ''.join(v), C[s]))
    r.sort(reverse=True); print(len(r), 'keys (vowels 1-5, consonant at 6), best:', r[:4]); print('rank of a e i o u, b:', [x[1:] for x in r].index(('aeiou', 'b')) + 1, r[[x[1:] for x in r].index(('aeiou', 'b'))]); print('best start other than b:', next(x for x in r if x[2] != 'b'))
