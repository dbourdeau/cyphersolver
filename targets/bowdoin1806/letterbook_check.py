"""Compare the code places of groups.tsv with Bowdoin's letterbook copy (letterbook.tsv).

Counts the places where the letterbook keeps the figures (and checks they are the same numbers) and the places where
it writes the words in clear (and checks they are the words the key gives). No key value is used to read the letterbook.

  python targets/bowdoin1806/letterbook_check.py
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent


def rows(name):
    with open(HERE / name, encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]


def main():
    rc = rows('groups.tsv')
    fc = rows('letterbook.tsv')
    assert len(rc) == len(fc), 'one letterbook row per code place'
    words = {'A': 'lord lauderdale', 'B': 'his lordship', 'C': 'lord yarmouth'}
    n = {'figures': 0, 'figures_same': 0, 'clear': 0, 'clear_same': 0, 'moved': 0}
    for r, f in zip(rc, fc):
        assert (r[0], r[1], r[2]) == (f[0], f[1], f[2]), (r[:3], f[:3])
        rnums = re.findall(r'\d+', re.sub(r'[\[\]]', '', r[3]))  # 50[1]: digit lost at the edge, supplied
        if f[6] == 'figures':
            n['figures'] += 1
            fnums = re.findall(r'\d+', f[4])
            n['figures_same'] += fnums == rnums
        else:
            n['clear'] += 1
            text = re.sub(r'\s+', ' ', re.sub(r'~~[^~]*~~|\[[^\]]*\]', ' ', f[4])).lower()
            hit = words[r[2]] in text
            n['clear_same'] += hit and f[6] == 'yes'
            n['moved'] += f[6] == 'moved' and hit
    print('code places: %d' % len(rc))
    print('letterbook keeps the figures: %d (same numbers: %d)' % (n['figures'], n['figures_same']))
    print('letterbook writes the words in clear: %d (the key\'s words at the same place: %d; same words two words earlier in the same sentence: %d)'
          % (n['clear'], n['clear_same'], n['moved']))


if __name__ == '__main__':
    main()
