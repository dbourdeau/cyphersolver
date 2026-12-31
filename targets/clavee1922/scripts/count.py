"""Count cipher words and holes per letter from texts/<letter>_cipher.txt (run id first on each line).
A word is a whitespace token; a token with {..} (a slip) or [..] (not read) is a hole. A slip marked {..}+ is
counted as read: a clear of the time on the same document (pencil or typed over the run, or a clear copy) gives the
right word (the clerk-slip rule, 28 Dec 2026). Slips copied as such by the gloss stay holes. Writes nothing."""
import pathlib, re
T = pathlib.Path(__file__).resolve().parent.parent
tot = [0, 0]
for f in sorted((T / 'texts').glob('*_cipher.txt')):
    w = [t for l in f.read_text(encoding='utf-8').splitlines() if l and l[0] != '#' for t in l.split()[1:]]
    h = sum(1 for t in w if ('{' in t and '}+' not in t) or '[..' in t)
    sl = sum(1 for t in w if '}+' in t)
    tot[0] += len(w); tot[1] += h
    print(f'{f.name[:-11]}\t{len(w)} words\t{h} holes\t{sl} glossed slips counted read\tread share {(len(w) - h) / len(w):.3f}')
print(f'all\t{tot[0]} words\t{tot[1]} holes\t{(tot[0] - tot[1]) / tot[0]:.3f}')
