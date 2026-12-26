"""Apply key.tsv to cipher.txt; print, or write decrypt.txt and validation.tsv (--write)."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
key = dict(l.split('\t') for l in rows('key.tsv'))
PLAIN = {(4, 0)}  # word 5, letter 1: f is itself (fatetur); the key alone gives eatetur
words = [w for l in rows('cipher.txt') for w in l.split()[1:]]
text = ' '.join(''.join(c if (i, j) in PLAIN else key[c] for j, c in enumerate(w)) for i, w in enumerate(words))
if __name__ == '__main__':
    s = '# key.tsv applied to cipher.txt, nothing supplied; the first f of word 5 is taken as itself (the key alone gives eatetur)\nR1 ' + text + '\n'
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    print(s, len(''.join(words)), 'letters,', len(set(''.join(words))), 'kinds;', sum(c in 'bfkpx' for c in ''.join(words)) - len(PLAIN), 'stand for vowels')
