"""Apply key.tsv to transcription.txt: python3 -I -B decode.py > decryption.txt ; with --tsv, one word per line.
33, 37, 38, 39, 43 name the table and hold until the next one. ; or : ends a word, and so do {clear} words. ? = no value in key.tsv."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
IND = {'33', '37', '38', '39', '43'}
key = {}
for l in open(os.path.join(D, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]:
    if l:
        t, n, v = l.split('\t')[:3]; key[t, n] = v
def words():
    ind = None; cur = []; loc = None
    for l in open(os.path.join(D, 'transcription.txt'), encoding='utf-8'):
        if l[0] == '#':
            if cur: yield loc, ind, cur; cur = []
            continue
        lab, rest = l.rstrip('\n').split(' ', 1)
        for x in re.findall(r'\{clear\}|[;:]|\d+', rest):
            if not x.isdigit():
                if cur: yield loc, ind, cur; cur = []
            elif x in IND:
                if cur: yield loc, ind, cur; cur = []
                ind = x
            elif ('word', x) in key:
                if cur: yield loc, ind, cur; cur = []
                yield lab, 'word', [x]
            else:
                if not cur: loc = lab
                cur.append(x)
    if cur: yield loc, ind, cur
if __name__ == '__main__':
    if '--tsv' in sys.argv:
        print('place\ttable\tnumbers\tvalue')
        for p, t, w in words(): print(p, t, ' '.join(w), key['word', w[0]] if t == 'word' else ''.join(key.get((t, n), '?') for n in w), sep='\t')
    else:
        last = None
        for p, t, w in words():
            v = '<' + key['word', w[0]] + '>' if t == 'word' else ''.join(key.get((t, n), '?') for n in w)
            print(('' if last is None else '\n') + p + ' ' + v if p != last else ' ' + v, end=''); last = p
        print()
