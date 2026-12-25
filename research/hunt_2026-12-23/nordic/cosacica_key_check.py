"""Two Latin cipher letters of 1655/56 in Diplomatica Cosacica 1a (R0000480, images 221-222 and 224-225)
against the key of targets/lilliecrona1657 (recovered blind from Swedish letters of 1657 by Viktor Kvant,
revised there), checked on the decipherments that lie beside them (images 235 left and right, and 220).
One reader, one pass. Control: the same key with its letter values shuffled over the same codes, 1000 times.
Run: python cosacica_key_check.py
"""
import csv, difflib, os, random, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
key = {}
for r in csv.reader((l for l in open(os.path.join(R, 'targets/lilliecrona1657/key.tsv'), encoding='utf8') if l[0].isdigit()), delimiter='\t'):
    key[int(r[0])] = '' if r[1] == 'NULL' else r[1]
# (cipher run, clear words of the same place)
RUNS = [
 ('3 27 12 32 5 17 36 70 79 3 35 45 36 8 10 9 8 5', 'dominum generalem'),
 ('30 27 49 69 5 17 36 70 79 3 16 71 36 16 8 9 83 99 47 17 70 5 29 8 15 8 10 16 17 37 70 6 44 71 18 99 10 32 33 17 107 36 6 17 80 29 30 3', 'dominum cancellarium exercitus zaparoviensis'),
 ('18 71 6 37 32 10 45 20 45 16 16 9 8 6 17 107 3 13 32 18 11 9 17 37 36 6 17 80 3 20', 'pastore ecclesiae kopyliensis'),
 ('600 3 6 9 70 80 17 71 3 26', 'slusia'),
 ('27 33 32 9 107 6 8 32 33 17 16 17 32 27 30 23', 'voleseovicio'),
 ('12 3 35 8 36 45 10 71 9 17 6', 'd generalis'),
 ('3 16 32 79 5 8 36 12 71 36 37 8 29 6 9 70 16 17 34 8', 'commendante sluciae'),
 ('3 20 12 3 35 8 36 45 10 71 9 17 3', 'b d generali'),
 ('18 10 17 36 16 17 18 45 5 3 10 71 35 32 37 7 17 70 79', 'principem ragotzium'),
 ('30 18 71 9 99 37 17 36 106 37 70 6 3 5 32 9 12 71 33 17 71 8', 'palatinatus moldaviae'),
 ('37 10 71 36 6 11 9 33 71 36 17 99 45', 'transsylvaniae'),
 ('3 16 31 34 36 27 3 1 37 71 10 102 99 10 47 32 10 70 79 3 18 8 10 23 9 8 35 71 37 32 6', 'chan tartarorum per legatos'),
 ('30 18 71 10 37 17 20 70 80 27 5 32 6 16 31 17 16 108 80', 'partibus moschicis'),
 ('23 12 32 36 8 16 3 16 8 10 37 71 79', 'donec certam'),
 ('41 17 12 71 79 30', 'fidam'),
 ('29 71 79 17 16 64 37 17 71 5 3', 'amicitiam'),
 ('27 10 8 15 23 18 32 9 32 36 17 71 8 29 45 33 8 10 37 45 102 70 10 21', 'rex poloniae evertetur'),
 ('3 12 70 16 71 37 70 6 3 80 9 70 16 8 36 80 17 6', 'ducatus slucensis'),
 ('18 10 32 37 8 16 37 17 32 36 8 5 3', 'protectionem'),
 ('12 70 71 6 9 8 35 17 32 36 8 6 3 13 11 32 70 17 8 36 6 107 5', 'duas legiones kyoviensem'),
 ('20 17 71 9 32 16 8 10 7 70 8 36 80 45 75', 'bialocerzuensem'),
 ('3 5 32 6 16 31 17 80', 'moschis'),
 ('29 18 71 10 17 16 37 70 10 70 79 3 18 32 9 83 17 16 17 37 70 80', 'pariturum pollicitus'),
 ('27 12 3 35 8 36 45 10 71 9 8 6', 'd generales'),
 ('30 12 300 16 17 36 16 8 9 83 71 10 70 80', 'd cincellarus'),
 # letter of 16 November 1656 O.S.
 ('16 32 36 37 10 71 20 18 32 9 69 36 32 6 3 18 10 32 27 8 70 17 37 71 2 41 17 12 8 29 9 17 20 8 10 37 71 102 8 14 70 8 3 71 10 5 71 200 80 70 5 18 6 17 80 6 8', 'contra polonos pro evita fide libertateque arma sumpsisse'),
 ('16 32 36 37 10 71 15 70 32 6 70 17 6', 'contra xu osuis'),
 ('17 36 8 15 70 17 37 71 10 8 33 17 32 9 8 36 37 8 10 3 16 70 18 17 8 10 17 36 37 27 16 8 10 70 17 16 17 20 70 6', 'in evitare violenter cupierint cervicibus'),
 ('34 9 17 0 3 17 70 36 35 8 36 12 32 80 33 17 36 16 17 8 36 12 32 6 61 70 8 36 8 62 70 3 80 70 8 3 80 20 5 27 14 70 71 5 3 14 98 32', 'alii iungendos vinciendos que nexu sue s r m quam quo'),
 ('5 32 9 12 71 33 17 71 8 29 33 37 10 17 70 6 14 70 8 2 18 71 9 99 37 17 36 17 80', 'moldaviae utriusque palatinis'),
 ('27 37 10 71 36 6 11 9 33 99 36 17 8 3 18 10 17 36 16 17 18 108 30 8 15 37 17 37 17 5 70 6 29 32 20 9 17 35 71 37 17 3', 'transylvaniae principi extitimus obligati'),
]
def dec(s, k): return ''.join(k.get(int(x), '?') for x in s.split())
def score(k):
    good = n = 0
    for c, p in RUNS:
        p = p.replace(' ', ''); d = dec(c, k)
        good += sum(b.size for b in difflib.SequenceMatcher(None, d, p, False).get_matching_blocks()); n += len(p)
    return good / n
if __name__ == '__main__':
    print(sum(len(c.split()) for c, _ in RUNS), 'groups in', len(RUNS), 'runs')
    for c, p in RUNS: print(f'{dec(c, key):62} {p}')
    print('clear letters matched in order: %.3f' % score(key))
    rnd = random.Random(1); codes = list(key); vals = [key[c] for c in codes]; out = []
    for _ in range(1000):
        v = vals[:]; rnd.shuffle(v); out.append(score(dict(zip(codes, v))))
    print('shuffled keys: mean %.3f, best %.3f' % (sum(out) / 1000, max(out)))
