"""Words read in the sixteen transcribed runs of cipher B. Reads key.txt and the two run files; writes words.tsv."""
import os
import re
H = os.path.dirname(os.path.abspath(__file__))
K = {}
for l in open(os.path.join(H, 'key.txt'), encoding='utf-8'):
    if l[0] not in '#\n':
        for n in re.findall(r'\d+', l.split('(')[0]):
            K[n] = l[0]
# lengths of the words in each run, by the gloss or the sense
DIV = {'R1': [9], 'R2': [2, 4], 'R3': [2, 7], 'R4': [8], 'R5': [7], 'R5b': [4], 'R6': [7], 'R7': [2, 3, 2],
       'R8': [5, 2, 3, 7], 'R9': [6], 'H1': [8], 'H2': [2, 8], 'H3': [9], 'H4': [9], 'H5': [2, 6], 'H6': [9]}
NOT = {('R4', 0): 'the cipher has ninguens, the gloss ninguem', ('H2', 1): '33 doubtful', ('H6', 0): '3 doubtful'}
groups = words = read = sure = 0
with open(os.path.join(H, 'words.tsv'), 'w', encoding='utf-8') as out:
    out.write('scan\trun\tnumbers\tdecoded\tgloss\tread\tnote\n')
    for page in ('m0063', 'm0062'):
        for l in open(os.path.join(H, page + '_runs.txt'), encoding='utf-8'):
            if l[0] != '@':
                continue
            rid, rest = l[1:].split(None, 1)
            body, _, gloss = [x.strip() for x in rest.split('|')]
            gloss = re.sub(r'\s*\(.*$', '', gloss.split(':', 1)[1]).strip()
            t = [x for x in body.split('.') if x != '#']
            assert sum(DIV[rid]) == len(t), rid
            groups += len(t)
            i = 0
            for j, n in enumerate(DIV[rid]):
                w, i = t[i:i + n], i + n
                d = ''.join(K.get(x.rstrip('*'), '?') for x in w)
                note = NOT.get((rid, j), '')
                ok = '?' not in d and not note
                doubt = any('*' in x for x in w) or (rid == 'H4')
                words += 1
                read += ok
                sure += ok and not doubt
                if ok and doubt:
                    note = 'a sign under a blot, settled by the gloss'
                out.write('\t'.join([page, rid, '.'.join(w), d, gloss, 'yes' if ok else 'no', note or '-']) + '\n')
print('letter groups %d; words %d; read %d (%.3f); without the two words with a blotted sign %d' % (groups, words, read, read / words, sure))
