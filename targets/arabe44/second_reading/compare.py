"""Do the two transcriptions of Arabe 44, f. 182r, made in two separate sessions, agree sign for sign? Prints the result."""
import re, os
H = os.path.dirname(os.path.abspath(__file__))
a = [w.split() for l in open(H + '/../transcription.txt', encoding='utf8') if re.match(r'l\d:', l) for w in l.split(':', 1)[1].split('/')]
b = [w.split() for l in open(H + '/signs.txt', encoding='utf8') if re.match(r'\d ', l) for w in l[2:].split('|')]
print('words', len(a), len(b), '| signs', sum(map(len, a)), sum(map(len, b)), '| same word lengths', [len(w) for w in a] == [len(w) for w in b])
pairs = [(x, y) for u, v in zip(a, b) for x, y in zip(u, v)]
ab, ba = {}, {}
for x, y in pairs: ab.setdefault(x, set()).add(y); ba.setdefault(y, set()).add(x)
print('shapes', len(ab), len(ba), '| one name for one name throughout:', all(len(v) == 1 for v in ab.values()) and all(len(v) == 1 for v in ba.values()))
key = lambda p: {l.split('\t')[0]: [] for l in open(p, encoding='utf8').read().split('\n')[1:] if l}
k1, k2 = key(H + '/../key.tsv'), key(H + '/key.tsv')
for p, k in ((H + '/../key.tsv', k1), (H + '/key.tsv', k2)):
    for l in open(p, encoding='utf8').read().split('\n')[1:]:
        if l: k[l.split('\t')[0]] += l.split('\t')[1].split('/')
print('same letter for every shape:', all(sorted(k1[x]) == sorted(k2[y]) for x, y in set(pairs)))
