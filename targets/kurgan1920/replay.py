"""Check all 102 slots, including the two outside 01–29. No repairs."""
from pathlib import Path
from itertools import permutations
import csv, json

D = Path(__file__).resolve().parent
DIVIDED, POLYPHONY = False, {}
SOURCES = dict(key='key.tsv', transcription='wire.txt', reading='division.txt')
# _replay folds Latin letters only. Use a one-to-one ASCII transport on this alphabet.
ABC = 'абвгдежзиклмнопрстуфхцчшщьыюя'
def latin(c):
    return 'a' + 'bc'[ABC.index(c)//16] + 'abcdefghklmnopqr'[ABC.index(c)%16]

def table(word):
    route = (1, 10, 20, 29, 19, 9)
    out = {}
    for i, letter in enumerate(dict.fromkeys(word + ABC)):
        r, col = divmod(i, 6)
        code = route[col] + (r if col < 3 else -r)
        out[f'{code:02}'] = letter
    return out

def body(name):
    return [v for line in (D/name).read_text(encoding='utf-8').splitlines()
            if not line.startswith('#') for v in line.split()]

def check():
    with (D/'key.tsv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    key = {r['pair']:r['keyword'] for r in rows}
    train = {r['pair']:r['train'] for r in rows if r['train'] != '?'}
    assert key == table('курган') and len(key) == 29
    assert len(train) == 17 and train.items() <= key.items()
    for label, line in [('снаряд','сбитшчпзднвкущюцожяаглфьыхмер'),
                        ('затвор','збкущшсираглфьячпжотдмхыюцнев')]:
        t = table(label)
        assert ''.join(t[k] for k in sorted(t)) == line
    groups = body('wire.txt')
    assert len(groups) == 34
    all_pairs = []
    with (D/'decryption.tsv').open(encoding='utf-8') as f:
        for i,(g,row) in enumerate(zip(groups, list(csv.reader(f,delimiter='\t'))[1:],strict=True)):
            add = ('164320','023461')[i % 2]
            digits = f'{(int(g)-int(add))%1000000:06}'
            pairs = [digits[j:j+2] for j in (0,2,4)]
            all_pairs.extend(pairs)
            assert row == [f'G{i+1:02}',g,add,' '.join(pairs),
                           *[''.join(m.get(p,'?') for p in pairs) for m in (train,key)]]
    assert sum(p in train for p in all_pairs[72:]) == 27
    assert body('validation.tsv') == [x for p in all_pairs for x in (p,key.get(p,'?'))]
    words = body('division.txt')
    assert ''.join(w.strip('[]') for w in words) == ''.join(key.get(p,'?') for p in all_pairs)
    counted = [w for w in words if w != 'тчк']
    assert [w for w in counted if w.startswith('[')] == ['[шетыре?та]','[ж]','[сребнен?о]']
    text = json.loads((D/'profile.json').read_text(encoding='utf-8'))['outcome']['texts'][0]
    assert (len(counted),text['cipher_words'],text['holes']) == (19,19,3)
    return all_pairs,key,words,train

def mechanical():
    ps,key,_,_ = check()
    return [('36', [[(p,latin(key[p]) if p in key else None) for p in ps]])]

def reading():
    words = check()[2]
    return {'36':' '.join(''.join(latin(c) if c in ABC else '#' if c=='?' else c
                                  for c in w) for w in words)}

if __name__ == '__main__':
    ps,key,words,train = check()
    print('102 slots, 17/17 training cells, 27/30 training-key hits at G25–34, 16/19 strict words')
    print(' '.join(words))
    print('Anagrams agreeing with the fit:', *(''.join(p) for p in permutations('курган')
          if train.items() <= table(''.join(p)).items()))
