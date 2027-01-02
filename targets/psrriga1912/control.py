"""Two controls for the key page of letter 14/К (page 26, the carriage of dogs). Needs numpy.

  1. Free line breaks. The lines of the page were set by hand, so every other text gets the same freedom: the program
     picks the start of the page and all 30 line breaks for the most agreements. A line has 15 to 45 letters; the last
     line of a paragraph may be shorter, from 4.
  2. Guessed before, printed after. The lines are placed by the writer's own letters alone (period_letters.txt). Then
     the 25 fractions that had been guessed from the sense are looked up on the lines that have one possible place.

    python control.py                 both controls on page26_1901.txt and rules_1901.txt (about a minute)
    python control.py guide.txt ...   the first control on other texts too, e.g. the machine-read text of the whole volume,
        https://archive.org/download/ukazatelzheleznodorozhnyhparohodnyhiin75/ukazatelzheleznodorozhnyhparohodnyhiin75_djvu.txt"""
import pathlib, random, sys
import numpy as np
H = pathlib.Path(__file__).resolve().parent
AB = 'абвгдежзийклмнопрстуфхцчшщъыьэюяѣіѳѵ'
IX = {c: i for i, c in enumerate(AB)}
LINES, LO, HI, SHORT = 31, 15, 45, 4
SLIPS = {(1, 3): 'е', (3, 2): 'ѣ', (10, 5): 'а', (20, 1): 'п'}     # the writer's slips corrected by the page; 3/8 is left as it is


def rows(name):
    return [l for l in (H / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def writer():
    """(line, place) -> the letter the writer set there first"""
    told = {}
    for l in rows('period_letters.txt'):
        word, cells = l.split('|')
        for c, x in zip(word.strip(), cells.split(), strict=True):
            told.setdefault(tuple(map(int, x.split('/'))), c)
    return told


def load(text):
    """letters of a text, and for each letter the distance to the end of its paragraph (0 when over HI)"""
    a, ends = [], []
    for l in text.split('\n'):
        if l.startswith('# '):
            continue
        if (not l.strip() or l.startswith('¶')) and a:
            ends.append(len(a))
        a += [IX[c] for c in l.lower() if c in IX]
    ends.append(len(a))
    left = np.zeros(len(a), np.int16)
    for e in ends:
        for k in range(min(HI, e), 0, -1):
            left[e - k] = k
    return np.array(a, np.int16), left


def place(text, key):
    """most agreements over all starts and line breaks, and for each line every start that gives the maximum"""
    tx, left = text
    n = len(tx)
    cum = np.zeros((LINES, HI + 1, n), np.int16)           # agreements among the first k letters of a line begun at p
    for (a, b), c in key.items():
        hit = np.zeros(n, np.int16)
        hit[:max(n - b + 1, 0)] = tx[b - 1:] == IX[c]
        cum[a - 1, b:] += hit
    ends = [(k, np.ones(n, bool) if k >= LO else left == k) for k in range(SHORT, HI + 1)]
    back = np.full((LINES + 1, n + HI + 1), -999, np.int16)
    back[LINES, :n + 1] = 0
    for a in range(LINES - 1, -1, -1):
        for k, ok in ends:
            np.maximum(back[a, :n], np.where(ok, cum[a, k] + back[a + 1, k:n + k], -999), out=back[a, :n])
    best = int(back[0, :n].max())
    fore = np.full((LINES + 1, n + HI + 1), -999, np.int16)
    fore[0, :n] = 0
    for a in range(LINES):
        for k, ok in ends:
            np.maximum(fore[a + 1, k:n + k], np.where(ok, fore[a, :n] + cum[a, k], -999), out=fore[a + 1, k:n + k])
    return best, [np.flatnonzero(fore[a, :n] + back[a, :n] == best) for a in range(LINES)]


def best_of(text, key, step=60000, over=LINES * HI):
    """place() in pieces, to keep the memory small"""
    tx, left = text
    return max(place((tx[i:i + step + over], left[i:i + step + over]), key)[0] for i in range(0, len(tx), step))


def check_guesses(text, told, guessed):
    best, starts = place(text, told)
    sure = [(starts[a - 1][0] + b - 1, c) for (a, b), c in guessed.items() if len(starts[a - 1]) == 1]
    sure = [(p, c) for p, c in sure if p < len(text[0])]
    return best, sum(AB[text[0][p]] == c for p, c in sure), len(sure)


def main():
    told = writer()
    guessed = {(int(r[1]), int(r[2])): r[3] for r in (l.split('\t') for l in rows('key.tsv'))
               if r[0] == '26' and (int(r[1]), int(r[2])) not in told}
    keys = {'as the writer set them': {**told, **guessed},
            'slips corrected': {**told, **SLIPS, **guessed}}
    dog, rest = load((H / 'page26_1901.txt').read_text(encoding='utf-8')), load((H / 'rules_1901.txt').read_text(encoding='utf-8'))
    print(len(told), 'fractions with the writer\'s letter,', len(guessed), 'guessed')
    print('\n1. Free line breaks: most agreements')
    texts = {'page26_1901.txt': dog, 'rules_1901.txt': rest}
    texts.update({pathlib.Path(f).name: load(pathlib.Path(f).read_text(encoding='utf-8', errors='replace')) for f in sys.argv[1:]})
    for name, t in texts.items():
        print(f'   {name}, {len(t[0])} letters:', '; '.join(f'{best_of(t, k)} of {len(k)} {what}' for what, k in keys.items()))
    rnd, got = random.Random(1), []
    for _ in range(200):
        letters = list(keys['slips corrected'].values())
        rnd.shuffle(letters)
        got.append(best_of(dog, dict(zip(keys['slips corrected'], letters))))
    print(f'   page26_1901.txt, key letters shuffled 200 times: mean {np.mean(got):.1f}, most {max(got)}')
    print('\n2. Lines placed by the writer\'s letters alone: guessed letters that agree')
    best, hit, sure = check_guesses(dog, told, guessed)
    print(f'   page26_1901.txt: {hit} of {sure} on lines with one place (the writer\'s letters: {best} of {len(told)})')
    res = []
    for _ in range(300):
        p = rnd.randrange(len(rest[0]) - 2600)
        res.append(check_guesses((rest[0][p:p + 2600], rest[1][p:p + 2600]), told, guessed))
    hits, sures = sum(r[1] for r in res), sum(r[2] for r in res)
    print(f'   300 random passages of rules_1901.txt: {hits} of {sures} = {100 * hits / sures:.1f}%, most in one passage {max(r[1] for r in res)}')


if __name__ == '__main__':
    main()
