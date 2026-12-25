"""Count the cipher words that each letter's text gets from the table of the OTHER letter (decode.py), word by word.

A word counts as read only if every one of its groups has a value in the other letter's table and the result is the word as the
combined table spells it (the cipher's own spelling, *_words.txt). Switch numbers are not words.

  python targets/keppel1728/count.py
"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d

def norm(s): return re.sub(r'[^a-z]', '', s.lower().replace('j', 'i').replace('v', 'u'))

def words(letter):
    txt = ' '.join(l for l in (HERE / (letter + '_words.txt')).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    for t in txt.split():
        w, _, n = t.partition(':')
        yield w.replace('_', ' '), int(n or 1)

def count(letter):
    g = [(t, k, v) for _, t, k, v in d.decode_groups(letter) if k != 'switch']
    i = read = total = 0; out = []
    for w, n in words(letter):
        part = g[i:i + n]; i += n; total += 1
        if len(part) == 1 and part[0][1] == 'word':
            ok = part[0][2] is not None and norm(part[0][2]) == norm(w)
        else:
            ok = all(v is not None for _, _, v in part) and norm(''.join(v for _, _, v in part)) == norm(w)
        read += ok; out.append((w, ok))
    assert i == len(g), (letter, i, len(g))
    return read, total, out

if __name__ == '__main__':
    R = T = 0
    for x in 'AB':
        r, t, _ = count(x); R += r; T += t
        print('letter %s with %s: %d of %d cipher words (%.3f)' % (x, d.KEY[x], r, t, r / t))
    print('both: %d of %d (%.3f)' % (R, T, R / T))
