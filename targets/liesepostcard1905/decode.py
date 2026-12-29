"""Postcard from Liese to "Lieses Hans", about 1905: apply key.tsv to transcription.txt, write decryption.txt. Run: python targets/liesepostcard1905/decode.py [--test]"""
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
    A = 'abcdefghiklmnopqrstuvwxyz'
    r = sorted(((sum(''.join(A[(int(n) - s) % 25] for n in num(w)) in lex for l in L for w in l), s) for s in range(1, 26)), reverse=True)
    print('whole words in the German lexicon, by the number for a:', r[:4])
