# Which two French words can stand behind the groups d13 731, just before "deux mots"?
# Takes every pair of short words (up to 5 letters) that comes before a word of number
# (un, deux, trois, quelques) in a corpus of French books, writes both words in the
# cipher and counts the signs that must be changed, added or dropped to get the print.
# s may be the figure 3, as in the rest of the notice.
# Run from the folder:  python scripts/pairs.py
# Pair list: scripts/pairs_fr.tsv.gz, from 12.6 million words of French books, accents
# and apostrophes removed (so "j'ai mis" is the pair "ai mis"; the j is scored apart).
import gzip, collections
enc = {'a':'1','e':'2','i':'3','o':'4','u':'5','l':'6','m':'7','n':'8','r':'9'}
def cost(word, group):
    w = [enc.get(c, c) for c in word]
    row = list(range(len(group) + 1))
    for i, c in enumerate(w, 1):
        new = [i]
        for j, g in enumerate(group, 1):
            same = c == g or (c == 's' and g == '3')
            new.append(min(row[j-1] + (not same), row[j] + 1, new[j-1] + 1))
        row = new
    return row[-1]
by = collections.defaultdict(list); n = 0
for line in gzip.open('scripts/pairs_fr.tsv.gz', 'rt', encoding='utf-8'):
    a, b, k = line.rstrip('\n').split('\t'); n += 1
    by[cost(a, 'd13') + cost(b, '731')].append((int(k), a + ' ' + b))
print('pairs tried:', n)
for c in range(4):
    print('%d signs changed: %d pairs ' % (c, len(by[c])), ', '.join('%s (%d)' % (p, k) for k, p in sorted(by[c], reverse=True)[:16]))
print("with the elided word joined: j'ai mis =", cost('jai', 'd13') + cost('mis', '731'), " dis moi =", cost('dis', 'd13') + cost('moi', '731'))
