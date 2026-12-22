"""Apply key.tsv to the code words of 10826 and 10827 and print the share with a value. Standard library only."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
STEMS = {'kneading': 'kneaded'}  # the only inflected form used


def lines(name):
    return [l.rstrip('\n') for l in open(HERE / name, encoding='utf-8') if l.strip() and not l.startswith('#')]


key = dict(l.split('\t')[:2] for l in lines('key.tsv')[1:])
print(len(key), 'code words in key.tsv')
total = valued = 0
for doc in ('10826', '10827'):
    words = ' '.join(lines(f'codewords_{doc}.txt')).split()
    exact = [w for w in words if w in key]
    stem = [w for w in words if w not in key and STEMS.get(w) in key]
    missing = [w for w in words if w not in exact and w not in stem]
    n = len(exact) + len(stem)
    total += len(words)
    valued += n
    print(f'{doc}: {len(words)} code words ({len(set(words))} distinct), exact {len(exact)}, stem {len(stem)}, '
          f'with a value {n}/{len(words)} = {n / len(words):.3f}; open: {" ".join(missing) or "none"}')
print(f'both: {valued}/{total} = {valued / total:.3f}')
